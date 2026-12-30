"""Build signed, emulator-only seven-digit TI-OS multiplication variants."""
from pathlib import Path
from shutil import copy,copytree
from subprocess import run,check_output
import os,sys

base=Path.cwd()
here=base/'research/bcd'
sys.path.insert(0,str(base/'tests'))
import emu

# Cache a three-byte descriptor in stack space for this product only.
# A banked routine cannot be called through an ordinary 16-bit pointer.
resolve='''        push hl
        push hl
        ld hl,#0
        add hl,sp
        ex de,hl
        ld a,#0x1b
        ld hl,#0x4084
        ld bc,#3
        rst 0x28
        .dw 0x5017
        ld a,-6(ix)
        or a
        jr nz,fallback
        ld a,-7(ix)
        cp #0x40
        jr c,row
fallback:
        ld hl,#ordinary
        ld -8(ix),l
        ld -7(ix),h
        jr row
invoke:
        jp (hl)
ordinary:
        rst 0x28
        .dw 0x4084
        ret'''
cached='''        ld l,-8(ix)
        ld h,-7(ix)
        call invoke'''
bcall='''        rst 0x28
        .dw 0x4084'''

env=dict(os.environ,PATH=str(base/'build/usr/bin')+':'+os.environ['PATH'])
def build(name):
    root=base/'build/bcd'/name
    for sub in ['src','tools']: copytree(base/sub,root/sub,dirs_exist_ok=True)
    # Both emulator-only images predate the ES loop unroll. The cached
    # image has only nine bytes of padding left with the counted loops.
    (root/'src/limbs.h').write_bytes(check_output(
        ['git','show','64f4ad3:plussix/src/limbs.h'],cwd=base))
    copy('Makefile',root)
    (root/'tests').mkdir(exist_ok=True)
    for name2 in ('runner.c','probe.inc'): copy(base/'tests'/name2,root/'tests')
    (root/'build').mkdir(exist_ok=True)
    for bank in ('poly','surds','desk'): copy(base/f'build/{bank}.bin',root/'build')
    header=root/'src/multiply.h'
    header.write_text((here/'fp7.h').read_text()+'\n/* A nonzero'+header.read_text().split('/* A nonzero')[1])
    asm=(here/'fp7.asm').read_text()
    (root/'src/multiply.asm').write_text(asm.replace('; RESOLVE',resolve if name=='cached7' else '')
                                           .replace('; MULTIPLY',cached if name=='cached7' else bcall))
    pack=root/'tools/pack.py'
    s=pack.read_text()
    pack.write_text(s[:s.index('assert address(\'_qs_low')] + s[s.index('code = bytearray()'):s.index('for t in range(199)')]+s[s.index("Path('build/core.bin')"):])
    run(['make','-s','-o','build/poly.bin','-o','build/surds.bin','-o','build/desk.bin',
        'all','KEY='+str(base/'build/rabbitsign-2.1/keys/0104.key')],cwd=root,env=env,check=True)

if __name__=='__main__':
    if '--build' in sys.argv:
        for name in ['cached7','bcall7']: build(name)
    if '--home' in sys.argv:
        from stack_cases import native,sequence
        link=base/'build/bcd/bcall-reference'
        if not link.exists(): link.symlink_to((base/'../bcall-reference').resolve(),target_is_directory=True)
        samples=[(7,8),(9999999,9999999),(123456789012345,98765432109876),
                 (int('1234567'*4),int('9876543'*4)),(10**49+1,10**49+1),
                 (int('1234567890'*5),int('9876543210'*5))]
        seq=emu.home+''.join(sequence(f'{a}*{b}') for a,b in samples)
        for variant in ('compact','bcall7','cached7'):
            root=base/'build/bcd'/variant
            (root/'tests').mkdir(exist_ok=True,parents=True)
            (root/'build').mkdir(exist_ok=True)
            if variant=='compact':
                for ext in ('sym','8xk'): copy(base/('build/PlusSix.'+ext),root/'build')
            copy(base/'tests/probe.inc',root/'tests')
            source=(base/'tests/runner.c').read_text()
            marker='if(pc==EVALUATED) {'
            (root/'tests/runner.c').write_text(source.replace(marker,marker+'''
                printf("integer ");
                for(int j=0;j<RAM(R(ix)+14);j++)putchar(RAM(R(ix)+16+j));
                puts("");'''))
            os.chdir(root)
            emu.prepare('PlusSix')
            for label,fixture in [('es',None),('big','general')]:
                _,events,_=emu.run(label,seq,fixture)
                answers=[e[1] for e in events if e[0]=='integer']
                assert answers==[str(a*b) for a,b in samples],(variant,label,answers)
                rows=[l.split() for l in Path('build/'+label+'.log').read_text().splitlines() if l.startswith('math ')]
                assert len(rows)==len(samples)
                for (a,b),row in zip(samples,rows):
                    assert row[6:8]==[str(int(not fixture)),'1'] and bytes.fromhex(row[8])==native(a*b)
                    print(variant,label,len(str(a)),len(str(b)),row[2],row[9],flush=True)
