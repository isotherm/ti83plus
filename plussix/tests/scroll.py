"""Signed keypad, LCD and token-window regressions for the fixed editor."""
from emu import prepare,run,home,Path
prepare('PlusSix',measure=True)
integ='2f 3 3 1a 28 2d 25 28 15 9 '
deriv='2f 3 3 22 28 2d 25 28 15 9 '
power='28 2d 9 '
digits='22 1a 12 23 1b 13 24 1c 14 21 '
def picture(name,s):
    Path('build/scroll-'+name+'.pbm').write_bytes(b'P4\n96 64\n'+s.lcd)
def rows(s,a=0,b=56):
    return s.lcd[a*12:b*12]
def case(name,seq):
    s,e,_=run('scroll-'+name,home+seq,'scroll')
    s=s[7:]
    assert s[-1].sp=='ffe5' and s[-1].active and s[-1].stacks[0]==s[-1].stacks[1],name
    return s,[x for x in e if x[0]=='scroll']

# Keep complete lines. An older result may fit without its input.
# Use independently specified heights and the first cold LCD render.
for cmd,name,h,answer in [(integ,'integral',27,17),(deriv,'derivative',22,7),
                   (power,'power',18,9),('22 9 ','integer',14,7),('22 d 12 9 ','fraction',30,15)]:
    s,e=case(name,cmd*4)
    hits=[x for x in s if x.key=='09']
    assert len(hits)==4 and all(x[3]=='0' for x in e if x[1]=='05')
    first=rows(hits[0],56-h)
    assert any(first) and not any(rows(hits[0],0,56-h))
    for i,newer in enumerate(hits,1):
        count=min(i,56//h)
        live=first*count
        if count<i and 56-count*h>=answer:
            live=first[-answer*12:]+live
        assert rows(newer)==live.rjust(672,b'\0'),name
    picture(name,hits[-1])
s,e=case('mixed',integ+deriv+'22 d 12 9 ')
assert rows(s[19],0,34)==rows(s[9],22)
assert rows(s[23],0,4)==bytes(48)
assert rows(s[23],4,26)==rows(s[19],34)
# A pass through the browser and a native context change must agree
# with incremental LCD reuse. Position a tall later numerator, then a
# nested radical, at the upper boundary of the retained history.
for name,expr in [('mixed-powers','22 d 12 a 28 2d d 1a 9 '),
                  ('nested','36 2d 12 a 1a 36 2d 1a 15 15 9 '),
                  ('solution','2f 3 12 28 2d b 1a 15 9 '),
                  ('radical-den','22 d 36 2d 1a 15 9 ')]:
    s,e=case(name,expr+power+'4 f 37 0 36 37 0')
    assert rows(s[-8])==rows(s[-1]),name
    assert rows(s[-8])==rows(s[-6]),name
    assert rows(s[-8],0,38)==rows(s[len(expr.split())-1],18),name
picture('mixed',s[-1])

s,e=case('wide',integ+digits*3+'2 '*9+'38 1b 9 0')
canvas=rows(s[9])
assert all(rows(x)==canvas for x in s[10:-2])
assert all(x[3]=='0' for x in e if x[1] in ('8f','01','02'))
assert s[24].text[112:127]==b'123456789012345'
assert s[25].text[112:127]==b'\xce34567890123456'
assert s[39].text[112:127]==b'\xce78901234567890'
assert s[48].text[112]==s[48].text[127]==0xce
assert s[-1].text.replace(b' ',b'').rstrip(b'\xe0').endswith(b'12345678901234567890154567890')
picture('horizontal',s[48])

# Restore both sides of the native gap after browsing. A two-byte
# function name is still a single edit unit.
s,e=case('cancel',integ+digits*2+'2 2 4 f 0')
assert s[-4].text[:112]==s[-1].text[:112]
assert rows(s[-1])==rows(s[9])
s,e=case('menu',integ+'22 '*13+'2f 3 1a 28 15 0')
assert rows(s[-1])==rows(s[9])
assert b'factor(X)' in s[-1].text[112:]
s,e=case('token-left','2f 3 1a 28 2d b 14 15 '+'2 '*6+'3 28 9 0')
assert s[-6].text[112:]==s[-4].text[112:]==b'factor(\xe0\x12-9)    '
assert s[-5].text[112:]==b'\xe0actor(X\x12-9)    '
assert b'(X+3)(X-3)' in s[-1].text
s,e=case('insert','22 '*18+'2 2 36 38 1a 9 0')
assert s[-1].text.replace(b' ',b'').rstrip(b'\xe0').endswith(b'1'*16+b'211')
s,e=case('short','22 '*13+'2 2 3 3')
assert all(x.text[112]!=0xce for x in s[-5:])
s,e=case('repeat',integ+'9')
assert rows(s[-1])==rows(s[9],27)+rows(s[9],29)

# A multirow native ENTRY and a journal recall must converge on the
# same one-line field, including when printed width exceeds token count.
for name,entry,tail in [('long','21 '*33+'22 ',b'0'*13+b'1'),
                        ('call','26 22 15 a '*5+'22 ',b'in(1)+sin(1)+1')]:
    for which,keys in [('entry','36 9 '*2),('history','4 4 9 0')]:
        s,e=case(name+which,entry+'9 '+integ+keys)
        before=s[-len(keys.split())-1]
        assert rows(s[-1])==rows(before),(name,which)
        assert s[-1].text[112:127]==b'\xce'+tail,(name,which,s[-1].text)
print('Fixed editor, mixed pixel heights, mid-line editing and recall passed')
