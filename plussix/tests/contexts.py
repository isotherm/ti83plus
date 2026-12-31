"""Signed app, physical keys and independent LCD/buffer observations."""
from emu import prepare,run,home,third,launch,Path
prepare('PlusSix')
mode='37 0 37 '
classic=mode+'1a 9 '
cas=mode+'22 9 '
plot='35 28 2d 31 '+'0 '*22

def session(name,seq):
    s,e,_=run('contexts-'+name,home+seq,'contexts')
    c=[x[1:] for x in e if x[0]=='context']
    assert len(c)==len(s)
    return s[7:],c[7:]

def compact(s):
    return s.text.replace(b' ',b'').rstrip(b'\xe0')

def picture(name,s):
    Path('build/'+name+'.pbm').write_bytes(b'P4\n96 64\n'+s.lcd)

s,c=session('mode',mode+'1a f 0 36 37 '+third)
assert s[0].lcd==s[5].lcd and s[2].lcd!=s[0].lcd
assert s[0].text==s[2].text==s[3].text
assert s[-1].text[78:112:16]==b'1-3'
picture('cas-mode',s[2])
s,c=session('switch',classic+third+cas+'f '+third)
assert b'.3333333333' in s[8].text and c[8][1]=='40'
assert s[-1].text[78:112:16]==b'1-3' and c[-1][1]=='00'
s,c=session('ans','28 2d 9 '+classic+'24 9 '+cas+'36 11 a 22 9')
assert compact(s[-1]).endswith(b'Ans+18'),compact(s[-1])
s,c=session('persist',mode+'1a 23 9 '+launch+'23 9 '+home+third)
assert c[-1][1]=='41' and b'.3333333333' in s[-1].text
assert not int(c[9][2],16)&17 and int(c[-1][2],16)&17==17
assert c[-1][3:5]==['7100','13']
s,c=session('exact',mode+'23 9 19 1b 9')
assert compact(s[-1]).endswith(b'1-2')
s,c=session('approx',mode+'1b 9 '+third)
assert b'.3333333333' in s[-1].text
s,c=session('ycancel','35 28 2d 35 f')
assert s[2].lcd==s[4].lcd and s[2].text==s[4].text
for key,answer in [('22',b'X\x12'),('1a',b'X\x122X'),('12',b'X\x12-9X=3,-3')]:
    s,c=session('y'+key,'35 28 2d '+('b 14 ' if key=='12' else '')+'35 '+key+' 0')
    assert compact(s[-1]).endswith(answer) and c[-1][0]=='40'
s,c=session('graph',plot+'31 f 0 31 23 0 35 1 1')
assert s[-10].lcd==s[-7].lcd and c[-10][8]=='0'
assert c[-10][7]==c[-9][7]==c[-7][7]
assert b'Y2=2X' in s[-4].text
assert b'\x81\x7fX\x12' in s[-1].text and b'\x82\x7f2X' in s[-1].text
picture('cas-graph',s[-9])
print('MODE persistence, Classic Ans, Y= handoff and GRAPH round trip passed')

# A returning TI context restores the text shadow. Compare the entire
# repaired LCD with the original typeset screen, including the cursor.
for name,keys in [('power','28 2d 9 '),('root','36 2d 1c 15 9 '),
                  ('integral','2f 3 3 1a 28 2d 25 28 15 9 '),
                  ('derivative','2f 3 3 22 28 2d 25 28 15 9 '),
                  ('exp','2f 3 3 22 36 2b 28 15 25 28 15 9 '),
                  ('wrapped-taylor','2f 3 3 1b 28 e 12 25 28 25 1a 25 22 15 9 '),
                  ('two','28 2d 9 28 2d 9 ')]:
    s,c=session('return-'+name,keys+'37 0 36 37')
    assert s[-5].lcd==s[-1].lcd and s[-5].text==s[-1].text,name
for key,cx in [('35','49'),('37','45'),('34','48'),('31','44')]:
    s,c=session('leave-'+key,'28 2d 9 4 '+key+' 0 0 36 37')
    assert c[-3][0]==cx and s[-1].lcd==s[2].lcd,(key,c[-3])
s,c=session('math','28 2d 9 4 2f 3 f')
assert s[4].lcd!=s[5].lcd and s[-1].lcd==s[2].lcd

# Scroll both lines of the same 30-digit record independently. Eight
# pixels of movement must coincide exactly across the other 88 pixels.
digits='22 1a 12 23 1b 13 24 1c 14 21 '*3
s,c=session('wide',digits+'9 4 3 3 2 32 3 3 2 f')
def shifted(a,b,lo,hi):
    assert a.lcd!=b.lcd
    for y in range(lo,hi):
        i=y*12
        assert a.lcd[i+1:i+12]==b.lcd[i:i+11],y
shifted(s[31],s[32],42,49)
shifted(s[35],s[36],49,56)
assert s[32].lcd==s[34].lcd and s[36].lcd==s[38].lcd
assert s[30].lcd==s[-1].lcd and s[30].text==s[-1].text
assert all(x[5:9:2]==c[30][5:9:2] for x in c[31:])
assert c[-1][9]==c[30][9]
picture('cas-pan',s[36])
s,c=session('whole','28 2d 9 '*3+'4 32 a a b b f')
# TRACE selects the result. Each +/- moves exactly one complete pair.
for i,submitted in [(10,8),(11,5),(12,2),(13,5),(14,8)]:
    actual=s[i].lcd[:56*12]
    plain=actual[:47*12]+bytes(v^255 for v in actual[47*12:])
    assert plain==s[submitted].lcd[:56*12],i
assert s[10].lcd==s[14].lcd and s[8].lcd==s[-1].lcd
picture('cas-scroll',s[11])
print('Shadow repair, context keys, horizontal panning and whole-pair navigation passed')

s,e,_=run('contexts-busy',home+third+launch+'23 9 '+third,'foreignKeys')
owners=[r[1:] for r in e if r[0]=='owner']
assert owners and all(x[1:]==['7e80','13','63'] and int(x[0],16)&1 for x in owners)
assert s[10].text[30:64:16]==b'1-3' and not s[-1].enabled
assert b'.3333333333' in s[-1].text and owners[-1][0]=='01'
print('Retained a foreign GetCSC handler through install and disable')

s,c=session('arrows',mode+'1 3 9 19 1b 9')
assert compact(s[-1]).endswith(b'1-2') and c[-1][1]=='01'
s,c=session('navigate','35 28 2d 35 1 9 0')
assert compact(s[-1]).endswith(b'X\x122X')
assert s[3].lcd!=s[4].lcd

# TI moves within a wrapped line, while 2nd ENTER recalls an expression.
for name,seq in [('entry',third+'4 1 36 9'),('wrapped','22 '*20+'4 1')]:
    stock=run('contexts-stock-'+name,'f '+seq)[0]
    s,c=session('classic-'+name,classic+'f '+seq)
    assert [x.text for x in s[-3:]]==[x.text for x in stock[-3:]]
    assert [x.lcd for x in s[-3:]]==[x.lcd for x in stock[-3:]]
assert [x.text.find(b'\xe0') for x in s[-3:]]==[20,4,20]
s,c=session('power',classic+'36 29 '+'0 '*7+'29 0 f '+third)
assert any(not x.active for x in s) and s[-1].active and c[-1][1]=='40'
assert b'.3333333333' in s[-1].text
s,c=session('resume','35 28 2d 35 1 f a 22 36 37 35 1')
assert b'\x81\x7fX\x12+1' in s[-1].text
print('Classic matches stock editing and ENTRY, survives power off, and Y= resumes')
