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
static U digit(U t) { return t>='0' && t<='9'; }
#if defined(CALC_BANK) && defined(__SDCC)
/* The shared parser owns v, tmp, r and op during parsing. Use the
 * first bytes of its empty operator stack as the request descriptor. */
static U kernel(Arena *w) __naked {
    w;
    __asm
        ex de,hl
        ld a,#2
        jp 0x9872
    __endasm;
}
static U parse(Arena *w,Poly *dest,const U *s,U len) {
    *(Poly**)w->op=dest;
    *(const U**)(w->op+2)=s;
    w->op[4]=len;
    return kernel(w);
}
static U multiply(Arena *w,Poly *a,const Poly *b) {
    *(Poly**)w->op=a;
    *(const Poly**)(w->op+2)=b;
    w->op[4]=255;
    return kernel(w);
}
#else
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
#endif
static Z value(Poly *p,Z x) {
    U i=deg(p); Z v=p->c[i];
    while(i) v=plus(times(v,x),p->c[--i]);
    return v;
}
