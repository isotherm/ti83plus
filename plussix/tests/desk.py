"""Exercise the desk through GetKey. Inspect both RAM and the actual LCD."""
from pathlib import Path
from emu import prepare, run, launch

prepare('PlusSix')
start=launch+'1b '
def session(name,keys):
    screens,_,_=run(name,start+keys,'desk')
    data=[bytes.fromhex(l[5:]) for l in Path('build/'+name+'.log').read_text().splitlines()
          if l.startswith('desk ')]
    assert len(data)==len(screens)
    return screens,data

def result(d):
    return d[340:340+d[338]]

screens,data=session('history','22 d 12 9 f 1a e 12 9 f f 1b 4 4 9 38 23 9')
assert result(data[10])==b'1/3' and result(data[15])==b'8'
assert data[19][:6]==b'P6H1\1\2'
assert result(data[-4])==b'1/3' and result(data[-1])==b'1/4'
assert screens[10].lcd!=screens[9].lcd
assert screens[10].stacks==screens[6].stacks
Path('build/desk.pbm').write_bytes(b'P4\n96 64\n'+screens[10].lcd)
screens,data=session('settings','37 f 1b 19 1b 9')
assert data[-1][4]==0 and not result(data[-1])
screens,data=session('editing','22 12 2 a 9')
assert result(data[-1])==b'4'
print('Desk history, editing, fractional display and mode passed')

def check(keys,expected):
    screens,data=session('cas-'+str(check.index),keys)
    check.index+=1
    assert screens[-1].active and screens[-1].stacks==screens[-2].stacks,keys
    assert result(data[-1])==expected,(keys,result(data[-1]),expected)
check.index=0
check('28 2d b 14 2f 1a',b'(X+3)(X-3)')
check('28 2d b 14 2f 12',b'X=3,-3')
check('1d 28 a 22 15 2d 9',b'X^2+2X+1')
check('28 2d b 22 25 28 b 22 2f 23',b'X+1 R 0')
check('28 2d a 22 25 12 2f 1b',b'10')
check('36 2d 1c 15 9',b'2\x10(2)')
check('28 2d a 22 2f 13 f f 1b 23 2f 24',b'17')
check('28 e 24 9',b'')
check('28 e 23 25 1a 17 22',b'12X^2')
check('28 2d 17 1a',b'X^3/3+C')
check('28 2d 25 21 25 1a 17 12',b'8/3')
check('1d 28 2d b 22 15 d 1d 28 b 22 15 25 22 17 23',b'2')
check('26 28 15 25 1b 17 1b',b'X-X^3/6+X^5/120')
check('26 1a 28 15 17 1a',b'-cos(2X)/2+C')
check('28 26 28 15 17 1a',b'-Xcos(X)+sin(X)+C')
check('22 d 1d 28 a 22 15 17 1a',b'ln|X+1|+C')
check('28 2d 30 22 17 13',b'(2X)Y')
screens,data=session('overlay','28 2d 35 22 35 1a f 35 22 9 f f 9 35 31 '+'0 '*24)
assert result(data[10])==b'Y1 OK' and result(data[12])==b'Y2 OK'
assert result(data[16])==b'X^2'
# Compare the whole native graph to entering the same Y equations by hand.
stock=run('manual-graph','35 28 e 1a 1 1a 28 31 '+'0 '*24)[0][-1]
assert stock.active and stock.lcd==screens[-1].lcd
Path('build/overlay.pbm').write_bytes(b'P4\n96 64\n'+stock.lcd)
screens,data=session('tangent','28 2d 25 12 35 12 f 35 22 9')
assert result(data[-1])==b'6X-9'
screens,data=session('shift','28 2d 25 1a 35 23 f 35 22 9')
assert result(data[-1])==b'X^2+4X+4'
check('28 2d 25 12 35 1b',b'6')
check('22 25 1a 25 12 25 23 33 22',b'-2')
check('22 25 1a 25 12 25 23 33 1a',b'[[-2,1][3/2,-1/2]]')
check('22 25 22 25 1b 25 22 25 11 22 25 22 33 12',b'X=3, Y=2')
check('22 25 1a 25 12 25 23 33 23',b'-5+10i')
check('22 25 1a 25 12 25 23 33 1b',b'11/25+2/25i')
check('1a 25 23 25 22 33 13',b'Y=(3)e^(2X)+(-2)')
check('22 25 1a 25 1a 25 23 33 1a',b'')
check('1a 28 2d a 28 b 22 2f 1a',b'(X+1)(2X-1)')
check('22 d 1d 22 a 28 2d 15 17 1a',b'atan(X)+C')
check('28 2d a 22 2f 12',b'X=+/-i')
check('22 25 21 25 21 25 21 25 1a 25 21 25 21 25 21 25 12 33 22',b'6')
check('28 a 28 30 22 17 13',b'')
check('28 2d a 1a 28 35 1a f 35 22 9',b'2X+2')
check('28 2d a 1a 28 35 24 f 35 22 9',b'X^2-2X')
check('28 2d a 1a 28 35 1c f 35 22 9',b'X^2')
screens,data=session('six-entries',''.join(k+' 9 f ' for k in '22 1a 12 23 1b 13 24'.split())+'4 '*7+'9')
assert data[-1][5]==6 and result(data[-1])==b'2'
screens,data=session('long-desk','22 21 e 14 14 9 '+'0 '*5+'32')
assert result(data[-1])==b'1'+b'0'*99 and screens[-1].lcd!=screens[-2].lcd
