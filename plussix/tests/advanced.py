"""Exercise the native menus on both signed apps, including MathPrint."""
import sys
import graph as g
from stack_cases import keys


keyboard=dict(keys,**{',':'25','(':'1d',')':'15','X':'28','²':'2d','^':'e','s':'26','>':'3','[':'36 c',']':'36 b','i':'36 19'})
adv='2f 3 3 3 3 '
alg='2f 3 '
calc='2f 3 3 '
cases=[
    ('brackets',adv+'1a','[[1,2][3,4]]','[[-2,1][3/2,-1/2]]'),
    ('product',adv+'23','[[1,2][3,4]],[[1][2]]','[[5][11]]'),
    ('rectangular',adv+'1b','1+2i,3+4i','11/25+2i/25'),
    ('det',adv+'22','1/2,0,0,2','1'),
    ('inverse',adv+'1a','1,2,3,4','[[-2,1][3/2,-1/2]]'),
    ('pivot',adv+'1a','0,1,0,1,0,0,0,0,2','[[0,1,0][1,0,0][0,0,1/2]]'),
    ('system',adv+'12','1,1,1,6,1,~1,0,~1,0,1,1,5','X=1,Y=2,Z=3'),
    ('complex',adv+'23','1/2,1,2,1','5i/2'),
    ('quotient',adv+'1b','1,2,3,4','11/25+2i/25'),
    ('repeated',adv+'13','2,~1,1,3','Y=e^(X)(2X+1)'),
    ('oscillator',adv+'13','0,~4,1,0','Y=(cos(2X))'),
    ('distinct',adv+'13','3,~2,1,0','Y=(-1)e^(2X)+(2)e^(X)'),
    ('conjugate',alg+'12','X²+1','X=i,-i'),
    ('cubic',alg+'12','X^3>-X','X=-1,1,0'),
    ('quartic',alg+'1a','X^4>+5X²+4','(X^2+1)(X^2+4)'),
    ('trig',calc+'1a','sX)²,X','X/2-sin(2X)/4+C'),
    ('shifted',calc+'1a','1/(X²+2X+5),X','(1/2)atan((X+1)/2)+C'),
    ('pole',calc+'1a','1/(X²+2X+1),X','-1/(X+1)+C'),
    ('singular',adv+'1a','1,2,2,4','Unevaluated'),
    ('zero',adv+'1b','1,1,0,0','Unevaluated'),
]
def sequence(row,mp=False):
    name,menu,expr,_=row
    return menu+' '+' '.join(keyboard[c] for c in expr if mp or c!='>')+' 15 9 0'
def configure(tag):
    g.model=tag[0]
    g.tag=tag
    g.mp=g.model in '4z'
    g.fixture=g.image(g.model,'253' if g.mp else '119' if tag.endswith('119') else '116')
def native(want,mp):
    if want=='Unevaluated': return want.upper().encode().hex()
    long='i' in want.replace('sin(','')
    for word,token in [('sin(',0xc2),('cos(',0xc4),('atan(',0xc7),('e^(',0xbf)]:
        want=want.replace(word,chr(token))
    data=bytearray()
    for c in want:
        if c=='/':
            data.extend((0xef,0x2e) if mp and long else (0xf6 if mp else 0x83,))
        elif c=='-':
            data.append(0xb0 if not data or data[-1] in (6,16,0x6a,0x2b,0x2c) else 0x71)
        else:
            data.append({'=':0x6a,',':0x2b if long else 0x2c,'i':0x2c,'[':6,']':7,
                         '(':16,')':17,'+':0x70,'^':0xf0}.get(c,ord(c)))
    return data.hex()

def modes(tag):
    for polar in (True,False):
        mode='37 1 1 1 3 '+('3 ' if polar else '')+'9 36 37 f '
        name='polar' if polar else 'param'
        graph='31 0 0 0 '
        plot=g.menu+'22 '
        expr='1c 26 1a 28 15 ' if polar else '22 28 '
        keys=plot+expr+'15 9 0 '+('' if polar else plot+'28 2d 15 9 0 ')
        ref='35 '+expr+('' if polar else '1 28 2d ')
        f,t,w=g.run(name,mode+keys+'35 0 '+graph)
        stock=g.run(name+'-ref',mode+ref+graph,None)[0][-1]
        assert f[-1]==stock and any(stock),(tag,name)
        label=b'SAVED R1' if polar else b'SAVED Y1T'
        if g.mp: assert w[-1]==label.hex(),w
        else: assert label in t[-7],t[-7]

def run(tag):
    configure(tag)
    for row in cases:
        name,_,_,want=row
        f,t,w=g.run('adv-'+name,sequence(row,g.mp and len(tag)==1))
        text=t[-1].replace(b' ',b'').rstrip(b'\xe0')

        if not g.mp:
            assert text.endswith(want.encode()),(tag,name,text)
        else:
            assert w==[native(want,len(tag)==1)],(tag,name,w,native(want,len(tag)==1))
    # Consume a retained matrix directly and confirm bare Ans preserves
    # both the matrix and the imaginary unit across both native writers.
    for row in (cases[0],cases[2]):
        f,t,w=g.run('adv-echo-'+row[0],sequence(row)+' 36 11 9 0')
        if g.mp: assert w==[native(row[3],len(tag)==1)]*2,w
        else: assert t[-1].replace(b' ',b'').rstrip(b'\xe0').endswith(b'Ans'+row[3].encode())
    f,t,w=g.run('adv-square-inverse',sequence(cases[0])+' '+adv+'23 36 11 25 36 11 15 9 0')
    square='[[11/2,-5/2][-15/4,7/4]]'
    if g.mp: assert w[-1]==native(square,len(tag)==1),w
    else: assert t[-1].replace(b' ',b'').rstrip(b'\xe0').endswith(square.encode())
    modes(tag)
    print(tag,'advanced checks passed',flush=True)
if __name__=='__main__':
    for tag in sys.argv[1:] or ['p','p119','4','4c','z','zc']:
        run(tag)
