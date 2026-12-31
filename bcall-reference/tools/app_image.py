"""Load the original Intel HEX pages into an isolated SDK image."""
def install(base,data,path):
    assert data[:8]==b'**TIFL**'
    copy=bytearray(base)
    lines=data[78:].splitlines()
    assert lines[-1]==b':00000001FF'
    page=-1
    for line in lines[:-1]:
        row=bytes.fromhex(line[1:].decode())
        assert line.startswith(b':') and sum(row)%256==0 and len(row)==5+row[0]
        if row[3]==2:
            page+=1
            assert row[:4]==bytes.fromhex('02000002') and int.from_bytes(row[4:6],'big')==page<10
            start=(21-page)*16384
            assert copy[start:start+16384]==bytes([255])*16384
            continue
        assert page>=0 and row[3]==0
        a=int.from_bytes(row[1:3],'big')-16384
        assert 0<=a<=16384-row[0]
        copy[start+a:start+a+row[0]]=row[4:-1]
    path.write_bytes(copy)
    length=copy[0x54011]-0x40
    assert 1<=length<=8
    return bytes(copy[0x54012:0x54012+length]).ljust(8,b'\0'),page+1
