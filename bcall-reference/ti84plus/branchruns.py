"""Replay the observed predecessors of untried app paths and try new UI inputs."""
from routes import db,cache,packages,routes,out as maps
from pathlib import Path
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import subprocess,json,os,sys
out=cache/'branches'
study=json.loads(Path('app-routes.json').read_text())
left={k:v for k,v in study['selectors'].items() if not v['runs']}
assert len(left)==168
roots=defaultdict(set)
def offset(node):
    p,i=node.split(':')
    return int(p)*16384+int(i,16)-16384
for k,v in left.items():
    for status,a,p,pc,chain,_ in v['sites']:
        if status=='path':roots[a].add(chain[0])
def replay():
    # Choose runs covering each observed start, preserving both models where possible.
    selected=[]
    for a,nodes in sorted(roots.items()):
        for model in db['apps'][a]['launch']:
            cover={}
            for tag in study['trials']:
                if not tag.startswith(a+'-'+model+'-'):continue
                seen=(maps/(tag+'.map')).read_bytes()[-16384*db['apps'][a]['pages']:]
                cover[tag]={x for x in nodes if seen[offset(x)]}
            while cover:
                tag=max(cover,key=lambda t:(len(cover[t]),-len(routes[t.split('-')[2]])))
                hit=cover.pop(tag)
                if not hit:break
                selected.append(tag)
                for ss in cover.values():ss.difference_update(hit)
    return selected
def run(tag):
    a,m,r=tag.split('-')
    pages=apps[a][0]
    image=bytearray(base[m])
    shift=int(r.startswith('mirageBack'))
    for n,page in pages.items():
        i=({'3':21,'4':41}[m]-shift-n)*16384
        assert image[i:i+16384]==b'\xff'*16384
        image[i:i+16384]=page
    if r.startswith(('mirage','parser')):
        other='a45d54ad32a9' if r.startswith('parser') else 'a1ec155203e1'
        for n,page in apps[other][0].items():
            i=({'3':21,'4':41}[m]-(0 if shift else len(pages))-n)*16384
            assert image[i:i+16384]==b'\xff'*16384
            image[i:i+16384]=page
    env=dict(os.environ,BRANCH_INPUT=str(out/(a+'.watch')),BRANCH_LOG=str(out/(tag+'.edge')),APP_MAP=str(out/(tag+'.map')))
    for key in ('APP_CLASSIC','FIXTURE_BOOT','BM_PREFIX','APP_SHIFT','SECOND_APP','MAKE_PROGRAM'):env.pop(key,None)
    if r.startswith('parser'):env['FIXTURE_BOOT']='1'
    if shift:env['APP_SHIFT']='1'
    if r.startswith(('mirageDown','parser')) or shift:env['SECOND_APP']='1'
    if r in ('bmprefix','twoBM'):env['BM_PREFIX']='2' if r=='twoBM' else '1'
    if r in prep:env['MAKE_PROGRAM']='1'
    p=subprocess.run([out/'rec',m,str(len(pages)+int(r.startswith(('mirage','parser')))),*routes[r].split()],input=image,capture_output=True,timeout=100,env=env,check=True)
    (out/tag).write_bytes(p.stdout)
    hits={line.split()[2] for line in p.stdout.decode().splitlines() if line.startswith('E ')}&left.keys()
    print(tag,*sorted(hits),flush=True)
from branchkeys import new,prep
def experiments():
    tags=[]
    for r in "cubic quartic roots unity6 linear tenth complex real triple odd even".split():
        new["0e760c"]["control"+r]=routes[r]
    for prefix,tests in new.items():
        a,=[a for a in db['apps'] if a.startswith(prefix)]
        for r,keys in tests.items():
            routes[r]=keys
            for m in db['apps'][a]['launch']:tags.append(f'{a}-{m}-{r}')
    return tags
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    emu=Path('.cache/tilem-2.0/emu')
    subprocess.run(['cc','-O3','-DAPP_BRANCHES','-I',emu,'ti84plus/apptrace.c',emu/'libtilemcore.a','-lm','-Wl,--wrap=time','-o',out/'rec'],check=True)
    apps={a[:12]:v for a,v in packages().items()}
    base={'3':Path('.cache/ti83plus.rom').read_bytes(),'4':(cache/'model4.bin').read_bytes()}
    tags=replay()+experiments()
    from appflow import decode
    for v in left.values():
        for status,a,p,pc,chain,_ in v['sites']:
            if status!='path':continue
            for node in chain[1:-1]:
                page,i=divmod(offset(node),16384)
                end,t,fall,k=decode(apps[a][0][page],i)
                if fall and t is not None:roots[a].add(node)
    for a in {t[:12] for t in tags}:
        (out/(a+'.watch')).write_text(''.join(n+'\n' for n in sorted(roots[a])))
    if sys.argv[1:]:tags=[t for t in tags if t.split('-')[2] in sys.argv[1:]]
    print('Trials',len(tags),flush=True)
    with ThreadPoolExecutor(4) as pool:list(pool.map(run,tags))
