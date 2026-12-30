"""Relocate helpers into unreachable packed-BCD indices before linking."""
from pathlib import Path
from shutil import copy,copytree
from subprocess import run
import os,re
from build import quarters,work

# One hole after each decade except the last. At 0x9a..0xff there
# are 102 words because the high nibble is invalid for 0xa0..0xff.
# Unmodified SDCC 4.2 functions, with their sizes checked below.
moves={
    0x0a: [('copy',12)],
    0x1a: [('widthFor',12)],
    0x2a: [('zeroPairs',7)],
    0x9a: [('qs',65),('finishQS',60),('flatten',39),('scatter',38)],
}

# Optional second experiment. Each entry is (byte length, assembly).
# These routines use SDCC's register ABI. get and small take a byte
# above the return PC. Retrieve it into B and discard it on return.
short={
    0x3a: (10,'''_number:
        sub #48
        cp #11
        sbc a,a
        neg
        ret
gap_false:
        xor a
        ret
'''),
    0x4a: (8,'''_isDigit:
        sub #48
        cp #10
        sbc a,a
        neg
        ret
'''),
    0x5a: (11,'''_small:
        pop de
        dec sp
        pop bc
        xor a
        cp b
        rla
        ld (hl),a
        inc hl
        ld (hl),b
        ex de,hl
        jp (hl)
'''),
    0x6a: (10,'''_one:
        ld a,(hl)
        dec a
        jr nz,gap_false
        inc hl
        ld a,(hl)
        and #15
        jr gap_test_one
'''),
    0x7a: (5,'''gap_test_one:
        dec a
        jr nz,gap_false
        inc a
        ret
'''),
    0x10a: (12,'''_get:
        pop de
        dec sp
        pop bc
        ld a,b
        srl b
        ld c,b
        ld b,#0
        add hl,bc
        jr gap_pair
'''),
    0x11a: (11,'''gap_pair:
        inc hl
        rra
        ld a,(hl)
        jr nc,gap_low
        rrca
        rrca
        rrca
        rrca
        jr gap_low
'''),
    0x12a: (4,'''gap_low:
        and #15
        ex de,hl
        jp (hl)
'''),
    0x13a: (12,'''_set:
        pop de
        pop bc
        push de
        ld a,c
        srl c
        ld e,c
        ld d,#0
        add hl,de
        jr gap_store
'''),
    0x14a: (10,'''gap_store:
        inc hl
        rra
        jr c,gap_high
        ld a,(hl)
        and #240
        or b
        ld (hl),a
        ret
'''),
    0x15a: (12,'''gap_high:
        ld a,b
        rlca
        rlca
        rlca
        rlca
        ld b,a
        ld a,(hl)
        and #15
        or b
        ld (hl),a
        ret
'''),
}

def offsets(path):
    return {name:int(addr,16) for addr,name in re.findall(
        r'^ +([0-9A-F]{6}) +\d+\s+([\w]+):',path.read_text(),re.M)}

def pack(name):
    compact=name=='dense'
    special=name!='moved'
    source=work/('100' if compact else '256')
    root=work/name
    for sub in ('src','tools'):
        copytree(sub,root/sub,dirs_exist_ok=True)
    out=root/'build'
    out.mkdir(exist_ok=True)
    copy(source/'build/journal.rel',out)
    asm=(source/'build/arithmetic.asm').read_text()
    old=offsets(source/'build/arithmetic.lst')
    table=quarters(100 if compact else 256)
    relocated={} if compact else moves
    start=asm.index('\tqs_table:')
    end=asm.index('_qs:',start)
    asm=asm[:start]+'TABLE_HERE\n'+asm[end:]
    def take(name):
        nonlocal asm
        i=asm.index('_'+name+':\n')
        j=asm.index('\n_',i)+1
        block=asm[i:j]
        asm=asm[:i]+asm[j:]
        return block
    fragments={}
    for slot,functions in relocated.items():
        fragments[slot]=(sum(n for _,n in functions),''.join(take(f) for f,_ in functions))
    if special:
        for helper in ('number','isDigit','one','small','get','set'):
            take(helper)
        if not compact: fragments.update(short)
    chunks=['qs_table:\n']
    cursor=0
    for slot,(size,code) in sorted(fragments.items()):
        assert cursor<=slot
        if slot>cursor:
            for i in range(cursor,slot,8):
                chunks.append('        .dw '+','.join(map(str,table[i:min(i+8,slot)]))+'\n')
        assert size<=(204 if slot==0x9a else 12)
        chunks.append(code)
        if size%2: chunks.append('        .db 0\n')
        cursor=slot+(size+1)//2
    for i in range(cursor,len(table),8):
        chunks.append('        .dw '+','.join(map(str,table[i:i+8]))+'\n')
    if compact:
        # Same helper instructions, adjacent after the dense table.
        chunks.extend(short[k][1] for k in sorted(short))
    (out/'arithmetic.asm').write_text(asm.replace('TABLE_HERE',''.join(chunks)))
    env=dict(os.environ,PATH=str(Path('build/usr/bin').resolve())+os.pathsep+os.environ['PATH'])
    for cmd in [['sdasz80','-plosgff','build/arithmetic.rel','build/arithmetic.asm'],
                ['sdcc','-mz80','--reserve-regs-iy','--opt-code-size','--no-std-crt0',
                 '--code-loc','0x4400','-o','build/core.ihx','build/arithmetic.rel','build/journal.rel'],
                ['python3','tools/pack.py']]:
        run(cmd,cwd=root,env=env,check=True)
    new=offsets(out/'arithmetic.lst')
    data=(out/'core.bin').read_bytes()
    t=new['qs_table']
    for i in range(199):
        k=i if compact else int(str(i),16)
        assert int.from_bytes(data[t+2*k:t+2*k+2],'little')==table[k],i
    # Check slot placement as well as all 199 reachable values.
    if special and not compact:
        for slot,(_,code) in short.items():
            label=code.split(':',1)[0]
            assert new[label]==t+slot*2,label
    for slot,functions in relocated.items():
        pos=t+slot*2
        for f,n in functions:
            assert new['_'+f]==pos,f
            pos+=n
    saved=(source/'build/core.bin').stat().st_size-len(data)
    assert old['_divmodCells']-new['_divmodCells']==saved
    assert saved=={'moved':233,'short':414,'dense':76}[name],saved
    print(root,len(data),'core bytes,',saved,'saved')

if __name__=='__main__':
    for variant in ('moved','short','dense'):
        pack(variant)
