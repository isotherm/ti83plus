"""Measure physical ENTER at Home. Optional argument is a build/ subfolder."""
import re
import subprocess
import sys
from pathlib import Path
import emu
from devices import image, PAGE
from mp_image import setup

cases={
    'solve':'2f 3 12 28 2d b 14 15 9',
    'sum':'22 d 12 a 22 d 13 9',
    'integral':'2f 3 3 1a 28 2d 25 28 25 21 25 1a 15 9',
    'unsupported':'2f 3 1a 28 e 24 15 9',
    'repeat':'22 d 12 9 9 9 9',
}

def occupied(app):
    raw=Path('build',app+'.bin').read_bytes()
    banks=[len(re.sub(b'\xff{16,}',b'',raw[i:i+PAGE])) for i in range(0,len(raw),PAGE)]
    print(app,banks,sum(banks))

def classic83(app):
    emu.prepare(app,True)
    for name,seq in cases.items():
        _,events,_=emu.run('cost-'+name,emu.home+seq+' 0','scroll')
        times=[round(int(x[2])/6000,2) for x in events if x[:2]==['scroll','05']]
        depth=max((int(x[1]) for x in events if x[0]=='depth'),default=0)
        assert len(times)==seq.split().count('9')
        print('83+',name,times,'ms, repaint stack',depth,flush=True)

def native84(app,mathprint):
    rom,init,hook=setup(image('4','253'),mathprint,app)
    for name,seq in cases.items():
        keys=(init+seq+' 0').split()
        out=subprocess.check_output(['build/mp-runner','4',f'{hook:x}',*keys],
                                    input=rom,timeout=80).decode().splitlines()
        idle=[round(int(x.split()[2])/6000,2) for x in out if x.startswith('idle ')]
        costs=[list(map(int,x.split()[2:])) for x in out if x.startswith('cost ')]
        assert len(idle)==len(costs)==seq.split().count('9')
        assert all(c[1]==6000 for c in costs)
        print('MathPrint' if mathprint else 'Classic',name,idle,'ms, max stack / FPS',
              max(c[2] for c in costs),max(c[3] for c in costs),flush=True)

for folder in sys.argv[1:]+['.']:
    p=str(Path(folder)/'PlusSix')
    occupied(p)
    occupied(p+'MP')
    classic83(p)
    native84(p+'MP',False)
    native84(p+'MP',True)
