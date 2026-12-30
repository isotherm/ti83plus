"""Isolate Euclid and exponentiation changes with the shipping multiplier."""
from pathlib import Path
from shutil import copytree,copy
from subprocess import run,check_output
import os,sys
sys.path.insert(0,'tests')
from linked import tokens

source=Path('src/arithmetic.c').read_text()
gcd=source.replace('''        divide(w,a,b);
        copy(a,&w->r); swap=a; a=b; b=swap;''','''        /* Same digit count bounds the quotient by nine. No quotient
         * storage, seed, digit shifts or remainder copy needed here. */
        if (a->n<=b->n) {
            while (cmp(a,b)>=0) sub(a,b);
        } else {
            divide(w,a,b);
            copy(a,&w->r);
        }
        swap=a; a=b; b=swap;''')
both=gcd[:gcd.index('    return reduce(w,a);')]+'''    return 1;
}
static U power(Work *w, Rat *v, U n) {
    Rat *b=&w->base;
    U bit=1;
    if (!n) {
        if (!v->num.n) return 0;
        unit(v);
        return 1;
    }
    if (n==1) return 1;
    /* The parser supplies a reduced fraction. All intermediate results
     * are powers of it and therefore remain reduced. Start at the top
     * set bit with v itself instead of multiplying by one. */
    *b=*v;
    while (bit<=n/2) bit<<=1;
    while ((bit>>=1)) {
        if (!product(w,v,v)) return 0;
        if ((n&bit) && !product(w,v,b)) return 0;
    }
    return 1;
}
'''+gcd[gcd.index('enum { PLUS'):]
both=both.replace('return product(w,a,b);','return product(w,a,b) && reduce(w,a);')
short=both.replace('    U i=a->n;\n    /* Seed', '''    U i=a->n;
    if (i<=b->n) {
        U d=0;
        copy(&w->r,a);
        while (cmp(&w->r,b)>=0) { sub(&w->r,b); ++d; }
        small(&w->q,d);
        return;
    }
    /* Seed''')
assert short!=both
cases=['9/7','355/113','123456789012345/98765432109876','832040/514229',
       '2^99','123456789^2','(2/3)^10','(17/23)^12','(2/3)^~9','(~3/4)^3',
       '0^0','0^1','0^~1','9^0','(~7)^1','(2\xac/3)^3','10^99*10']
cases += [f'({a}/{b})^{n}' for a,b in [(1,2),(6,9),(3,2),(7,5)] for n in range(16)]
data=b''.join(bytes([len(e),0])+e.translate(tokens).encode('latin1') for e in cases)
results=[]
for name,code in [('base',source),('gcd',gcd),('both',both),('div',short)]:
    root=Path('build/bcd')/name
    for sub in ['src','tools']: copytree(sub,root/sub,dirs_exist_ok=True)
    copy('Makefile',root)
    (root/'src/arithmetic.c').write_text(code)
    run(['make','-sB','build/core.bin'],cwd=root,check=True,
        env=dict(os.environ,PATH=str(Path('build/usr/bin').resolve())+':'+os.environ['PATH']))
    out=root/'build'
    copy('build/kernels',out)
    pc=(out/'core.inc').read_text().splitlines()[0].split()[-1]
    rows=check_output(['build/kernels',out/'core.bin',pc],input=data).splitlines()
    assert len(rows)==len(cases)
    answers=[r.partition(b' ')[2] for r in rows]
    if not results: reference=answers
    assert answers==reference
    results.append([int(r.split()[0]) for r in rows])
    print(name,(out/'core.bin').stat().st_size,len(rows),'checks')
for i,e in enumerate(cases[:10]):
    assert reference[i]
    print(e,*(r[i] for r in results))
