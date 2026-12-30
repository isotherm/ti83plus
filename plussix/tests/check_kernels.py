"""Compare signed coefficient kernels with host arithmetic in TilEm."""
from fractions import Fraction
from pathlib import Path
from random import Random
from stack_cases import native
import re, subprocess, sys

emu=Path('../bcall-reference/.cache/tilem-2.0/emu')
subprocess.run(['cc','-O2','-I'+str(emu),'tests/kernels.c',emu/'libtilemcore.a',
                '-lm','-o','build/kernels'],check=True)
for bank in sys.argv[1:] or ('build/poly','build/surds'):
    listing=Path(bank+'.lst').read_text()
    offsets=[re.search(r'^\s*([0-9A-F]{6})\s+\d+ _'+fn+':',listing,re.M)[1]
             for fn in ('times','plus','gcd')]
    subprocess.run(['build/kernels',*offsets],input=Path(bank+'.bin').read_bytes(),check=True)


tokens=str.maketrans('+-*/^~(),.@', ''.join(map(chr,[112,113,130,131,240,176,16,17,43,58,188])))

def check_bank(bank,pc,cases):
    data=bytearray()
    for expr,mode,want in cases:
        data.extend((len(expr),mode))
        data.extend(expr.translate(tokens).encode('latin1'))
    rows=subprocess.check_output(['build/kernels',bank+'.bin',str(pc)],input=data).splitlines()
    assert len(rows)==len(cases)
    for (expr,mode,want),row in zip(cases,rows):
        clocks,_,answer=row.partition(b' ')
        assert bytes.fromhex(answer.decode())==want,(expr,mode,answer,want)
        if bank.endswith('poly'): print(expr,mode,int(clocks),'clocks')
    print(bank,len(rows),'linked evaluator cases passed')

for bank in sys.argv[1:] or ('build/poly','build/surds'):
    if bank.endswith('poly'):
        check_bank(bank,0x4000,[
            ('(X+1)^6',0,b'X^6+6X^5+15X^4+20X^3+15X^2+6X+1'),
            ('(3X-7)(5X+2)',0,b'15X^2-29X-14'),
            ('X^6-1,X-1',3,b'X^5+X^4+X^3+X^2+X+1 R 0'),
            ('30000X+X',0,b''),
            ('X^2+1,~1',3,b'-X^2-1 R 0'),
            ('30000X-10001',0,b'30000X-10001'),
            ('6X^2-9X,3X',3,b'2X-3 R 0'),
            ('6X^2-9X,~3X',3,b'-2X+3 R 0'),
            ('5X^2,3X',3,b'')])
    if bank.endswith('surds'):
        check_bank(bank,0x4000,[('@30000)',0,b'100\x10(3)'),
            ('@29929)',0,b'173'),('@8)+@18)',0,b'5\x10(2)')])

rng=Random(83)
cases=[]
def numeric(expr,value,mode=0):
    cases.append((expr,mode,b'' if value is None else native(value)+str(value).encode()))

for _ in range(80):
    a,b=(rng.randrange(1,10**rng.randint(1,47)) for _ in range(2))
    numeric(f'{a}+{b}',a+b)
    numeric(f'{a}-{b}',a-b)
    numeric(f'{a}*{b}',a*b)
    numeric(f'{a}/{b}',Fraction(a,b))
    a,b,c,d=(rng.randint(1,9999) for _ in range(4))
    numeric(f'({a}/{b})+({c}/{d})',Fraction(a,b)+Fraction(c,d))
numeric('9'*100+'+1',None)
numeric('1'+'0'*99+'-1',10**99-1)
numeric('9'*50+'*'+'9'*51,None)
numeric('1'+'0'*50+'*'+'1'+'0'*49,10**99)
numeric('2^99',2**99)
numeric('.5+1/3',Fraction(5,6),1)
numeric('0/17',0)
pc=int(Path('build/core.inc').read_text().splitlines()[0].split()[-1])
check_bank('build/core',pc,cases)
