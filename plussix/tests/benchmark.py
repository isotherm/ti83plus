"""Benchmark the signed app on a fresh calculator for each expression."""
from emu import prepare,run,home,Path
import re, os
prepare('PlusSix',measure=True)
cases=[
    ('third','22 d 12',b'1-3'),
    ('derivative','2f 3 3 22 28 2d 25 28 15',b'2X'),
    ('partial','2f 3 3 22 28 2d 30 22 a 28 30 22 2d 25 30 22 15',b'X^2+2XY'),
    ('sub','2f 3 3 1a 1a 28 1e 28 2d 15 25 28 15',b'sin(X^2)+C'),
    ('taylor','2f 3 3 1b 28 e 12 25 28 25 1a 25 22 15',b'3X^2-3X+1'),
    ('factor','2f 3 1a 28 2d b 14 15',b'(X+3)(X-3)'),
    ('big','22 21 e 1a 21',b'1'+b'0'*20)]
for case,seq,expected in cases:
    s,events,_=run('meter-'+case,home+seq+' 9 0')
    assert s[-1].text.replace(b' ',b'').rstrip(b'\xe0').endswith(expected),s[-1].text
    assert s[-1].stacks[0]==s[-1].stacks[1]
    values=[e[1:] for e in events if e[0]=='timing']
    assert len(values)==1 and int(values[0][0])
    print(case,*values[0])
    if not os.getenv('STRICT_LCD'):
        os.environ['STRICT_LCD']='1'
        slow,_,_=run('slow-'+case,home+seq+' 9 0')
        del os.environ['STRICT_LCD']
        assert slow[-1].lcd==s[-1].lcd,case
    Path('build/meter-'+case+'.pbm').write_bytes(b'P4\n96 64\n'+s[-1].lcd)
b=Path('build/PlusSix.bin').read_bytes()
print('unsigned',len(b))
for page in range((len(b)+16383)//16384):
    data=b[page*16384:(page+1)*16384]
    print(page,'span',len(data.rstrip(b'\xff')),'padding',
          [(m.start(),len(m[0])) for m in re.finditer(b'\xff{16,}',data)])
