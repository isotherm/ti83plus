"""Match physical ROM targets to live TilEm traces and record entry instructions."""
import hashlib
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path
from probes import verify, CACHE

ROM = (CACHE/'ti83plus.rom').read_bytes()
if hashlib.sha256(ROM).hexdigest() != '9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123':
    raise SystemExit('Requires the TI-83 Plus 1.16 debugger image')
dasm = CACHE/'tools/usr/bin/z80dasm'
if not dasm.exists():
    dasm = shutil.which('z80dasm') or 'z80dasm'


def entry(page, pc, path):
    offset = page*0x4000 + pc%0x4000
    path.write_bytes(ROM[offset:offset+96])
    text = subprocess.check_output([dasm,'-a','-g',str(pc),path],text=True,stderr=subprocess.DEVNULL)
    listing = []
    for line in text.splitlines():
        asm,sep,address = line.partition(';')
        if not sep or not asm.strip():
            continue
        asm = ' '.join(asm.split())
        here = int(address,16)
        if not listing:
            assert here == pc
        opcode = asm.split()[0]
        if asm == 'rst 28h':
            start = offset+here-pc+1
            asm += f' [${int.from_bytes(ROM[start:start+2],"little"):04X}]'
        listing.append(asm)
        if opcode in ('jr','jp','call','ret','reti','retn','rst','djnz','halt') or len(listing)>=8:
            break
    assert listing
    return listing


constants={0x4243:(0x15b9,'801570796326794897'),0x4246:(0x15c2,'7f7853981633974483'),
           0x4249:(0x15ef,'62831853071796'),0x424c:(0x15f6,'31415926535898')}


def static_routes():
    # The last records precede executable code at 1B:50EC and 1F:40D5.
    with tempfile.TemporaryDirectory(dir=CACHE) as d:
        path = Path(d)/'block'
        for first,stop,table in [(0x4000,0x50ec,0x1b),(0x8018,0x80d5,0x1f)]:
            assert (stop-first)%3 == 0
            for id in range(first,stop,3):
                off = table*0x4000 + id%0x4000
                pc = int.from_bytes(ROM[off:off+2],'little')
                raw = ROM[off+2]
                page = raw & 31
                assert 0 < pc < 0x8000 and (pc < 0x4000) == (raw==0)
                if id in constants:
                    addr,value=constants[id]
                    assert page==0 and pc==addr and ROM[pc:pc+len(value)//2].hex()==value
                    yield f'{id:04X}',dict(target=f'00:{pc:04X}',offset=f'{off:05X}',bank='00',entry=[],data=value)
                    continue
                yield f'{id:04X}', dict(target=f'{page:02X}:{pc:04X}',offset=f'{off:05X}',
                                        bank=f'{raw:02X}',entry=entry(page,pc,path))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with Python assertions enabled')
    sources = json.loads(Path('sources.json').read_text())
    routes, notes, exits = verify(sources)
    evidence = dict(static_routes())
    assert len(evidence) == 1507
    assert {k:v['target'] for k,v in evidence.items()} == routes
    for id,row in evidence.items():
        if id in notes:
            row['tested'] = notes[id]
            row['exits'] = exits[id]
        if row['entry'] == ['ret']:
            row['static'] = 'Immediate return, no routine body'
    print(len(evidence),'static routes match TilEm')
    Path('evidence.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n')
