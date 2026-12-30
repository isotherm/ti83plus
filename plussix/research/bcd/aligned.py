"""Build aligned byte planes and a self-contained multiply module from SDCC 4.2."""
from pathlib import Path
from shutil import copy,copytree
from subprocess import run
import os
from build import quarters,work
from gaps import offsets,short

# _CODE starts at $4400. Low bytes occupy $44 (and $45 for BCD sums
# >=100). The high bytes are one or two pages above the low bytes.
# RL H forms $44 or $45 directly from the carry produced by DAA.
def index_code(bcd):
    sum_page = '''        daa
        ld l,a
        ld h,#0x22
        rl h
''' if bcd else '''        ld l,a
        ld h,#0x44
'''
    diff_adjust='        daa\n' if bcd else ''
    step='        inc h\n'*(2 if bcd else 1)
    return sum_page+'''        ld a,b
        sub c
        jr nc,qs_diff
        ld a,c
        sub b
qs_diff:
'''+diff_adjust+'''        ld c,(hl)
'''+step+'''        ld b,(hl)
        ld l,a
        ld h,#0x44
        ld a,c
        sub (hl)
        daa
        ld e,a
'''+step+'''        ld a,b
        sbc a,(hl)
        daa
        ld d,a
'''

def check_module(root,env,expected):
    # Link without journal, other arithmetic, SDCC runtime or startup code.
    out=root/'build'
    (out/'alone.asm').write_text(
        '        .module multiply\n        .area _CODE\n'
        '        .globl _qs,_rows,_finishQS,_flatten,_scatter,_zeroPairs\n'
        '        .include "build/multiply.inc"\n')
    run(['sdasz80','-plosgff','build/alone.rel','build/alone.asm'],
        cwd=root,env=env,check=True)
    run(['sdldz80','-n','-i','-b','_CODE=0x4400','build/alone.ihx','build/alone.rel'],
        cwd=root,env=env,check=True)
    module=bytearray()
    for line in (out/'alone.ihx').read_text().splitlines():
        row=bytes.fromhex(line[1:])
        assert not sum(row)%256 and row[0]+5==len(row)
        if row[3]==1: break
        assert row[3]==0 and int.from_bytes(row[1:3],'big')==0x4400+len(module)
        module.extend(row[4:-1])
    assert module==expected
    (out/'multiply.bin').write_bytes(module)

def build(bcd,name=None,tune=None):
    source=work/('256' if bcd else '100')
    root=work/(name or ('planes' if bcd else 'linear'))
    for sub in ('src','tools'):
        copytree(sub,root/sub,dirs_exist_ok=True)
    out=root/'build'
    out.mkdir(exist_ok=True)
    copy(source/'build/journal.rel',out)
    asm=(source/'build/arithmetic.asm').read_text()
    def take(name):
        nonlocal asm
        i=asm.index('_'+name+':\n')
        j=asm.index('\n_',i)+1
        block=asm[i:j]
        asm=asm[:i]+asm[j:]
        return block

    # Use the same six helpers as short/dense, outside the module.
    for name in ('number','isDigit','one','small','get','set'):
        take(name)
    helpers=''.join(short[k][1] for k in sorted(short))
    rows=take('rows').split('\tqs_table:')[0]
    i=rows.index('\tadd\ta,c\n')+len('\tadd\ta,c\n')
    j=rows.index('\tpop\tbc\n',i)
    rows=rows[:i]+index_code(bcd)+rows[j:]
    if tune: rows=tune(rows,bcd)
    qs,finish,flat,scatter,zero=map(take,['qs','finishQS','flatten','scatter','zeroPairs'])
    words=quarters(256 if bcd else 100)
    stride=512 if bcd else 256
    data=[v&255 for v in words]+[0]*(stride-len(words))+[v>>8 for v in words]
    if bcd:
        header,loop=rows.split('\tqs_row:')
        # One extra jump at setup. All column and row branches stay local.
        holes=[(0x09a,102,qs+header+'        jp qs_row\n'),
               (0x199,103,finish+flat),
               (0x29a,102,'qs_row:'+loop+zero)]
        tail=scatter
    else:
        holes=[(199,57,take('indices')+zero)]
        tail=rows+qs+finish+flat+scatter

    def values(begin,end):
        return ''.join('        .db '+','.join(map(str,data[i:min(i+12,end)]))+'\n'
                       for i in range(begin,end,12))
    module='qs_table:\n'
    cursor=0
    for start,length,code in holes:
        module+=values(cursor,start)+code
        cursor=start+length
        # Fill exactly to the next page. Count code bytes with the assembler.
        module+='        .rept '+str(cursor)+'-(.-qs_table)\n        .db 0\n        .endm\n'
    module+=values(cursor,len(data))+tail+'qs_end:\n'
    (out/'multiply.inc').write_text(module)
    asm=asm.replace('\n_copy:\n','\n        .include "build/multiply.inc"\n'+helpers+'\n_copy:\n')
    (out/'arithmetic.asm').write_text(asm)
    env=dict(os.environ,PATH=str(Path('build/usr/bin').resolve())+os.pathsep+os.environ['PATH'])
    for cmd in [['sdasz80','-plosgff','build/arithmetic.rel','build/arithmetic.asm'],
                ['sdcc','-mz80','--reserve-regs-iy','--opt-code-size','--no-std-crt0',
                 '--code-loc','0x4400','-o','build/core.ihx','build/arithmetic.rel','build/journal.rel'],
                ['python3','tools/pack.py']]:
        run(cmd,cwd=root,env=env,check=True)
    symbols=offsets(out/'arithmetic.lst')
    binary=(out/'core.bin').read_bytes()
    assert symbols['qs_table']==0
    for i in range(199):
        k=int(str(i),16) if bcd else i
        assert binary[k]+256*binary[k+stride]==words[k],i
    check_module(root,env,binary[:symbols['qs_end']])
    print(root,len(binary),'core bytes,',symbols['qs_end'],'module bytes')

if __name__=='__main__':
    build(True)
    build(False)
