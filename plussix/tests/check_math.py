"""Exercise the shipped C evaluator with an independent rational oracle."""
from ctypes import c_char_p, CDLL, c_ubyte, POINTER
from decimal import Decimal, localcontext, ROUND_HALF_UP
from fractions import Fraction
from random import Random
from pathlib import Path
import sys
from subprocess import run

run(['cc','-std=c99','-O2','-Wall','-Wextra','-Werror','-shared','-fPIC',
     'src/arithmetic.c','-o','build/math.so'],check=True)
evaluate=CDLL('./build/math.so').host
evaluate.argtypes=[POINTER(c_ubyte),c_char_p,c_ubyte,c_ubyte,POINTER(c_ubyte)]
evaluate.restype=c_ubyte
tokens=str.maketrans('+-*/^~().', ''.join(map(chr,[112,113,130,131,240,176,16,17,58])))
linked=[]
count=0

def check(expr, expected, mode=0):
    global count
    count+=1
    buf=(c_ubyte*4096)(*([0xa5]*4096))
    src=expr.translate(tokens).encode('latin1')
    out=(c_ubyte*116)()
    success=evaluate(buf,src,len(src),mode,out)
    linked.append((src,mode,bytes(out[:10+success]) if success else b''))
    assert bool(success)==(expected is not None), (expr,expected,success)
    if not success:
        return
    result=bytes(out[10:10+success]).decode('latin1')
    assert result==str(expected),(expr,expected,result)
    if isinstance(expected,str):
        assert out[0]==0
        return
    assert out[0]==1
    with localcontext() as ctx:
        ctx.prec=14
        ctx.rounding=ROUND_HALF_UP
        n=Decimal(expected.numerator)/Decimal(expected.denominator)
        digits=''.join(str(i) for i in n.as_tuple().digits).ljust(14,'0')
        bcd=bytes([128 if n<0 else 0,128+n.adjusted()])+bytes.fromhex(digits)
        assert bytes(out[1:10])==bcd,(expr,bcd,bytes(out[1:10]))

rng=Random(83)
for _ in range(1500):
    a,b,c,d=(rng.randint(1,999999) for _ in range(4))
    x,y=Fraction(a,b),Fraction(c,d)
    op=rng.choice('+-*/')
    check(f'({a}/{b}){op}({c}/{d})',{'+':x+y,'-':x-y,'*':x*y,'/':x/y}[op])
for _ in range(500):
    a,b=rng.randrange(10**45),rng.randrange(1,10**45)
    check(f'{a}*{b}',a*b)
    check(f'{a}-{b}',a-b)
    check(f'{a}/{b}',Fraction(a,b))
for src, expected in [
    ('(17/23)^12',Fraction(17,23)**12),('(6/9)^~9',Fraction(3,2)**9),
    ('(~3/4)^3',Fraction(-27,64)),('(~2/3)^4',Fraction(16,81)),
    ('0^1',0),('0^~1',None),('9^0',1),('(~7)^1',-7),
    ('832040/514229',Fraction(832040,514229)),('99/11',9),('11/99',Fraction(1,9)),
    ('9'*50+'*'+'9'*50,None),('8'*50+'*'+'9'*50,int('8'*50)*(10**50-1)),('9'*51+'*'+'9'*50,None),
    ('1'+'0'*50+'*'+'1'+'0'*49,10**99),
    ('2^99',2**99),('10^99',10**99),('10^99*10',None),('0^0',None),
    ('~2^2',-4),('(~2)^3',-8),('2^~3',Fraction(1,8)),('1/0',None),
    ('2^3^2',64),('2(1+2)',6),('1/3+2/3',1),('1/3-1/3',0),
    ('1/3+1/7',Fraction(10,21)),('0.5',None),('2^100',None),
    ('1\x0c',1),('3\x0d',9),('2\x0f',8),('1+',None),('X',None),
    ('\xac/2','\xc4/2'),('2\xac+\xac','3\xc4'),('\xac/\xac',1),
    ('\xbb1','\xdb'),('\xbf1)','\xdb'),('1+\xac',None),
    ('('*33+'1',None),('1+('*11+'1',None),('1/3+1/6',Fraction(1,2))]:
    check(src,expected)
check('.5+1/3',Fraction(5,6),1)
check('1/3',None,2)
print(count,'host arithmetic checks passed')

if '--linked' in sys.argv:
    from linked import check_bank
    pc=int(Path('build/core.inc').read_text().splitlines()[0].split()[-1])
    check_bank('build/core',pc,linked)
