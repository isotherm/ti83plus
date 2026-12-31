"""Compare two-calculator app sends, a VAR request and a nested boot call."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import json
import subprocess

if not __debug__:
    raise SystemExit('Run without -O')
cache = Path('.cache')
rom = cache/'ti83plus.rom'
image = rom.read_bytes()
assert sha256(image).hexdigest() == '9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
apps = json.loads(Path('transfers.json').read_text())['4F30']

def run(path, *args):
    proc = subprocess.run([cache/'trace', path, *args], stdin=subprocess.DEVNULL,
                          capture_output=True, text=True, check=True, timeout=120)
    warnings = proc.stderr.splitlines()
    assert all(x == 'Reading from read-protected sector' for x in warnings)
    return proc.stdout.splitlines(), len(warnings)

# About displays the product information, then conditionally formats the ID.
# Check the gate descriptor as well as the caller and the loop in its target.
assert image[0x6512:0x6517]==bytes.fromhex('ef7e80 2037')
assert image[0x6543:0x6546]==bytes.fromhex('cd733c')
assert image[0x3c73:0x3c79]==bytes.fromhex('cd712b 085c 7d')
assert image[0x75c25:0x75c32]==bytes.fromhex('111004 ef2780 2805 efae80 18f3')
watch=[0x6512,0x7c35b,0x6515,0x6543,0x3c73,0x75c08,0x75c2d,0x7d31b,0x654e]
about_log=cache/'about.log'
about=subprocess.run([cache/'trace',rom,'--about',about_log],
                     input=''.join(f'{pc:x} 1\n' for pc in watch),text=True,
                     capture_output=True,check=True,timeout=30)
events=[line.split() for line in about_log.read_text().splitlines()]
assert not about.stderr and all(e[0]=='about' for e in events)
assert [e[2] for e in events]==['06512','7C35B','06515','0654E']
assert events[2][5]=='0100' and events[3][1]=='06515'

def send(app):
    path = cache/(app+'.rom')
    data = path.read_bytes()
    assert data[:0x4000] == image[:0x4000] and data[0x58000:] == image[0x58000:]
    assert data[0x54006:0x5400a] == bytes.fromhex('80120104')
    lines, warnings = run(path, '--app-peers', cache/(app+'-peers.log'))
    assert not warnings and lines[-3:] == ['lookup FF90 600D FFD7','8096 field=4006 appID=match standard=NZ custom=NZ result=NZ','peer 73 71ECB 71ECE 71F0D'], (app,lines[-2:])
    return app

with ThreadPoolExecutor(max_workers=3) as pool:
    checked = list(pool.map(send, sorted(apps)))
print(len(checked), 'app senders skipped the field call', flush=True)
wire = (cache/'area.wire').read_bytes()
assert sha256(wire[:-4]).hexdigest() == apps['ti-areaform']['sha256']
lines, warnings = run(rom,'--install-peers',cache/'install-peers.log')
assert not warnings and lines[-3:] == ['lookup FF90 6058 FFD7','8096 field=4006 appID=match standard=NZ custom=NZ result=NZ','peer 73 71ECB 71ECE 71F0D']
assert 'installed AreaForm 16384' in (cache/'install-peers.log').read_text()
installed_log=cache/'installed-about.log'
installed=subprocess.run([cache/'trace',rom,'--installed-about',installed_log],
                         input=''.join(f'{pc:x} 1\n' for pc in watch),text=True,
                         capture_output=True,check=True,timeout=90)
installed_lines=installed_log.read_text().splitlines()
assert not installed.stderr and 'installed AreaForm 16384' in installed_lines
second=[line.split() for line in installed_lines if line.startswith('about ')]
assert [e[2] for e in second]==[e[2] for e in events]
assert events[2][8]=='6001' and second[2][8]=='604C' and second[2][5]=='0100' and second[3][1]=='06515'
lines, warnings = run(rom,'--var-prefix',cache/'var-prefix.log')
assert not warnings and lines[-1]=='VAR 71799 717EC 717EF 717F1 ACK CTS'
lines, warnings = run(rom,'--nested-boot')
assert lines==['entry FEF0 1EAA 0003 0A00 6000 FFFF 89F0 0 6',
               'return FEF2 1F08 40142025 16396 16396','outer FF00 FF90 16402']
assert warnings==16402+16396
results = {
    '4F2D': dict(apps=checked, installed_separately='AreaForm', lookup='8096',
                 af='FF90', hl_preloaded='600D', hl_installed='6058',
                 branch='1C:5ECE', destination='1C:5F0D', entered=False),
    '8096': dict(header='15:4006', appID='838D', copied_bytes=4,
                 standard='NZ', custom='NZ', returned='NZ', compared_candidate=False),
    'about_after_install': dict(app='AreaForm', af=second[2][5], before_hl=events[2][8],
                               after_hl=second[2][8], taken='01:654E', entered=False),
    '804E': dict(command='06', type='25', reply=['ACK','CTS'], last_branch='1C:57EF',
                 payload_sent=False, entered=False),
    'about': dict(ui='2nd MEM > About',serial='807E',af=events[2][5],branch='01:6515',
                  taken='01:654E',skipped_call='01:6543',gate='00:3C73',routine='1D:5C08',
                  lookup='8027',field='0410',site='1D:5C2D',entered=False),
    '80AE': dict(outer='804E', outer_input='isolated', caller='1F:49BE', target='1F:531B',
                 flash_locked=True, sp='FEF0', af='1EAA', bc='0003', de='0A00', hl='6000',
                 ix='FFFF', iy='89F0', returned_to='1F:49C1', return_sp='FEF2', return_af='1F08',
                 steps=40142025, warnings_before=6, warnings_inside=16396, warnings_replay=16396,
                 flash_unchanged=True)
}
Path('callers.json').write_text(json.dumps(results,indent=2)+'\n')
print('AreaForm reinstall, VAR header and nested boot replay checked')
