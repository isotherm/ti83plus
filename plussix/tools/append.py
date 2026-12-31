"""Pasmo fills the two or three front banks."""
from pathlib import Path
import sys
out=Path(sys.argv[1])
mp=len(sys.argv)>2
assert out.stat().st_size==(2 if mp else 3)*16384
with out.open('ab') as stream:
    stream.write(Path('build/surds.bin').read_bytes().ljust(16384,b'\xff'))
    stream.write(Path(sys.argv[2] if mp else 'build/language.bin').read_bytes().ljust(16384,b'\xff'))
    stream.write(Path('build/calculus.bin').read_bytes().ljust(16384,b'\xff'))
    stream.write(Path('build/advanced.bin').read_bytes())
