"""Exercise calculator workflows without patching firmware."""
from pathlib import Path
from collections import Counter
import subprocess
import json
from compare import CACHE
targets={r['target']:k for k,r in reversed(list(json.loads(Path('evidence.json').read_text()).items())) if 'data' not in r}
def pos(t):
    return int(t[:2],16)*16384+int(t[3:],16)%16384

addresses=''.join(f'{pos(t):X} {targets[t]}\n' for t in targets)
run=subprocess.run([CACHE/'trace',CACHE/'ti83plus.rom','--session',CACHE/'session.log'],
                    input=addresses,text=True,stdout=subprocess.PIPE,check=True)
(CACHE/'screens.txt').write_text(run.stdout)
print(run.stdout)
visits=[line.split() for line in (CACHE/'session.log').open() if not line.startswith('#')]
print(len(visits),'visits to',len({v[2] for v in visits}),'physical targets')
print(Counter(v[0] for v in visits))

# Check the actual home-screen expression/result rows (16 columns each).
screens={line.split(' ',1)[0]:line.split(' ',1)[1] for line in run.stdout.splitlines()}
for label,expr,result in [('sum','2+3','5'),('product','6*7','42'),('fraction','1/2','.5'),
                          ('trig','sin(0)','0'),('power','2^3','8'),('edit','12','12'),
                          ('store','4.X','4'),('recall','X.','16')]:
    assert screens[label][:16].strip()==expr and screens[label][16:32].strip()==result,label
print('Eight independent home-screen results matched')

# The idle editor owns the free gap. Release it through the OS before
# exercising object allocation. Keep the original home snapshot for comparison.
def invoke(snapshot_option,selector,patches=(),hl=0xa000):
    fields=[(snapshot_option<<16)+int(selector,16),0x100,3,0xa100,hl,0xa300,0x89f0,len(patches)]
    fields.extend(v for pair in patches for v in pair)
    out=subprocess.run([CACHE/'trace',CACHE/'ti83plus.rom'],input=' '.join(f'{x:x}' for x in fields),
                       text=True,capture_output=True,check=True)
    values=out.stdout.splitlines()[-1].split()
    assert values[0]==selector
    mem=bytes.fromhex(values[-1])
    assert len(mem)==32768
    return mem

closed=invoke(8,'476E')
assert closed[0x1820:0x1826]==bytes.fromhex('f59d'*3) and not closed[0x9f1]&4
(CACHE/'closed.ram').write_bytes(closed[16384:]+closed[:16384])
