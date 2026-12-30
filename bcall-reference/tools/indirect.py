"""Check two pointer tables by running only through the indirect jump."""
import json
import subprocess
from pathlib import Path

cache=Path('.cache')
rom=(cache/'ti83plus.rom').read_bytes()
rows=json.loads(Path('evidence.json').read_text())
tables={}
fixtures=[]
for k,base,stride in [('4B9D',0x5eed,2),('50DA',0x4e2a,1)]:
    b=int(rows[k]['target'][:2],16)
    off=b*16384+base-16384
    entries=[]
    for i in range(21):
        p=off+2*i
        pc=int.from_bytes(rom[p:p+2],'little')
        assert 0x4000<=pc<0x8000
        entries.append(dict(a=i*stride,word=f'{b:02X}:{base+i*2:04X}',target=f'{b:02X}:{pc:04X}'))
        fixtures.append(f'{k} {i*stride:X} {b:X} {pc:X}')
    tables[k]=entries
result=subprocess.run([cache/'trace',cache/'ti83plus.rom','--indirect','-'],input='\n'.join(fixtures),
                      text=True,capture_output=True,check=True)
assert len(result.stdout.splitlines())==42
(cache/'indirect.json').write_text(json.dumps(tables,indent=1)+'\n')
print('42 indirect jumps matched table words')
