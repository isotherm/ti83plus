"""Compare local, BCALL and ROM-specific ES arithmetic on signed pages."""
from pathlib import Path
from fractions import Fraction
from shutil import copy
from subprocess import run,check_output
import sys,os,re

base=Path.cwd()
sys.path.insert(0,str(base/'tests'))
from stack_cases import native,sequence
import emu

root=base/'build/os-cells'
root.mkdir(exist_ok=True)
ref=root.parent/'bcall-reference'
if not ref.exists(): ref.symlink_to((base/'../bcall-reference').resolve(),target_is_directory=True)
env=dict(os.environ,PATH=str(base/'build/usr/bin')+':'+os.environ['PATH'])
def execute(*args):
    run(args,check=True,env=env)

# Hold the pre-quarter-square Horner driver, register setup, tag skipping
# and carry propagation constant. Change only the seven-byte operations.
os.chdir(root)
for sub in ['src','tools','build','tests']: Path(sub).mkdir(exist_ok=True)
for file in ['src/arithmetic.c','src/limbs.h','src/packed.h','src/journal.c',
             'src/journal.h','src/desk.h','tools/pack.py','Makefile']:
    Path(file).write_bytes(check_output(['git','show','cb28655:plussix/'+file],cwd=base))
for file in ['src/plussix.asm','src/gate.inc','tests/runner.c','tests/probe.inc',
             'build/poly.bin','build/desk.bin','build/surds.bin']:
    copy(base/file,file)
execute('make','-s','build/core.bin')
if (base/"build/kernels").exists():
    from evaluator import compare
    os.chdir(base)
    compare(root/"build")
    os.chdir(root)
original=Path('build/arithmetic.asm').read_text()
def adjust(variant):
    asm=original
    for label,selector in [('combine_add',0x41fe),('combine_sub',0x4204),('shift_pair',0x41e9)]:
        index=0x68000+selector
        assert emu.base[index+2]==0
        target=int.from_bytes(emu.base[index:index+2],'little')
        i=asm.index('\t'+label+':\n')
        j=asm.index('\tdjnz\t'+label+'\n',i)+len('\tdjnz\t'+label+'\n')
        if variant=='unrolled':
            body=asm[asm.index('\n',i)+1:asm.index('\tdjnz\t'+label+'\n',i)]*7
        elif variant=='bcall':
            body=f'\trst 0x28\n\t.dw 0x{selector:x}\n'
        else:
            body=f'\tcall 0x{target:x}\n'
        asm=asm[:i]+'\t'+label+':\n'+body+asm[j:]
    for label in ['shift_cell','combine_cell']:
        old='\t'+label+':\n'+('\tpush\tbc\n' if label=='combine_cell' else '')
        assert old+'\tld\tb,#7\n' in asm
        asm=asm.replace(old+'\tld\tb,#7\n',old)
    return asm

samples=['9+8','9'*28+'+1','1'+'0'*28+'-1','7*8','1234*5678',
         '123456789012345*98765432109876','1234567890'*5+'*9',
         '1234567890'*5+'*'+'9876543210'*5,'100/15','832040/514229']
for variant in ('local','bcall','direct','unrolled','compact'):
    if variant=='compact':
        for file in ['PlusSix.8xk','PlusSix.sym','core.bin']:
            copy(base/'build'/file,'build')
    else:
        if variant!='local':
            Path('build/arithmetic.asm').write_text(adjust(variant))
            execute('sdasz80','-plosgff','build/arithmetic.rel','build/arithmetic.asm')
        execute('make','-s','-o','build/surds.bin','-o','build/poly.bin','-o','build/desk.bin','all','KEY='+str(base/'build/rabbitsign-2.1/keys/0104.key'))
    emu.prepare('PlusSix')
    print(variant,'core bytes',Path('build/core.bin').stat().st_size,flush=True)
    for start in range(0,len(samples),5):
        batch=samples[start:start+5]
        emu.run(variant,emu.home+''.join(map(sequence,batch)))
        rows=[l.split() for l in Path('build/'+variant+'.log').read_text().splitlines() if l.startswith('math ')]
        assert len(rows)==len(batch)
        for expr,row in zip(batch,rows):
            a,op,b=re.fullmatch(r'(\d+)(.)(\d+)',expr).groups()
            a,b=int(a),int(b)
            value={'+':a+b,'-':a-b,'*':a*b,'/':Fraction(a,b)}[op]
            assert row[6:8]==['1','1'] and bytes.fromhex(row[8])==native(value),(expr,row)
            print(variant,expr,*row[2:6],flush=True)
