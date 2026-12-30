"""Independent coefficient checks for the same portable bank used by the app."""
import ctypes, sys
from random import Random
from subprocess import run
run(['cc','-std=c99','-O2','-Wall','-Wextra','-Werror','-fPIC','-shared',
     '-Isrc','-x','c','-','-o','build/surds.so'],input=b'''
#include "surds.c"
int evaluate(const U *s,U n,U op,U *out) {
    Work w;
    desk->edit.n=n; desk->command=op;
    for(U i=0;i<n;i++) desk->edit.t[i]=s[i];
    if(!entry(&w)) return 0;
    for(U i=0;i<desk->length;i++) out[i]=desk->answer[i];
    return desk->length;
}
''',check=True)
evaluate=ctypes.CDLL('./build/surds.so').evaluate
evaluate.argtypes=[ctypes.c_char_p,ctypes.c_ubyte,ctypes.c_ubyte,ctypes.c_char_p]
evaluate.restype=ctypes.c_int
table=str.maketrans('+-*/^~(),@.', ''.join(map(chr,[112,113,130,131,240,176,16,17,43,188,58])))
linked=[]
count=0
def check(src,op,want):
    global count
    buf=ctypes.create_string_buffer(106)
    inp=src.translate(table).encode('latin1')
    assert len(inp)<=128
    n=evaluate(inp,len(inp),op,buf)
    assert buf.raw[:n]==want.replace('@','\x10(').encode(),(src,op,buf.raw[:n],want)
    linked.append((inp,op,buf.raw[:n]))
    count+=1

for expr,expected in [
    ('@8)+@18)','5@2)'), ('@12)*@3)','6'), ('@2/3)','@6)/3'),
    ('1/@2)','@2)/2'), ('1/(1+@2))','-1+@2)'),
    ('(@2)+@3))^2','5+2@6)'), ('(@2)+@3))(@3)-@2))','1'),
    ('1/(@2)+@3))','-@2)+@3)'), ('(A+B)^2','A^2+2AB+B^2'),
    ('(X+@2))^2','X^2+2X@2)+2'), ('X/2+X/3','5X/6'),
    ('(1+@2))^~1','-1+@2)'), ('@2)/@8)','1/2'),
    ('@2)+1/0',''), ('@0)','0'), ('@X^2)',''), ('30000A+A',''),
    ('@30001)',''), ('X^7',''), ('0^0',''), ('1/(2-@4))','')]:
    check(expr,0,expected)
check('@3+2@2))',0,'1+@2)')
check('@3-2@2))',0,'-1+@2)')
check('@5+2@6))',0,'@2)+@3)')
check('@2+@2))',0,'')
check('.5X+X/3',0,'5X/6')
check('1.2.3A',0,'')
check('X^2+1,@2)',4,'3')
check('AB+B,A,@8)',4,'B+2B@2)')
check('X^2-2,X-@2)',3,'X+@2) R 0')
check('X^2+1,2X',3,'X/2 R 1')
check('X+@8)',5,'F(X)=X+2@2)')
check('@2)',6,'3@2)')
check("X^2-2",2,"X=@2),-@2)")
check("X^2-2",1,"(X-@2))(X+@2))")
check("@2)X-3",2,"X=3@2)/2")
check("X^2+2X-1",2,"X=-1+@2),-1-@2)")
print(count,'sparse algebra checks passed')

rng=Random(89)
from math import isqrt
for _ in range(250):
    a,b=rng.randint(1,100),rng.randint(1,100)
    m=a*b
    d=max(i for i in range(1,isqrt(m)+1) if m%(i*i)==0)
    r=m//(d*d)
    check(f'@{a})@{b})',0,(str(d) if d!=1 or r==1 else '')+(f'@{r})' if r!=1 else ''))
    check(f'(@{a})+@{b}))(@{a})-@{b}))',0,str(a-b))
    check(f'(X+@{a}))(X-@{a}))',0,f'X^2-{a}')
print(count,'checks including randomized radical identities passed')
check('X^2Y+XY^2,Y',7,'X^2+2XY')
check('X^2Y+XY^2,X',7,'2XY+Y^2')
check('X^2Y^3,Y,2',7,'6X^2Y')
check('Y^2,Y,',7,'')
check('XY/2,Y',8,'XY^2/4+C')
check('@2)X^2/3,X',7,'2X@2)/3')
check('X^3,Z',7,'0')
check('Y^6,Y',8,'')

if '--linked' in sys.argv:
    from linked import check_bank
    check_bank('build/surds',0x4000,linked)
