"""Physical TRACE, typed X, CAS results and stock graph controls."""
import sys
import graph as g

def suite():
    run=g.run
    base='35 28 2d '
    cursor='31 0 0 32 0 '
    trace=base+cursor
    def answer(result,text,tokens):
        f,t,w=result
        if g.mp:
            assert w[-1:]==[tokens],w
        else:
            assert t[-1].strip().rstrip(b'\xe0').strip().endswith(text),t[-1]
        return f
    exact=run('trace-exact',trace+'1a 9 32 22 0 31 0 0')
    f=exact[0]
    assert f[-1]==run('trace-control',base+'1 23 28 b 23 31 0 0',None)[0][-1]
    assert f[:10]==run('trace-stock',trace+'1a 9 36 37',None)[0][:10]
    answer(run('trace-minus',trace+'11 1a 9 32 1a 0'),b'-4','b034')
    answer(run('trace-zero',trace+'32 1a 0'),b'0','30')
    f=answer(run('trace-step',trace+'3 32 1a 0'),b'0.42553192','303a3432353533313932')
    f=answer(run('trace-cancel',trace+'3 32 f 3 32 1a 0'),b'0.85106382','303a3835313036333832')
    # CLEAR restores all graph pixels apart from the blinking 5-dot X.
    changed={(i//12,i%12,x^y) for i,(x,y) in enumerate(zip(f[8],f[10])) if x!=y}
    blink={(29,5,2),(29,6,32),(31,6,128),(33,5,2),(33,6,32)}
    assert changed in (set(),blink) and f[8]!=f[9],changed
    # Down selects the second equation. Its derivative is 3, even at 0.
    answer(run('trace-second',base+'1 12 28 '+cursor+'1 32 1a 0'),b'3','33')
    answer(run('trace-last','35 '+'1 '*9+'28 2d '+cursor+'1a 9 32 1a 0'),b'4','34')
    f=run('trace-half',trace+'19 1b 9 32 22 0 31 0 0')[0]
    assert f[-1]==run('trace-half-control',base+'1 28 b 19 1a 1b 31 0 0',None)[0][-1]
    f=run('trace-arrow-line',trace+'3 32 22 0 31 0 0')[0]
    keys='21 22 1a 12 23 1b 13 24 1c 14'.split()
    def number(s):
        return ' '.join('19' if d=='.' else keys[int(d)] for d in s)
    # The stock curve uses an independently calculated slope and intercept.
    line=number('.42553192')+' 28 b '+number('.04526935373472')
    assert f[-1]==run('trace-arrow-control',base+'1 '+line+' 31 0 0',None)[0][-1]
    answer(run('trace-left',trace+'2 32 1a 0'),b'-0.425531914','b0303a343235353331393134')
    # Right leaves the exponent on the MathPrint template.
    cubic='35 28 e 12 '+('3 ' if g.mp and not g.tag.endswith('c') else '')+'b 1a 28 a 22 '
    answer(run('trace-cubic',cubic+cursor+'19 1b 9 32 1a 0'),b'-1.25','b0313a3235')
    answer(run('trace-ans',trace+'1a 9 32 1a 0 a 22 9 0'),b'5','35')
    answer(run('trace-unsupported','35 26 28 15 '+cursor+'32 1a 0'),b'Unevaluated','554e4556414c5541544544')
    print(g.tag,'TRACE checks passed',flush=True)

if __name__=='__main__':
    for tag in sys.argv[1:] or ['p','p119','s','s119','4','4c','z','zc']:
        g.tag=tag
        g.model=tag[0]
        g.mp=g.model in '4z'
        g.fixture=g.image(g.model,'253' if g.mp else '119' if tag.endswith('119') else '116')
        suite()
