"""Compare complete LCD bands, including y=7+8n, across real Home keys."""
from emu import prepare,run,home,Path
prepare('PlusSix',measure=True)
integ='2f 3 3 1a 28 2d 25 28 15 9 '
deriv='2f 3 3 22 28 2d 25 28 15 9 '
full='22 9 '*2+integ
def band(s,start,count=1):
    return s.lcd[start*96:(start+count)*96]
def case(name,seq):
    s,e,_=run('scroll-'+name,home+seq,'scroll')
    moves=[list(map(int,x[3:])) for x in e if x[0]=='scroll']
    if name in ('derivative','integral'):
        assert moves[-1]==[0,3,0]  # no OS scroll, three full moves
    if name=='wrap': assert moves.count([1,0,1])==2
    if name=='native-long': assert moves[-1]==[2,0,2]
    s=s[7:]
    assert s[-1].sp=='ffe5' and s[-1].active and s[-1].stacks[0]==s[-1].stacks[1]
    return s
for cmd,name in [(integ,'integral'),(deriv,'derivative')]:
    s=case(name,cmd*4)
    pair=band(s[9],0,3)
    assert any(pair[84:96])
    assert band(s[19],0,3)==band(s[19],3,3)==pair
    for i in (29,39):
        assert band(s[i],0)==pair[-96:]
        assert band(s[i],1,3)==band(s[i],4,3)==pair
    Path('build/scroll-'+name+'.pbm').write_bytes(b'P4\n96 64\n'+s[-1].lcd)

s=case('wrap',full+'22 '*35)
original=band(s[13],4,3)
assert any(original[84:96])
for i in range(14,len(s)):
    shifts=(i-13)//16
    assert band(s[i],4-shifts,3)==original
    for j in range(7):
        if j!=4-shifts: assert not any(band(s[i],j)[84:])
for name,keys,at in [('token','22 '*15+'26 ',3),('menu','22 '*13+'2f 3 1a ',3),
                     ('mid','22 '*17+'2 '*4+'9 ',0),('repeat','9 ',2),
                     ('native','26 1a 15 9 ',2),('store','22 2a 28 9 ',2),
                     ('clear','22 '*16+'f 22 9 ',2),('entry','36 9 9 ',1)]:
    s=case(name,full+keys)
    assert band(s[-1],at,3)==original,name
    if name=='repeat': assert band(s[-1],5,2)==original[96:]
# One flag can cover multiple SCREENUP calls. Walk back through three
# short inputs to the 34-cell line with both recall mechanisms.
for name,keys in [('native-long','36 9 '*4),('history-long','4 '*4+'9 0')]:
    s=case(name,'21 '*33+'22 9 f '+full+keys)
    assert band(s[-1],2,3)==original,name
    assert s[-1].text[80:114]==b'0'*33+b'1'
# Printed width differs from token count for function names.
s=case('wide-call','26 22 15 a '*5+'22 9 f '+full+'36 9 '*4)
assert band(s[-1],2,3)==original and s[-1].text[80:116]==b'sin(1)+'*5+b'1'
print('All eight scanlines survived native edits, recall and repeated scrolls')
