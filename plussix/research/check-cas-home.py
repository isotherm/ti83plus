"""Probe TI-83 Plus OS 1.16 Home interception using the BCALL reference cache.
Run after the reference's community application tests. No ROM file is changed.
"""
from pathlib import Path
import subprocess
import tempfile

root = Path(__file__).resolve().parents[2] / 'bcall-reference'
emu = root / '.cache/tilem-2.0/emu'
rom = root / '.cache/omnicalc.rom'
# Give the installed Home hook a temporary test body for one ENTER only.
# CP 1 / RET Z passes the key through. For submit (2) return NZ.
# For display (0) return either Z (show Done) or NZ (hide Done).
probe = """
 static byte saved[7];
 byte *entry=calc->mem+21*16384+0x1de7;
 if(step==19 && getenv("PROBE_MODE")){
   if(k!=9 || RAM(0x9b8c)!=0xe6 || RAM(0x9b8d)!=0x5d ||
      RAM(0x9b8e)!=21 || entry[-1]!=0x83) exit(12);
   memcpy(saved,entry,7);
   byte stub[]={0xfe,1,0xc8,0xb7,0xc9,0,0};
   if(!strcmp(getenv("PROBE_MODE"),"hide"))
     memcpy(stub+3,(byte[]){0x3e,1,0xb7,0xc9},4);
   memcpy(entry,stub,7);
 }
 if(step==20 && getenv("PROBE_MODE")) memcpy(entry,saved,7);
"""
source = (root/'tools/apps.c').read_text()
assert source.count(' step++;') == 1
keys = '9 22 f f 1a a 12 9 f 12 a 12 9 f 36 11 a 22 9'.split()
with tempfile.TemporaryDirectory() as tmp:
    src, exe = Path(tmp)/'probe.c', Path(tmp)/'probe'
    src.write_text(source.replace(' step++;',' step++;\n'+probe))
    subprocess.run(['cc','-O2','-I'+str(emu),src,emu/'libtilemcore.a','-lm','-o',exe],check=True)
    for mode, middle, last in [('control','3+3 6','Ans+1 7'),('cancel','3+3 Done','Ans+1 6'),('hide','3+3','Ans+1 6')]:
        lines = subprocess.check_output([exe,rom,'1',*keys],text=True,
            env={} if mode=='control' else {'PROBE_MODE':mode}).splitlines()
        screens = [' '.join(line.split()[4:]) for line in lines if line.startswith('key 09 ')][-3:]
        events = [(line.split()[2],line[-2:]) for line in lines if line.startswith('callback 19 ') and line.split()[2] in ('9B8C','9BAC')]
        print(mode, screens, events)
        assert screens == ['2+3 5',middle,last]
        parser = [('9BAC','00'),('9BAC','01')] if mode=='control' else []
        assert events == [('9B8C','01'),('9B8C','02'),*parser,('9B8C','00')]
