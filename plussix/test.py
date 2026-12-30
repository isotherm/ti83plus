"""Run OS 1.16 from reset with the actual signed page and keypad inputs."""
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import subprocess

if not __debug__:
    raise SystemExit('Tests require assertions')
cache = Path('../bcall-reference/.cache')
emu = cache / 'tilem-2.0/emu'
base = (cache / 'ti83plus.rom').read_bytes()
assert sha256(base).hexdigest() == '9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
assert base[0x54000:0x58000] == b'\xff' * 16384


def prepare(name):
    global rom, sym
    rom = bytearray(base)
    app = Path(f'build/{name}.8xk').read_bytes()
    assert app[:8] == b'**TIFL**' and app[16:24] == b'\x07PlusSix'
    assert len(app) == 78 + int.from_bytes(app[74:78], 'little')
    rows = app[78:].splitlines()
    assert rows[0] == b':020000020000FC' and rows[-1] == b':00000001FF'
    pos = 0x4000
    for row in rows[1:-1]:
        data = bytes.fromhex(row[1:].decode())
        assert row.startswith(b':') and sum(data) % 256 == 0
        assert len(data) == 5 + data[0] and data[3] == 0
        assert pos == int.from_bytes(data[1:3], 'big') and pos + data[0] <= 0x8000
        rom[0x50000+pos:0x50000+pos+data[0]] = data[4:-1]
        pos += data[0]
    sym = {}
    for line in Path(f'build/{name}.sym').read_text().splitlines():
        label, _, address = line.split()
        sym[label] = int(address[:-1], 16)
    assert rom[0x50000 + sym['hook']] == 0x83
    flags = [f'-D{k}={sym.get(v, 0)}' for k, v in
             [('HOOK', 'hook'), ('RENDER', 'render'), ('START', 'start'), ('DONE', 'done'),
              ('CHECK', 'checkEntry'), ('PROBE_END', 'probeEnd')]]
    subprocess.run(['cc', '-O2', '-I'+str(emu), *flags, 'runner.c',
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
    output = subprocess.check_output(['build/runner', *seq.split()], input=rom,
                                     env={'BUSY': busy} if busy else {}, timeout=40)
    Path(f'build/{name}.log').write_bytes(output)
    screens, events, probes = [], [], []
    for line in output.decode().splitlines():
        if line.startswith('screen'):
            _, key, pc, sp, flags, ptr, active, fp, fps, buf, lcd = line.split()
            screens.append(Screen(key, sp, bool(int(flags, 16) & 16), int(ptr, 16),
                                  bool(int(active)), (fp, fps), bytes.fromhex(buf), bytes.fromhex(lcd)))
        elif line.startswith('probe'):
            probes.append(line.split()[1:])
        else:
            events.append(line.split())
    print(name, len(screens), 'screens,', len(events), 'events')
    return screens, events, probes


def fraction(s, row=1):
    assert s.enabled
    assert s.vector == 0x150000 + sym['hook']
    assert s.text[16*row+14:16*(row+3):16] == b'1-3'
    # Decode the independent LCD scanout in column 14. Check all 144 bits.
    pixels = [int.from_bytes(s.lcd[i+10:i+12], 'big') >> 6 & 63
              for i in range(row*96, (row+3)*96, 12)]
    assert pixels == [8,24,8,8,8,8,28,0, 0,0,0,62,0,0,0,0, 62,4,8,4,2,34,28,0]
    assert s.text[16*(row+3)] == 0xe0


prepare('PlusSix')
screens, events, _ = run('first', home + third)
first = screens[-1]
assert screens[-6].text.startswith(b'PlusSix enabled')
assert first.text.startswith(b'1/3') and b'.333' not in first.text
fraction(first)
assert [e[2] for e in events if int(e[1],16)==sym['hook']+1][-3:] == ['01','02','00']
assert events[-1][-1] == 'op1=007f33333333333333'
Path('build/home.pbm').write_bytes(b'P4\n96 64\n' + first.lcd)

for case, seq, result in [
        ('ans', ans3, b'1'), ('store', '36 11 2a 28 9 f 28 c 12 9', b'1'),
        ('ordinary', '1a a 12 9', b'5'), ('samevalue', '1a d 13 9', b'.3333333333'),
        ('suffix', '22 d 12 a 21 9', b'.3333333333'),
        ('parentheses', '1d 22 d 12 15 9', b'.3333333333'),
        ('half', '22 d 1a 9', b'.5'), ('list', '36 1d 22 25 1a 36 15 9', b'{1 2}')]:
    control = run(case+'-stock', third+clear+seq)[0][-1]
    actual = run(case, home+third+clear+seq)[0][-1]
    assert actual.text == control.text and actual.text.rstrip().endswith(result+b'\xe0'), actual
    assert actual.stacks == control.stacks

screens, events, _ = run('repeat', home + third + '9 '*32)
for s in screens[-32:]:
    fraction(s, 4)
    assert s.stacks == first.stacks
assert {e[3] for e in events if int(e[1],16)==sym['hook']+1 and e[2]=='00'} == {'sp=ffd5'}
assert sum(int(e[1],16) == sym['render'] for e in events) == 33
screens, _, _ = run('recall', home+third+'36 9 9')
assert screens[-2].text[64:67] == b'1/3'
fraction(screens[-1], 4)

for case, keys in [('mode','37 36 37 '), ('yequ','35 36 37 '),
                   ('graph','31 0 0 36 37 '), ('power','36 29 '+'0 '*7+'29 0 ')]:
    screens, _, _ = run(case, home+third+keys+clear+third)
    fraction(screens[-1])
    if case == 'power':
        assert not screens[-8].active and screens[-1].active
    if case == 'mode':
        fraction(screens[-6])
for case, keys in [('dividezero','22 d 21 9 '), ('syntax','22 d 9 ')]:
    stock = run(case+'-stock', keys)[0][-1]
    screens, _, _ = run(case, home+keys+'22 f '+third)
    assert screens[-7].lcd == stock.lcd
    fraction(screens[-1])

screens, _, _ = run('toggle', home+third+launch+'f f '+third+home+clear+third)
disabled = next(s for s in screens if s.text.startswith(b'PlusSix off'))
assert not disabled.enabled
assert any(not s.enabled and b'.3333333333' in s.text for s in screens)
fraction(screens[-1])
for mode in ['address', 'page']:
    status = run('busy-'+mode, launch, mode)[0][-1]
    assert status.text.startswith(b'Home hook busy') and status.enabled
    assert status.vector == (first.vector ^ 1 if mode == 'address' else first.vector-65536)

# MODE, move down to the last row, select Horiz and return to Home.
keys = '37 1 1 1 1 1 1 1 3 9 36 37 f ' + third
stock = run('split-stock', keys)[0][-1]
split, log, _ = run('split', home+keys)
assert not any(int(e[1],16) == sym['render'] for e in log)
assert split[-1].text == stock.text and b'.3333333333' in stock.text

prepare('Probe')
screens, events, probes = run('temporary', home+third+'9 '*15+ans3)
assert probes == [['9df8','b5fa','b5fa','b5fa']]*16
assert screens[-1].text.rstrip().endswith(b'1\xe0')
assert screens[-1].stacks == first.stacks
print('PASS: signed PlusSix and temporary-storage probe on TI-83 Plus OS 1.16')
