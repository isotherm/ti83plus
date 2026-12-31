"""Build the local OS fixture from the family CD. No calculator image is distributed."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

P=16384
cache=Path('.cache/84')

def records(lines):
    for line in lines:
        data=bytes.fromhex(line[1:].split()[0].decode())
        assert line.startswith(b':') and len(data)==data[0]+5 and sum(data)%256==0
        if data[3]==1:
            return
        yield data[3],int.from_bytes(data[1:3],'big'),data[4:-1]
    raise ValueError('Missing end of Intel HEX stream')

def load():
    raw=subprocess.check_output(['7z','e','-so','../../TI-83_TI-84Plus_Family_1.5.iso','software/TI84_253MP.8XU'])
    assert sha256(raw).hexdigest()=='6f73c1168512d1720f202428e0505657306451a77e594c67e5d37e31c575e8a0'
    rom=bytearray(b'\xff'*(64*P))
    rows=iter(raw[78:].splitlines())
    header=b''.join(d for _,_,d in records(rows))
    pages=set()
    for kind,addr,data in records(rows):
        if kind==2:
            n=int.from_bytes(data,'big')
            page=n if n<8 else n+32
            pages.add(page)
        else:
            assert kind==0 and addr%P+len(data)<=P
            pos=page*P+addr%P
            rom[pos:pos+len(data)]=data
    assert pages==set(range(8))|set(range(52,62))
    trailer=b''.join(d for _,_,d in records(rows))
    return rom,header,trailer

if __name__=='__main__':
    cache.mkdir(exist_ok=True)
    rom,header,trailer=load()
    (cache/'os.bin').write_bytes(rom)
    if len(sys.argv)>1:
        boot=Path(sys.argv[1]).read_bytes()
        assert sha256(boot).hexdigest()=='3de07feb5a2a415679cb3976787270a5cb82d0ee9cc97669e24d29f024ab0b85'
        rom[0x56]=0x5a
        rom[58*P:58*P+321]=header.ljust(256,b'\0')+trailer[2:67]
        for kind,addr,data in records(iter(boot.splitlines())):
            if kind==0:
                assert P<=addr<addr+len(data)<=2*P
                rom[62*P+addr:62*P+addr+len(data)]=data
        (cache/'model4.bin').write_bytes(rom)
