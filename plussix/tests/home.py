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
s=session('gap','22 d 12 2 2f f 23 9')
assert compact(s[-1])==b'1/41-4'
s=session('cancel',third+'28 2d 2f 3 f')
assert s[-1].text==s[5].text and s[-1].lcd==s[5].lcd
s=session('wrap',''.join(k+' 9 ' for k in '22 1a 12 23 1b 13 24'.split())+'4 '*8+'1 9')
assert compact(s[-1]).endswith(b'2')
s=session('derivative','12 2a 28 9 2f 3 3 22 28 2d 25 28 15 9 36 11 a 28 9')
assert compact(s[13]).endswith(b'2X') and compact(s[-1]).endswith(b'Ans+X2X+3')
picture('editor-home',s[8])
s=session('factor','2f 3 1a 28 2d b 14 15 9 4 3 9 9')
assert compact(s[8]).endswith(b'(X+3)(X-3)')
assert compact(s[-1]).endswith(b'(X+3)(X-3)X^2-9')
picture('factor-home',s[8])
s=session('define','2f 3 13 28 2d a 22 15 9 2f 3 24 23 15 9 36 11 a 22 9')
assert compact(s[-1]).endswith(b'17Ans+118')
for name,seq,want in [
    ('matrix','2f 3 3 3 3 22 22 25 1a 25 12 25 23 15 9',b'-2'),
    ('radical','2f 3 22 36 2d 1c 15 15 9',b'2\x10(2)'),
    ('expand','2f 3 22 1d 28 a 22 15 2d 15 9',b'X^2+2X+1'),
    ('unsupported','2f 3 22 28 e 24 15 9',b'Unevaluated'),
    ('recall-y','2f 3 3 3 22 28 2d 15 9 0 2f 3 3 3 14 22',b'X^2'),
    ('new','22 d 12 9',b'1/31-3')]:
    s=session(name,seq+' 0')
    assert compact(s[-1]).endswith(want),(name,compact(s[-1]))
s=session('integral','2f 3 3 12 28 2d 25 21 25 1a 15 9 36 11 a 22 9')
assert compact(s[11]).endswith(b'8-3') and compact(s[-1]).endswith(b'11--3')
s=session('decimal','19 1b 9 4 3 9 a 22 9')
assert compact(s[-1]).endswith(b'.5+11.5')
s=session('formal-chain','1d 28 a 22 15 2d 9 36 11 b 22 9 2f 3 1a 36 11 15 9')
assert compact(s[-1]).endswith(b'Ans-1X^2+2Xfactor(Ans)(X+2)(X)')
s=session('indexed','22 d 12 9 1a 9 36 11 1d 1a 15 a 22 9')
assert compact(s[-1]).endswith(b'Ans(2)+14-3')
s=session('formal-index','28 2d 9 1a 9 36 11 1d 1a 15 a 22 9')
assert compact(s[-1]).endswith(b'Ans(2)+1X^2+1')
s=session('preview','22 d 12 2f f 9')
picture('preview-home',s[3])
assert s[2].lcd==s[4].lcd and s[2].lcd!=s[3].lcd
s=session('setting','27 1 9 1a 9 19 1b 9')
assert compact(s[-1]).endswith(b'1-2')
s=session('overlay','2f 3 3 3 22 28 2d 15 9 0 2f 3 3 3 1a 28 2d 15 9 0 35 31 '+'0 '*24)
stock=run('manual-home-graph','35 28 e 1a 1 1a 28 31 '+'0 '*24)[0][-1]
assert stock.lcd==s[-1].lcd
print('Home recall, editing, menus, native Ans, variables and graph passed')

# Inspect the actual monochrome scanout independently of the text shadow.
def row(screen,y):
    return int.from_bytes(screen.lcd[12*y:12*y+12],'big')

# Both d and dY have their ink centered at column four. The
# original small digits rise two pixels without touching the separator.
s=session('typeset-y','2f 3 3 22 28 2d 30 22 a 28 30 22 2d 25 30 22 15 9 0')
def extent(first,last):
    ink=0
    for y in range(first,last+1):
        ink|=row(s[-1],y)>>87
    return 9-ink.bit_length(),9-(ink&-ink).bit_length()
assert extent(2,6)==(3,5) and extent(10,14)==(1,7)
assert row(s[-1],8)>>87==511
assert row(s[-1],6) and not row(s[-1],7) and row(s[-1],8)
# Both Xs occupy rows 18..22. The 2 is the full five-row TI glyph.
assert [(row(s[-1],y)>>20)&15 for y in range(16,21)]==[12,2,4,8,14]
for shift in (24,7):
    assert [(row(s[-1],y)>>shift)&15 for y in range(18,23)]==[10,10,4,10,10]
assert not row(s[-1],23)
s=session('typeset-wrapped','2f 3 3 1b 28 e 12 25 28 25 1a 25 22 15 9 0')
assert not any(s[-1].lcd[:96])
assert row(s[-1],8).bit_count()==2 and row(s[-1],10).bit_count()>8

s=session('bar','1a d 12 a 22 d 24 9 4 f 37 36 37')
assert s[7].lcd==s[9].lcd
assert row(s[7],19)==row(s[-1],19)==0xfff<<6
picture('bar-home',s[7])
s=session('root-native','36 2d 1c 15 9 4 f 36 11 9')
assert compact(s[4]).endswith(b'2\x10(2)') and s[4].lcd==s[6].lcd
assert compact(s[-1]).endswith(b'Ans2\x10(2)')
assert row(s[4],8)==0xfc<<84 and row(s[4],24)==0x1f8  # both roofs
picture('root-home',s[4])
s=session('series','2f 3 3 1b 26 28 15 25 28 25 1b 15 9 0 4 f')
assert compact(s[13]).endswith(b'X-X^3/6+X^5/120')
assert s[13].lcd==s[-1].lcd
assert not any(s[13].lcd[:96]) and any(s[13].lcd[96:192])
picture('series-home',s[13])
picture('history-home',s[-2])
s=session('antiderivative','2f 3 3 1a 28 2d 25 28 15 9 0 36 11 1d 22 15 9')
assert compact(s[-1]).endswith(b'Ans(1)X^3/3+C')
picture('integral-home',s[10])
print('Solid bars, typeset answers, symbolic replay and LCD restoration passed')
assert [row(s[10],y)>>91 for y in range(7)]==[3,5,4,4,4,20,24]
assert row(s[10],16)==0x3ff030 and row(s[10],18)==0x60740  # bar, clear column, plus and C
s=session('exponential','2f 3 3 22 36 2b 28 15 25 28 15 9 0')
assert [row(s[-1],y)&255 for y in range(16,21)]==[80,80,32,80,80]
assert row(s[-1],23)==0 and row(s[-1],20)==0x550
s=session('explicit-series','2f 3 3 1b 26 28 15 25 28 25 1b 25 21 15 9 0')
assert compact(s[-1]).endswith(b'X-X^3/6+X^5/120')
s=session("missing-series-variable","2f 3 3 1b 26 28 15 25 1b 15 9 0")
assert compact(s[-1]).endswith(b"Unevaluated")

# SCREENUP moves seven scanlines per band. A full one-band result
# must survive repeated OS scrolls without a single dropped pixel.
s=session('scroll-powers','28 2d 9 '*5+'4 4 4 3 1 1 1')
def band(screen,first,last):
    return screen.lcd[first*96:last*96]
power=band(s[2],1,2)
assert any(power)
for i in (8,11,14):
    end=6 if i==8 else 7
    for n in range(3):
        assert band(s[i],end-1-2*n,end-2*n)==power
    assert all(row(s[i],y)==0 for y in range(7,64,8))
assert band(s[15],5,6)==bytes(x^255 for x in band(s[14],5,6))
assert band(s[16],3,4)==bytes(x^255 for x in band(s[14],3,4))
assert band(s[16],4,7)==band(s[14],4,7)
assert band(s[17],2,3)==power
assert band(s[18],2,3)==bytes(x^255 for x in power)
assert band(s[-1],0,7)==band(s[14],0,7)
picture('scroll-home',s[14])
picture('history-home',s[16])
s=session('down','28 2d 1 9')
assert s[2].lcd==s[1].lcd and compact(s[-1]).endswith(b'X^2')
s=session('cancel-math','28 2d 9 28 2d 2f 3 f')
assert s[-1].lcd==s[4].lcd
picture('algebra-menu',s[6])
s=session('integrate-x','2f 3 3 1a 28 2d 25 28 15 9 0 22 9 22 9 22 9')
assert compact(s[10]).endswith(b'X^3/3+C')
assert band(s[10],0,3)==band(s[14],0,3)
assert band(s[10],2,3)==band(s[16],0,1)
picture('calc-menu',s[2])
s=session('limits-x','2f 3 3 1a 28 2d 25 28 25 21 25 1a 15 9 0')
assert compact(s[-1]).endswith(b'8-3')
s=session('fnint','2f 14 28 2d 25 28 25 21 25 1a 15 9 0')
assert compact(s[-1]).endswith(b'2.666666667')
s=session('native-num','2f 2 2 2 22 11 12 15 9')
assert compact(s[-1]).endswith(b'3')
print('Scroll fidelity, inline history, MATH tabs and native fnInt passed')
