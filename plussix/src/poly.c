/* Exact one-variable polynomial engine. All mutable algebra scratch lives
 * in the caller's FPS reservation. No recursion on the Z80 hardware stack. */
#include "desk.h"
#ifdef __SDCC
__at (0x98a0) Desk activeDesk;
#endif
typedef short Z;
#define DEG 6
#define BOUND 30000
typedef struct { Z c[DEG+1]; } Poly;
typedef struct {
    Poly v[12],tmp,p,q,r;
    U op[CAP],top,n;
} Arena;
typedef char fits_arena[sizeof(Arena)<=360?1:-1];
#include "checked.h"
static void clear(Poly *p) {
    U i=DEG+1; while(i) p->c[--i]=0;
}
static U deg(const Poly *p) {
    U n=DEG; while(n && !p->c[n]) --n;
    return n;
}
static void printPoly(Poly *p) {
    U i=DEG+1,start=desk->length;
    while(i) {
        Z a=p->c[--i];
        if(!a) continue;
        if(a<0) { out('-'); a=-a; }
        else if(desk->length!=start) out('+');
        if(!i || a!=1) num(a);
        if(i) { out('X'); if(i>1) { out('^'); num(i); } }
    }
    if(start==desk->length) out('0');
}
static U multiply(Arena *w,Poly *a,const Poly *b) {
    U i,j,m=deg(a),n=deg(b);
    if(m+n>DEG) return 0;
    clear(&w->tmp);
    for(i=0;i<=m;i++) if(a->c[i])
        for(j=0;j<=n;j++) if(b->c[j])
            w->tmp.c[i+j]=plus(w->tmp.c[i+j],times(a->c[i],b->c[j]));
    *a=w->tmp;
    return !desk->status;
}
static U power(Arena *w,Poly *a,Z e) {
    if(e<0 || e>DEG || (!e && !deg(a) && !a->c[0])) return 0;
    if(!e) { clear(a); a->c[0]=1; return 1; }
    if(e==1) return 1;
    w->r=*a;
    while(--e) if(!multiply(w,a,&w->r)) return 0;
    return 1;
}
static U apply(Arena *w) {
    U op=w->op[--w->top],i;
    Poly *a,*b;
    if(!w->n) return 0;
    b=&w->v[w->n-1];
    if(op==0xb0) {
        for(i=0;i<=DEG;i++) b->c[i]=-b->c[i];
        return 1;
    }
    if(w->n<2) return 0;
    --w->n; a=b-1;
    if(op==0xf0) return !deg(b) && power(w,a,b->c[0]);
    if(op==0x82) return multiply(w,a,b);
    for(i=0;i<=DEG;i++) a->c[i]=plus(a->c[i],op==0x70?b->c[i]:-b->c[i]);
    return !desk->status;
}
static U prec(U op) {
    if(op==16) return 0;
    if(op==0xf0) return 4;
    if(op==0xb0) return 3;
    return op==0x82 ? 2 : 1;
}
static U push(Arena *w,U op) {
    if(op!=16 && op!=0xb0)
        while(w->top && prec(w->op[w->top-1])>=prec(op)) if(!apply(w)) return 0;
    if(w->top==CAP) return 0;
    w->op[w->top++]=op;
    return 1;
}
static U digit(U t) { return t>='0' && t<='9'; }
static U parse(Arena *w,Poly *dest,const U *s,U len) {
    U i=0,need=1;
    w->n=w->top=0;
    while(i<len) {
        U t=s[i++];
        if(t==0xb0 && need) { if(!push(w,t)) return 0; }
        else if(t=='X' || digit(t) || t==16) {
            Poly *v;
            if(!need && !push(w,0x82)) return 0;
            if(t==16) { if(!push(w,t)) return 0; need=1; continue; }
            if(w->n>=12) return 0;
            v=&w->v[w->n++]; clear(v);
            if(t=='X') v->c[1]=1;
            else {
                Z x=t-'0';
                while(i<len && digit(s[i])) x=plus(times(x,10),s[i++]-'0');
                v->c[0]=x;
            }
            need=0;
        } else if(need) return 0;
        else if(t==17) {
            while(w->top && w->op[w->top-1]!=16) if(!apply(w)) return 0;
            if(!w->top) return 0;
            --w->top;
        } else if(t==13 || t==15) {
            if(!power(w,&w->v[w->n-1],t==13?2:3)) return 0;
        } else if(t==0x70 || t==0x71 || t==0x82 || t==0xf0) {
            if(!push(w,t)) return 0;
            need=1;
        } else return 0;
    }
    if(need) return 0;
    while(w->top) if(w->op[w->top-1]==16 || !apply(w)) return 0;
    if(w->n!=1 || desk->status) return 0;
    *dest=w->v[0]; return 1;
}
static Z value(Poly *p,Z x) {
    U i=deg(p); Z v=p->c[i];
    while(i) v=plus(times(v,x),p->c[--i]);
    return v;
}
/* Nonzero numerator and divisor. Zero signals a nonintegral result.
 * SDCC 4.2 leaves the remainder magnitude in HL alongside DE. */
#ifdef __SDCC
static Z exactQuotient(Z a,Z b) __naked {
    a; b;
    __asm
        ld a,d
        or a
        jr nz,quot_other
        dec e
        jr nz,quot_restore
        ex de,hl
        ret
quot_restore:
        inc e
quot_other:
        call __divsint
        ld a,h
        or l
        ret z
        ld de,#0
        ret
    __endasm;
}
#else
static Z exactQuotient(Z a,Z b) { return a%b ? 0 : a/b; }
#endif
static U divide(Arena *w) {
    U d=deg(&w->q),n,i;
    Z b=w->q.c[d];
    if(!b) return 0;
    clear(&w->r);
    while((n=deg(&w->p))>=d && w->p.c[n]) {
        Z a=exactQuotient(w->p.c[n],b);
        if(!a) return 0;
        n-=d; w->r.c[n]=a;
        w->p.c[n+d]=0; /* Exact leading term cancels. */
        for(i=0;i<d;i++) w->p.c[n+i]=plus(w->p.c[n+i],-times(a,w->q.c[i]));
        if(desk->status) return 0;
    }
    printPoly(&w->r); text(" R "); printPoly(&w->p);
    return 1;
}
static void radical(Z x) {
    Z a;
    U imag=x<0;
    if(imag) x=-x;
    if(!x) { out('0'); return; }
    a=squareFactors(&x);
    if(a!=1 || (x==1 && !imag)) num(a);
    if(imag) out('i');
    if(x!=1) { out(0x10); out('('); num(x); out(')'); }
}
static U solve(Poly *p) {
    Z a=p->c[2],b=p->c[1],c=p->c[0],d,s=0,square=0;
    if(deg(p)>2 || !deg(p)) return 0;
    text("X=");
    if(!a) { ratio(-c,b); return 1; }
    d=plus(times(b,b),-times(times(4,a),c));
    while(square<absz(d)) { square+=2*s+1; ++s; }
    if(d>0 && square!=d) return 0; /* Reduce real roots in the surd bank. */
    if(d<0 && square==-d) {
        Z q=times(2,a);
        if(!q) return 0;
        if(b) ratio(-b,q);
        text("+/-");
        if(s!=absz(q)) ratio(s,absz(q));
        out('i'); return 1;
    }
    if(square==d) {
        ratio(plus(-b,s),times(2,a));
        if(s) { out(','); ratio(plus(-b,-s),times(2,a)); }
    } else {
        out('('); num(-b); text("+/-"); radical(d); text(")/("); num(times(2,a)); out(')');
    }
    return 1;
}
#include "calculus.h"
#include "advanced.h"
/* Extract content and bounded integer roots by synthetic division. */
static U factor(Arena *w,Poly *p) {
    Z g=0,x;
    U i,d=deg(p);
    if(!d) return 0;
    for(i=0;i<=d && g!=1;i++) g=gcd(g,p->c[i]);
    if(p->c[d]<0) g=-g;
    if(g!=1) {
        num(g);
        for(i=0;i<=d;i++) p->c[i]/=g;
    }
    for(i=1;i<=12 && d;i++) {
        if(p->c[d]%i) continue;
        for(x=-24;x<=24 && d;x++) {
            if((x && p->c[0]%x) || gcd(x,i)!=1) continue;
            if(!linearFactor(p,&w->tmp,i,x)) { desk->status=0; continue; }
            out('('); if(i!=1) num(i); out('X');
            if(x) { if(x<0) out('+'); num(-x); }
            out(')');
            *p=w->tmp; --d; --x;
        }
    }
    if(d==2 && !desk->length) {
        Z disc=plus(times(p->c[1],p->c[1]),-times(times(4,p->c[0]),p->c[2]));
        if(!desk->status && disc>0) return 0;
        desk->status=0;
    }
    if(d) { out('('); printPoly(p); out(')'); }
    else if(p->c[0]!=1) num(p->c[0]);
    return 1;
}
static U command(Arena *w) {
    U *s=desk->edit.t,n=desk->edit.n,k=0,op=desk->command;
    Poly *p=&w->p;
    if(!n || n>CAP) return 0;
    if(op>=18 && op<=23) return advanced(w,s,n,op);
    if(op==24 || op==25) {
        U j;
        if(!parse(w,p,s,n)) return 0;
        for(j=1;j<=DEG;j+=2) p->c[j]=op==24?-p->c[j]:0;
        printPoly(p); return 1;
    }
    if(op>=13 && op<=17) {
        Z a,b;
        k=find(s,n,0x2b);
        if(!parse(w,p,s,k)) return 0;
        if(op<=14) {
            if(k<n) return 0;
            if(op==14) diff(p);
        } else {
            if(k==n || !constant(w,s+k+1,n-k-1,&a)) return 0;
            if(op==16) {
                U i,j;
                /* In-place Taylor shift, descending degree. */
                for(i=deg(p);i;i--)
                    for(j=i-1;j<deg(p);j++) p->c[j]=plus(p->c[j],times(a,p->c[j+1]));
            } else {
                b=value(p,a); diff(p);
                if(op==17) { num(value(p,a)); return 1; }
                b=plus(b,-times(a,value(p,a)));
                a=value(p,a); clear(p); p->c[0]=b; p->c[1]=a;
            }
        }
        printPoly(p); return 1;
    }
    if(op>=7) return calculus(w,s,n,op);
    while(k<n && s[k]!=0x2b) ++k;
    if(!op && s[0]==0xbc && n>1) {
        U j;
        for(j=1;j<n-1;j++) if(s[j]==17) return 0;
        if(s[n-1]==17) --n;
        if(!parse(w,p,s+1,n-1) || deg(p)) return 0;
        radical(p->c[0]); return 1;
    }
    if(!parse(w,p,s,k)) return 0;
    if(k<n && !parse(w,&w->q,s+k+1,n-k-1)) return 0;
    if(op==3 || op==4) {
        if(k==n) return 0;
        if(op==3) return divide(w);
        if(deg(&w->q)) return 0;
        num(value(p,w->q.c[0])); return 1;
    }
    if(k<n) return 0;
    switch(op) {
    case 0: printPoly(p); return 1;
    case 1: return factor(w,p);
    case 2: return solve(p);
    case 5: desk->book.fn=desk->edit; text("F(X)="); printPoly(p); return 1;
    case 6:
        if(deg(p) || !desk->book.fn.n || !parse(w,&w->q,desk->book.fn.t,desk->book.fn.n)) return 0;
        num(value(&w->q,p->c[0])); return 1;
    }
    return 0;
}
U symbolic(void *scratch) {
    Arena *w=scratch;
    desk->length=desk->split=desk->status=0;
    if(command(w) && !desk->status) return 1;
    desk->length=0; return 0;
}
