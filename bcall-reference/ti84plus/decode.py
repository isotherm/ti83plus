"""Decode from each verified instruction boundary, never linearly through the table."""
from image import cache,P
from pathlib import Path
import json,re,subprocess,tempfile
from functools import lru_cache

@lru_cache(None)
def block(buf,pc):
    with tempfile.NamedTemporaryFile(dir=cache) as f:
        f.write(buf)
        f.flush()
        text=subprocess.check_output(['.cache/tools/usr/bin/z80dasm','-a','-t','-u','-g',str(pc),f.name],
                                     stderr=subprocess.DEVNULL,text=True)
    result=[]
    origin=pc
    for line in text.splitlines():
        m=re.fullmatch(r'\s*(.*?)\s*;([a-f0-9]{4})\t([\da-f ]+)\t.*',line)
        if not m:continue
        asm,addr,code=m.groups()
        assert int(addr,16)==pc
        raw=bytes.fromhex(code)
        assert raw==buf[pc-origin:pc-origin+len(raw)]
        pc+=len(raw)
        if code.strip()=='ef':
            pos=pc-origin
            assert pos+2<=len(buf)
            result.append((f'bcall ${int.from_bytes(buf[pos:pos+2],"little"):04X}',3))
            break
        result.append((asm.strip(),len(raw)))
        if asm.split()[0] in 'call rst jp jr djnz ret reti retn halt'.split():break
    else:
        raise ValueError(f"No block terminator at {origin:04X}")
    return result

def decode(rom,where):
    p,pc=[int(x,16) for x in where.split(':')]
    off=p*P+pc%P
    buf=rom[off:min(off+96,(p+1)*P)]
    instr=block(buf,pc)
    return [' · '.join(x for x,n in instr),buf[:sum(n for _,n in instr)].hex()]

if __name__=='__main__':
    rom=(cache/'os.bin').read_bytes()
    base=Path('.cache/ti83plus.rom').read_bytes()
    old=json.load(open('evidence.json'))
    rows={}
    for line in (cache/'dispatch').read_text().splitlines():
        k,where,*out=line.split()
        data=k in {'4243','4246','4249','424C'}
        pair=[decode(rom,where) if not data else None]
        if k in old:pair.append(decode(base,old[k]['target']) if not data else None)
        rows[k]=pair
    (cache/'blocks.json').write_text(json.dumps(rows,indent=2))
