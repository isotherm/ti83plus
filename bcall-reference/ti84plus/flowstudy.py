from routes import db,pending,pool,out,routes,trials
from appdata import read_trace
from appflow import walk,local_evidence,test_decode
from corpus import packages,cache
from collections import Counter,defaultdict
from pathlib import Path
import json
test_decode()
runs=defaultdict(list)
for a,m,route in trials():runs[a].append(out/f'{a}-{m}-{route}.map')
apps={a[:12]:v for a,v in packages().items()}
sites=defaultdict(dict)
for k,v in pending.items():
 for a,p,pc,op in v['sites']:
    sites[a][p,int(pc,16)-16384]=k
old=json.loads(Path('evidence.json').read_text())
new={l[:4]:l.split()[1] for l in (cache/'dispatch').read_text().splitlines()}
records=defaultdict(list)
results=defaultdict(list)
for a in sorted(pool):
 pages,names=apps[a]
 seeds=set()
 for file in sorted(runs[a]):
    tag=file.stem
    _,model,route=tag.split('-')
    raw=file.read_bytes()[-16384*len(pages):]
    seeds.update(divmod(j,16384) for j,c in enumerate(raw) if c)
    for k,site,dest,step,jump,x,e,y in read_trace(file.with_suffix('')):
        if k not in pending:continue
        p=(21 if model=='3' else 41)-int(site[:2],16)
        i=int(site[2:],16)-16384
        assert sites[a][p,i]==k and (p,i) in seeds
        target=old[k]['target'] if model=='3' else new[k]
        assert dest==target.replace(':','') and x[:6]==e[:6] and int(x[6],16)-int(e[6],16)==(0 if jump else 6),(tag,k,site,dest,target)
        if y:assert not jump and x[6]==y[6]
        records[k].append((tag,site,step,jump,target,x,y))
 pred,inside=walk(pages,seeds)
 for loc,k in sites[a].items():
    p,i=loc
    status='entry' if any(r[0].startswith(a) and int(r[1][2:],16)==i+16384 and int(r[1][:2],16)==(21 if r[0][13]=='3' else 41)-p for r in records[k]) else 'pc' if loc in seeds else 'path' if loc in pred else 'operand' if loc in inside else 'unknown'
    other,reason=local_evidence(pages[p],i,k)
    if status=='unknown' and other:status=other
    chain=[]
    node=inside[loc] if status=='operand' else loc
    while node in pred:
        chain.append('%d:%04X'%(node[0],node[1]+16384));node=pred[node]
    results[k].append([status,a,p,f'{i+16384:04X}',chain[::-1],reason])
(cache/'analysis.json').write_text(json.dumps([results,records]))
print(Counter(t[0] for rs in results.values() for t in rs),sum(map(bool,records.values())),sum(map(len,records.values())))
