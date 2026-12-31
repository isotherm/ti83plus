/* Find a monic quadratic divisor of a monic quartic by matching
 * coefficients. For (X²+aX+b)(X²+cX+d), c and d are fixed by a,b.
 * Check every coefficient before returning either factor. */
static U splitFour(Arena *w,Poly *p) {
    Z a,b,c,d;
    if(deg(p)!=4 || p->c[4]!=1 || !p->c[0]) return 0;
    for(b=-32;b<=32;b++) {
        if(!b || p->c[0]%b) continue;
        d=p->c[0]/b;
        for(a=-32;a<=32;a++) {
            c=plus(p->c[3],-a);
            if(plus(plus(b,d),times(a,c))==p->c[2] &&
               plus(times(a,d),times(b,c))==p->c[1] && !desk->status) {
                clear(&w->q); clear(&w->r);
                w->q.c[2]=w->r.c[2]=1;
                w->q.c[1]=a; w->q.c[0]=b;
                w->r.c[1]=c; w->r.c[0]=d;
                return 1;
            }
            desk->status=0;
        }
    }
    return 0;
}
/* Emit exact roots of the remaining degree one or two. Do not
 * report just the rational roots of an unsolved higher polynomial. */
static U tailRoots(Poly *p) {
    Z a=p->c[2],b=p->c[1],c=p->c[0],d,q,k,t;
    U imaginary,i;
    if(desk->length>2) out(',');
    if(!a) { ratio(-c,b); return 1; }
    q=times(2,a);
    d=plus(times(b,b),-times(times(4,a),c));
    if(desk->status) return 0;
    imaginary=d<0;
    d=absz(d);
    if(!d) { ratio(-b,q); return 1; }
    k=squareFactors(&d);
    for(i=0;i<2;i++) {
        if(i) out(',');
        if(!imaginary && d==1) ratio(plus(-b,i?-k:k),q);
        else {
            if(b) ratio(-b,q);
            if(i) out('-'); else if(b) out('+');
            t=gcd(k,q);
            if(k!=t) num(k/t);
            if(imaginary) out('i');
            if(d!=1) { out(0x10); out('('); num(d); out(')'); }
            if(absz(q)!=t) { out('/'); num(absz(q)/t); }
        }
    }
    return !desk->status;
}
static U higher(Arena *w,Poly *p) {
    Z x,q;
    text("X=");
    for(q=1;q<=12 && deg(p)>2;q++) {
        if(p->c[deg(p)]%q) continue;
        for(x=-24;x<=24 && deg(p)>2;x++) {
            if((x && p->c[0]%x) || gcd(x,q)!=1) continue;
            if(!linearFactor(p,&w->tmp,q,x)) { desk->status=0; continue; }
            if(desk->length>2) out(',');
            ratio(x,q);
            do { *p=w->tmp; } while(deg(p) && linearFactor(p,&w->tmp,q,x));
            if(desk->status) return 0;
        }
    }
    if(!deg(p)) return 1;
    if(deg(p)<=2) return tailRoots(p);
    if(!splitFour(w,p)) return 0;
    if(!tailRoots(&w->q)) return 0;
    if(w->q.c[1]==w->r.c[1] && w->q.c[0]==w->r.c[0]) return 1;
    return tailRoots(&w->r);
}
