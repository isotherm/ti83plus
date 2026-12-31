/* Logical page 6. All parser calls borrow the existing polynomial
 * bank and return before we repurpose its 360-byte workspace. */
#ifdef __SDCC
#define CALC_BANK
#include "polynomial.h"
#endif
#include "systems.h"
#include "operands.h"

static U parsePart(Arena *w,Poly *p,U *s,U n) {
    U saved=desk->command,ok;
    desk->command=7;
    ok=parse(w,p,s,n);
    desk->command=saved;
    return ok;
}
static U arguments(Arena *w,Rat *v,U *s,U n) {
    U count=0,i,k;
    while(n && count<20) {
        Z a,b=1;
        for(i=0;i<n && s[i]!=0x2b;i++);
        for(k=0;k<i && s[k]!=0x83;k++);
        if(!k || i+1==n || !parsePart(w,&w->p,s,k) || deg(&w->p)) return 0;
        a=w->p.c[0];
        if(k<i) {
            /* A slash must separate two whole factors. Never turn
             * 1+2/3 into (1+2)/3, or 1/2+3 into 1/(2+3). */
            U j,depth=0;
            for(j=0;j<i;j++) {
                if(s[j]==16) ++depth;
                if(s[j]==17 && depth) --depth;
                if(!depth && (s[j]==0x70 || s[j]==0x71 ||
                   (j>k && (s[j]==0x82 || (j>k+1 && s[j]==16))))) return 0;
            }
            if(!parsePart(w,&w->p,s+k+1,i-k-1) || deg(&w->p)) return 0;
            b=w->p.c[0];
        }
        if(!b) return 0;
        set(v+count++,a,b);
        if(i==n) return count;
        s+=i+1; n-=i+1;
    }
    return 0;
}
static void exponential(Z a) {
    if(!a) return;
    text("e^(");
    if(a==-1) out('-'); else if(a!=1) num(a);
    text("X)");
}
static void coef(Z a,Z b) {
    out('('); ratio(a,b); out(')');
}
/* Three arguments give y'=ay+b. Four give y''=ay'+by, with
 * initial values y(0), y'(0). Use exact characteristic roots only. */
static U ode(Arena *w,Rat *v,U count) {
    Z a,b,c,d,x,y,h;
    U i;
    if(count!=3 && count!=4) return 0;
    for(i=0;i<count;i++) if(v[i].d!=1) return 0;
    a=v[0].n; b=v[1].n; c=v[2].n;
    text("Y=");
    if(count==3) {
        if(!a) {
            clear(&w->p); w->p.c[0]=c; w->p.c[1]=b;
            printPoly(&w->p); return 1;
        }
        x=plus(times(a,c),b);
        if(!x) { num(c); return 1; }
        coef(x,a); exponential(a);
        if(b) { out('+'); coef(-b,a); }
        return 1;
    }
    d=v[3].n;
    h=plus(times(a,a),times(4,b));
    for(x=0;x*x<absz(h);x++);
    if(x*x!=absz(h) || (x-a)%2) return 0;
    if(h>0) {
        y=(a-x)/2;
        coef(plus(d,-times(y,c)),x); exponential((a+x)/2);
        out('+'); coef(plus(times((a+x)/2,c),-d),x); exponential(y);
    } else {
        a/=2; x/=2;
        y=plus(d,-times(a,c));
        exponential(a);
        if(!x) {
            clear(&w->p); w->p.c[0]=c; w->p.c[1]=y;
            out('('); printPoly(&w->p); out(')');
        } else {
            out('(');
            if(c) {
                if(c!=1) num(c);
                text("cos("); if(x!=1) num(x); text("X)");
            }
            if(y) {
                if(c) out('+');
                if(y!=x) coef(y,x);
                text("sin("); if(x!=1) num(x); text("X)");
            }
            if(!c && !y) out('0');
            out(')');
        }
    }
    return 1;
}
#include "extra_integrals.h"
static U dispatch(Arena *w) {
    U op=desk->command,n=desk->edit.n,*s=desk->edit.t,count;
    Rat *v=(Rat*)desk->equation;
    if(op==8) return integrateMore(w,s,n);
    if(op<18) return 0;
    for(count=0;count<n;count++) {
        if(s[count]==6) return matrixCommand(w,s,n,op);
        if(s[count]==0x2c && (op==21 || op==22)) {
            U i=0;
            while(i<n && s[i]!=0x2b) ++i;
            return i<n && rectangular(s,i,v) && rectangular(s+i+1,n-i-1,v+2)
                && gaussian(v,op);
        }
    }
    count=arguments(w,v,s,n);
    if(!count || desk->status) return 0;
    if(op<=20) return eliminate((Rat*)w,v,count,op);
    if(op==23) return ode(w,v,count);
    return count==4 && gaussian(v,op);
}
#ifdef __SDCC
#include "equation_slot.h"
U entry(void *scratch) {
    if(!scratch) return graphSlot();
    desk->length=desk->status=desk->split=0;
    if(dispatch(scratch) && !desk->status) return 1;
    desk->length=0;
    return 0;
}
#endif
