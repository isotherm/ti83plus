"""Run OS 1.16 from reset with the actual signed page and keypad inputs."""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import subprocess, os

if not __debug__:
    raise SystemExit('Tests require assertions')
cache = Path('../bcall-reference/.cache')
emu = cache / 'tilem-2.0/emu'
base = (cache / 'ti83plus.rom').read_bytes()
assert sha256(base).hexdigest() == '9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
assert base[0x54000:0x58000] == b'\xff' * 16384


if os.getenv('PLUS_OS')=='119':
    from os_image import os119
    base=os119(base,cache)
sym={}
def load_package(name):
    global rom, sym, pages
    rom = bytearray(base)
    app = Path(f'build/{name}.8xk').read_bytes()
    assert app[:8] == b'**TIFL**' and app[16:24] == b'\x07PlusSix'
    assert len(app) == 78 + int.from_bytes(app[74:78], 'little')
    rows = app[78:].splitlines()
    assert rows[0] == b':020000020000FC' and rows[-1] == b':00000001FF'
    page=0
    pos = 0x4000
    for row in rows[1:-1]:
        data = bytes.fromhex(row[1:].decode())
        assert row.startswith(b':') and sum(data) % 256 == 0
        if data[3]==2:
            page+=1
            assert pos==0x8000 and data[4:6]==page.to_bytes(2,'big')
            pos=0x4000
            continue
        assert len(data) == 5 + data[0] and data[3] == 0
        assert pos == int.from_bytes(data[1:3], 'big') and pos + data[0] <= 0x8000
        offset=0x50000-page*16384+pos
        assert rom[offset:offset+data[0]]==bytes([255])*data[0]
        rom[offset:offset+data[0]] = data[4:-1]
        pos += data[0]
    pages=page+1
    assert rom[0x54000+27]==pages
    sym.clear()
    for line in Path(f'build/{name}.sym').read_text().splitlines():
        label, _, address = line.split()
        sym[label] = int(address[:-1], 16)
    assert rom[0x50000 + sym['hook']] == 0x83


def prepare(name,measure=False):
    load_package(name)
    flags = [f'-D{k}={sym.get(v, 0)}' for k, v in
             [('SIZE_CHOSEN','sizeChosen'), ('MATH_ENTRY','evaluateStack'), ('GENERAL','general'), ('EVALUATED','evaluated'),
              ('HOOK', 'hook'), ('RENDER', 'render'), ('START', 'start'), ('DONE', 'done'),
              ('FINISH_ACTION','finishAction'),
              ('MEM_RESULT','memResult'), ('CHECK', 'checkEntry'), ('PROBE_END', 'probeEnd')]]
    if measure:
        flags.append("-DGATE_LENGTH="+str(sym['gateEnd']-sym['gate']))
    subprocess.run(['cc', '-O2', '-I'+str(emu), *flags, 'tests/runner.c',
                    emu/'libtilemcore.a', '-lm', '-o', 'build/runner'], check=True)


@dataclass
class Screen:
    key: str
    sp: str
    enabled: bool
    vector: int
    active: bool
    stacks: tuple
    text: bytes
    lcd: bytes


launch = '27 1 9 '
home = launch + '9 '
third = '22 d 12 9 '
ans3 = '36 11 c 12 9 '
clear = 'f '


def run(name, seq, busy=None):
    env={'BUSY': busy} if busy else {}
    if os.getenv('STRICT_LCD'): env['STRICT_LCD']='1'
    output = subprocess.check_output(['build/runner', *seq.split()], input=rom,
                                     env=env, timeout=40)
    Path(f'build/{name}.log').write_bytes(output)
    screens, events, probes = [], [], []
    for line in output.decode().splitlines():
        if line.startswith('screen'):
            _, key, pc, sp, flags, ptr, active, fp, fps, buf, lcd = line.split()
            screens.append(Screen(key, sp, bool(int(flags, 16) & 16), int(ptr, 16),
                                  bool(int(active)), (fp, fps), bytes.fromhex(buf), bytes.fromhex(lcd)))
        elif line.startswith(('math ', 'cells ', 'desk ', 'free ')):
            continue
        elif line.startswith('probe'):
            probes.append(line.split()[1:])
        else:
            events.append(line.split())
    print(name, len(screens), 'screens,', len(events), 'events')
    return screens, events, probes

