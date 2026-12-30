"""Link the SDCC code into Pasmo's bank without a CRT or writable globals."""
from pathlib import Path
import re

m = Path('build/core.map').read_text()
def address(symbol):
    return int(re.search(r'^\s*([\dA-F]+)\s+'+symbol+r'\b', m, re.M)[1],16)

start = address('s__CODE')
assert start == 0x4400 and not any(address('l__'+s) for s in ('DATA','INITIALIZED','INITIALIZER'))
assert address('_qs_low')==0x4400 and address('_qs_high')==0x4500
code = bytearray()
for line in Path('build/core.ihx').read_text().splitlines():
    row = bytes.fromhex(line[1:])
    assert not sum(row)%256 and len(row)==row[0]+5
    if row[3]==1:
        break
    assert row[3]==0 and int.from_bytes(row[1:3], 'big')==start+len(code)
    code.extend(row[4:-1])
assert len(code)==address('l__CODE') and start+len(code)<0x7f80
for t in range(199):
    assert code[t]+256*code[256+t]==int(str(t*t//4),16)
Path('build/core.bin').write_bytes(code)
Path('build/core.inc').write_text(''.join(
    f"{name} equ {address('_'+name)}\n"
    for name in ('evaluate','frameSize','evaluateStack','initHome','saveMode','finishReply','substitute','publish','answerPtr','nativeHistory')))
