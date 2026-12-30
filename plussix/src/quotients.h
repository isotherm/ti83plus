/* A rational expression must be a quotient of complete factors. */
static U quotientAt(U *s,U k) {
    U i,d=0;
    for(i=0;i<k;i++) {
        if(s[i]==16) ++d;
        if(s[i]==17) { if(!d) return k; --d; }
        if(!d && s[i]==0x83) {
            if(i>1 && digit(s[0])) { U j=0; while(j<i && digit(s[j])) ++j; if(j<i && (j+1!=i || s[j]!='X')) return k; }
            if(!i || i+1==k || (i>1 && !digit(s[0]) && (s[0]!=16 || s[i-1]!=17)) ||
               (i+2<k && (s[i+1]!=16 || s[k-1]!=17))) return k;
            return i;
        }
        if(!d && (s[i]==0x71 || s[i]==0x70)) return k;
    }
    return k;
}
static U quotientRule(Arena *w) {
    Poly *p=&w->p,*q=&w->q,*r=&w->r;
    U i;
    if(!deg(q)) return 0;
    *r=*p; diff(r);
    if(!multiply(w,r,q)) return 0;
    w->v[0]=*q; diff(w->v);
    if(!multiply(w,p,w->v)) return 0;
    for(i=0;i<=DEG;i++) r->c[i]=plus(r->c[i],-p->c[i]);
    if(!deg(r) && !r->c[0]) { out('0'); return 1; }
    if(deg(r)) out('(');
    printPoly(r);
    if(deg(r)) out(')');
    text("/("); printPoly(q); text(")^2");
    return 1;
}
static void logTerm(Z a,Z b,Poly *p) {
    if(!a) return;
    if(b<0) { b=-b; a=-a; }
    if(a<0) out('-'); else if(desk->length) out('+');
    if(absz(a)!=b) ratio(absz(a),b);
    text("ln(abs("); printPoly(p); text("))");
}
static U rationalIntegral(Arena *w) {
    Poly *p=&w->p,*q=&w->q;
    Z x,y,a,b,c;
    if(deg(q)!=2 || deg(p)>1 || q->c[2]!=1) return 0;
    a=p->c[1]; b=p->c[0]; c=q->c[1];
    if(!c && q->c[0]==1) return 0;
    if(times(a,c)==times(2,b)) {
        if(a) logTerm(a,2,q); else out('0');
    } else {
        /* Two distinct integer roots. Residues are P(r)/Q'(r). */
        for(x=-24;x<=24;x++) if(!value(q,x)) break;
        if(x>24 || desk->status) return 0;
        y=plus(-c,-x);
        if(x==y) return 0;
        clear(q); q->c[1]=1; q->c[0]=-x;
        logTerm(value(p,x),plus(x,-y),q);
        q->c[0]=-y;
        logTerm(value(p,y),plus(y,-x),q);
    }
    text("+C"); return 1;
}
static U sideLimit(Arena *w,U *s,U n) {
    Z a,side=0;
    U i=find(s,n,0x2b),sign=0;
    Poly *p=&w->p,*q=&w->q;
    if(i==n || !parse(w,&w->r,s,i) || deg(&w->r)) return 0;
    a=w->r.c[0];
    if(!parse(w,&w->r,s+i+1,n-i-1) || deg(&w->r)) return 0;
    side=w->r.c[0];
    if(absz(side)!=1 || (!deg(q) && !q->c[0])) return 0;
    while(!value(q,a)) {
        if(desk->status || !deg(q)) return 0;
        if(value(p,a)) {
            if(value(p,a)<0) sign=1;
            do { diff(q); if(side<0) sign^=1; } while(!value(q,a) && deg(q));
            if(value(q,a)<0) sign^=1;
            if(sign) out('-');
            text("infinity"); return 1;
        }
        diff(p); diff(q);
    }
    ratio(value(p,a),value(q,a)); return 1;
}
static U rational(Arena *w,U *s,U k,U n,U op) {
    U j=quotientAt(s,k);
    if(j==k || !parse(w,&w->p,s,j) || !parse(w,&w->q,s+j+1,k-j-1)) return 0;
    if(op==7 && k==n) return quotientRule(w);
    if(op==8 && (k==n || (k+2==n && s[k+1]=='X'))) return rationalIntegral(w);
    if(op==10 && k<n) return sideLimit(w,s+k+1,n-k-1);
    return 0;
}
