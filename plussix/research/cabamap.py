"""Optional independent reproduction against Michael Vincent's v1.02 ZIP."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import subprocess
from zipfile import ZipFile

ref=Path('../bcall-reference')
emu=ref/'.cache/tilem-2.0/emu'
archive=Path('build/cabamap.zip').read_bytes()
assert sha256(archive).hexdigest()=='c8c4412a14ffb0d8c06c56497bcbc08fba3ff2a037eb2025eb00d8b1e910e06e'
with ZipFile(BytesIO(archive)) as z:
    app=z.read('cabamap.8xk')
    with ZipFile(BytesIO(z.read('cabamap_source.zip'))) as sources:
        assert {'interface.asm','equates.inc','cabamap.asm','div.asm','mul.asm'}<=set(sources.namelist())

# Add a passive final read to the reference keypad driver. statVars holds
# the first RPN pointer. No Cabamap source or binary is linked into PlusSix.
src=(ref/'tools/apps.c').read_text()
stop=' tilem_calc_free(calc);'
assert src.count(stop)==1
src=src.replace(stop,r'''
 unsigned p=RAM(0x8a3a)+256*RAM(0x8a3b);
 if(p<0x8000 || p>0xfffd)return 12;
 unsigned count=RAM(p)+256*(RAM(p+1)&127);
 if(!count || p+count+2>65536)return 13;
 printf("result %04x ",p);
 for(unsigned j=0;j<count+2;j++)printf("%02x",RAM(p+j));
 puts("");
''' + stop)
subprocess.run(['cc','-O2','-I'+str(emu),'-x','c','-','-x','none',
                emu/'libtilemcore.a','-lm','-o','build/cab'],input=src,text=True,check=True)
rom=bytearray((ref/'.cache/ti83plus.rom').read_bytes())
assert sha256(rom).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
assert app[:8]==b'**TIFL**' and app[17:25]==b'Cabamap '
lines=app[78:].splitlines()
assert lines[0]==b':020000020000FC' and lines[-1]==b':00000001FF'
for line in lines[1:-1]:
    data=bytes.fromhex(line[1:].decode())
    assert data[3]==0 and sum(data)%256==0 and len(data)==data[0]+5
    start=0x50000+int.from_bytes(data[1:3],'big')
    assert 0x54000<=start<=0x58000-data[0]
    rom[start:start+data[0]]=data[4:-1]
Path('build/cab.rom').write_bytes(rom)
for keys,result in [('1a 9 12 b',-1),('1a 9 13 23 e',2**64),('1a 9 22 21 1a 23 e',2**1024)]:
    output=subprocess.check_output(['build/cab','build/cab.rom','1','9',
                                    *keys.split(),*(['0']*8)],text=True,timeout=30)
    _,addr,payload=output.splitlines()[-1].split()
    digits=str(abs(result))
    packed=bytes.fromhex('0'*(len(digits)%2)+digits)
    header=len(packed)+(0x8000 if result<0 else 0)
    assert bytes.fromhex(payload)==header.to_bytes(2,'little')+packed
    print(keys,addr,len(digits),'digits verified')
