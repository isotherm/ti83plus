"""Measure OS integration through the real program, list and memory editors."""
from pathlib import Path
import emu
from emu import prepare,run,launch,home,third,cache
from stack_cases import keys

prepare('PlusSix')
def dim(n,k):
    return ' '.join(keys[c] for c in str(n))+' 2a 36 20 3 12 36 '+k+' 15 9 f '
for n in (422,557,597,622,627,632,637,647,657):
    name='pressure'+str(n)
    s,_,_=run(name,home+dim(999,'22')+dim(999,'1a')+dim(n,'12')+'1a d 12 a 22 d 24 9 f '+third)
    free=[int(l.split()[1]) for l in Path('build/'+name+'.log').read_text().splitlines()
          if l.startswith('free ')][-2:]
    print('free',n,free)
    assert (b'17' in s[-6].text)==(free[0]>=2204)
    assert (b'.8095238095' in s[-6].text)==(free[0]<2204)
    assert (s[-1].text[78:112:16]==b'1-3')==(free[1]>=593)
    assert (b'.3333333333' in s[-1].text)==(free[1]<593)
    assert s[-1].stacks==s[-6].stacks

# A formal request should never accidentally evaluate X numerically when
# there is room for an editor but insufficient space for the closed gate.
s,_,_=run('pressure-command',home+dim(999,'22')+dim(999,'1a')+dim(557,'12')+
          'f 2f 3 3 22 28 2d 15 9 0 f '+third)
assert b'No RAM' in s[-6].text and s[-6].stacks==s[-1].stacks
assert s[-1].text[78:112:16]==b'1-3'

# PRGM > NEW > A. Run it, then exercise the Home hook again.
for name,body,want in [('frac','22 d 12',b'.3333333333'),('store','22 d 12 2a 28 9 28 c 12',b'1'),
                       ('power','1a e 22 21',b'1024'),('sum','1a d 12 a 22 d 24',b'.8095238095'),
                       ('list','36 1d 22 25 1a 36 15',b'{1 2}')]:
    seq='1f 3 3 9 2f 9 '+body+' 36 37 1f 9 9 '
    stock=run('basic-native-'+name,seq)[0][-1]
    plus=run('basic-plus-'+name,home+seq+'f '+third)[0]
    assert stock.text.startswith(b'prgmA') and stock.text.rstrip().endswith(want+b'\xe0'),stock
    assert stock.text.strip()==plus[-6].text.strip(),name
    assert all(int(a,16)+13==int(b,16) for a,b in zip(plus[-6].stacks,stock.stacks)),name
    assert plus[-1].text[78:112:16]==b'1-3'

# Memory management > AppVars > ENTER. Reset destroys RAM, retaining Flash.
archive='36 a 1a 4 4 9 9 0 0 '
for name,interruption in [('archive-history',''),('interrupted','36 37 1a a 12 1 23 ')]:
    s,_,_=run(name,launch+'1a 9 2f 3 13 28 2d a 22 15 9 '+archive+interruption+
              'reset '+archive+'36 37 '+launch+'9 4 9 f 2f 3 24 23 15 9 0')
    archived=[x for x in s if b'*P6HIST' in x.text]
    assert any(x.enabled for x in archived) and any(not x.enabled for x in archived)
    assert any(b' P6HIST' in x.text and not x.enabled for x in s)
    assert sum(x.text.startswith(b'PlusSix Exact') for x in s)>=2
    assert s[-9].text.lstrip().startswith(b'define(X\x12+1)') and s[-1].text.rstrip().endswith(b'17 \xe0')
print('TI-BASIC, pressure, archive and interrupted session passed')

# The debugger image discovers a single externally supplied app reliably.
# Launch each real app independently, then replay the conflicting descriptor.
initial=emu.rom
for name,seq in [('graph3','0 9 35 34 31 0 0 36 37 '),
                 ('symbolic','0 0 9 9 9 f f '),('omnicalc','0 9 22 f f ')]:
    other=(cache/(name+'.rom')).read_bytes()
    emu.rom=initial[:21*16384]+other[21*16384:22*16384]+initial[22*16384:]
    emu.rom[(22-emu.pages)*16384:21*16384]=emu.base[(22-emu.pages)*16384:21*16384]
    screens,events,_=run('peer-'+name,launch+seq+'f 1a a 12 9 f '+third,'peer')
    assert events[-1][0]=='peer' and int(events[-1][1])>0,(name,events[-1])
    print(name,events[-1],hex(screens[-1].vector))
    assert screens[-1].active and b'.3333333333' in screens[-1].text
    assert screens[-1].enabled==(name=='omnicalc')
    if name=='omnicalc': assert screens[-1].vector==0x155de6
emu.rom=initial
busy=run('peer-busy',launch+'1b','Omnicalc')[0][-1]
assert busy.text.startswith(b'Home hook busy') and busy.vector==0x135de6
