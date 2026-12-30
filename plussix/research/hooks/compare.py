"""Compare stock TI-84 Plus Home under three configurations in TilEm."""
from pathlib import Path
import subprocess
import sys
import struct
from PIL import Image
sys.path.insert(0,'research/mathprint')
import run

out=Path('build/hooks')
out.mkdir(exist_ok=True)
run.compile_trace()
sheet=Image.new('L',(4*98,3*66),220)
boot='29 0 29 f'
mode=' 37 4 4 4 4 4 4 '
cases=[('243',boot,0x7ca0),('classic',boot+mode+'3 9 1 36 37 f',0x7da1),
       ('mp',boot+mode+'9 1 36 37 f',0x7d88)]
for row,(name,setup,insert) in enumerate(cases):
    old=name=='243'
    mp=name=='mp'
    rom=run.image(old)
    assert rom[0x64:].startswith(b'2.43 ' if old else b'2.53MP ')
    folder=out/name
    folder.mkdir(exist_ok=True)
    # Power, select and recall result, division, grouped division, shortcut menu.
    keys='1a -e -12 -3 -9 -4 9 f 22 d 12 -9 f 1d 22 a 1a 15 d 12 -9 f 30 35'
    expected=['32f033','318333','10317032118333']
    if mp:
        keys+=' 9 1a e 12 3 -1 36 2d 14 15 -9 f 30 35 9 22 a 1a 1 12 -9'
        expected+=['1032f03311ef2e10bc1039111111','1031703211ef2e33']
    log=subprocess.check_output(['../../mp/trace','0',*setup.split(),*keys.split()],
                                cwd=folder,input=rom,timeout=45)
    (folder/'log').write_bytes(log)
    lines=[r.split() for r in log.decode().splitlines()]
    rows=[r for r in lines if r[0].isdigit()][len(setup.split()):]
    assert len(rows)==len(keys.split())
    assert rows[1][3].split('|')[1:]==(['','ef1e'] if mp else ['32f0',''])
    assert rows[2][3].split('|')[1:]==(['33',''] if mp else ['32f033',''])
    assert rows[6][3].split('|')[1:]==(['',''] if old else ['38',''])

    # Check the accumulator and pointer at every observed parser token.
    scans={}
    for tag,*fields in lines:
        if tag=='parser':
            step,addr,a,preview=fields
            scans.setdefault(step,[]).append((int(addr,16),a,preview))
    assert len(scans)==len(expected)
    for scan,want in zip(scans.values(),expected):
        assert scan[0][2].startswith(want)
        tokens=bytes.fromhex(want)
        assert [(p-scan[0][0],int(a,16)) for p,a,_ in scan]==[
            (i,b) for i,b in enumerate(tokens) if not i or tokens[i-1]!=0xef]

    def visited(i):
        buf=(folder/(rows[i][0]+'.bin')).read_bytes()
        return {(p,pc) for p,pc,*_ in struct.iter_unpack('8H',buf)}
    key=visited(1)
    addr=0x38*run.PAGE+insert-0x4000
    assert (0x38,insert) in key
    assert rom[addr:addr+3]==bytes.fromhex('ef5053' if mp else 'ef4e49')
    assert ((0x34,0x43c4) in key)==mp
    assert ((0x37,0x6f36) in visited(4))==(not old)
    for col,i in enumerate([2,5,6,23]):
        lcd=Image.frombytes('1',(96,64),bytes.fromhex(rows[i][-1]))
        sheet.paste(lcd.convert('L').point(lambda v:255-v),(col*98+1,row*66+1))
    print(name,'verified',len(scans),'parser streams, key dispatch, history and result paths')
sheet.resize((1176,594),0).save(out/'comparison.png')
