"""Build a temporary polynomial bank and compare with the current release."""
import os
from pathlib import Path
from shutil import copytree, copy
from subprocess import run
from tempfile import TemporaryDirectory

# |a|+|b| <= 255 implies |ab| <= 16256. Reuse the normal sign return.
# Outside that range the normal checked loop handles wide operands.
lookup = """        ld a,h
        or d
        jr nz,table_fallback
        ld a,l
        add a,e
        jr c,table_fallback
        ld c,a
        ld a,l
        sub e
        jr nc,table_diff
        neg
table_diff:
        ld b,#0
        ld hl,#quarters
        add hl,bc
        add hl,bc
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld c,a
        ld hl,#quarters
        add hl,bc
        add hl,bc
        ld a,e
        sub (hl)
        ld e,a
        inc hl
        ld a,d
        sbc a,(hl)
        ld d,a
        jr table_sign
table_fallback:
"""
table = 'quarters:\n'+''.join(
    '        .dw '+','.join(str(i*i//4) for i in range(n,n+8))+'\n'
    for n in range(0,256,8))

with TemporaryDirectory(dir='build') as tmp:
    root=Path(tmp)
    copytree('src',root/'src')
    copytree('tools',root/'tools')
    copy('Makefile',root)
    header=root/'src/coeff.h'
    code=header.read_text()
    pos=code.index('        or a\n        sbc hl,de',code.index('static Z times'))
    code=code[:pos]+lookup+code[pos:]
    # The table puts the shared error handler outside JR range.
    code=code.replace('        jr coeff_error','        jp coeff_error')
    code=code.replace('        pop af\n        ret p','table_sign:\n        pop af\n        ret p')
    pos=code.index('    __endasm;',pos)
    header.write_text(code[:pos]+table+code[pos:])
    env=dict(os.environ,PATH=str(Path('build/usr/bin').resolve())+os.pathsep+os.environ['PATH'])
    run(['make','build/poly.bin'],cwd=root,env=env,check=True)
    run(['python3','tests/check_kernels.py','build/poly',str(root/'build/poly')],check=True)
