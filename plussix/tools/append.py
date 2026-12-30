"""Pasmo fills three banks before its 16-bit address wraps."""
from pathlib import Path
import sys
out=Path(sys.argv[1])
assert out.stat().st_size==3*16384
with out.open('ab') as stream:
    stream.write(Path('build/surds.bin').read_bytes().ljust(16384,b'\xff'))
    stream.write(Path(sys.argv[2] if len(sys.argv)>2 else 'build/language.bin').read_bytes().ljust(16384,b'\xff'))
    stream.write(Path('build/calculus.bin').read_bytes())
