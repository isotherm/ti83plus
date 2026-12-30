"""Drive the OS CALC menu, linked Y records and symbolic analysis."""
import os
import sys
from pathlib import Path
import graph as g

graph='31 0 0 '
menu='36 32 3 '
square='35 28 2d '
d=menu+'1b 9 9 0 0 '
integral=menu+'13 9 9 0 0 '
def case(name,keys,expected=(),stock=False):
    f,t,w=g.run('calc-'+name,keys,None if stock else 'current')
    rows=(g.out/(g.tag+'-calc-'+name+'.log')).read_text().splitlines()
    replies=[bytes.fromhex(l.split()[3]) for l in rows if l.startswith('analysis ')]
    assert replies==list(expected),(name,replies,expected)
    return f

def suite():
    # Match link results to stock renders, independent of our CAS.
    ref=lambda name,keys: case(name,keys+graph,stock=True)[-1]
    direct=case('native',square+graph+'36 32 22 1a 9 0 36 37')
    stock=case('stock',square+graph+'36 32 22 1a 9 0 36 37',stock=True)
    assert direct[7][96:]==stock[7][96:] and direct[8:12]==stock[8:12]
    f=case('zero',square+'b 1a '+graph+menu+'22 9 9 0',[b'X=\x10(2),-\x10(2)'])
    assert f[-1]==f[7] and f[-1]!=f[-3]
    case('intersect',square+'1 28 a 1a '+graph+menu+'1a 9 9 9',[b'(2,4)\n(-1,1)'])
    case('turn',square+'b 28 '+graph+menu+'12 9 9',[b'min (1/2,-1/4)'])
    right='3 ' if g.mp and not g.tag.endswith('c') else ''
    cubic='35 28 e 12 '+right+'b 12 28 '
    case('cubic',cubic+graph+menu+'12 9 9 '+menu+'23 9 9',
         [b'min (1,-2)\nmax (-1,2)',b'(0,0)'])
    case('radical-turn',square+'a 36 2d 1a '+(right or '15 ')+'a 22 '+graph+menu+'12 9 9',
         [b'min (0,1+\x10(2))'])
    case('none',square+'a 22 '+graph+menu+'22 9 9',[b'None'])
    case('stationary','35 28 e 12 '+graph+menu+'12 9 9',[b'None'])
    case('measure',square+graph+menu+'1c 9 21 9 1a 9 9 '+menu+'14 9 21 9 22 9 9',
         [b'2\x10(5)',b'(2\x10(5)+asinh(2))/4'])
    case('signed','35 28 '+graph+menu+'14 9 11 22 9 1a 9 9',[b'3\x10(2)'])
    f=case('cancel',square+graph+menu+'1a 9 f 0 '+menu+'22 2 3 f 0')
    assert f[-1]==f[5]==f[11]
    linked=b'Y2=d(Y1,X)'
    f=case('chain',square+graph+d+menu+'13 1a 9 0 0 35 f 12 28 2d '+graph+'35 0',
           [linked,b'Y3=int(Y2,X)'])
    assert f[13]==ref('d-ref',square+'1 1a 28 ')
    assert f[28]==ref('chain-ref','35 12 28 2d 1 13 28 1 12 28 2d ')
    f=case('integral',square+graph+integral+'35 f 28 '+graph,[b'Y2=int(Y1,X)'])
    assert f[13]==ref('i-ref',square+'1 28 e 12 '+right+'d 12 ')
    assert f[-1]==ref('i-edit','35 28 1 28 2d d 1a ')
    f=case('grow',square+graph+d+'35 f 22 21 28 2d a 28 '+graph+'35 f 28 '+graph,[linked])
    assert f[-1]==ref('shrink','35 28 1 22 ')
    f=case('manual',square+graph+d+'35 1 f 12 28 '+graph+'35 f 1a 28 2d '+graph,[linked])
    assert f[-1]==ref('manual-ref','35 1a 28 2d 1 12 28 ')
    f=case('unlink',square+graph+d+menu+'24 1a 9 35 f 1a 28 2d '+graph,[linked,b'Unlinked Y2'])
    assert f[-1]==ref('unlink-ref','35 1a 28 2d 1 1a 28 ')
    f=case('cleared',square+graph+d+'35 f '+graph,[linked])
    assert f[-1]==ref('empty','35 ')
    case('empty-slot',square+graph+menu+'22 1a 9 0')
    case('full','35 '+('28 1 '*9)+'28 '+graph+menu+'1b 9 9',[b'Y slots full'])
    extras()
    print(g.tag,'CALC checks passed',flush=True)

def extras():
    def ref(name,keys):
        return case(name,keys+graph,stock=True)[-1]
    linked=b'Y2=d(Y1,X)'
    trig='35 26 28 15 '
    f=case('trig',trig+graph+d+'35 f 1e 28 15 '+graph,[linked])
    assert f[14]==ref('trig-ref',trig+'1 1e 28 15 ')
    assert f[-1]==ref('cos-ref','35 1e 28 15 1 11 26 28 15 ')
    scale='1a 2a 30 2f 9 35 30 2f 28 2d '
    f=case('parameter',scale+graph+d,[linked])
    assert f[-1]==ref('scaled-ref',scale+'1 1a 30 2f 28 ')
    # The same link can grow and shrink with other records behind it.
    many=square+graph+d+integral+'35 f 12 28 2d a 28 '+graph+'35 f 28 '+graph
    f=case('resize',many,[linked,b'Y3=int(Y1,X)'])
    assert f[-1]==ref('resize-ref','35 28 1 22 1 28 2d d 1a ')
    # Keep TI's own calculations usable after a refused low-RAM operation.
    def dim(n,k):
        return n+' 2a 36 20 3 12 36 '+k+' 15 9 f '
    pressure=dim('14 14 14','22')+dim('14 14 14','1a')+dim('12 21 21','12')
    f=case('pressure',pressure+square+graph+menu+'1b 9 9 0 36 37 1a a 12 9 0')
    assert f[-1]==case('pressure-ref',pressure+square+graph+'36 37 1a a 12 9 0')[-1]

if __name__=='__main__':
    for tag in sys.argv[1:] or ['p','p119','s','s119','4','4c','z','zc']:
        g.tag=tag
        g.model=tag[0]
        g.mp=g.model in '4z'
        g.fixture=g.image(g.model,'253' if g.mp else '119' if tag.endswith('119') else '116')
        sym=Path('build/'+('mp-' if g.mp else '')+'contexts.sym')
        marks={w[0]:w[2][:-1] for w in map(str.split,sym.read_text().splitlines()) if len(w)==3}
        os.environ['PLUS_GRAPH_MARKS']=','.join(marks[k] for k in ('graphService','graphReply','graphRestore'))
        suite()
