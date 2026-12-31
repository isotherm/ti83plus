"""Independent Fraction oracle for the linked Z80 bank, including pivots."""
from fractions import Fraction as F
from random import Random
from linked import check_bank
rng=Random(6)
cases=[]
def trial(args,op,expected):
    seq=','.join(map(str,args)).replace('-','~')
    cases.append((seq,op,str(expected).encode()))
def det(a):
    if not a: return F(1)
    return sum((-1)**i*x*det([r[:i]+r[i+1:] for r in a[1:]]) for i,x in enumerate(a[0]))
def imaginary(a,b):
    x=str(a) if a or not b else ''
    if b:
        x+=('+' if a and b>0 else '')+({1:'',-1:'-'}.get(b.numerator,str(b.numerator)))+'i'
        if b.denominator!=1: x+='/'+str(b.denominator)
    return x
for n in range(1,5):
    for _ in range(20):
        rows=[[F(rng.randrange(-2,3)) for _ in range(n)] for _ in range(n)]
        if n<4: rows[0][0]/=2
        v=sum(rows,[])
        d=det(rows)
        trial(v,18,d)
        sol=[F(rng.randrange(-2,3)) for j in range(n)]
        trial(sum([r+[sum(a*b for a,b in zip(r,sol))] for r in rows],[]),20,
              ', '.join(f'{k}={x}' for k,x in zip('XYZW',sol)) if d else '')
        inv=''
        if d:
            inv='['
            for i in range(n):
                row=[(-1)**(i+j)*det([r[:i]+r[i+1:] for r in rows[:j]+rows[j+1:]])/d for j in range(n)]
                inv+='['+','.join(map(str,row))+']'
            inv+=']'
        trial(v,19,inv if len(inv)<=105 else '')
for _ in range(80):
    a,b,c,d=v=[F(rng.randrange(-4,5),rng.randrange(1,4)) for _ in range(4)]
    trial(v,21,imaginary(a*c-b*d,a*d+b*c))
    den=c*c+d*d
    trial(v,22,imaginary((a*c+b*d)/den,(b*c-a*d)/den) if den else '')
for args,op in [('1,2,3',18),('1,2,3,',18),('1/0,1,2,3',19),('30000,1,1,3',18),
                ('1,1,0,0',22),('1,2,3,4,5',20),('1,1,1,1',23)]:
    cases.append((args,op,b''))
check_bank('build/advanced',0x4000,cases)
check_bank('build/poly',0x4000,[
    ('X^3-X',2,b'X=-1,1,0'),
    ('(X-2)^5',2,b'X=2'),
    ('X^4+5X^2+4',1,b'(X^2+1)(X^2+4)'),
    ('X^4+5X^2+4',2,b'X=i,-i,2i,-2i'),
    ('X^3-2X',2,b'X=0,\x10(2),-\x10(2)'),
    ('X^3+X+1',2,b''),
    ('(X-1)(X^3+X+1)',2,b''),
    ('(2X-1)(3X+1)(X-1)',2,b'X=1,1/2,-1/3'),
])
check_bank('build/advanced',0x4000,[
    ('2,~1,1,3',23,b'Y=e^(X)(2X+1)'),
    ('0,~4,1,0',23,b'Y=(cos(2X))'),
    ('3,~2,1,0',23,b'Y=(-1)e^(2X)+(2)e^(X)'),
    ('1/(X^2+2X+1),X',8,b'-1/(X+1)+C'),
    ('1/(X^2+2X+5),X',8,b'(1/2)atan((X+1)/2)+C'),
    ('(2X+4)/(X^2+2X+5)',8,b'ln(X^2+2X+5)+atan((X+1)/2)+C'),
    ('1/(X^2+2)+1',8,b''),
    ('1/(X^2+2X+5),Y',8,b''),
    (bytes.fromhex('c258110d2b58'),8,b'X/2-sin(2X)/4+C'),
    (bytes.fromhex('c4325811f032'),8,b'X/2+sin(4X)/8+C'),
])
from linked import tokens
def data(s):
    return s.translate(tokens).translate(str.maketrans('[]i','\x06\x07\x2c')).encode('latin1')
check_bank('build/advanced',0x4000,[
    (data('[[1,2][3,4]]'),18,b'-2'),
    (data('[[1/2,0][0,1/3]]'),19,b'[[2,0][0,3]]'),
    (data('[[1,2][3]]'),19,b''),
    (data('[[1,2][3,4]],[[1][2]]'),21,b'[[5][11]]'),
    (data('[[1,2]],[[1,2]]'),21,b''),
    (data('1+2i,3+4i'),22,b'11/25+2i/25'),
    (data('1/2+i,2+i'),21,b'5i/2'),
    (data('i,i'),21,b'-1'),
    (data('i,0'),22,b''),
])
