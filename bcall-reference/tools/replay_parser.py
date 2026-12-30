"""Replay frozen $4AFE fixtures independently, without running the capture script."""
import argparse,hashlib,json,subprocess
from pathlib import Path

if not __debug__:raise SystemExit('Run without -O')
cli=argparse.ArgumentParser(description=__doc__)
cli.add_argument('number',nargs='?',type=int,choices=range(1,13),help='snapshot number, default all')
args=cli.parse_args()
cache=Path('.cache')
rom=cache/'ti83plus.rom'
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
records=json.loads(Path('parser-live.json').read_text())
assert len(records)==12
for i,r in enumerate(records,1):
    if args.number and args.number!=i:continue
    path=cache/f'parser-{i:02d}.sav'
    assert hashlib.sha256(path.read_bytes()).hexdigest()==r['sha256'],path
    result=subprocess.check_output([cache/'trace',rom,'--frozen',path],text=True,timeout=10).split()
    assert result[:7]==[r['after'][k] for k in ('af','bc','de','hl','ix','iy','sp')]
    assert int(result[7])==r['steps'] and result[8]==r['lowest_sp']
    assert bool(int(result[9]))==r['program_name_checked']
    assert bytes.fromhex(result[10]).strip().decode()==r['result']
    print(f"{i:02d}  {r['expression']} → {r['result']}  ({r['steps']} steps)")
