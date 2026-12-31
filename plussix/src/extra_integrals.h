/* Additional indefinite integrals. Require a complete matched expression
 * so a trailing term cannot accidentally become part of a denominator. */
static void weight(Z n,Z d) {
    if(n<0) out('-');
    else if(desk->length) out('+');
    if(absz(n)!=d) coef(absz(n),d);
}
static U integrateMore(Arena *w,U *s,U n) {
    Poly *p=&w->p,*q=&w->q;
    U k;
    Z a,b,h,r,t;
    if(n>2 && s[n-2]==0x2b && s[n-1]=='X') n-=2;
    if(n>=4 && (s[0]==0xc2 || s[0]==0xc4)) {
        /* Power reduction for sin(aX+b)^2 and cos(aX+b)^2. */
        if(s[n-1]==13) --n;
        else if(s[n-2]==0xf0 && s[n-1]=='2') n-=2;
        else return 0;
        if(n<3 || s[n-1]!=17 || !parsePart(w,p,s+1,n-2) || deg(p)!=1) return 0;
        a=p->c[1];
        p->c[0]=times(2,p->c[0]); p->c[1]=times(2,a);
        text("X/2"); out((s[0]==0xc2)==(a>0)?'-':'+');
        text("sin("); printPoly(p); text(")/"); num(times(4,absz(a)));
        text("+C"); return 1;
    }
    for(k=0;k<n && s[k]!=0x83;k++);
    if(!k || k+3>=n || s[k+1]!=16 || s[n-1]!=17) return 0;
    if(k>1 && !(s[0]==16 && s[k-1]==17)) {
        U j=0;
        while(j<k && digit(s[j])) ++j;
        if(j!=k && !(j+1==k && s[j]=='X')) return 0;
    } else if(k>1) {
        /* Parse only the interior to ensure the grouping is real. */
        ++s; --k; --n;
        if(!parsePart(w,p,s,k-1)) return 0;
        goto denominator;
    }
    if(!parsePart(w,p,s,k)) return 0;
denominator:
    if(deg(p)>1 || !parsePart(w,q,s+k+2,n-k-3) ||
       deg(q)!=2 || q->c[2]!=1 || q->c[1]%2) return 0;
    /* P/Q = a Q'/2Q + (b-ah)/((X+h)^2+r^2). */
    a=p->c[1]; h=q->c[1]/2; b=plus(p->c[0],-times(a,h));
    t=plus(q->c[0],-times(h,h));
    if(t<0 || desk->status) return 0;
    for(r=0;r*r<t;r++);
    if(r*r!=t) return 0;
    clear(p); p->c[1]=1; p->c[0]=h;
    if(!r) {
        if(a) { weight(a,1); text("ln(abs("); printPoly(p); text("))"); }
        if(b) {
            if(b<0 && a) out('+');
            num(-b); text("/("); printPoly(p); out(')');
        }
    } else {
        if(a) { weight(a,2); text("ln("); printPoly(q); out(')'); }
        if(b) {
            weight(b,r); text("atan(");
            if(r!=1) out('(');
            printPoly(p);
            if(r!=1) { text(")/"); num(r); }
            out(')');
        }
    }
    if(!desk->length) out('0');
    text("+C"); return 1;
}
