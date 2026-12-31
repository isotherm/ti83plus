"""Physical keys against signed PlusSix and English 2.53MP in TilEm."""
from pathlib import Path
import re
import subprocess
import sys
from mp_image import setup, mode
from devices import image

out=Path('build/495')
out.mkdir(exist_ok=True)
third='22 d 12 9 '
square='1d 28 a 22 15 2d 9 '
wide='58f036703658f03570313558f03470323058f03370313558f0327036587031'
def dim(n,key):
    return n+' 2a 36 20 3 12 36 '+key+' 15 9 f '
pressure=dim('14 14 14','22')+dim('14 14 14','1a')+dim('1b 1b 24','12')
def run(name,keys,package='PlusSixMP',old=False):
    rom,init,hook=setup(fixture,mp,package,old)
    log=subprocess.check_output(['build/mp-runner',model,f'{hook:x}',*(init+keys).split()],
                                input=rom,timeout=60)
    label=model+('-mp-' if mp else '-cl-')+name
    (out/(label+'.log')).write_bytes(log)
    rows=[line.split() for line in log.decode().splitlines()]
    writes=[':'.join(x[2:]) for x in rows if x[0]=='write']
    costs=[x[2:] for x in rows if x[0]=='cost']
    frames=[x for x in rows if x[0].isdigit()][len(init.split()):]
    for i,row in enumerate(frames):
        (out/f'{label}-{i}.pbm').write_bytes(b'P4\n96 64\n'+bytes.fromhex(row[-1]))
    idle=[x[2] for x in rows if x[0]=='idle']
    print(label,len(writes),'writes, first cost',costs[:1],'idle',idle[:1],flush=True)
    return writes,frames,rows

def check(name,keys,want,package='PlusSixMP',old=False):
    writes,frames,rows=run(name,keys,package,old)
    assert len(writes)==len(want.split()),(name,writes,want)
    for value,pattern in zip(writes,want.split()):
        assert re.fullmatch(pattern,value),(name,value,pattern)
    state=[r for r in rows if r[0]=='state'][-1]
    assert state[2]==str(int(bool(package) and not old and name!='disable' and name!='sync')),state
    assert state[3]==state[4],(name,state)
    assert any(bytes.fromhex(frames[-1][-1])),name
    return frames,rows

def suite():
    div='f6' if mp else '83'
    frac='18:31'+div+'33'
    four='18:34'+div+'33'
    power='18:58f0327032587031'
    right='3 ' if mp else ''
    for name,keys,want in [('third',third,frac),('square',square,power)]:
        # Same cold boot, same keys, incompatible old package as timing control.
        check('old-'+name,keys,'15:.*','PlusSix')
        frames,rows=check(name,keys+'4 9 9 0',want+' '+want)
        assert frames[-3][3].split('|')[1],name
        assert len([r for r in rows if r[0]=='idle'])==2
        if name=='third':
            assert [r[3] for r in rows if r[:1]==['event'] and r[2]=='00']==['007f33333333333333']*2
    value=('02:' if mp else '04:')+wide
    frames,_=check('wide','1d 28 a 22 15 e 13 '+right+'9 0 4 3 3 3 9 9 0',value+' '+value)
    assert frames[-8][-1]!=frames[-7][-1] and frames[-3][3].split('|')[1].endswith('587031')
    if not mp:
        # Both wrapped rows must survive the next key at the bottom.
        bottom,_=check('bottom','22 9 '*3+'1d 28 a 22 15 e 13 9 0 22',
                       '18:31 '*3+value)
        rows=bytes.fromhex(frames[7][-1])[96:288]
        assert all(bytes.fromhex(f[-1])[480:672]==rows for f in bottom[-3:])
    check('menu','2f 3 1a 28 2d b 14 15 9 2f 3 3 1a 28 2d 25 28 15 9 '
          '2f 3 3 22 28 26 28 15 25 28 15 9',
          '18:10587033111058713311 18:58f033'+div+'337043 18:c258117058c45811')
    check('store','28 2d 2a 30 22 9 30 22 a 22 9 1a 2a 28 9 28 2d 9',
          '18:58f032 18:58f0327031 18:32 18:34')
    check('ans','28 a 22 9 1a a 12 9 36 11 a 22 9 36 11 1d 12 15 9',
          '18:587031 18:35 18:36 18:587031')
    check('solve','2f 3 12 28 2d b 14 15 9 0 36 11 9 0',
          '18:586a332cb033 18:586a332cb033')
    check('solve-radical','2f 3 12 28 2d b 1a 15 9 0','18:586abc32112cb0bc3211')
    check('root','36 2d 1c 15 9 0 36 11 2d 9','18:32bc3211 18:38')
    check('decimal','19 1b 9 36 11 a 22 9','00:2e35 00:312e35')
    check('list','28 a 22 9 36 1d 22 25 1a 36 15 9 36 11 a 22 9','18:587031 01:32.* 01:33.*')
    check('low',pressure+'28 a 22 9 0 f 1a a 12 9 0',
          '00:393939 00:393939 00:353537 00:4e4f2052414d 18:35')
    check('exact','27 1 9 1a 9 f '+third+'36 11 a 22 9',frac+' '+four)
    decimal='00:2e33333333333333333333'
    check('approx','27 1 9 12 9 f '+third,decimal)
    for name,keys,want,stock in [('pixels','1a a 12 9','18:35','00:35'),
                                 ('disable',third,decimal,decimal)]:
        plain,_=check(name+'-stock',keys,stock,None)
        actual,_=check(name,('f 27 1 9 23 9 f f ' if name=='disable' else '')+keys,want)
        assert plain[-1][-1]==actual[-1][-1],name
    seed='24 9 28 a 22 9 '
    check('round',seed+mode(not mp)+mode(mp)+'36 11 a 22 9','18:37 18:587031 18:38')
    check('cross','28 a 22 9 '+mode(not mp)+third+mode(mp)+'36 11 a 22 9',
          '18:587031 '+('18:318333' if mp else '18:31f633')+' '+four)
    check('sync',seed+'f 27 1 9 23 9 f f 36 11 a 22 9','18:37 18:587031 00:38')
    check('basic',seed+'1f 3 3 9 2f 9 1a a 12 36 37 1f 9 9 36 11 a 22 9',
          '18:37 18:587031 00:35 18:36')
    check('basicas','1f 3 3 9 2f 9 2f 2 2 1a 13 22 25 30 a 28 2d 25 28 30 a 15 36 37 1f 9 9 0 f '+third,
          '04:3258 '+frac)
    check('negative','1a b 12 9 4 9 9','18:b031 18:b031')
    if mp:
        # Traverse the recalled line end to end with the OS shortcuts.
        pan,_=check('pan','1d 28 a 22 15 e 13 3 9 4 9 36 2 36 3 9',value+' '+value)
        assert pan[-4][-1]!=pan[-2][-1] and pan[-4][3].split('|')[-1].endswith('587031')
        check('template','30 35 9 28 a 22 1 1a a 22 9 0 36 9 0 9 0 c 12 9',
              '18:58f6337031f633 18:58f6337031f633 18:587031')
        check('unsupported','2f 3 1a 28 e 24 3 15 9 0 22 a 22 9','00:554e4556414c5541544544 18:32')
        check('error','28 a 22 9 22 d 21 9 0 22 f 36 11 a 22 9','18:587031 0e:.* 18:587032')
        check('repeat','22 a 22 9 '*16+'4 9 9','18:32 '*17)
        check('big','22 21 e 12 21 3 9 0 4 9 9 0',('02:31'+'30'*30+' ')*2)
        den='1a 14 14 1c 14 '
        large='1d 28 a 1b 15 e 13 3 d '+den+'a 36 2d 1a 15 3 d '+den
        terms=['58f036','333058f035','33373558f034','3235303058f033','3933373558f032',
               '313837353058','3135363235','bc3211']
        answer='02:'+'70'.join(t+'ef2e3239393839' for t in terms)
        check('large',large+'9 0 4 9 0 9 0',answer+' '+answer)

models=sys.argv[1:] or '4z'
for model in models:
    fixture=image(model,'253')
    for mp in (True,False):
        suite()
if '4' in models and Path('build/243.8xu').exists():
    sys.path.insert(0,'research/mathprint')
    from run import image as legacy
    model,mp,fixture='4',False,legacy(True)
    _,rows=check('wrong',third,'',old=True)
    assert not any(r[0]=='event' for r in rows)
elif '4' in models:
    print('SKIP optional 2.43 rejection fixture')
print('Native Home tests passed')
