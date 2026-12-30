"""Run from plussix after build.py. All results come from linked Z80 code."""
from collections import defaultdict
from pathlib import Path
from random import Random
from statistics import mean
from subprocess import run,check_output
import re,sys

work=Path('build/bcd')
work.mkdir(parents=True,exist_ok=True)
emu=Path('../bcall-reference/.cache/tilem-2.0/emu')
fp7='--fp7' in sys.argv
runner=work/('fp-runner' if fp7 else 'runner')
if fp7:
    sys.path.insert(0,'tests')
    import emu as os_image
    (work/'fp.rom').write_bytes(os_image.base)
run(['cc','-O2',*(['-DFP7'] if fp7 else []),'-I'+str(emu),'research/bcd/runner.c',emu/'libtilemcore.a',
     '-lm','-o',runner],check=True)
rng=Random(83100)
cases=[]
def sample(label,a,b):
    for engine in ('big','es'):
        m,k=len(str(a)),len(str(b))
        if engine=='big' and (m>100 or k>100): continue
        if engine=='es' and m+k+1>128: continue
        n=(m+k+1)//14+1 if engine=='es' else 0
        cases.append((engine,label,n,a,b))
for a,b in [(0,0),(0,123),(97,0),(1,999),(999,1),(9,9),(12,34),(99,99),
            (10**99,9),(10**99,10),(10**50-1,10**51-1),(10**50,10**49),
            (10**63-1,10**64-1),(10**126-1,9)]:
    sample('edges',a,b)
if '--quick' not in sys.argv:
    for a in range(100):
        for b in range(100):
            sample('exhaustive',a,b)
for width in [1,2,4,7,10,14,20,28,40,50,63]:
    for _ in range(32):
        sample(str(width),*(rng.randrange(10**(width-1),10**width) for _ in range(2)))
for width in (14,50):
    for digit in '159':
        sample(digit+'s-'+str(width),int(digit*width),int(digit*width))
    sample('sparse-'+str(width),10**(width-1)+1,10**(width-1)+1)
for k in (1,2,4,8,16):
    for _ in range(32):
        a=rng.randrange(10**49,10**50)
        b=rng.randrange(10**(k-1),10**k)
        sample('50x'+str(k),a,b)
        sample('50x'+str(k),b,a)
sample('home',123456789012345,98765432109876)
for _ in range(240):
    i=rng.randrange(1,101)
    j=rng.randrange(1, min(101,128-i))
    sample('mixed',rng.randrange(10**i),rng.randrange(10**j))

def packed(a):
    s=str(a) if a else ''
    return len(s),bytes.fromhex('0'*(len(s)%2)+s)[::-1]

data=bytearray()
for engine,label,n,a,b in cases:
    m,x=packed(a)
    k,y=packed(b)
    data.extend((n,m,k))
    data.extend(x+y)

controls={'planes':'short','linear':'dense','shadowb':'mainb','shadowc':'mainc'}
results={}
rom_times=defaultdict(list)
variants=(0,10,100,256,'moved','short','dense') if '--gaps' in sys.argv else (0,10,100,256)
if '--aligned' in sys.argv:
    variants=('short','dense','planes','linear')
if "--fast" in sys.argv:
    variants=("planes","linear","mainb","mainc","shadowb","shadowc")
if '--release' in sys.argv:
    variants=('release',)
if fp7:
    variants=('release','bcall7','cached7')
for variant in variants:
    d=Path('build') if variant=='release' else work/str(variant)/'build'
    listing=(d/'arithmetic.lst').read_text()
    # The release links the table and the column loop ahead of arithmetic.c.
    entry=int((d/'core.inc').read_text().splitlines()[0].split()[-1])
    origin=entry-int(re.search(r'^\s*([0-9A-F]{6})\s+\d+ _evaluate::',listing,re.M)[1],16)
    def address(name):
        offset=int(re.search(r'^\s*([0-9A-F]{6})\s+\d+ _'+name+':',listing,re.M)[1],16)
        return str(origin+offset)
    args=[runner,d/'core.bin',address('mul'),address('multiplyCells')]
    if fp7:
        ret=re.search(r'^\s*([0-9A-F]+)\s+_fpdone\b',(d/'core.map').read_text(),re.M)
        args.extend([work/'fp.rom',emu.parent.parent/'closed.ram',str(int(ret[1],16) if ret else 0)])
    rows=check_output(args,input=data).decode().splitlines()
    assert len(rows)==len(cases)
    groups=defaultdict(list)
    stack=defaultdict(int)
    for case,row in zip(cases,rows):
        engine,label,n,a,b=case
        cycles,depth,product,*extra=row.split()
        if variant=='cached7':
            calls,ticks=map(int,extra)
            # One FlashToRam lookup per active product, one indirect
            # call per nonzero pair. Check the measured break-even point.
            old=results['bcall7'][engine,label][len(groups[engine,label])]
            assert old-int(cycles)==(845*calls-2712 if calls else 0),(case,calls,old,cycles)
            rom_times[engine,label].append(ticks)
        actual=str(a*b) if a*b else ''
        if n: want=actual.zfill(14*n)
        elif len(actual)>100: want='overflow'
        else: want=str(len(actual))+':'+'0'*(len(actual)%2)+actual
        assert want==product,(variant,case,want,product)
        stack[engine]=max(stack[engine],int(depth))
        control=controls.get(variant)
        if control in results:
            # Compare matching calls, including odd widths and zero rows.
            left,right=(a,b) if len(str(a))>=len(str(b)) else (b,a)
            active=a*b!=0 and (n or (right!=1 and left!=1 and
                                    len(str(a))+len(str(b))<=101))
            pairs=len(packed(left)[1])*sum(bool(v) for v in packed(right)[1])
            before=results[control][engine,label][len(groups[engine,label])]
            saving={'planes':60*pairs-10,'linear':61*pairs,
                    'shadowb':15*pairs,'shadowc':15*pairs}[variant]
            assert before-int(cycles)==(saving if active else 0),(variant,case,before,cycles)
        groups[engine,label].append(int(cycles))
    if variant=='moved': assert groups==results[256]
    results[variant]=groups
    print(variant,len(rows),'passed, core', (d/'core.bin').stat().st_size,'stack',dict(stack),flush=True)
print('engine group count',*variants,*(['cached-ROM-only'] if fp7 else []))
for key,items in results[variants[0]].items():
    if key==('big','63'): continue  # overflow rejection, no multiplication
    if key[1] in ('mixed','edges','exhaustive'): continue
    print(*key,len(items),*(round(mean(g[key])) for g in results.values()),
          *([round(mean(rom_times[key]))] if fp7 else []))
