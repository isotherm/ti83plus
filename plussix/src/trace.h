/* TI's TRACE cursor usually supplies a decimal. Keep its significant
 * digits in packed BCD and use Horner evaluation on the same polynomial
 * as the integer path. Reuse the parser's now dead value stack. */
typedef struct { U neg,ex,m[7]; } TraceReal;
typedef struct { TraceReal x,slope,intercept; } TraceWork;
typedef char trace_fits[sizeof(TraceWork)<=sizeof(((Arena*)0)->v)?1:-1];

static void traceMul(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x4084
        pop ix
        ret
    __endasm;
}
static void traceSub(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x406f
        pop ix
        ret
    __endasm;
}
static void traceAdd(Z a) __naked {
    a;
    __asm
        push ix
        push hl
        bit 7,h
        jr z,trace_positive
        xor a
        sub l
        ld l,a
        sbc a,a
        sub h
        ld h,a
trace_positive:
        rst 0x28
        .dw 0x4792
        pop hl
        bit 7,h
        jr z,trace_plus
        ld hl,#0x8483
        set 7,(hl)
trace_plus:
        rst 0x28
        .dw 0x4072
        pop ix
        ret
    __endasm;
}
#define REAL1 (*(volatile TraceReal*)0x8478)
#define REAL2 (*(volatile TraceReal*)0x8483)
static void horner(Poly *p,TraceReal *x) {
    U i=deg(p);
    REAL1.neg=REAL1.ex=0;
    for(U j=0;j<7;j++) REAL1.m[j]=0;
    for(;;) {
        if(p->c[i]) traceAdd(p->c[i]);
        if(!i--) return;
        REAL2=*x;
        traceMul();
    }
}
static U traceNumber(TraceReal *r,const U *s,U n) {
    U i,d=0,dot=0;
    I e=-1;
    r->neg=0;
    if(n && *s==0xb0) { r->neg=128; ++s; --n; }
    for(i=0;i<7;i++) r->m[i]=0;
    for(i=0;i<n;i++) {
        U c=s[i];
        if(c==0x3a && !dot) { dot=1; continue; }
        if(!digit(c)) return 0;
        if(!dot) ++e;
        c-='0';
        if(!c && !d) { --e; continue; }
        if(d>=14) return 0;
        r->m[d/2]|=d&1?c:c<<4;
        ++d;
    }
    if(!dot || !d || e< -12 || e>4) return 0;
    r->ex=128+e;
    return 1;
}
static void tracePrint(TraceReal *r) {
    I i,e;
    U end;
    if(!r->m[0]) { out('0'); return; }
    if(r->neg&128) out('-');
    e=r->ex-128;
    if(e< -24 || e>24) { desk->status=1; return; }
    if(e<0) out('0');
    end=desk->length;
    for(i=e<0?e+1:0;i<14 || i<=e;i++) {
        U c=0;
        if(i==e+1) out('.');
        if(i>=0 && i<14) {
            c=r->m[i/2];
            c=i&1?c&15:c>>4;
        }
        out('0'+c);
        if(c || i<=e) end=desk->length;
    }
    desk->length=end;
}
static U decimalPoint(Arena *w,const U *s,U n,U scale,U tangent) {
    TraceWork *v=(TraceWork*)w->v;
    Poly *p=&w->p;
    if(!traceNumber(&v->x,s,n)) return 0;
    if(tangent) { horner(p,&v->x); v->intercept=REAL1; }
    diff(p);
    if(desk->status) return 0;
    horner(p,&v->x);
    v->slope=REAL1;
    if(!tangent) tracePrint(&v->slope);
    else {
        REAL2=v->x;
        traceMul();
        REAL2=v->intercept;
        traceSub();
        v->intercept=REAL1;
        v->intercept.neg^=128;
        if(v->slope.m[0]) {
            U start=desk->length;
            tracePrint(&v->slope);
            if(desk->length==start+1+(v->slope.neg>>7) &&
               desk->answer[desk->length-1]=='1') --desk->length;
            out('X');
        }
        if(v->intercept.m[0] || !v->slope.m[0]) {
            if(v->slope.m[0] && !(v->intercept.neg&128)) out('+');
            tracePrint(&v->intercept);
        }
    }
    if(scale) out(')');
    return 1;
}
