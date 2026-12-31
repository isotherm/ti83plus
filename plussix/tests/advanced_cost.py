"""Time event 2 through post-reply HALT with the signed release files."""
from pathlib import Path
import sys
import os
import subprocess
import emu
from devices import image
from mp_image import setup
from advanced import cases,sequence

assert 'PLUS_REPLAY' not in os.environ
for folder in sys.argv[1:]+['.']:
    for model in ['p','4c','4']:
        app=str(Path(folder)/('PlusSix' if model=='p' else 'PlusSixMP'))
        if model=='p':
            emu.load_package(app)
            rom,init,hook=emu.rom,'29 0 29 f 27 1 9 9 f ',emu.sym['hook']+1
        else:
            rom,init,hook=setup(image('4','253'),model=='4',app)
        for row in cases:
            name=row[0]
            if name not in ('inverse','quotient','system','cubic','trig','oscillator','quartic'): continue
            keys=(init+sequence(row,model=='4')).split()
            log=subprocess.check_output(['build/mp-runner',model[0],f'{hook:x}',*keys],
                                        input=rom,timeout=100)
            rows=log.decode().splitlines()
            cost,=[r.split() for r in rows if r.startswith('cost ')]
            idle,=[r.split() for r in rows if r.startswith('idle ')]
            state=[r.split() for r in rows if r.startswith('state ')][-1]
            assert state[2]=='1' and state[3]==state[4] and cost[3]=='6000'
            print(folder,model,name,round(int(idle[2])/6000,2),*cost[-2:],flush=True)
