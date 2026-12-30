"""Build a transient TilEm fixture from local TI updates. Never write a ROM."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output

def installed(base,update):
    rows=iter(update[78:].splitlines())
    def block():
        for line in rows:
            r=bytes.fromhex(line[1:].split()[0].decode())
            assert line.startswith(b':') and not sum(r)%256 and r[0]+5==len(r)
            if r[3]==1: return
            yield r[3],int.from_bytes(r[1:3],'big'),r[4:-1]
    header=b''.join(d for _,_,d in block())
    rom=bytearray(base)
    for kind,addr,data in block():
        if kind==2:
            page=int.from_bytes(data,'big')
            assert page in (*range(8),*range(24,30))
        else:
            assert kind==0
            start=page*16384+addr%16384
            rom[start:start+len(data)]=data
    trailer=b''.join(d for _,_,d in block())
    assert trailer[:3]==bytes.fromhex('020d40')
    # Preserve the debugger's installed state and device metadata. Map
    # the original update header and trailer exactly as in the 1.16 image.
    rom[0x56]=base[0x56]
    rom[0x68000:0x68100]=header.ljust(256,b'\0')
    rom[0x68100:0x68141]=trailer[2:67]
    rom[0x68141:0x68200]=base[0x68141:0x68200]
    return bytes(rom)

def os119(base,cache):
    assert installed(base,(cache/'OS116.8Xu').read_bytes())==base
    update=check_output(['7z','e','-so','../../TI-83_TI-84Plus_Family_1.5.iso',
                         'software/TI83Plus_OS119.8Xu'])
    assert sha256(update).hexdigest()=='f28ae5ac0390590f20d30d04bce3fa1a443155126024fe4338ba912f365adecb'
    return installed(base,update)
