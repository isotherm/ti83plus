"""Read-only About branch coverage for a compatible local TI-83 Plus image."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

if len(sys.argv)!=2:
    raise SystemExit('usage: python3 tools/about_coverage.py PATH_TO_LOCAL_ROM')
ref=Path('.cache/ti83plus.rom').read_bytes()
if sha256(ref).hexdigest()!='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123':
    raise SystemExit('The SDK reference image does not match.')
path=Path(sys.argv[1])
data=path.read_bytes()
# Compare code only. Do not persist image data, display text or identifiers.
if len(data)!=len(ref) or any(data[i*16384:(i+1)*16384]!=ref[i*16384:(i+1)*16384]
                              for i in [0,1,0x1d,0x1f]):
    raise SystemExit('About code banks differ from the SDK build. No result inferred.')
del data
p=subprocess.run(['.cache/trace',path,'--about-coverage'],stdin=subprocess.DEVNULL,
                 capture_output=True,timeout=30)
if p.returncode or not p.stdout.startswith(b'About GetCalcSerial=1 '):
    raise SystemExit('The expected About path was not observed.')
print(p.stdout.decode('ascii').strip())
