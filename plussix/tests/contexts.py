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
assert s[-1].text[30:64:16]==b'1-3'
picture('cas-mode',s[2])
s,c=session('switch',classic+third+cas+'f '+third)
assert b'.3333333333' in s[8].text and c[8][1]=='40'
assert s[-1].text[30:64:16]==b'1-3' and c[-1][1]=='00'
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
    s,c=session('y'+key,'35 28 2d '+('b 14 ' if key=='12' else '')+'35 '+key+' 22 0')
    assert compact(s[-1]).endswith(answer) and c[-1][0]=='40'
s,c=session('graph',plot+'31 f 0 31 23 22 0 35 1 1')
assert s[-11].lcd==s[-8].lcd and c[-11][8]=='0'
assert c[-11][7]==c[-10][7]==c[-8][7]
assert b'Y2 OK' in s[-4].text
assert b'\x81\x7fX\x12' in s[-1].text and b'\x82\x7f2X' in s[-1].text
picture('cas-graph',s[-10])
print('MODE persistence, Classic Ans, Y= handoff and GRAPH round trip passed')
