/* Same evaluator on the host and Z80. No globals, heap, recursion or floats.
 * Magnitudes are little-endian packed BCD. n=0 is the unique zero. */
typedef unsigned char U;
typedef signed char I;
#define DIGITS 100
#define VALUES 10
#define OPS 32
#define INPUT 128
#define LIMIT 1692
#define WIDTH 15
#define OUTPUT 105
typedef struct { U n, d[DIGITS/2]; } Big;
typedef struct { Big num, den; U neg; I pi, e; } Rat;
typedef struct {
    U mode, len;
    const U *input;
    U store, real[9], pos, split;
    U buf[OUTPUT+1];
    U count, top, ops[OPS], budget;
    Big q, r;

    Rat vals[VALUES], base;
    Big x, y, z, gcdA, gcdB;
} Work;
typedef char check_size[sizeof(Work)<=LIMIT ? 1 : -1];

static U get(const Big *a,U i) {
    U t=a->d[i>>1];
    return i&1 ? t>>4 : t&15;
}
static void set(Big *a,U i,U digit) {
    U *p=a->d+(i>>1);
    if (i&1) *p=(*p&15)|(digit<<4);
    else *p=(*p&240)|digit;
}
static void small(Big *a, U n) {
    a->n = n ? 1 : 0;
    a->d[0] = n;
}
static U one(const Big *a) { return a->n==1 && get(a,0)==1; }
#ifdef __SDCC
#include "packed.h"
#else
static void copy(Big *to, const Big *a) {
    U i = ((to->n = a->n)+1)/2;
    while (i) { --i; to->d[i] = a->d[i]; }
}
static void trim(Big *a) {
    while (a->n && !get(a,a->n-1)) --a->n;
}
static I cmp(const Big *a, const Big *b) {
    U n = a->n;
    if (n!=b->n) return (I)(n-b->n);
    while (n) {
        U x,y;
        --n; x=get(a,n); y=get(b,n);
        if (x!=y) return (I)(x-y);
    }
    return 0;
}
/* Append to the low end, a = 10*a + d. */
static U digit(Big *a, U d) {
    U n = a->n;
    if (!n && !d) return 1;
    if (n==DIGITS) return 0;
    {
        U i;
        for (i=0;i<=(n>>1);i++) {
            U x=a->d[i];
            a->d[i]=(x<<4)|d;
            d=x>>4;
        }
    }
    ++a->n;
    return 1;
}
static U add(Big *a, const Big *b) {
    U i=0, carry=0;
    while (i<b->n || carry) {
        if (i==DIGITS) return 0;
        if (i<a->n) carry+=get(a,i);
        else ++a->n;
        if (i<b->n) carry+=get(b,i);
        set(a,i++,carry>=10 ? carry-10 : carry);
        carry = carry>=10;
    }
    return 1;
}
/* a >= b */
static void sub(Big *a, const Big *b) {
    U i=0, borrow=0;
    while (i<b->n || borrow) {
        I d = get(a,i)-borrow;
        if (i<b->n) d-=get(b,i);
        borrow = d<0;
        set(a,i++,borrow ? d+10 : d);
    }
    trim(a);
}
#endif
#ifdef __SDCC
#include "multiply.h"
#endif
static U mul(Big *out, const Big *a, const Big *b) {
#ifndef __SDCC
    U i,j,n;
#endif
    if (!a->n || !b->n) { out->n=0; return 1; }
    if (one(a)) { copy(out,b); return 1; }
    if (one(b)) { copy(out,a); return 1; }
#ifdef __SDCC
    if (a->n+b->n>DIGITS+1) return 0;
    if (a->n<b->n) { const Big *t=a; a=b; b=t; }
    {
        U p[51];
        qs(p,a->d,b->d,a->n,b->n);
        return finishQS(out,p,a->n+b->n);
    }
#else
    n=a->n+b->n;
    if (n>DIGITS+1) return 0;
    if (n>DIGITS) n=DIGITS;
    out->n=n;
    for (i=0;i<(n+1)/2;++i) out->d[i]=0;
    for (i=0;i<a->n;++i) {
        U k=i, c=0;
        for (j=0;j<b->n;++j) {
            U t=c+get(out,k)+get(a,i)*get(b,j);
            c=0;
            while (t>=10) { t-=10; ++c; }
            set(out,k++,t);
        }
        if (c) {
            if (k==DIGITS) return 0;
            set(out,k,c);
        }
    }
    trim(out);
    return 1;
#endif
}
/* Long division by a nonzero magnitude. Each step takes <=9 subtractions. */
static void divide(Work *w, const Big *a, const Big *b) {
    U i=a->n;
    if (i<=b->n) {
        U d=0;
        copy(&w->r,a);
        while (cmp(&w->r,b)>=0) { sub(&w->r,b); ++d; }
        small(&w->q,d);
        return;
    }
    /* Seed with the largest whole-byte prefix strictly shorter than b.
     * No quotient digit can be nonzero there, including during Euclid. */
    U j=0;
    i=i<b->n ? 0 : (i-b->n+2)&~1;
    if (i>a->n) i=a->n;
    w->r.n=a->n-i;
    while (j<(w->r.n+1)/2) { w->r.d[j]=a->d[i/2+j]; ++j; }
    w->q.n=i;
    if (i) w->q.d[(i-1)/2]=0;
    while (i) {
        U d=0;
        digit(&w->r,get(a,--i));
        while (cmp(&w->r,b)>=0) { sub(&w->r,b); ++d; }
        set(&w->q,i,d);
    }
    while (w->q.n && !get(&w->q,w->q.n-1)) --w->q.n;
}
static void unit(Rat *v) {
    small(&v->num,1); small(&v->den,1);
    v->neg=v->pi=v->e=0;
}
static U reduce(Work *w, Rat *v) {
    Big *a=&w->gcdA, *b=&w->gcdB;
    if (!v->den.n) return 0;
    if (!v->num.n) { unit(v); v->num.n=0; return 1; }
    if (one(&v->den) || one(&v->num)) return 1;
    copy(a,&v->num); copy(b,&v->den);
    while (b->n) {
        Big *swap;
        if (one(b)) return 1;
        if (!w->budget) return 0;
        --w->budget;
        /* Same digit count bounds the quotient by nine. No quotient
         * storage, seed, digit shifts or remainder copy needed here. */
        if (a->n<=b->n) {
            while (cmp(a,b)>=0) sub(a,b);
        } else {
            divide(w,a,b);
            copy(a,&w->r);
        }
        swap=a; a=b; b=swap;
    }
    divide(w,&v->num,a); copy(&v->num,&w->q);
    divide(w,&v->den,a); copy(&v->den,&w->q);
    return 1;
}
static void invert(Work *w, Rat *v) {
    copy(&w->x,&v->num); copy(&v->num,&v->den); copy(&v->den,&w->x);
    v->pi=-v->pi; v->e=-v->e;
}
static U product(Work *w, Rat *a, Rat *b) {
    int p=a->pi+b->pi, e=a->e+b->e;
    if (p < -99 || p>99 || e < -99 || e>99) return 0;
    if (!mul(&w->x,&a->num,&b->num) || !mul(&w->y,&a->den,&b->den)) return 0;
    copy(&a->num,&w->x); copy(&a->den,&w->y);
    a->neg^=b->neg; a->pi=p; a->e=e;
    return 1;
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
enum { PLUS=0x70, MINUS=0x71, TIMES=0x82, OVER=0x83, POW=0xf0,
       NEG=0xb0, LP=0x10, RP=0x11, PI=0xac, EXP=0xbf };
static U apply(Work *w) {
    U op=w->ops[--w->top];
    Rat *a, *b;
    if (!w->count) return 0;
    b=&w->vals[w->count-1];
    if (op==NEG) { if (b->num.n) b->neg^=1; return 1; }
    if (w->count<2) return 0;
    --w->count;
    a=b-1;
    if (op==POW) {
        U n=0;
        if (b->pi || b->e || !one(&b->den) || b->num.n>2) return 0;
        if (b->num.n) n=get(&b->num,0);
        if (b->num.n==2) n+=10*get(&b->num,1);
        if (b->neg) { if (!a->num.n) return 0; invert(w,a); }
        return power(w,a,n);
    }
    if (op==OVER) { if (!b->num.n) return 0; invert(w,b); }
    if (op==TIMES || op==OVER) return product(w,a,b) && reduce(w,a);
    if (op==MINUS) b->neg^=1;
    if (!b->num.n) return 1;
    if (!a->num.n) { *a=*b; return 1; }
    if (a->pi!=b->pi || a->e!=b->e) return 0;
    if (!mul(&w->x,&a->num,&b->den) || !mul(&w->y,&b->num,&a->den)
        || !mul(&w->z,&a->den,&b->den)) return 0;
    if (a->neg==b->neg) {
        if (!add(&w->x,&w->y)) return 0;
    } else if (cmp(&w->x,&w->y)<0) {
        sub(&w->y,&w->x); copy(&w->x,&w->y); a->neg=b->neg;
    } else sub(&w->x,&w->y);
    copy(&a->num,&w->x); copy(&a->den,&w->z);
    return reduce(w,a);
}
static U priority(U op) {
    if (op==LP) return 0;
    if (op==POW) return 4;
    if (op==NEG) return 3;
    return op==TIMES || op==OVER ? 2 : 1;
}
static U push(Work *w,U op) {
    if (w->top>=OPS) return 0;
    w->ops[w->top++]=op;
    return 1;
}
static U binary(Work *w,U op) {
    while (w->top && priority(w->ops[w->top-1])>=priority(op))
        if (!apply(w)) return 0;
    return push(w,op);
}
static U number(U t) { return t>=0x30 && t<=0x3a; }
static U parse(Work *w) {
    U i=0, need=1;
    w->budget=255; w->count=w->top=0;
    while (i<w->len) {
        U t=w->input[i++];
        if (t==NEG && need) {
            if (!push(w,NEG)) return 0;
        } else if (t==LP || number(t) || t==PI || t==EXP || t==0xbb) {
            Rat *v;
            if (!need && !binary(w,TIMES)) return 0;
            if (t==LP) { if (!push(w,LP)) return 0; need=1; continue; }
            if (w->count>=VALUES) return 0;
            v=&w->vals[w->count++]; unit(v);
            if (t==PI) v->pi=1;
            else if (t==0xbb) {
                if (i>=w->len || w->input[i++]!=0x31) return 0;
                v->e=1;
            } else if (t==EXP) {
                if (i>=w->len || w->input[i++]!='1') return 0;
                if (i<w->len && w->input[i++]!=RP) return 0;
                v->e=1;
            } else {
                U dot=0, any=0;
                --i; v->num.n=0;
                while (i<w->len && number(w->input[i])) {
                    t=w->input[i++];
                    if (t==0x3a) {
                        if (dot || w->mode!=1) return 0;
                        dot=1;
                    } else {
                        if (!digit(&v->num,t-'0') || (dot && !digit(&v->den,0))) return 0;
                        any=1;
                    }
                }
                if (!any || (dot && !reduce(w,v))) return 0;
            }
            need=0;
        } else if (need) return 0;
        else if (t==RP) {
            while (w->top && w->ops[w->top-1]!=LP)
                if (!apply(w)) return 0;
            if (!w->top) return 0;
            --w->top;
        } else if (t==0x0c || t==0x0d || t==0x0f) {
            Rat *v=&w->vals[w->count-1];
            if (t==0x0c) { if (!v->num.n) return 0; invert(w,v); }
            else if (!power(w,v,t==0x0d ? 2 : 3)) return 0;
        } else if (t==PLUS || t==MINUS || t==TIMES || t==OVER || t==POW) {
            if (!binary(w,t)) return 0;
            need=1;
        } else return 0;
    }
    if (need) return 0;
    while (w->top) {
        if (w->ops[w->top-1]==LP) --w->top; /* TI auto-closes at ENTER */
        else if (!apply(w)) return 0;
    }
    return w->count==1;
}
static void put(Work *w,U c) {
    if (w->pos<=OUTPUT) w->buf[w->pos++]=c;
}
static void symbol(Work *w,U c,U n) {
    put(w,c);
    if (n>1) {
        put(w,'^');
        if (n>9) put(w,'0'+n/10);
        put(w,'0'+n%10);
    }
}
static void part(Work *w,Big *a,I pi,I e) {
    U n=a->n;
    if (!n) put(w,'0');
    if (!one(a) || (pi<=0 && e<=0))
        while (n) put(w,'0'+get(a,--n));
    if (pi>0) symbol(w,0xc4,pi);
    if (e>0) symbol(w,0xdb,e);
}
static U format(Work *w) {
    Rat *v=w->vals;
    w->pos=w->split=0;
    if (v->neg) put(w,'-');
    part(w,&v->num,v->pi,v->e);
    if (!one(&v->den) || v->pi<0 || v->e<0) {
        w->split=w->pos;
        put(w,'/');
        part(w,&v->den,-v->pi,-v->e);
    }
    return w->pos<=OUTPUT;
}
/* Round only once at the boundary to TI's 14 BCD digits. The workspace
 * holds exact operands throughout. Leave symbolic constants to TI-OS. */
static U native(Work *w) {
    Rat *v=w->vals;
    U i=0,j,d=0,integer;
    int exponent;
    w->store=0;
    if (v->pi || v->e) return 1;
    for (j=0;j<9;++j) w->real[j]=0;
    w->real[1]=0x80;
    if (v->num.n) {
        integer=one(&v->den);
        if (integer) copy(&w->q,&v->num);
        else divide(w,&v->num,&v->den);
        j=w->q.n;
        exponent=(int)j-1;
        while (i<15) {
            if (j) d=get(&w->q,--j);
            else {
                if (integer || !w->r.n) { d=0; break; }
                if (!digit(&w->r,0)) return 0;
                d=0;
                while (cmp(&w->r,&v->den)>=0) { sub(&w->r,&v->den); ++d; }
                if (!i && !d) {
                    if (--exponent < -99) return 0;
                    continue;
                }
            }
            if (i==14) break;
            w->real[2+i/2]|=i&1 ? d : d<<4;
            ++i;
        }
        if (d>=5) {
            j=9;
            while (--j>=2) {
                U pair=w->real[j];
                if (pair==0x99) { w->real[j]=0; continue; }
                w->real[j]+=((pair&15)==9 ? 7 : 1);
                break;
            }
            if (j==1) { w->real[2]=0x10; ++exponent; }
        }
        if (exponent>99) return 0;
        w->real[0]=v->neg ? 0x80 : 0;
        w->real[1]=128+exponent;
    }
    w->store=1;
    return 1;
}
U evaluate(Work *w) {
    return w->mode<2 && w->len<=INPUT && parse(w) && native(w) && format(w);
}

#ifndef __SDCC
U host(Work *w,const U *src,U len,U mode,U *out) {
    U i;
    w->mode=mode; w->input=src; w->len=len;
    if (!evaluate(w)) return 0;
    out[0]=w->store;
    for (i=0;i<9;++i) out[i+1]=w->real[i];
    for (i=0;i<w->pos;++i) out[i+10]=w->buf[i];
    return w->pos;
}
#else
#include "limbs.h"
#endif
