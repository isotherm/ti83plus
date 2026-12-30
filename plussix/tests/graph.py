"""Cold signed-app graph sessions. Compare actual LCDs to native plots."""
from pathlib import Path
import os
import subprocess
import sys
import emu
from devices import image,PAGE
from mp_image import mode

out=Path(os.getenv('PLUS_GRAPH_DIR','build/graph'))
out.mkdir(exist_ok=True)
menu='2f 3 3 3 '
overlay='35 28 2d 31 0 0 31 1b 1a 15 9 31 0 0 31 13 1a 15 9 0'
parameter='22 2a 30 2f 9 '+menu+'22 30 2f 28 2d 15 9 35 31 0 0 36 37 1a 2a 30 2f 9 31 0 0'
trig=menu+'22 26 28 15 15 9 '+menu+'1a 26 28 15 15 9 35 1 31 0 0'

def run(name,keys,package='current'):
    rom=bytearray(fixture)
    init='29 0 29 f '+(mode(not tag.endswith('c')) if mp else '')
    hook=0
    if package:
        app='PlusSixMP' if mp else 'PlusSix'
        emu.load_package(('base5/' if package=='base' else '')+app)
        hook=emu.sym['hook']+1
        end=len(rom)//PAGE-22 if model!='p' else 22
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
    common=menu+'1a 28 2d 15 9 0 31 0 0'
    plot=run('direct',common)[0][-1]
    if (Path('build/base5')/('PlusSixMP.8xk' if mp else 'PlusSix.8xk')).exists():
        assert plot==run('old',common,'base')[0][-1]
    f,t,w=run('overlay',overlay)
    assert f[5]==run('square','35 28 2d 31 0 0',None)[0][-1]
    assert f[13]!=f[5] and f[13]==run('tangent','35 28 2d 1 23 28 b 23 31 0 0',None)[0][-1]
    if mp:
        assert w==['59326a34587134','34'],w
    else:
        assert b'Y2=4X-4' in t[10] and t[-1].strip().rstrip(b'\xe0').strip().endswith(b'4')
    f,t,w=run('derivative','35 28 2d 35 23 0 35 1 31 0 0')
    assert f[-1]==run('line','35 28 2d 1 1a 28 31 0 0',None)[0][-1]
    f,t,w=run('cancel','35 28 2d 35 f a 22 36 37 35 31 0 0 31 f')
    assert f[2]==f[4] and f[-3]==f[-1]
    f,t,w=run('zeros','35 28 2d b 14 35 12 0')
    if mp: assert w==['586a332cb033'],w
    else:
        assert b'X=3,-3' in t[-1] and any(f[-1][48*12:56*12])
    f,t,w=run('roots','35 28 2d b 1a 35 12 0')
    if mp: assert w==['586abc32112cb0bc3211'],w
    else: assert b'X=\x10(2),-\x10(2)' in t[-1] and any(f[-1][48*12:56*12])
    f,t,w=run('y0','35 '+'1 '*9+'28 2d 35 1a 0')
    if mp: assert w==['3258'],w
    else: assert b'2X' in t[-1]
    f,t,w=run('diff','35 28 2d 35 1a 0')
    if mp: assert w==['3258']
    else: assert b'2X' in t[-1]
    # Native direct entry and movement must match TI before a second
    # Y=, including the taller MathPrint row. Select Y2 without a digit.
    pair='35 28 2d 1 12 28'
    f,t,w=run('row',pair+' 35 1a 0')
    assert f[:6]==run('stock-row',pair,None)[0]
    if mp: assert w==['33'],w
    else: assert t[-1].strip().rstrip(b'\xe0').strip().endswith(b'3')
    # Left from Y2 targets Y1. Both directions wrap at Y0/Y1.
    f,t,w=run('switch',pair+' 35 2 2 3 3 2 1a 0')
    assert f[6]==f[10] and f[7]==f[9]==f[11] and f[8]!=f[7]!=f[6]
    if mp: assert w==['3258'],w
    else: assert b'2X' in t[-1]
    f,t,w=run('graph-row',pair+' 31 0 0 31 3 1a 0')
    if mp: assert w==['33'],w
    else: assert t[-1].strip().rstrip(b'\xe0').strip().endswith(b'3')
    f,t,w=run('trig',trig)
    assert f[-1]==run('sincos','35 26 28 15 1 1e 28 15 31 0 0',None)[0][-1]
    f,t,w=run('parameter',parameter)
    assert f[19]!=f[-1] and f[-1]==run('double','35 1a 28 2d 31 0 0',None)[0][-1]

    live=('35 30 2f 28 2d 35 24 22 0 35 35 23 0 35 1 31 0 0 '
          '31 24 a 0 31 0 0 31 24 b 0 31 0 0')
    f,t,w=run('live',live)
    assert f[17]==f[31] and f[17]!=f[24]
    assert f[24]==run('scaled','35 1a 28 2d 1 23 28 31 0 0',None)[0][-1]
    if mp: assert w==['31','59326a4110325811','32','31'],w
    f,t,w=run('missing','35 35 1b 0 22 a 22 9')
    if mp: assert w==['32'],w
    else: assert b'1+1' in t[-1] and b'2' in t[-1]
    slots='35 22 1 1a 1 12 1 23 1 1b 1 13 1 24 1 1c 1 14 1 21 36 37 '
    f,t,w=run('full',slots+menu+'22 28 2d 15 9 0 31 0 0')
    if mp: assert w==['5920534c4f54532046554c4c'],w
    else: assert b'Y SLOTS FULL' in t[-4]
    assert f[-1]==run('full-native',slots+'31 0 0',None)[0][-1]
    f,t,w=run('negative','35 28 2d 35 1b 11 1a 15 9 0 31 0 0')
    assert f[-1]==run('neg-line','35 28 2d 1 11 23 28 b 23 31 0 0',None)[0][-1]
    f,t,w=run('bad',menu+'22 28 a 15 9 0 35 28 2d 31 0 0')
    assert f[-1]==(out/(tag+'-square.lcd')).read_bytes()[-768:]
    if mp: assert w==['554e4556414c5541544544'],w
    def dim(n,k):
        return n+' 2a 36 20 3 12 36 '+k+' 15 9 f '
    pressure=dim('14 14 14','22')+dim('14 14 14','1a')+dim('1b 1b 24','12')
    f,t,w=run('low','35 28 2d 36 37 '+pressure+menu+'1a 28 2d 15 9 0 f 1a a 12 9 0 35 1')
    if mp: assert w[-2:]==['4e4f2052414d','35'],w
    else: assert b'No RAM' in t[-9] and b'5' in t[-4]
    assert f[-1]==run('low-control','35 28 2d 36 37 35 1',None)[0][-1]
    print(tag,'graph checks passed',flush=True)

if __name__=='__main__':
    for tag in sys.argv[1:] or ['p','p119','s','s119','4','4c','z','zc']:
        model=tag[0]
        mp=model in '4z'
        fixture=image(model,'253' if mp else '119' if tag.endswith('119') else '116')
        suite()
