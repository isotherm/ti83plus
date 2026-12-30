"""After make all, compare cached 14-digit ROM calls with the linked ES loops."""
from fractions import Fraction
from random import Random
from statistics import mean
from pathlib import Path
from shutil import copy
from subprocess import run,check_output
import os,re,sys

base=Path.cwd()
here=base/'research/bcd'
sys.path.insert(0,str(base/'tests'))
import emu
from stack_cases import native,sequence,expression
from linked import tokens

out=base/'build/cache14'
out.mkdir(exist_ok=True)
env=dict(os.environ,PATH=str(base/'build/usr/bin')+':'+os.environ['PATH'])
cache=(base/emu.cache).resolve()
tilem=cache/'tilem-2.0/emu'
run(['cc','-O2','-I'+str(tilem),here/'cache14.c',tilem/'libtilemcore.a','-lm','-o',out/'runner'],check=True)
(out/'os.rom').write_bytes(emu.base)
link=out/'bcall-reference'
if not link.exists(): link.symlink_to((base/'../bcall-reference').resolve(),target_is_directory=True)
for selector in [0x41e9,0x41fe,0x4204]:
    i=0x68000+selector
    addr=int.from_bytes(emu.base[i:i+2],'little')
    assert emu.base[i+2]==0 and addr<0x4000
    print(hex(selector),hex(addr))

def patch(kind):
    s=(base/'build/arithmetic.asm').read_text()
    if kind=='unrolled': return s
    # Reconstruct the original counted loops and the cached-ROM control
    # from the release's .rept blocks, keeping the same outer driver.
    for label,stub in [('combine_add',0x9875),('combine_sub',0x9878),('shift_pair',0x9872)]:
        marker='\t'+label+':\n'
        i=s.index(marker)+len(marker)
        block='\t.rept\t7\n'
        assert s.startswith(block,i)
        j=s.index('\t.endm\n',i)
        body=s[i+len(block):j]+'\tdjnz\t'+label+'\n' if kind=='local' else f'\tcall 0x{stub:x}\n'
        s=s[:i]+body+s[j+len('\t.endm\n'):]
    s=s.replace('\tcombine_next:\n','\tcombine_next:\n\tpop\tbc\n')
    for label in ['shift_cell','combine_cell']:
        old='\t'+label+':\n'
        save='\tpush\tbc\n' if label=='combine_cell' else ''
        s=s.replace(old,old+save+('\tld\tb,#7\n' if kind=='local' else ''))
    if kind=='cached':
        s=s.replace('_evaluateStack::\n',(here/'cache14.asm').read_text())
    return s

def build(kind):
    root=out/kind
    for sub in ['src','build','tests','tools']: (root/sub).mkdir(parents=True,exist_ok=True)
    for name in ['src/plussix.asm','src/gate.inc','tests/runner.c','tests/probe.inc',
                 'build/multiply.rel','build/journal.rel','tools/pack.py',
                 'build/poly.bin','build/desk.bin','build/surds.bin']:
        copy(base/name,root/name)
    os.chdir(root)
    Path('build/arithmetic.asm').write_text(patch(kind))
    def execute(*cmd): run(cmd,env=env,check=True)
    execute('sdasz80','-plosgff','build/arithmetic.rel','build/arithmetic.asm')
    execute('sdcc','-mz80','--reserve-regs-iy','--opt-code-size','--no-std-crt0',
            '--code-loc','0x4400','-o','build/core.ihx','build/multiply.rel','build/arithmetic.rel','build/journal.rel')
    execute('python3','tools/pack.py')
    core=Path('build/core.bin')
    if kind=='unrolled': assert core.read_bytes()==(base/core).read_bytes()
    execute('pasmo','--bin','src/plussix.asm','build/PlusSix.bin','build/PlusSix.sym')
    with open('build/PlusSix.bin','ab') as f: f.write(Path('build/surds.bin').read_bytes())
    key=Path(os.getenv('KEY','build/rabbitsign-2.1/keys/0104.key'))
    if not key.is_absolute(): key=base/key
    execute('rabbitsign',*(['-k',key] if key.exists() else []),'-b','-g','-o','build/PlusSix.8xk','build/PlusSix.bin')
    execute('rabbitsign',*(['-k',key] if key.exists() else []),'-c','build/PlusSix.8xk')
    print(kind,core.stat().st_size,'core bytes')
    lst=Path('build/arithmetic.lst').read_text()
    entry=int(Path('build/core.inc').read_text().splitlines()[2].split()[-1])
    def offset(marker):
        return int(re.search(r'^ +([0-9A-F]{6}) ',lst[lst.index(marker):],re.M)[1],16)
    origin=entry-offset('; Function evaluateStack')
    def loc(name):
        return origin+int(re.search(r'^ +([0-9A-F]{6}) +\d+\s+'+name+':',lst,re.M)[1],16)
    return [entry,origin+offset('while ((an=places(y,n))'),origin+offset('if (x==scratch)'),
            loc('_divmodCells'),loc('_combine'),loc('run14') if kind=='cached' else entry]

cases=[(9,'+',8),(10**28-1,'+',1),(10**90-1,'+',1),(10,'-',1),
       (10**28,'-',1),(10**90,'-',1),(100,'/',15),(832040,'/',514229),
       (10**20+1,'/',10**14+1),(10**28-1,'/',10**14-1),
       (int('1234567890'*4),'/',int('9876543210'*4)),
       (10**50-1,'/',37),(10**60-1,'/',10**30-1)]
rng=Random(1403)
extra=[]
for digits in (6,14,28,40):
    for _ in range(12):
        a,b=(rng.randrange(10**(digits-1),10**digits) for _ in range(2))
        extra.extend((a,op,b) for op in '+-/')
results={}
def expected(a,op,b):
    return {'+':a+b,'-':a-b,'/':Fraction(a,b)}[op]
def measure(kind,addr):
    data=bytearray()
    for args in cases+extra:
        expr=expression(*args).translate(tokens).encode('latin1')
        data.extend(bytes([len(expr)])+expr)
    rows=check_output([out/'runner',out/'os.rom',cache/'closed.ram','build/core.bin',*map(str,addr)],input=data).decode().splitlines()
    assert len(rows)==len(cases+extra)
    stats=results[kind]=[]
    for args,row in zip(cases+extra,rows):
        *fields,answer=row.split()
        assert answer==str(expected(*args)),(kind,args,row)
        stats.append(list(map(int,fields)))
        total,setup,gcd,division,combine,calls,gcalls,reads,depth,arith,garith=stats[-1]
        assert reads==int(kind=='cached')
        if kind!='local':
            i=len(stats)-1
            ref=results['local'][i]
            hits=results['cached'][i][5]
            ghits=results['cached'][i][6]
            saving,cost=(56,5185) if kind=='cached' else (93,0)
            # The release also drops PUSH BC / POP BC in add/sub.
            extra_save=21 if kind=='unrolled' else 0
            assert ref[0]-total==saving*hits-cost+extra_save*results['cached'][i][9],(kind,args,ref,stats[-1])
            assert ref[2]-gcd==saving*ghits+extra_save*results['cached'][i][10]
        if len(stats)<=len(cases): print(kind,expression(*args),*fields,flush=True)
    for digits in (6,14,28,40):
        for op in '+-/':
            subset=[r for r,(a,o,b) in zip(stats[len(cases):],extra) if o==op and len(str(a))==digits]
            print('mean',kind,digits,op,*(round(mean(row[j] for row in subset)) for j in [0,2,3,4,5]))

def signed(kind):
    emu.prepare('PlusSix')
    for k in range(0,len(cases),4):
        batch=cases[k:k+4]
        emu.run('home'+str(k),emu.home+''.join(sequence(expression(*args)) for args in batch))
        rows=[l.split() for l in Path('build/home'+str(k)+'.log').read_text().splitlines() if l.startswith('math ')]
        assert len(rows)==len(batch),(kind,k,rows)
        for args,row in zip(batch,rows):
            assert row[6:8]==['1','1'] and bytes.fromhex(row[8])==native(expected(*args)),(kind,args,row)
            assert sum(map(int,row[3:6]))==results[kind][cases.index(args)][5]
            print('signed',kind,expression(*args),*row[2:6],flush=True)

print('variant expression total setup gcd quotient-divmod combine calls gcd-calls reads stack add-sub gcd-sub')
for kind in ('local','cached','unrolled'):
    addr=build(kind)
    measure(kind,addr)
    if '--home' in sys.argv: signed(kind)
