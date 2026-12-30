/* Same evaluator on the host and Z80. No globals, heap, recursion or floats.
 * Magnitudes are little-endian base ten. n=0 is the unique zero. */
typedef unsigned char U;
typedef signed char I;
#define DIGITS 100
#define VALUES 10
#define OPS 32
#define INPUT 128
#define LIMIT 4096
#define WIDTH 15
#define OUTPUT 105
typedef struct { U n, d[DIGITS]; } Big;
typedef struct { Big num, den; U neg; I pi, e; } Rat;
typedef struct {
    U mode, len, input[INPUT];       /* assembly interface */
    U lines, text[7][17];           /* column, then 15 characters */
    U store, real[9];               /* offset 250, native Ans payload */
    U count, top, ops[OPS], budget;
    Big q, r;
    U buf[OUTPUT+1], pos;
    Rat vals[VALUES], base;
    Big x, y, z, gcdA, gcdB;
} Work;
typedef char check_size[sizeof(Work)<=LIMIT ? 1 : -1];

static void small(Big *a, U n) {
    a->n = n ? 1 : 0;
    a->d[0] = n;
}
static void copy(Big *to, const Big *a) {
    U i = to->n = a->n;
    while (i) { --i; to->d[i] = a->d[i]; }
}
static void trim(Big *a) {
    while (a->n && !a->d[a->n-1]) --a->n;
}
static U one(const Big *a) { return a->n==1 && a->d[0]==1; }
static I cmp(const Big *a, const Big *b) {
    U n = a->n;
    if (n!=b->n) return (I)(n-b->n);
    while (n) {
        --n;
        if (a->d[n]!=b->d[n]) return (I)(a->d[n]-b->d[n]);
    }
    return 0;
}
/* Append to the low end, a = 10*a + d. */
static U digit(Big *a, U d) {
    U n = a->n;
    if (!n && !d) return 1;
    if (n==DIGITS) return 0;
    while (n) { a->d[n] = a->d[n-1]; --n; }
    a->d[0] = d;
    ++a->n;
    return 1;
}
static U add(Big *a, const Big *b) {
    U i=0, carry=0;
    while (i<b->n || carry) {
        if (i==DIGITS) return 0;
        if (i<a->n) carry+=a->d[i];
        else ++a->n;
        if (i<b->n) carry+=b->d[i];
        a->d[i++] = carry>=10 ? carry-10 : carry;
        carry = carry>=10;
    }
    return 1;
}
/* a >= b */
static void sub(Big *a, const Big *b) {
    U i=0, borrow=0;
    while (i<b->n || borrow) {
        I d = a->d[i]-borrow;
        if (i<b->n) d-=b->d[i];
        borrow = d<0;
        a->d[i++] = borrow ? d+10 : d;
    }
    trim(a);
}
static U mul(Big *out, const Big *a, const Big *b) {
    U i,j,n;
    if (!a->n || !b->n) { out->n=0; return 1; }
    if (one(a)) { copy(out,b); return 1; }
    if (one(b)) { copy(out,a); return 1; }
    n=a->n+b->n;
    if (n>DIGITS+1) return 0;
    if (n>DIGITS) n=DIGITS;
    out->n=n;
    for (i=0;i<n;++i) out->d[i]=0;
    for (i=0;i<a->n;++i) {
        U k=i, c=0;
        for (j=0;j<b->n;++j) {
            U t=c+out->d[k]+a->d[i]*b->d[j];
            c=0;
            while (t>=10) { t-=10; ++c; }
            out->d[k++]=t;
        }
        if (c) {
            if (k==DIGITS) return 0;
            out->d[k]=c;
        }
    }
    trim(out);
    return 1;
}
/* Long division by a nonzero magnitude. Each step takes <=9 subtractions. */
static void divide(Work *w, const Big *a, const Big *b) {
    U i=a->n;
    w->r.n=0;
    w->q.n=i;
    while (i) {
        U d=0;
        digit(&w->r,a->d[--i]);
        while (cmp(&w->r,b)>=0) { sub(&w->r,b); ++d; }
        w->q.d[i]=d;
    }
    trim(&w->q);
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
        divide(w,a,b);
        copy(a,&w->r); swap=a; a=b; b=swap;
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
    return reduce(w,a);
}
static U power(Work *w, Rat *v, U n) {
    Rat *b=&w->base;
    if (!n && !v->num.n) return 0;
    *b=*v; unit(v);
    while (n) {
        if ((n&1) && !product(w,v,b)) return 0;
        n>>=1;
        if (n && !product(w,b,b)) return 0;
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
        if (b->num.n) n=b->num.d[0];
        if (b->num.n==2) n+=10*b->num.d[1];
        if (b->neg) { if (!a->num.n) return 0; invert(w,a); }
        return power(w,a,n);
    }
    if (op==OVER) { if (!b->num.n) return 0; invert(w,b); }
    if (op==TIMES || op==OVER) return product(w,a,b);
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
        while (n) put(w,'0'+a->d[--n]);
    if (pi>0) symbol(w,0xc4,pi);
    if (e>0) symbol(w,0xdb,e);
}
static void row(Work *w,U start,U length,U width) {
    U *p=w->text[w->lines++];
    *p++=WIDTH-width+(width-length)/2;
    while (length--) *p++=w->buf[start++];
    *p=0;
}
static U format(Work *w) {
    Rat *v=w->vals;
    U n,d,width,i;
    w->pos=w->lines=0;
    if (v->neg) put(w,'-');
    part(w,&v->num,v->pi,v->e);
    n=w->pos;
    if (!one(&v->den) || v->pi<0 || v->e<0) {
        put(w,'/');
        part(w,&v->den,-v->pi,-v->e);
        if (w->pos>OUTPUT) return 0;
        d=w->pos-n-1;
        width=n>d?n:d;
        if (width<=WIDTH) {
            row(w,0,n,width);
            row(w,n+1,d,width);
            for (i=0;i<17;++i) w->text[2][i]=w->text[1][i];
            w->text[1][0]=WIDTH-width;
            for (i=1;i<=width;++i) w->text[1][i]='-';
            w->text[1][width+1]=0;
            w->lines=3;
            return 1;
        }
    }
    if (w->pos>OUTPUT) return 0;
    for (i=0;i<w->pos;i+=WIDTH) {
        U size=w->pos-i;
        if (size>WIDTH) size=WIDTH;
        row(w,i,size,size);
        if (w->pos>WIDTH) w->text[w->lines-1][0]=0;
    }
    return 1;
}
/* Round only once at the boundary to TI's 14 BCD digits. The workspace
 * holds exact operands throughout. Leave symbolic constants to TI-OS. */
static U native(Work *w) {
    Rat *v=w->vals;
    U i=0, j, *digits=w->buf;
    int exponent;
    w->store=0;
    if (v->pi || v->e) return 1;
    for (j=0;j<9;++j) w->real[j]=0;
    w->real[1]=0x80;
    if (v->num.n) {
        if (one(&v->den)) copy(&w->q,&v->num);
        else divide(w,&v->num,&v->den);
        exponent=(int)w->q.n-1;
        j=w->q.n;
        while (i<15 && j) digits[i++]=w->q.d[--j];
        while (i<15) {
            U d=0;
            if (!one(&v->den) && w->r.n) {
                if (!digit(&w->r,0)) return 0;
                while (cmp(&w->r,&v->den)>=0) { sub(&w->r,&v->den); ++d; }
            }
            if (!i && !d) {
                if (--exponent < -99) return 0;
            } else digits[i++]=d;
        }
        if (digits[14]>=5) {
            j=14;
            while (j && digits[j-1]==9) digits[--j]=0;
            if (j) ++digits[j-1];
            else { digits[0]=1; ++exponent; }
        }
        if (exponent>99) return 0;
        w->real[0]=v->neg ? 0x80 : 0;
        w->real[1]=128+exponent;
        for (i=0;i<7;++i) w->real[i+2]=(digits[i*2]<<4)|digits[i*2+1];
    }
    w->store=1;
    return 1;
}
U evaluate(Work *w) {
    return w->mode<2 && w->len<=INPUT && parse(w) && format(w) && native(w);
}

#ifdef __SDCC
#include "limbs.h"
#endif
