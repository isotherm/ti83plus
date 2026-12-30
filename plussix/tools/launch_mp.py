"""Start a disposable TI-84 Plus with the signed 2.53MP app enabled."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile

os.chdir(Path(__file__).resolve().parents[1])
sys.path.insert(0,'tests')
from devices import image
from mp_image import setup

rom,keys,hook=setup(image('4','253'))
with tempfile.TemporaryDirectory(dir=Path('build').resolve()) as work:
    path=Path(work)/'PlusSixMP.rom'
    state=path.with_suffix('.sav')
    path.write_bytes(rom)
    subprocess.run(['build/mp-runner','4',f'{hook:x}',*keys.split()],input=rom,
                   env=dict(os.environ,PLUS_STATE=str(state)),
                   stdout=subprocess.DEVNULL,check=True)
    subprocess.run(['tilem2','--rom='+str(path),'--state-file='+str(state)],
                   env=dict(os.environ,XDG_CONFIG_HOME=work),check=True)
