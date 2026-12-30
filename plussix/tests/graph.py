"""Cold signed-app graph sessions. Compare actual LCDs to native plots."""
import os
from pathlib import Path
import subprocess
import sys
import emu
from devices import image,PAGE
from mp_image import mode

out=Path('build/graph')
out.mkdir(exist_ok=True)
menu='2f 3 3 3 '
overlay='35 28 2d 31 0 0 31 1b 22 1a 15 9 31 0 0 31 13 22 1a 15 9 0'
parameter='22 2a 30 2f 9 '+menu+'22 30 2f 28 2d 15 9 35 31 0 0 36 37 1a 2a 30 2f 9 31 0 0'
trig=menu+'22 26 28 15 15 9 '+menu+'1a 26 28 15 15 9 35 1 31 0 0'

def run(name,keys,package='current'):
    rom=bytearray(fixture)
    init='29 0 29 f '+(mode(tag!='4c') if mp else '')
    hook=0
    if package:
        app='PlusSixMP' if mp else 'PlusSix'
        emu.load_package(('base5/' if package=='base' else '')+app)
        hook=emu.sym['hook']+1
        end=len(rom)//PAGE-22 if mp else 22
        pages=5 if mp else 6
        assert rom[(end-pages)*PAGE:end*PAGE]==b'\xff'*(pages*PAGE)
        rom[(end-pages)*PAGE:end*PAGE]=emu.rom[(22-pages)*PAGE:22*PAGE]
        init+='27 1 9 9 f '
    log=subprocess.check_output(['build/mp-runner',model,f'{hook:x}',*(init+keys).split()],
                                input=rom,timeout=90)
    path=out/(tag+'-'+name)
    path.with_suffix('.log').write_bytes(log)
    rows=[s.split() for s in log.decode().splitlines()]
    frames=[bytes.fromhex(r[-1]) for r in rows if r[0].isdigit()][len(init.split()):]
    texts=[bytes.fromhex(r[-1]) for r in rows if r[0]=='context'][len(init.split()):]
    writes=[r[-1] for r in rows if r[0]=='write']
    last=[r for r in rows if r[0]=='state'][-1]
    assert len(frames)==len(keys.split()) and last[2]==str(int(bool(package))),path
    assert last[3]==last[4],(path,last)
    path.with_suffix('.lcd').write_bytes(b''.join(frames))
    print(path,[(r[0],*r[2:]) for r in rows if r[0] in ('cost','idle')],flush=True)
    return frames,texts,writes

def suite():
    f,t,w=run('overlay',overlay)
    assert f[5]==run('square','35 28 2d 31 0 0',None)[0][-1]
    assert f[14]!=f[5] and f[14]==run('tangent','35 28 2d 1 23 28 b 23 31 0 0',None)[0][-1]
    if mp:
        assert w==['5932204f4b','34'],w
    else:
        assert b'Y2 OK' in t[11] and t[-1].strip().rstrip(b'\xe0').strip().endswith(b'4')
    f,t,w=run('derivative','35 28 2d 35 23 22 0 35 1 31 0 0')
    assert f[-1]==run('line','35 28 2d 1 1a 28 31 0 0',None)[0][-1]
    f,t,w=run('cancel','35 28 2d 35 f a 22 36 37 35 31 0 0 31 f')
    assert f[2]==f[4] and f[-3]==f[-1]
    f,t,w=run('zeros','35 28 2d b 14 35 12 22 0')
    if mp: assert w==['586a332cb033'],w
    else: assert b'X=3,-3' in t[-1]
    f,t,w=run('diff','35 28 2d 35 1a 22 0')
    if mp: assert w==['3258']
    else: assert b'2X' in t[-1]
    f,t,w=run('trig',trig)
    assert f[-1]==run('sincos','35 26 28 15 1 1e 28 15 31 0 0',None)[0][-1]
    f,t,w=run('parameter',parameter)
    assert f[19]!=f[-1] and f[-1]==run('double','35 1a 28 2d 31 0 0',None)[0][-1]

if __name__=='__main__':
    for tag in sys.argv[1:] or ['p','p119','4','4c','z']:
        model=tag[0]
        mp=model!='p'
        fixture=image(model,'253' if mp else '119' if tag=='p119' else '116')
        suite()
