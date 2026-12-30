"""Independent coefficient checks for the same portable bank used by the app."""
import ctypes, sys
from fractions import Fraction
from random import Random
from subprocess import run
run(['cc','-std=c99','-O2','-Wall','-Wextra','-Werror','-fPIC','-shared',
     '-Isrc','-x','c','-','-o','build/poly.so'],input=b'''
#include "poly.c"
int evaluate(const U *s,U n,U op,U *out) {
    Arena w;
    desk->edit.n=n; desk->command=op;
    for(U i=0;i<n;i++) desk->edit.t[i]=s[i];
    if(!symbolic(&w)) return 0;
    for(U i=0;i<desk->length;i++) out[i]=desk->answer[i];
    return desk->length;
}
''',check=True)
evaluate=ctypes.CDLL('./build/poly.so').evaluate
evaluate.argtypes=[ctypes.c_char_p,ctypes.c_ubyte,ctypes.c_ubyte,ctypes.c_char_p]
evaluate.restype=ctypes.c_int
table=str.maketrans('+-*/^~(),', ''.join(map(chr,[112,113,130,131,240,176,16,17,43])))
linked=[]
count=0
def check(src,op,want):
    global count
    buf=ctypes.create_string_buffer(106)
    inp=src.translate(table).encode('latin1')
    assert len(inp)<=40
    n=evaluate(inp,len(inp),op,buf)
    assert buf.raw[:n]==want.encode(),(src,op,buf.raw[:n],want)
    linked.append((inp,op,buf.raw[:n]))
    count+=1

def poly(coeffs):
    parts=[]
    for i,x in reversed(list(enumerate(coeffs))):
        if not x: continue
        parts.append('-' if x<0 else '+' if parts else '')
        if not i or abs(x)!=1: parts.append(str(abs(x)))
        if i: parts.append('X' if i==1 else 'X^'+str(i))
    return ''.join(parts) or '0'

rng=Random(83)
for _ in range(300):
    a,b,c,d=[rng.randint(1,10) for _ in range(4)]
    expr=f'({a}X-{b})({c}X+{d})'
    co=[-b*d,a*d-b*c,a*c]
    check(expr,0,poly(co))
    check(expr,7,poly([co[1],2*co[2]]))
    check(expr+',2',7,str(2*co[2]))
    check(expr+',3',4,str((3*a-b)*(3*c+d)))
    check(expr+',0,1',9,str(sum(Fraction(x,i+1) for i,x in enumerate(co))))
    check(expr+f',{a}X-{b}',3,poly([d,c])+' R 0')
for expr,op in [('30000X+X',0),('X^7',0),('1/0',8),('X,0',7),
                ('X^2,Y',4),('X,X^0-1',3),('1/X,0',10),('X^6*X',0)]:
    check(expr,op,'')
print(count,'algebra and calculus checks passed')

if '--linked' in sys.argv:
    from linked import check_bank
    check_bank('build/poly',0x4000,[r for r in linked if r[1]<7])
    check_bank('build/calculus',0x4000,[r for r in linked if r[1]>=7])

# Parameters stay symbolic so one native store can redraw every overlay.
linked.clear()
for expr,op,want in [
    ('AX^2',14,'A(2X)'),('B*(X^2+3X)',14,'B(2X+3)'),
    ('AX^2,2',15,'A(4X-4)'),('AX^2,~2',15,'A(-4X-4)'),
    ('AX^2,2',16,'A(X^2+4X+4)'),('AX^2,2',17,'A(4)'),
    ('AX^2+X',14,''),('A*X^2+1,2',15,''),('AX^2,30000',15,'')]:
    check(expr,op,want)
if '--linked' in sys.argv:
    check_bank('build/poly',0x4000,linked)
