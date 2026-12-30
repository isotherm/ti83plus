static void out(U c) {
    if(desk->length<105) desk->answer[desk->length++]=c;
    else desk->status=1;
}
static void text(const char *s) { while(*s) out(*s++); }
#ifndef __SDCC
static void num(Z n) {
    static const Z place[]={10000,1000,100,10};
    U i,started=0;
    if(n<0) { out('-'); n=-n; }
    if(n>=10) for(i=0;i<4;i++) {
        U d=0;
        while(n>=place[i]) { n-=place[i]; ++d; }
        if(d || started) { out('0'+d); started=1; }
    }
    out('0'+n);
}
/* Factor out squares. After removing 4, only odd candidates matter.
 * Even the first square past BOUND fits in signed 16 bits (175^2). */
static inline Z squareFactors(Z *value) {
    Z n=*value,i=2,square=4,a=1;
    while(square<=n) {
        if(n%square) {
            if(i==2) { i=3; square=9; }
            else { square+=4*(i+1); i+=2; }
        } else { n/=square; a*=i; }
    }
    *value=n;
    return a;
}
#endif
static Z absz(Z n) { return n<0?-n:n; }
#ifdef __SDCC
#include "coeff.h"
#else
static Z gcd(Z x,Z y) {
    x=absz(x); y=absz(y);
    while(y) { Z t=x%y; x=y; y=t; }
    return x;
}
#endif
static void ratio(Z x,Z y) {
    Z g;
    if (!y) { desk->status=1; return; }
    if(y<0) { x=-x; y=-y; }
    g=gcd(x,y); if(g!=1) { x/=g; y/=g; }
    num(x);
    if(y!=1) { out('/'); num(y); }
}
#ifndef __SDCC
static Z checked(long x) {
    if(x>BOUND || x< -BOUND) { desk->status=1; return 0; }
    return x;
}
static Z times(Z a,Z b) { if (b && absz(a)>BOUND/absz(b)) { desk->status=1; return 0; } return a*b; }
static Z plus(Z a,Z b) { return checked((long)a+b); }
#endif
