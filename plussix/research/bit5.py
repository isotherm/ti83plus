"""Replay isolated TI-OS 1.16 BCALLs using the reference's closed editor."""
from pathlib import Path
import subprocess

ref=Path('../bcall-reference')
cache=ref/'.cache'
raw=(cache/'closed.ram').read_bytes()
initial=raw[16384:]+raw[:16384]
OP=0x8478
calls=0
# Compile a test-local copy with a tagged real in the reference archive
# fixture. Its 22-byte record comparison and Flash guards remain enabled.
trace=Path('build/bit-trace').resolve()
def build_trace():
    src=(ref/'tools/trace.c').read_text()
    needle='81,0,0,0,128,112'
    assert src.count(needle)==1
    src=src.replace(needle,'81,0,0,32,128,112')
    emu=cache/'tilem-2.0/emu'
    subprocess.run(['cc','-O2','-I'+str(emu),'-I'+str(ref/'tools'),
                    '-x','c','-','-x','none',emu/'libtilemcore.a','-lm','-o',trace],
                   input=src,text=True,check=True)


def call(k, patch, *, after=None, af=0, bc=0x100, de=0xa100, hl=0xa000, options=24):
    global calls
    mem={}
    if after is not None:
        # Preserve RAM between calls, excluding the trace trampoline and CPU stack.
        mem={i+32768:x for i,x in enumerate(after[:0x7e67])
             if initial[i]!=x and not 0x1d8a<=i<=0x1d8c}
    for addr,blob in patch.items():
        mem.update((addr+i,x) for i,x in enumerate(blob))
    args=[(options<<16)+k,af,bc,de,hl,0,0x89f0,len(mem)]
    for pair in mem.items(): args.extend(pair)
    out=subprocess.check_output([trace,'.cache/ti83plus.rom'],cwd=ref,
        input=' '.join(f'{v:x}' for v in args)+'\n',text=True)
    row=out.splitlines()[-1].split()
    assert int(row[0],16)==k
    calls+=1
    return int(row[1],16),bytes.fromhex(row[7])

def real(tag,digit):
    return bytes([tag,128,digit*16])+bytes(6)

def check():
    build_trace()
    for tag in range(0,256,32):
        val=real(tag,2)
        args={OP:val,OP+11:real(0,3)}
        assert call(0x40ff,args)[0]&64
        for k,addr in [(0x412f,0x483),(0x43ba,0x1df5)]:
            assert call(k,args)[1][addr:addr+9]==val
        assert call(0x408d,args)[1][0x478:0x481]==real(tag^128,2)
        for k,exp in [(0x4072,real(0,1 if tag&128 else 5)),(0x4084,real(tag&128,6))]:
            assert call(k,args)[1][0x478:0x481]==exp
        for store,read,addr in [(0x4abf,0x4ad7,0x1daa),(0x4ad1,0x4ae0,0x1db7)]:
            saved=call(store,args)[1]
            recalled=call(read,{OP:bytes(11)},after=saved)[1]
            assert saved[addr:addr+9]==val
            assert recalled[0x478:0x481]==real(tag&0xbf,2)
    for tag in [0,32]:
        f,m=call(0x47e9,{0xa000:real(tag,2)})
        assert (f&64)==(0 if tag else 64)
        assert m[0x2000:0x2009]==real(tag,2)
    for flag in [0,1]:
        m=call(0x4b8b,{0xfd73:bytes([3+32*(1-flag)])},hl=0xfd73,af=256+flag)[1]
        assert m[0x7d73]==3+32*flag
    prepared=call(0x42f7,{OP:bytes(11)},hl=3,de=0x9dc1)[1]
    for tokens in [b'2p3',b'1\x830']:
        f,m=call(0x4a98,{0x9dbf:b'\x03\0'+tokens,OP:b'\3^\x10'+bytes(8),0x8d1b:b'\1'},
                 hl=0xfd73,de=0x9dbf,af=256,after=prepared)
        assert m[0x478:0x481]==(real(0,5) if tokens==b'2p3' else bytes([32])+bytes(8))
    name=b'\0Q'+bytes(9)
    created=call(0x430f,{OP:name},hl=9)[1]
    stored=call(0x4fd8,{OP:name,0x9db7:real(32,7),0x8a14:b'\0'},after=created,
                options=26+8192,af=256,hl=0xfd3d,de=0x9db7,bc=3)[1]
    assert stored[0x7d37:0x7d3b]==bytes.fromhex('510c4001')
    recalled=call(0x4fd8,{OP:name,0x8a14:b'\0'},after=stored,
                  options=26+16384,af=0xc00,hl=0xfd3d,de=0x4001,bc=0xc03)[1]
    assert recalled[0x1db7:0x1dc0]==real(32,7)
    assert recalled[0x7d37:0x7d3b]==bytes.fromhex('51009db7')
    print(calls,'BCALLs')
if __name__=='__main__':
    check()
