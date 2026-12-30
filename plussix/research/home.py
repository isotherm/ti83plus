"""Probe the signed hook's live editor and the OS event-1 return convention."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tests'))
from emu import prepare,run,home
prepare('PlusSix')
for variant,want in [('trace','123'),('traceZ','143'),('traceN','13')]:
    screens,_,_=run('key-'+variant,home+'22 1a 12 9',variant)
    assert screens[-1].text[80:96].strip()==want.encode()
    print(variant,want)
screens,events,_=run('gap',home+'22 d 12 2 3 2a 30 2f 9 36 11 c 12 9','trace')
ed=[e for e in events if e[0]=='edit']
ks=[int(e[2][:2],16) for e in ed if e[1]=='01']
assert ks==[0,0x8f,0x83,0x91,2,1,0x8a,0x9a,5,0xc5,0x82,0x91,5],ks
right=next(e for e in ed if e[2][:2]=='01')
top,cursor,tail,end=map(lambda x:int(x,16),right[4:8])
assert cursor-top==2 and end-tail==1
assert [e[1] for e in ed if e[1]!='01']==['03','02','00','02','00']
assert all((int(e[8],16)&4!=0)==(e[1]=='01') for e in ed)
assert screens[-1].text.rstrip().endswith(b'1 \xe0')
print('Home key, gap, submit, store and native Ans passed')
