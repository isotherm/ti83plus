"""Independent coefficient checks for the same portable bank used by the app."""
import ctypes
from fractions import Fraction
from subprocess import run
run(['cc','-std=c99','-O2','-Wall','-Wextra','-Werror','-fPIC','-shared',
     '-Isrc','-x','c','-','-o','build/calculus.so'],input=b'''
#include "calculus.c"
int evaluate(const U *s,U n,U op,U *out) {
    Arena w;
    desk->edit.n=n; desk->command=op;
    for(U i=0;i<n;i++) desk->edit.t[i]=s[i];
    if(!entry(&w)) return 0;
    for(U i=0;i<desk->length;i++) out[i]=desk->answer[i];
    return desk->length;
}
''',check=True)
evaluate=ctypes.CDLL('./build/calculus.so').evaluate
evaluate.argtypes=[ctypes.c_char_p,ctypes.c_ubyte,ctypes.c_ubyte,ctypes.c_char_p]
evaluate.restype=ctypes.c_int
table=str.maketrans('+-*/^~(),', ''.join(map(chr,[112,113,130,131,240,176,16,17,43])))
count=0
def check(src,op,want):
    global count
    buf=ctypes.create_string_buffer(106)
    src=src.replace("sin(","\xc2").replace("cos(","\xc4").replace("exp(","\xbf").replace("ln(","\xbe")
    inp=src.translate(table).encode('latin1')
    assert len(inp)<=40
    n=evaluate(inp,len(inp),op,buf)
    assert buf.raw[:n]==want.encode(),(src,op,buf.raw[:n],want)
    count+=1

check('Xsin(X)',7,'sin(X)+Xcos(X)')
check('cos(2X),3',7,'8sin(2X)')
check('exp(X^2)',7,'2Xe^(X^2)')
check('2Xcos(X^2),X',8,'sin(X^2)+C')
check('3X^2exp(X^3),X',8,'e^(X^3)+C')
check('Xexp(X),X',8,'(X)e^(X)-(1)e^(X)+C')
check('X^3,X,2,1',11,'3X^2-3X+1')
check('ln(1+X),X,4',11,'X-X^2/2+X^3/3-X^4/4')
check('exp(X),X,4',11,'1+X+X^2/2+X^3/6+X^4/24')
check('(X+1)/(X-1)',7,'-2/(X-1)^2')
check('1/(X^2-1),X',8,'-1/2ln(abs(X+1))+1/2ln(abs(X-1))+C')
check('2X/(X^2+4),X',8,'ln(abs(X^2+4))+C')
check('sin(3X)/X,0',10,'3')
check('1/X,0,~1',10,'-infinity')
check('1/X,0,1',10,'infinity')
check('1/X,0',10,'')
check('(X^2-4)/(X-2),2',10,'4')
# Independent binomial expansion around an integer center.
from math import comb
def polynomial(co):
    terms=[]
    for i,c in reversed(list(enumerate(co))):
        if not c: continue
        sign='-' if c<0 else '+' if terms else ''
        letter='X' if i==1 else 'X^'+str(i) if i else ''
        terms.append(sign+('' if i and abs(c)==1 else str(abs(c)))+letter)
    return ''.join(terms) or '0'
for a in [-2,-1,1,2]:
    for degree in range(1,7):
        for order in range(7):
            co=[sum(comb(degree,i)*a**(degree-i)*comb(i,j)*(-a)**(i-j)
                    for i in range(j,min(degree,order)+1)) for j in range(degree+1)]
            check(f'X^{degree},X,{order},{str(a).replace("-","~")}',11,polynomial(co))
for a in range(1,8):
    for b in range(1,6):
        p=polynomial([b,0,a])
        check(f'{2*a}Xcos({p}),X',8,f'sin({p})+C')
        check(f'{2*a}Xsin({p}),X',8,f'-cos({p})+C')
        check(f'({a}X+{b})/(X+1)',7,f'{a-b}/(X+1)^2' if a!=b else '0')
        check(f'{a}X^2+{b}X,0,2',9,str(Fraction(8*a,3)+2*b))
for order in range(2,7):
    for a in range(1,5):
        c=a**order*(-1 if order&2 else 1)
        factor=polynomial([c]) if abs(c)>1 else '-' if c<0 else ''
        check(f'sin({a}X),{order}',7,factor+('cos(' if order&1 else 'sin(')+polynomial([0,a])+')')
print(count,'calculus bank checks passed')
