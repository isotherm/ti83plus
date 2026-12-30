/* Sparse polynomials over real multiquadratic numbers. Each nonzero
 * term is n/d times sqrt(r) times a sorted string of variables. */
#include "desk.h"
#ifdef __SDCC
__at (0x98a0) Desk activeDesk;
#endif
typedef short Z;
#define BOUND 30000
#define DEG 6
#define TERMS 9
#include "checked.h"
typedef struct { Z n,d,r; U degree,v[DEG]; } Term;
typedef struct { U n; Term t[TERMS]; } Sum;
typedef struct {
    Sum stack[8], product, aux, arg, q, rem;
    U op[CAP],top,n;
} Work;
#ifdef __SDCC
typedef char fits_work[sizeof(Work)<=1692?1:-1];
#endif

static void unit(Term *t,Z n) {
    t->n=n; t->d=t->r=1; t->degree=0;
}
static void constant(Sum *s,Z n) {
    s->n=n!=0; unit(s->t,n);
}
static void scale(Term *t,Z a,Z b) {
    Z g;
    if(!b) { desk->status=1; return; }
    if(b<0) { b=-b; a=-a; }
    if(t->d!=1 && (g=gcd(a,t->d))!=1) { a/=g; t->d/=g; }
    if(b!=1 && (g=gcd(t->n,b))!=1) { b/=g; t->n/=g; }
    t->n=times(t->n,a); t->d=times(t->d,b);
}
static I order(Term *a,Term *b) {
    U i;
    if(a->degree!=b->degree) return a->degree>b->degree?-1:1;
    for(i=0;i<a->degree;i++) if(a->v[i]!=b->v[i]) return a->v[i]<b->v[i]?-1:1;
    return a->r==b->r?0:a->r<b->r?-1:1;
}
static U collect(Sum *s,Term *x) {
    U i,k;
    if(desk->status) return 0;
    if(!x->n) return 1;
    for(i=0;i<s->n;i++) {
        Term *t=s->t+i;
        I cmp=order(x,t);
        if(cmp<0) break;
        if(!cmp) {
            Z g=gcd(t->d,x->d),b=x->d/g,a=t->d/g;
            Z n=plus(times(t->n,b),times(x->n,a));
            if(!n) {
                --s->n;
                for(;i<s->n;i++) s->t[i]=s->t[i+1];
            } else {
                Z h=gcd(n,g);
                t->n=n/h; t->d=times(a,x->d/h);
            }
            return !desk->status;
        }
    }
    if(s->n==TERMS) return 0;
    for(k=s->n++;k>i;k--) s->t[k]=s->t[k-1];
    s->t[i]=*x;
    return 1;
}
static void negate(Sum *s) {
    U i;
    for(i=0;i<s->n;i++) s->t[i].n=-s->t[i].n;
}
static U add(Sum *a,Sum *b) {
    U i;
    for(i=0;i<b->n;i++) if(!collect(a,b->t+i)) return 0;
    return 1;
}
static U multiply(Work *w,Sum *a,Sum *b) {
    U i,j,k,h;
    Sum *p=&w->product;
    p->n=0;
    for(i=0;i<a->n;i++) for(j=0;j<b->n;j++) {
        Term x;
        Term *y=b->t+j;
        Z g;
        x=a->t[i];
        if(x.degree+y->degree>DEG) return 0;
        for(k=0;k<y->degree;k++) {
            h=x.degree++;
            while(h && x.v[h-1]>y->v[k]) { x.v[h]=x.v[h-1]; --h; }
            x.v[h]=y->v[k];
        }
        g=gcd(x.r,y->r);
        x.r=times(x.r/g,y->r/g);
        scale(&x,y->n,y->d);
        scale(&x,g,1);
        if(!collect(p,&x)) return 0;
    }
    *a=*p; return 1;
}
/* Flip the sign of one prime square root throughout the denominator.
 * Multiplying by this conjugate eliminates that prime in every term. */
static U divide(Work *w,Sum *a,Sum *b) {
    U i;
    Z d;
    for(i=0;i<b->n;i++) if(b->t[i].degree) return 0;
    while(b->n && (d=b->t[b->n-1].r)>1) {
        Z f=2;
        for(;f<=d/f && d%f;f++);
        if(d%f) f=d;
        w->aux=*b;
        for(i=0;i<b->n;i++) if(!(b->t[i].r%f)) w->aux.t[i].n=-b->t[i].n;
        if(!multiply(w,a,&w->aux) || !multiply(w,b,&w->aux)) return 0;
    }
    if(!b->n) return 0;
    for(i=0;i<a->n;i++) scale(a->t+i,b->t->d,b->t->n);
    return !desk->status;
}
static U simpleRoot(Sum *s) {
    Term *t=s->t;
    Z i,n,a;
    if(!s->n) return 1;
    if(s->n!=1 || t->r!=1 || t->n<0 || t->degree) return 0;
    n=times(t->n,t->d);
    a=squareFactors(&n);
    t->r=n; i=gcd(a,t->d); t->n=a/i; t->d/=i;
    return !desk->status;
}
/* sqrt(u + v sqrt(r)) = sqrt((u+D)/2) +/- sqrt((u-D)/2)
 * when D = sqrt(u^2 - v^2 r) is rational. The larger component
 * comes first so the principal square root stays nonnegative. */
static U root(Work *w,Sum *s) {
    Sum *a=&w->aux,*b=&w->rem;
    U negative;
    if(s->n<2) return simpleRoot(s);
    if(s->n!=2 || s->t->degree || s->t->r!=1 || s->t->n<=0) return 0;
    negative=s->t[1].n<0;
    a->n=b->n=1;
    a->t[0]=s->t[0]; b->t[0]=s->t[1];
    if(!multiply(w,a,a) || !multiply(w,b,b)) return 0;
    negate(b);
    if(!add(a,b) || !simpleRoot(a) || !a->n || a->t->r!=1) return 0;
    b->t[0]=s->t[0]; s->n=1;
    if(!add(s,a)) return 0;
    negate(a);
    if(!add(b,a)) return 0;
    scale(s->t,1,2); scale(b->t,1,2);
    if(desk->status || !simpleRoot(s) || !simpleRoot(b)) return 0;
    if(negative) negate(b);
    return add(s,b);
}
static U power(Work *w,Sum *a,Z n) {
    if(n>DEG || n< -DEG || (!n && !a->n)) return 0;
    w->aux=*a; constant(a,1);
    if(n<0) {
        w->rem=w->aux;
        if(!divide(w,a,&w->rem)) return 0;
        w->aux=*a; n=-n;
    } else if(n) *a=w->aux;
    while(n>1) { if(!multiply(w,a,&w->aux)) return 0; --n; }
    return 1;
}
static U apply(Work *w) {
    U op=w->op[--w->top];
    Sum *a,*b;
    if(!w->n) return 0;
    b=&w->stack[w->n-1];
    if(op==0xb0) { negate(b); return 1; }
    if(op==0xbc) return root(w,b);
    if(w->n<2) return 0;
    --w->n; a=b-1;
    if(op==0x82) return multiply(w,a,b);
    if(op==0x83) return divide(w,a,b);
    if(op==0xf0) {
        if(b->n && (b->n!=1 || b->t->degree || b->t->r!=1 || b->t->d!=1)) return 0;
        return power(w,a,b->n?b->t->n:0);
    }
    if(op==0x71) negate(b);
    return add(a,b);
}
static U prec(U t) {
    if(t==16 || t==0xbc) return 0;
    if(t==0xf0) return 4;
    if(t==0xb0) return 3;
    return t==0x82 || t==0x83?2:1;
}
static U push(Work *w,U t) {
    if(prec(t) && t!=0xb0)
        while(w->top && prec(w->op[w->top-1])>=prec(t)) if(!apply(w)) return 0;
    if(w->top==CAP) return 0;
    w->op[w->top++]=t;
    return 1;
}
static U digit(U t) { return t>='0' && t<='9'; }
static U parse(Work *w,Sum *dest,U *s,U len,U replace) {
    U i=0,need=1;
    w->top=w->n=0;
    while(i<len) {
        U t=s[i++];
        if(t==0xb0 && need) { if(!push(w,t)) return 0; }
        else if((t>='A' && t<='Z') || digit(t) || t==0x3a || t==16 || t==0xbc) {
            Sum *v;
            if(!need && !push(w,0x82)) return 0;
            if(t==16 || t==0xbc) { if(!push(w,t)) return 0; need=1; continue; }
            if(w->n==8) return 0;
            v=&w->stack[w->n++];
            if(digit(t) || t==0x3a) {
                Z x=0,d=1;
                U point=0,seen=0;
                --i;
                while(i<len && (digit(s[i]) || s[i]==0x3a)) {
                    if(s[i]==0x3a) {
                        if(point) return 0;
                        point=1;
                    } else {
                        x=plus(times(x,10),s[i]-'0');
                        if(point) d=times(d,10);
                        seen=1;
                    }
                    ++i;
                }
                if(!seen || desk->status) return 0;
                constant(v,x);
                if(x && d!=1) scale(v->t,1,d);
            } else if(t==replace) *v=w->arg;
            else { constant(v,1); v->t->degree=1; v->t->v[0]=t; }
            need=0;
        } else if(need) return 0;
        else if(t==17) {
            while(w->top && prec(w->op[w->top-1])) if(!apply(w)) return 0;
            if(!w->top) return 0;
            if(w->op[w->top-1]==16) --w->top;
            else if(!apply(w)) return 0;
        } else if(t==13) {
            if(!power(w,&w->stack[w->n-1],2)) return 0;
        } else if(t==0x70 || t==0x71 || t==0x82 || t==0x83 || t==0xf0) {
            if(!push(w,t)) return 0;
            need=1;
        } else return 0;
    }
    if(need) return 0;
    while(w->top) if(w->op[w->top-1]==16 || !apply(w)) return 0;
    if(w->n!=1 || desk->status) return 0;
    *dest=w->stack[0]; return 1;
}
static void show(Sum *s) {
    U i,j,k;
    if(!s->n) out('0');
    for(i=0;i<s->n;i++) {
        Term *t=s->t+i;
        if(i && t->n>0) out('+');
        if(!t->degree && t->r==1) { ratio(t->n,t->d); continue; }
        if(t->n<0) out('-');
        if(absz(t->n)!=1) num(absz(t->n));
        for(j=0;j<t->degree;j=k) {
            out(t->v[j]);
            for(k=j+1;k<t->degree && t->v[j]==t->v[k];k++);
            if(k>j+1) { out('^'); num(k-j); }
        }
        if(t->r!=1) { out(0x10); out('('); num(t->r); out(')'); }
        if(t->d!=1) { out('/'); num(t->d); }
    }
}
/* Long division in X. The divisor's leading coefficient may itself
 * be a sum of radicals. Each pass must lower the remaining degree. */
static U univariate(Sum *s) {
    U i,j;
    for(i=0;i<s->n;i++) for(j=0;j<s->t[i].degree;j++) if(s->t[i].v[j]!='X') return 0;
    return 1;
}
static void leading(Sum *dst,Sum *s) {
    U i=0;
    while(i<s->n && s->t[i].degree==s->t->degree) {
        dst->t[i]=s->t[i]; dst->t[i].degree=0; ++i;
    }
    dst->n=i;
}
static U quotient(Work *w,Sum *a,Sum *b) {
    Sum *x=w->stack,*y=x+1;
    U d,i,j;
    if(!b->n || !univariate(a) || !univariate(b)) return 0;
    w->rem.n=0;
    while(a->n && (d=a->t->degree)>=b->t->degree) {
        leading(x,a); leading(y,b);
        if(!divide(w,x,y)) return 0;
        for(i=0;i<x->n;i++) {
            x->t[i].degree=d-b->t->degree;
            for(j=0;j<x->t[i].degree;j++) x->t[i].v[j]='X';
        }
        if(!add(&w->rem,x) || !multiply(w,x,b)) return 0;
        negate(x);
        if(!add(a,x) || (a->n && a->t->degree>=d)) return 0;
    }
    show(&w->rem); text(" R "); show(a); return 1;
}
/* Form roots in the same coefficient field. Discriminants outside
 * the supported square-root domain stay unevaluated. */
static U roots(Work *w,Sum *p,U factor) {
    Sum *c=w->stack,*b=c+1,*a=b+1,*d=a+1,*x=d+1,*y=x+1,*den=y+1;
    U i;
    if(!univariate(p) || !p->n || !p->t->degree || p->t->degree>2) return 0;
    a->n=b->n=c->n=0;
    for(i=0;i<p->n;i++) {
        Term t;
        U k;
        t=p->t[i]; k=t.degree; t.degree=0;
        if(!collect(c+k,&t)) return 0;
    }
    if(!a->n) {
        if(factor) return 0;
        negate(c);
        if(!divide(w,c,b)) return 0;
        text("X="); show(c); return 1;
    }
    *d=*b;
    if(!multiply(w,d,b) || !multiply(w,c,a)) return 0;
    for(i=0;i<c->n;i++) scale(c->t+i,-4,1);
    if(!add(d,c) || !root(w,d)) return 0;
    negate(b); *x=*y=*b;
    if(!add(x,d)) return 0;
    negate(d);
    if(!add(y,d)) return 0;
    for(i=0;i<a->n;i++) scale(a->t+i,2,1);
    *den=*a;
    if(!divide(w,x,den)) return 0;
    *den=*a;
    if(!divide(w,y,den)) return 0;
    if(factor) {
        for(i=0;i<a->n;i++) scale(a->t+i,1,2);
        if(a->n!=1 || a->t->n!=1 || a->t->r!=1 || a->t->d!=1) {
            out('('); show(a); out(')');
        }
        for(i=0;i<2;i++) {
            Sum *z=i?y:x;
            negate(z);
            text("(X");
            if(z->n) { if(z->t->n>0) out('+'); show(z); }
            out(')');
        }
    } else {
        text("X="); show(x);
        if(d->n) { out(','); show(y); }
    }
    return 1;
}
#include "partials.h"
static U command(Work *w) {
    U *s=desk->edit.t,n=desk->edit.n,k=0,op=desk->command,replace=0;
    Sum *p=&w->q;
    if(!n || n>CAP) return 0;
    while(k<n && s[k]!=0x2b) ++k;
    if(op==7 || op==8 || op==12) return partials(w,s,n,k,op);
    if(op==6) {
        if(!desk->book.fn.n || !parse(w,&w->arg,s,n,0)) return 0;
        s=desk->book.fn.t; k=desk->book.fn.n; replace='X';
    } else if(op==4 || op==3) {
        if(k==n) return 0;
        if(op==4) replace='X';
        if(op==4 && k+3<n && s[k+2]==0x2b && s[k+1]>='A' && s[k+1]<='Z') {
            replace=s[k+1];
            if(!parse(w,&w->arg,s+k+3,n-k-3,0)) return 0;
        } else if(!parse(w,&w->arg,s+k+1,n-k-1,0)) return 0;
    } else if(k<n) return 0;
    if(!parse(w,p,s,k,replace)) return 0;
    if(op==1 || op==2) return roots(w,p,op==1);
    if(op==3) return quotient(w,p,&w->arg);
    if(op==5) { desk->book.fn=desk->edit; text("F(X)="); }
    else if(op!=0 && op!=4 && op!=6) return 0;
    show(p);
    return 1;
}
#ifdef __SDCC
#include "analysis.h"
#include "curve.h"
#include "compile.h"
#endif
U entry(void *scratch) {
    desk->length=desk->split=desk->status=0;
#ifdef __SDCC
    if(desk->command>=0x90 && desk->command<=0x9f) scratch=(void*)(*(unsigned*)0x9824-1692);
    if(desk->command==0x90 || desk->command==0x9f) return linkElementary(scratch);
    if(desk->command==0x9e) return compileCurve(scratch);
    if(desk->command>0x90 && desk->command<=0x9b) {
        U op=desk->command-0x90;
        if(op==2 && !loadCurve(desk->age,&desk->book.fn)) return 0;
        return loadCurve(desk->cursor,&desk->edit) && exactGraph(scratch,op) && !desk->status;
    }
#endif
    if(command(scratch) && !desk->status) return 1;
    desk->length=0; return 0;
}
