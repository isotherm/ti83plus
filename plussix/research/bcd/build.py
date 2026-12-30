"""Generate isolated SDCC builds from the current tree. Run from plussix."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from shutil import copytree,copy
from subprocess import run
from zipfile import ZipFile
import os,re

here=Path(__file__).resolve().parent
work=Path('build/bcd')

def quarters(layout):
    # Layout 256 means packed-byte indexing, still arithmetic in base 100.
    table=[0]*{10:19,100:199,256:409}[layout]
    for i in range(19 if layout==10 else 199):
        slot=int(str(i),16) if layout==256 else i
        table[slot]=int(str(i*i//4),16)
    return table

def check_cabamap(path):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()=='c8c4412a14ffb0d8c06c56497bcbc08fba3ff2a037eb2025eb00d8b1e910e06e'
    with ZipFile(BytesIO(raw)) as z, ZipFile(BytesIO(z.read('cabamap_source.zip'))) as src:
        text=src.read('header.inc').decode('latin1').split('Multiply_Table:')[1]
    assert [int(s,16) for s in re.findall(r'([0-9a-fA-F]+)h',text)]==quarters(256)
    print('Verified all 409 Cabamap table words, including the padding.')

def variant(layout):
    root=work/str(layout)
    root.mkdir(parents=True,exist_ok=True)
    for name in ('src','tools'):
        copytree(name,root/name,dirs_exist_ok=True)
    copy('Makefile',root)
    src=root/'src'
    if layout:
        table=quarters(layout)
        directive='.db' if layout==10 else '.dw'
        (src/'quarters.inc').write_text(''.join(
            '        '+directive+' '+','.join(map(str,table[i:i+8]))+'\n'
            for i in range(0,len(table),8)))
        copy(here/'rows.h',src)
        path=src/'arithmetic.c'
        s=path.read_text()
        # Keep the zero, identity, length and operand-order guards.
        s=s.replace('    U i;\n#ifndef __SDCC\n    U j,n;', '#ifndef __SDCC\n    U i,j,n;')
        s=s.replace('static U mul(Big',f'#define RADIX {layout}\n#include "rows.h"\nstatic U mul(Big')
        start=s.index('    out->n=0;',s.index('static U mul(Big'))
        s=s[:start]+(here/'general.inc').read_text()+s[s.index('#else',start):]
        path.write_text(s.replace('    trim(out);\n#endif\n    return 1;',
                                  '    trim(out);\n    return 1;\n#endif'))
        path=src/'limbs.h'
        s=path.read_text()
        path.write_text(s[:s.index('static U multiplyCells')]+(here/'cells.inc').read_text()
                        +s[s.index('static U divmodCells'):])
    env=dict(os.environ,PATH=str(Path('build/usr/bin').resolve())+os.pathsep+os.environ['PATH'])
    with (root/'build.log').open('w') as log:
        run(['make','-B','build/core.bin'],cwd=root,env=env,stdout=log,stderr=log,check=True)

if __name__=='__main__':
    archive=Path('build/cabamap.zip')
    if archive.exists(): check_cabamap(archive)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(variant,[0,10,100,256]))
