"""Full signed-app workflows, beginning at the native TI Home prompt."""
from emu import Path,prepare,run,home,third
prepare('PlusSix')

def session(name,seq):
    screens=run('home-'+name,home+seq)[0][7:]
    last=screens[-1]
    assert last.enabled and last.active
    assert last.sp=='ffe5' and last.stacks[0]==last.stacks[1],(name,last.sp,last.stacks)
    return screens

def compact(s):
    return s.text.replace(b' ',b'').rstrip(b'\xe0')

def picture(name,s):
    Path('build/'+name+'.pbm').write_bytes(b'P4\n96 64\n'+s.lcd)

# The real may predate PlusSix, or change without a Home store event.
s=run('home-existing','1b 2a 28 9 '+home+'f 28 d 1a 9')[0]
assert compact(s[-1]).endswith(b'X/25-2')
s=session('basic-replace','22 d 12 2a 28 9 1f 3 3 9 2f 9 14 2a 28 36 37 1f 9 9 f 28 d 1a 9')
assert compact(s[-1]).endswith(b'X/29-2')
s=session('result','1a d 12 a 22 d 24 9 4 3 9 a 22 9')
assert s[8].lcd!=s[9].lcd and compact(s[10]).endswith(b'17/21')
assert compact(s[-1]).endswith(b'17/21+138--21')
picture('history-home',s[9])
s=session('input',third+'4 9 2 23 9')
assert compact(s[-1]).endswith(b'1/41-4')
s=session('gap','22 d 12 2 1 f 23 9')
assert compact(s[-1])==b'1/41-4'
s=session('cancel',third+'28 2d 1 2f f f')
assert s[-1].text==s[5].text and s[-1].lcd==s[5].lcd
s=session('wrap',''.join(k+' 9 ' for k in '22 1a 12 23 1b 13 24'.split())+'4 '*8+'1 9')
assert compact(s[-1]).endswith(b'2')
s=session('derivative','12 2a 28 9 28 2d 1 17 22 36 11 a 28 9')
assert compact(s[8]).endswith(b'2X') and compact(s[-1]).endswith(b'Ans+X2X+3')
picture('editor-home',s[6])
s=session('factor','28 2d b 14 1 2f 1a 4 3 9 9')
assert compact(s[6]).endswith(b'(X+3)(X-3)')
assert compact(s[-1]).endswith(b'(X+3)(X-3)X^2-9')
picture('factor-home',s[6])
s=session('define','28 2d a 22 1 2f 13 23 1 2f 24 36 11 a 22 9')
assert compact(s[-1]).endswith(b'17Ans+118')
for name,seq,want in [
    ('matrix','22 25 1a 25 12 25 23 1 33 22',b'-2'),
    ('radical','36 2d 1c 15 1 2f 22',b'2\x10(2)'),
    ('expand','1d 28 a 22 15 2d 1 2f 22',b'X^2+2X+1'),
    ('unsupported','28 e 24 1 2f 22',b'Unevaluated'),
    ('recall-y','28 2d 1 35 22 1 35 22',b'X^2'),
    ('new','22 d 12 9',b'1/31-3')]:
    s=session(name,seq+' 0')
    assert compact(s[-1]).endswith(want),(name,compact(s[-1]))
s=session('integral','28 2d 25 21 25 1a 1 17 12 36 11 a 22 9')
assert compact(s[8]).endswith(b'8-3') and compact(s[-1]).endswith(b'11--3')
s=session('decimal','19 1b 9 4 3 9 a 22 9')
assert compact(s[-1]).endswith(b'.5+11.5')
s=session('formal-chain','1d 28 a 22 15 2d 9 36 11 b 22 9 36 11 1 2f 1a')
assert compact(s[-1]).endswith(b'Ans-1X^2+2XAns(X+2)(X)')
s=session('indexed','22 d 12 9 1a 9 36 11 1d 1a 15 a 22 9')
assert compact(s[-1]).endswith(b'Ans(2)+14-3')
s=session('formal-index','28 2d 9 1a 9 36 11 1d 1a 15 a 22 9')
assert compact(s[-1]).endswith(b'Ans(2)+1X^2+1')
s=session('preview','22 d 12 1 f 9')
picture('preview-home',s[3])
assert s[2].lcd==s[4].lcd and s[2].lcd!=s[3].lcd
s=session('setting','1 37 f 19 1b 9')
assert compact(s[-1]).endswith(b'1-2')
s=session('overlay','28 2d 1 35 22 28 2d 1 35 1a 35 31 '+'0 '*24)
stock=run('manual-home-graph','35 28 e 1a 1 1a 28 31 '+'0 '*24)[0][-1]
assert stock.lcd==s[-1].lcd
print('Home recall, editing, menus, native Ans, variables and graph passed')

# Inspect the actual monochrome scanout independently of the text shadow.
def row(screen,y):
    return int.from_bytes(screen.lcd[12*y:12*y+12],'big')

s=session('bar','1a d 12 a 22 d 24 9 4 f 37 36 37')
assert s[7].lcd==s[9].lcd
assert row(s[7],19)==row(s[-1],19)==0xfff<<6
picture('bar-home',s[7])
s=session('root-native','36 2d 1c 15 9 4 f 36 11 9')
assert compact(s[4]).endswith(b'2\x10(2)') and s[4].lcd==s[6].lcd
assert compact(s[-1]).endswith(b'Ans2\x10(2)')
assert row(s[4],6)==0xfc<<84 and row(s[4],22)==0x1f8  # both roofs
picture('root-home',s[4])
s=session('series','26 28 15 25 28 25 1b 1 17 1b 0 4 f')
assert compact(s[10]).endswith(b'X-X^3/6+X^5/120')
assert s[10].lcd==s[-1].lcd
picture('series-home',s[10])
picture('history-home',s[-2])
s=session('antiderivative','28 2d 1 17 1a 36 11 1d 22 15 9')
assert compact(s[-1]).endswith(b'Ans(1)X^3/3+C')
picture('integral-home',s[4])
print('Solid bars, typeset answers, symbolic replay and LCD restoration passed')
assert row(s[4],1)>>89==7 and row(s[4],13)>>93==7
assert all(row(s[4],y)&(1<<92) for y in range(3,12))
assert row(s[4],29)==0x3ff240  # bar, clear column, plus and C
s=session('explicit-series','26 28 15 25 28 25 1b 25 21 1 17 1b 0')
assert compact(s[-1]).endswith(b'X-X^3/6+X^5/120')
s=session("missing-series-variable","26 28 15 25 1b 1 17 1b 0")
assert compact(s[-1]).endswith(b"Unevaluated")
