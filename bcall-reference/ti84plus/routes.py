"""Try menu and editor routes on private copies of the candidate packages."""
from corpus import cache,packages
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os,json,subprocess,sys
out=cache/'routes'
db=json.loads(Path('app-sites.json').read_text())
pending={k:v for k,v in db['selectors'].items() if v['sites'] and not v['samples'] and not v.get('controlled')}
assert len(pending)==251
pool={a for v in pending.values() for a,*_ in v['sites']}
routes={'menu':'1 9 0 1 9 22 9 3 9 1a 9 35 34 33 32 31 f 37 9 31 36 32 31',
        'field':'22 9 0 22 9 1a 9 12 9 1 3 9 31 32 33 34 35 36 37 31 36 32'}
focused={
 '00b78':{'mode':'22 0 37 1 1 1 3 9 36 37 36 35 9 1 1 1 1 1 1 1 1 36 37 35 28 9 31 0 36 31 1 1 3 4 2 9 1 9 36 37 36 34 1 1 1 9',
 'plot':'22 0 35 28 9 31 0 32 3 3 36 32 1 9 36 37 20 9 22 9 1a 9 4 3 2 1 36 37 36 35 9 9 1 3 3 1 1 1 1 1 1 1 1 1 1 36 37 36 31 1 3 4 2',
 'stat':'22 0 36 35 9 1 3 9 1 1 1 1 1 1 36 37 36 35 1 9 1 3 3 3 9 1 1 1 1 1 36 37 36 34 1 9 36 31 9 1 9 3 9'},
 '291c24':{'surface':'9 35 35 9 28 9 31 0 32 3 1 2 4 33 9 34 1 9 35 9 22 9 31 0'},
 '0e760':{'poly':'9 9 31 22 9 1a 9 22 9 31 0 32 33 34 35 9 31 31','simul':'9 1a 31 22 9 1a 9 12 9 22 9 22 9 1a 9 31 0 32 33 34 35 9 31 31'},
 '284e3':{'unit':'9 1a 9 9 22 9 1 9 9 3 9 31 32 33 34 35','vector':'9 23 9 9 22 9 1a 9 12 9 31 32 33 34 35 1 9','data':'9 12 9 22 9 1a 9 12 9 31 32 33 34 35 1 9'},
 '7a1a0':{'offline':'0 0 0 1a 0 22 9 1a 9 12 9 9 1 9 31 9'},
 '5ce2d':{'none':'0 32 0 35 9 34 9 33 9 32 9 31 9'},
 'b26b98':{'range':'9 12 9 9 1 9 1 9 31 32 33 34 35 9','logger':'9 1a 9 1 9 1 9 31 32 33 34 35 9'},
 '72cdea':{'defaults':'12 9 1 9 1 9 1 9 1 9 1 9 f 13 9 1 9 1 9','pic':'1a 23 9 1 9 1 9 f f 13 9 9 1 9 1 9 1 9'},
 '541cb':{'water':'30 16 1a 30 14 9 35 9 9 31'}
}
more={
'0e760':{**{label:'9 9 '+'3 '* (n-2)+'9 31 '+' '.join(t+' 9' for t in terms.split())+' 31 0 0 0 0 0 0 31 0'
 for label,n,terms in [('cubic',3,'22 1a 12 23'),('quartic',4,'22 1a 12 23 1b'),('quintic',5,'22 1a 12 23 1b 13'),('complex',2,'22 21 22'),('tenth',10,'22 1a 12 23 1b 13 24 1c 14 22 22'),('real',2,'22 12 1a')]},
 'roots':'9 9 1 3 9 31 22 9 21 9 22 9 31 0 0 0 0 31 0'},
'291c24':{'three':'9 35 35 12 28 a 30 22 9 34 1 1 1 3 9 31 0 0 0 32 3 1 2 4 33 9 34 1 9 35 9 22 9 31 0','diff':'9 35 35 1a 28 9 1 9 34 1 1 1 31 0 32 3 1 2 4 33 9 35 9'},
'00b78':{'stats':'22 0 20 9 22 9 1a 9 12 9 36 37 20 3 9 9 0 36 37 36 35 9 1 3 9 1 9 1 9 1 9 1 9 1 9 1 9 36 37 36 31 1 3 4 9'},
'284e3':{'lists':'9 12 35 9 22 9 1a 9 12 9 1 3 9 31 32 33 34 35 34 9 9','convert':'9 1a 9 9 22 9 1 1 3 1 4 9 1a 9 1 1 1 1 1 1 1 1 1 1 1 1 31'},
'541cb':{'edit':'30 16 1a 30 14 2 2 3 36 38 30 16 38 2 4 1 9 f 30 16 1a 30 14 9 35 9'},
'b26b98':{'gauge':'9 9 1 1 9 22 9 1a 9 1 9 1 9 1 9 1 9 1 9 1 9 9'},
'72cdea':{'next':'13 9 1 9 1 9 1 9 1 9 1 9 1 9 1 9 1 9 1 9 1 9 1 9 1 9 1 9'}}
for prefix,runs in more.items():focused[prefix].update(runs)
extra={'0e760':{**{label:'9 9 '+('2 ' if n==1 else '3 '*(n-2))+'9 31 '+' '.join(t+' 9' for t in terms.split())+' 31 0 0 0 0 0 0'
 for label,n,terms in [('linear',1,'1a 23'),('unity',3,'22 21 21 22'),('unity4',4,'22 21 21 21 22'),('unity6',6,'22 21 21 21 21 21 22'),('triple',3,'22 12 12 22'),('zero',3,'22 21 22 21'),('odd',5,'12 11 23 21 11 1b 11 13 1a'),('even',6,'22 21 1a 21 12 21 23')]},
 'matrix':'9 1a 31 22 9 1a 9 12 9 22 9 22 9 1a 9 31 0 0 31 0'},
'ce6b7':{'local':'22 0 37 1 1 1 1 1 1 1 1 9 36 37 36 35 9 1 3 9 1 1 1 1 1 1 1 36 37 36 34 1 9 36 31 9 1 9 3 9 36 37 20 9 22 9 1a 9'},
'62c1b':{'help':'0 0 9 9 0 36 21 0 a 0 35 34 33 32 31 9 0 36 21 0 a 0 9'},
'23e38':{'paste':'9 0 36 21 0 a 0 9 0 f 35 36 21 a 0 9 0 36 37 1f 3 3 9 30 2f 9 36 21 a 9 0 9'},
'11210':{'library':'9 0 9 1 9 1 9 9 1 9 31 35 9 0'},
'291c24':{'rotate':'9 35 35 12 31 0 0 0 0 1 3 4 2 32 1 3 4 2 9 33 9 0 35 35 22 9'},
'541cb':{'long':'30 16 1a 30 14 30 16 1a 30 14 30 16 1a 30 14 30 16 1a 30 14 30 16 1a 30 14 30 16 1a 30 14 4 1 2 3 9 35 9'}}
for prefix,runs in extra.items():focused.setdefault(prefix,{}).update(runs)
last={'0e760':{**{label:'9 9 '+'3 '*(n-2)+'9 1 3 9 31 22 9 22 a 36 19 9 '+'1a 9 '*(n-2)+'22 9 31 0 0 0 0 0 0' for label,n in [('imaginary',2),('imag3',3),('imag4',4),('imag5',5)]},
 'pair':'9 9 3 3 9 31 22 9 11 1a 9 1a 9 11 1a 9 22 9 31 0 0 0 0 0',
 'degenerate':'9 9 3 3 9 31 22 9 21 9 21 9 21 9 21 9 31 0 0 0'},
'11210':{'dummy':'9 13 0 0 9 0 9 f 9','info':'9 22 0 0 9 f 0 9','viewlog':'9 24 0 1 1 4 4 9 f 0'},
'62c1b':{'translate':'0 0 9 0 9 0 36 21 0 a 0 35 34 33 32 31 9 0 36 21 0 a 9 0'},
'23e38':{'equation':'0 0 9 0 35 36 21 0 a 0 9 0 36 37 1f 3 3 9 30 2f 9 36 21 a 9 0 9'},
'00b78':{'table':'22 0 36 34 1 1 1 3 9 1 3 9 36 31 22 9 1a 9 1 2 3 4 9 36 37 36 2b 9 1 9 36 37 36 2c 1 9 36 37'}}
for prefix,runs in last.items():focused.setdefault(prefix,{}).update(runs)
catalog={'00b78':{'chars':'22 0 36 21 3 9 3 1 1 2 4 9 36 37 36 21 2 9 1 3 4 9',
'letters':'22 0 36 21 4 9 3 1 1 2 4 9 36 37 36 21 1 9 3 1 2 4 9'},
'ce6b7':{'catalog':'22 0 36 21 3 9 3 1 1 2 4 9 36 37 36 21 4 9 3 1 4 2 9'},
'23e38':{'catalogvar':'0 0 9 0 1f 3 3 9 30 2f 9 0 36 21 a 9 0 36 37 35 36 21 a 9'},
'284e3':{'scroll':'9 1a 9 9 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 4 4 4 4 4 4 4 4 4 4 4 4 4 4 9 31'},
'11210':{'log':'9 23 0 9 13 9 1b 9 24 1 4 9 0'}}
for prefix,runs in catalog.items():focused.setdefault(prefix,{}).update(runs)
final={'00b78':{'tegn':'22 0 36 21 23 9 3 1 2 4 9 0','tegn2':'22 0 36 21 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 9 3 1 4 2 9'},
'ce6b7':{'select':'22 0 36 21 9 3 1 2 4 9 0'},
'284e3':{'constant':'9 1a 35 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 4 4 4 4 4 9 32 9 1 9'},
'5ce2d':{'sensorless':'0 32 0 0 0 0 0 0 0 0 0 34 9 9 9 35 9 22 9 1a 9 31 35 9','sensorless2':'0 32 0 0 0 0 0 0 0 0 0 35 9 9 9 9 1 9 9 9 9 31'},
'7a1a0':{'setup':'0 0 0 1a 0 0 0 22 9 9 9 9 1 9 1 9 1a 9 1a 9 1a 9','tools':'0 0 0 1a 0 0 0 1b 9 1 9 1 9 1a 9 1a 9 1a 9'}}
for prefix,runs in final.items():focused.setdefault(prefix,{}).update(runs)
disk={'5ce2d':{'saveas':'0 32 '+'0 '*9+'35 12 0 22 1a 12 2 3 38 4 1 9 31 9','filename':'0 32 '+'0 '*9+'35 1 1 9 0 30 2f 30 27 2 3 38 4 1 9 31 9','setupmenu':'0 32 '+'0 '*9+'34 1 9 0 31 9 9 31 9 35 9'},
'00b78':{'symbol'+str(n):'22 0 36 21 '+'1 '*n+'9 3 1 2 4 9' for n in (12,13,14,15,20,21,22)}}
for prefix,runs in disk.items():focused[prefix].update(runs)
adjust={'284e3':{'results':'9 9 '+'22 a 1a 9 '*10,'moreunits':'9 1a 9 9 '+'22 9 3 9 '*9},
'62c1b':{'mathhelp':'0 0 9 0 9 0 2f a 0 9 0 f 2f 1 a 9 0 f 36 21 a 9','menuhelp':'0 0 9 0 9 0 2f a 0 35 34 33 32 31 f 0 2f a f 9'},
'72cdea':{'toggle':'23 9 9 9 f 23 9 9 f 24 9 0','options':'13 9 9 1 9 1 9 1 9 1 9 f 13 9 9 9 f 24 9'}}
for prefix,runs in adjust.items():focused[prefix].update(runs)
routes.update({k:v for runs in focused.values() for k,v in runs.items()})
def trials():
 cases=[(a,4,'menu') for a in sorted(pool)]
 cases.extend((a,3,'field') for a in sorted(pool) if '3' in db['apps'][a]['launch'])
 for prefix,rr in focused.items():
    a,=[item for item in pool if item.startswith(prefix)]
    for model in db['apps'][a]['launch']:
        if model=='3' and prefix=='11210':continue
        cases.extend((a,int(model),r) for r in rr)
 assert len(set(cases))==len(cases)==394
 return cases

def run(case):
 a,m,route=case
 path=out/f'{a}-{m}-{route}'
 pages,names=apps[a]
 img=bytearray(base[m])
 for n,page in pages.items():
    i=((21 if m==3 else 41)-n)*16384
    assert img[i:i+16384]==b'\xff'*16384
    img[i:i+16384]=page
 if a=='11210367e0b9' and route not in ('menu','field'):
    for n,page in apps['24eff2cfeb09'][0].items():
        i=(41-len(pages)-n)*16384
        assert img[i:i+16384]==b'\xff'*16384
        img[i:i+16384]=page
 env=dict(os.environ,APP_MAP=str(path)+'.map')
 env.pop('APP_CLASSIC',None)
 r=subprocess.run([out/'rec',str(m),str(len(pages)),*routes[route].split()],input=img,capture_output=True,timeout=80,env=env,check=True)
 path.write_bytes(r.stdout)
 hits={v.split()[2] for v in r.stdout.decode().splitlines() if v.startswith('E ')}&pending.keys()
 print(path.name,names[0].split('!')[-1],*sorted(hits),flush=True)
if __name__=='__main__':
 out.mkdir(exist_ok=True)
 emu=Path('.cache/tilem-2.0/emu')
 subprocess.run(['cc','-O3','-I',emu,'ti84plus/apptrace.c',emu/'libtilemcore.a','-lm','-Wl,--wrap=time','-o',out/'rec'],check=True)
 apps={a[:12]:v for a,v in packages().items()}
 base={3:Path('.cache/ti83plus.rom').read_bytes(),4:(cache/'model4.bin').read_bytes()}
 cases=trials()
 if len(sys.argv)>1:cases=[c for c in cases if c[2] in sys.argv[1:]]
 assert cases
 with ThreadPoolExecutor(4) as workers:list(workers.map(run,cases))
