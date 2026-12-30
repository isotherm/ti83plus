"""Pack one ROM-only SDCC module behind a JP at $4000."""
from pathlib import Path
import re, sys
name=sys.argv[1]
base=Path('build')/name
m=base.with_suffix('.map').read_text()
def addr(s):
    return int(re.search(r'^\s*([\dA-F]+)\s+'+s+r'\b',m,re.M)[1],16)
assert "___muluint2ulong" not in m, "SDCC long multiplier clobbers TI-OS IY"
assert not any(addr('l__'+s) for s in ('DATA','INITIALIZED','INITIALIZER'))
code=bytearray([195])+addr('_symbolic' if name=='poly' else '_entry').to_bytes(2,'little')
for line in base.with_suffix('.ihx').read_text().splitlines():
    r=bytes.fromhex(line[1:])
    assert not sum(r)%256 and len(r)==r[0]+5
    if r[3]==1: break
    assert r[3]==0 and int.from_bytes(r[1:3],'big')==0x4000+len(code)
    code.extend(r[4:-1])
assert len(code)==addr('l__CODE')+3 and len(code)<(0x3100 if name=="poly" else 16256)
print(name,len(code),'bytes')
base.with_suffix('.bin').write_bytes(code)
