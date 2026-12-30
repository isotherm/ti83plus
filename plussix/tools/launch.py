"""Boot a fresh signed PlusSix in TilEm and hand off to its GUI."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

os.chdir(Path(__file__).resolve().parents[1])
sys.path.insert(0, 'tests')
import emu

emu.prepare('PlusSix')
with tempfile.TemporaryDirectory(dir=Path('build').resolve()) as work:
    rom = Path(work)/'PlusSix.rom'
    state = rom.with_suffix('.sav')
    rom.write_bytes(emu.rom)
    subprocess.run(['build/runner', *emu.home.split()], input=emu.rom,
                   env=dict(os.environ, PLUS_STATE=str(state)),
                   stdout=subprocess.DEVNULL, check=True)
    subprocess.run(['tilem2', '--rom='+str(rom), '--state-file='+str(state)],
                   env=dict(os.environ, XDG_CONFIG_HOME=work), check=True)
