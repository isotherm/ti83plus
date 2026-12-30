"""Assemble and time the isolated variants with real keypad input on OS 1.16."""
from pathlib import Path
from shutil import copy
from subprocess import run
import os,sys,re

base=Path.cwd()
sys.path.insert(0,str(base/'tests'))
from stack_cases import native,sequence
import emu

env=dict(os.environ,PATH=str(base/'build/usr/bin')+os.pathsep+os.environ['PATH'])
key=Path(os.getenv('KEY','build/rabbitsign-2.1/keys/0104.key')).resolve()
sign=['rabbitsign']+(['-k',key] if key.exists() else [])
samples=[(7,8),(1234,5678),(123456789012345,98765432109876),
         (int('1234567'*4),int('9876543'*4)),(int('1234567890'*5),9),
         (int('1234567890'*5),int('9876543210'*5))]
seq=emu.home+''.join(sequence(f'{a}*{b}') for a,b in samples)
ref=base/'build/bcd/bcall-reference'
if not ref.exists(): ref.symlink_to((base/'../bcall-reference').resolve(),target_is_directory=True)
variants=(0,10,100,256,'moved','short','dense') if '--gaps' in sys.argv else (0,10,100,256)
if '--aligned' in sys.argv:
    variants=('short','dense','planes','linear')
if "--fast" in sys.argv:
    variants=("planes","linear","mainb","mainc","shadowb","shadowc")
for variant in variants:
    os.chdir(base/'build/bcd'/str(variant))
    Path('tests').mkdir(exist_ok=True)
    for file in ['probe.inc','runner.c']:
        copy(base/'tests'/file,'tests')
    for bank in ['poly.bin','desk.bin']:
        copy(base/'build'/bank,'build')
    run(['pasmo','--bin','src/plussix.asm','build/PlusSix.bin','build/PlusSix.sym'],env=env,check=True)
    symbols=Path('build/PlusSix.sym').read_text()
    end=int(re.search(r'^lowMsg\s+EQU\s+([0-9A-F]+)H',symbols,re.M)[1],16)+7
    print('variant',variant,'first page spare',0x8000-end,flush=True)
    assert end<=0x8000
    with open('build/PlusSix.bin','ab') as f: f.write((base/'build/surds.bin').read_bytes())
    run(sign+['-b','-g','-o','build/PlusSix.8xk','build/PlusSix.bin'],env=env,check=True)
    run(sign+['-c','build/PlusSix.8xk'],env=env,check=True)
    emu.prepare('PlusSix')
    for name,fixture in [('es',None),('big','general')]:
        emu.run(name,seq,fixture)
        rows=[l.split() for l in Path('build/'+name+'.log').read_text().splitlines() if l.startswith('math ')]
        assert len(rows)==len(samples),(name,len(rows))
        for (a,b),row in zip(samples,rows):
            assert row[6:8]==[str(int(not fixture)),'1'] and bytes.fromhex(row[8])==native(a*b),(a,b,row)
            print(variant,name,len(str(a)),len(str(b)),row[2],row[9])
