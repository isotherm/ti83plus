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
