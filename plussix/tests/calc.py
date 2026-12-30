"""Drive the OS CALC menu, linked Y records and symbolic analysis."""
import os
import sys
from pathlib import Path
import graph as g

graph='31 0 0 '
menu='36 32 3 '
square='35 28 2d '
native='36 32 '
deriv='2f 3 22 '
primitive='2f 3 1a '
y1='2f 3 3 22 '
y2='2f 3 3 1a '
y3='2f 3 3 12 '
end='25 28 15 '
d=deriv+y1+end
integral=primitive+y1+end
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
    # The first column adds the OS scroll arrow beside item 7.
    assert direct[7][96:672]==stock[7][96:672] and direct[8:12]==stock[8:12]
    f=case('zero',square+'b 1a '+graph+menu+'1a 9 9 0',[b'X=\x10(2),-\x10(2)'])
    assert f[-1]==f[7] and f[-1]!=f[-3]
    case('intersect',square+'1 28 a 1a '+graph+menu+'1b 9 9 9',[b'(2,4)\n(-1,1)'])
    case('turn',square+'b 28 '+graph+menu+'12 9 9',[b'min (1/2,-1/4)'])
    right='3 ' if g.mp and not g.tag.endswith('c') else ''
    cubic='35 28 e 12 '+right+'b 12 28 '
    case('cubic',cubic+graph+native+'14 9 9 '+menu+'1c 9 9',
         [b'min (1,-2)\nmax (-1,2)',b'(0,0)'])
    case('radical-turn',square+'a 36 2d 1a '+(right or '15 ')+'a 22 '+graph+menu+'12 9 9',
         [b'min (0,1+\x10(2))'])
    case('none',square+'a 22 '+graph+menu+'1a 9 9',[b'None'])
    case('stationary','35 28 e 12 '+graph+menu+'12 9 9',[b'None'])
    case('measure',square+graph+menu+'14 9 21 9 1a 9 9 '+menu+'21 9 21 9 22 9 9',
         [b'2\x10(5)',b'(2\x10(5)+asinh(2))/4'])
    case('signed','35 28 '+graph+menu+'21 9 11 22 9 1a 9 9',[b'3\x10(2)'])
    f=case('cancel',square+graph+menu+'1b 9 f 0 '+menu+'1a 2 3 f 0')
    assert f[-1]==f[5]==f[11]
    case('shortcuts',square+'b 1a '+graph+native+'1c 9 9 '+native+'14 9 9',
         [b'X=\x10(2),-\x10(2)',b'min (0,-2)'])
    case('cross',square+'1 28 a 1a '+graph+native+'21 9 9 9',[b'(2,4)\n(-1,1)'])
    case('max',cubic+graph+menu+'23 9 9 '+menu+'12 9 9',[b'max (-1,2)',b'min (1,-2)'])
    case('missing-max',square+graph+menu+'23 9 9',[b'None'])
    case('points',square+'d 12 '+graph+menu+'22 9 11 1a 9 9 '+menu+'13 9 1a 9 9',
         [b'4/3',b'4/3'])
    case('area',square+graph+menu+'24 9 21 9 1a 9 9 '+menu+'24 9 1a 9 21 9 9',
         [b'8/3',b'-8/3'])
    case('empty-slot',square+graph+menu+'1a 1a 9 0')
    case('unsupported','35 26 28 15 '+graph+menu+'1a 9 9')
    chain=square+'1 '+d+'1 '+primitive+y2+end
    f=case('chain',chain+graph+'35 f 12 28 2d '+graph+'35 0 1 1')
    assert f[27]==ref('chain-ref',square+'1 1a 28 1 28 2d ')
    assert f[35]==ref('edit-ref','35 12 28 2d 1 13 28 1 12 28 2d ')
    # Y2 and Y3 must contain the source again after each trip through GRAPH.
    data=(g.out/(g.tag+'-calc-chain.log')).read_text().splitlines()
    edits=[r.split()[3].split('|') for r in data if r[0].isdigit()]
    assert ''.join(edits[-2][1:])=='bb635e102b5811',edits[-2]
    assert ''.join(edits[-1][1:])=='bb6d5e112b5811',edits[-1]
    assert f[28][12*23:]==f[36][12*23:]
    f=case('integral',square+'1 '+integral+graph+'35 f 28 '+graph)
    assert f[15]==ref('i-ref',square+'1 28 e 12 '+right+'d 12 ')
    assert f[-1]==ref('i-edit','35 28 1 28 2d d 1a ')
    f=case('manual',square+'1 '+d+graph+'35 1 f 12 28 '+graph+'35 f 1a 28 2d '+graph)
    assert f[-1]==ref('manual-ref','35 1a 28 2d 1 12 28 ')
    f=case('reverse','35 '+deriv+y3+end+'1 '+primitive+y1+end+'1 28 2d '+graph)
    assert f[-1]==ref('reverse-ref','35 1a 28 1 28 2d 1 28 2d ')
    f=case('order',square+'1 '+deriv+y1+'25 28 25 1a 15 '+graph)
    assert f[-1]==ref('order-ref',square+'1 1a ')
    f=case('nested',square+'1 '+deriv+d+end+graph)
    assert f[-1]==ref('nested-ref',square+'1 1a ')
    f=case('sum',square+'1 '+d+'a 12 '+graph+menu+'1a 1a 9 0',[b'X=-3/2'])
    assert f[-1]==ref('sum-ref',square+'1 1a 28 a 12 ')
    f=case('expression',square+'1 '+deriv+y1+'a 28 '+end+graph)
    assert f[-1]==ref('expr-ref',square+'1 1a 28 a 22 ')
    f=case('trig','35 26 28 15 1 '+d+graph+'35 f 1e 28 15 '+graph)
    assert f[16]==ref('trig-ref','35 26 28 15 1 1e 28 15 ')
    assert f[-1]==ref('cos-ref','35 1e 28 15 1 11 26 28 15 ')
    scale='1a 2a 30 2f 9 35 30 2f 28 2d '
    f=case('parameter',scale+'1 '+d+graph)
    assert f[-1]==ref('scaled-ref',scale+'1 1a 30 2f 28 ')
    f=case('resize',chain+graph+'35 f 12 28 2d a 28 '+graph+'35 f 28 '+graph)
    assert f[-1]==ref('resize-ref','35 28 1 22 1 28 ')
    f=case('cycle',square+'1 '+deriv+y2+end+graph+'22 35 1 f 1a 28 '+graph)
    assert f[-1]==ref('cycle-ref',square+'1 1a 28 ')
    f=case('vars',square+'1 '+deriv+'17 3 22 22 '+end+graph)
    assert f[-1]==ref('vars-ref',square+'1 1a 28 ')
    f=case('inline','35 '+deriv+'28 2d '+end+graph+'35 0 '+graph)
    assert f[-1]==ref('inline-ref','35 1a 28 ')
    f=case('table',square+'1 '+d+'36 31 0')
    assert f[-1]==case('table-ref',square+'1 1a 28 36 31 0',stock=True)[-1]
    # Keep TI's own calculations usable after a refused low-RAM operation.
    def dim(n,k):
        return n+' 2a 36 20 3 12 36 '+k+' 15 9 f '
    pressure=dim('14 14 14','22')+dim('14 14 14','1a')+dim('12 21 21','12')
    f=case('pressure',pressure+square+graph+menu+'1a 9 9 0 36 37 1a a 12 9 0')
    assert f[-1]==case('pressure-ref',pressure+square+graph+'36 37 1a a 12 9 0')[-1]
    print(g.tag,'CALC checks passed',flush=True)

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
