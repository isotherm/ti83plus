static void out(U c) {
    if(desk->length<105) desk->answer[desk->length++]=c;
    else desk->status=1;
}
static void text(const char *s) { while(*s) out(*s++); }
static void num(Z n) {
    U d[5],i=0;
    if(n<0) { out('-'); n=-n; }
    do { d[i++]=n%10+'0'; n/=10; } while(n);
    while(i) out(d[--i]);
}
static Z absz(Z n) { return n<0?-n:n; }
static Z gcd(Z x,Z y) {
    x=absz(x); y=absz(y);
    while(y) { Z t=x%y; x=y; y=t; }
    return x;
}
static void ratio(Z x,Z y) {
    Z g;
    if (!y) { desk->status=1; return; }
    if(y<0) { x=-x; y=-y; }
    g=gcd(x,y); x/=g; y/=g;
    num(x);
    if(y!=1) { out('/'); num(y); }
}
static Z checked(long x) {
    if(x>BOUND || x< -BOUND) { desk->status=1; return 0; }
    return x;
}
static Z times(Z a,Z b) { if (b && absz(a)>BOUND/absz(b)) { desk->status=1; return 0; } return a*b; }
static Z plus(Z a,Z b) { return checked((long)a+b); }
