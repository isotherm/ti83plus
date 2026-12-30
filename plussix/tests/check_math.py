"""Exercise the shipped C evaluator with an independent rational oracle."""
from ctypes import CDLL, c_ubyte, POINTER
from decimal import Decimal, localcontext, ROUND_HALF_UP
from fractions import Fraction
from random import Random
from subprocess import run

run(['cc','-std=c99','-O2','-Wall','-Wextra','-Werror','-shared','-fPIC',
     'src/arithmetic.c','-o','build/math.so'],check=True)
evaluate=CDLL('./build/math.so').evaluate
evaluate.argtypes=[POINTER(c_ubyte)]
evaluate.restype=c_ubyte
tokens=str.maketrans('+-*/^~().', ''.join(map(chr,[112,113,130,131,240,176,16,17,58])))
count=0

def check(expr, expected, mode=0):
    global count
    count+=1
    buf=(c_ubyte*4096)(*([0xa5]*4096))
    src=expr.translate(tokens).encode('latin1')
    buf[0]=mode
    buf[1]=len(src)
    buf[2:2+len(src)]=src
    success=evaluate(buf)
    assert bool(success)==(expected is not None), (expr,expected,success)
    if not success:
        return
    lines=[bytes(buf[i+1:i+17]).split(b'\0')[0].decode('latin1') for i in range(131,131+buf[130]*17,17)]
    result='/'.join(lines[::2]) if len(lines)==3 and not lines[1].strip('-') else ''.join(lines)
    assert result==str(expected),(expr,expected,result)
    if isinstance(expected,str):
        assert buf[250]==0
        return
    assert buf[250]==1
    with localcontext() as ctx:
        ctx.prec=14
        ctx.rounding=ROUND_HALF_UP
        n=Decimal(expected.numerator)/Decimal(expected.denominator)
        digits=''.join(str(i) for i in n.as_tuple().digits).ljust(14,'0')
        bcd=bytes([128 if n<0 else 0,128+n.adjusted()])+bytes.fromhex(digits)
        assert bytes(buf[251:260])==bcd,(expr,bcd,bytes(buf[251:260]))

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
