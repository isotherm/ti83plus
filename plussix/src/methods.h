/* Coefficients of P(a+u). Shifting back after truncation gives the
 * polynomial in X at a nonzero Taylor center without numerical sampling. */
static void shiftAt(Poly *p,Z a) {
    U i,j,d=deg(p);
    for(i=d;i;i--) for(j=i-1;j<d;j++)
        p->c[j]=plus(p->c[j],times(a,p->c[j+1]));
}
static U taylorAt(Arena *w,U *s,U k,U n) {
    Z a=0,f=1;
    U i,m;
    if(k+4>n || s[k+1]!='X' || s[k+2]!=0x2b || !digit(s[k+3])) return 0;
    m=s[k+3]-'0';
    if(m>6) return 0;
    if(k+4<n && (s[k+4]!=0x2b || !constant(w,s+k+5,n-k-5,&a))) return 0;
    if(a) {
        if(!parse(w,&w->p,s,k)) return 0;
        shiftAt(&w->p,a);
        for(i=m+1;i<=DEG;i++) w->p.c[i]=0;
        shiftAt(&w->p,-a);
        printPoly(&w->p); return 1;
    }
    if(k==3 && s[0]==0xbf && s[1]=='X' && s[2]==17) {
        for(i=0;i<=m;i++) { if(i) f*=i; term(1,f,i,!i); }
    } else if(k==5 && s[0]==0xbe && s[1]=='1' && s[2]==0x70 && s[3]=='X' && s[4]==17) {
        for(i=1;i<=m;i++) term(i&1?1:-1,i,i,i==1);
        if(!m) out('0');
    } else return 0;
    return 1;
}
static void fun(U t,Poly *p) {
    text(t==0xc2?"sin(":t==0xc4?"cos(":"e^(");
    printPoly(p); out(')');
}
static void factorP(Poly *p) {
    U d=deg(p),wrap=d && (p->c[0] || d>1);
    if(!d && absz(p->c[0])==1) { if(p->c[0]<0) out('-'); return; }
    if(wrap) out('(');
    printPoly(p);
    if(wrap) out(')');
}
static U productRule(Arena *w,U t) {
    Poly *p=&w->p,*q=&w->q;
    w->tmp=*p; diff(&w->tmp);
    if(deg(&w->tmp) || w->tmp.c[0]) {
        factorP(&w->tmp); fun(t,q);
    }
    w->r=*q; diff(&w->r);
    if(!multiply(w,p,&w->r)) return 0;
    if(t==0xc4) { U i; for(i=0;i<=DEG;i++) p->c[i]=-p->c[i]; }
    if(deg(p) || p->c[0]) {
        if(desk->length && (p->c[deg(p)]>0 || deg(p)>1 || (deg(p) && p->c[0]))) out('+');
        factorP(p); fun(t==0xc2?0xc4:t==0xc4?0xc2:t,q);
    }
    if(!desk->length) out('0');
    return 1;
}
/* Integrate P(X)f(Q(X)) by matching P=c Q'. Otherwise integrate
 * polynomial times sin(X), cos(X) or exp(X) by repeated parts. */
static U substitution(Arena *w,U t) {
    Poly *p=&w->p,*q=&w->q,*r=&w->r;
    Z a,b;
    U i;
    *r=*q; diff(r);
    if(!deg(r) && !r->c[0]) return 0;
    b=r->c[deg(r)]; a=p->c[deg(r)];
    for(i=0;i<=DEG;i++) if(times(p->c[i],b)!=times(r->c[i],a)) break;
    if(i>DEG) {
        Z g=gcd(a,b);
        a/=g; b/=g;
        if(b<0) { b=-b; a=-a; }
        if(t==0xc2) a=-a;
        if(!a) { text("0+C"); return 1; }
        if(a<0) out('-');
        if(absz(a)!=1) num(absz(a));
        fun(t==0xc2?0xc4:t==0xc4?0xc2:t,q);
        if(b!=1) { out('/'); num(b); }
    } else {
        I sign=1;
        if(deg(q)!=1 || q->c[1]!=1) return 0;
        do {
            if(t==0xc2) sign=-sign;
            if(t!=0xbf) t=t==0xc2?0xc4:0xc2;
            if(sign<0) out('-'); else if(desk->length) out('+');
            out('('); printPoly(p); out(')'); fun(t,q);
            sign=-sign;
            diff(p);
        } while(deg(p) || p->c[0]);
    }
    text("+C"); return 1;
}
static U functionRule(Arena *w,U *s,U k,U n,U op) {
    U i,t,j;
    Z order=1,c=1;
    for(i=0;i<k;i++) if(s[i]==0xc2 || s[i]==0xc4 || s[i]==0xbf) break;
    if(i==k || s[k-1]!=17) return 0;
    t=s[i]; j=i;
    if(i && s[i-1]==0x82) --j;
    if(i && !parse(w,&w->p,s,j)) return 0;
    if(!i) { clear(&w->p); w->p.c[0]=1; }
    if(!parse(w,&w->q,s+i+1,k-i-2)) return 0;
    if(op==8) {
        if(k<n && (k+2!=n || s[k+1]!='X')) return 0;
        if(i && s[0]=='X' && j==1 && t!=0xbf && deg(&w->q)==1 &&
           w->q.c[1]==1 && !w->q.c[0]) return 0;
        return substitution(w,t);
    }
    if(k<n && (!parse(w,&w->r,s+k+1,n-k-1) || deg(&w->r))) return 0;
    if(k<n) order=w->r.c[0];
    if(order<1 || order>9) return 0;
    if(order==1) return productRule(w,t);
    if(i || deg(&w->q)!=1) return 0;
    while(order--) {
        c=times(c,w->q.c[1]);
        if(t==0xc4) c=-c;
        if(t!=0xbf) t=t==0xc2?0xc4:0xc2;
    }
    if(c<0) out('-');
    if(absz(c)!=1) num(absz(c));
    fun(t,&w->q);
    return 1;
}
#include "quotients.h"
#include "endpoints.h"
static U methods(Arena *w,U *s,U n,U op) {
    U k=find(s,n,0x2b);
    if(!k) return 0;
    if((op==8 || op==9) && endpoints(s,k,n,op)) return 1;
    if(op==10 && k+2==n && s[k+1]=='0' && k>=5 && s[0]==0xc2 &&
       s[k-3]==17 && s[k-2]==0x83 && s[k-1]=='X' &&
       parse(w,&w->p,s+1,k-4) && !w->p.c[0]) {
        num(w->p.c[1]); return 1;
    }
    if((op==7 || op==8 || op==10) && rational(w,s,k,n,op)) return 1;
    if(op==11) return taylorAt(w,s,k,n);
    if(op==7 || op==8) return functionRule(w,s,k,n,op);
    return 0;
}
