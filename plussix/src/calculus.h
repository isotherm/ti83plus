/* Each operation consumes the same native tokens and arena as algebra.
 * Commas delimit integer arguments. Variable and command state are local. */
static void diff(Poly *p) {
    U i;
    for(i=0;i<DEG;i++) p->c[i]=times(p->c[i+1],i+1);
    p->c[DEG]=0;
}
static U constant(Arena *w,const U *s,U len,Z *result) {
    if(!parse(w,&w->q,s,len) || deg(&w->q)) return 0;
    *result=w->q.c[0]; return 1;
}
static U find(const U *s,U n,U t) {
    U i=0; while(i<n && s[i]!=t) ++i;
    return i;
}
#if !defined(__SDCC) || defined(CALC_BANK)
static void term(Z a,Z b,U e,U first) {
    Z g=gcd(a,b);
    if(!a) return;
    if(b<0) { b=-b; a=-a; }
    if(a<0) { out('-'); a=-a; }
    else if(!first) out('+');
    a/=g; b/=g;
    if(!e || a!=1) num(a);
    if(e) { out('X'); if(e>1) { out('^'); num(e); } }
    if(b!=1) { out('/'); num(b); }
}
static void integral(Poly *p) {
    U i=DEG+1,start=desk->length;
    while(i) {
        --i; term(p->c[i],i+1,i+1,desk->length==start);
    }
    if(start==desk->length) out('0');
}
static void definite(Poly *p,Z lo,Z hi) {
    U i;
    Z a=1,b=1,n=0,d=1;
    for(i=1;i<=deg(p)+1;i++) {
        Z m,g;
        a=times(a,lo); b=times(b,hi);
        if(!p->c[i-1]) continue;
        m=times(plus(b,-a),p->c[i-1]);
        n=plus(times(n,i),times(d,m));
        d=times(d,i); g=gcd(n,d);
        if(!g) { desk->status=1; return; }
        n/=g; d/=g;
    }
    if(!desk->status) ratio(n,d);
}
/* sin(aX+b), cos(aX+b), ln(X) and the first integration-by-parts
 * step for X sin(X) and X cos(X). */
static U elementary(Arena *w,U *s,U n,U op) {
    U parts=0,t;
    Z a;
    if(n>=3 && s[0]=='X' && op==8) {
        ++s; --n;
        if(*s==0x82) { ++s; --n; }
        parts=1;
    }
    t=*s;
    if(t!=0xc2 && t!=0xc4 && t!=0xbe) return 0;
    if(s[n-1]==17) --n;
    if(n<2 || !parse(w,&w->p,s+1,n-1)) return 0;
    if(deg(&w->p)!=1) {
        if(op!=7 || t==0xbe) return 0;
        if(!deg(&w->p)) { out('0'); return 1; }
        w->q=w->p;
        diff(&w->q);
        if(t==0xc4) out('-');
        if(w->q.c[0] || deg(&w->q)>1) {
            out('('); printPoly(&w->q); out(')');
        } else printPoly(&w->q);
        text(t==0xc2?"cos(":"sin("); printPoly(&w->p); out(')');
        return 1;
    }
    a=w->p.c[1];
    if(t==0xbe) {
        if(parts || a!=1 || w->p.c[0]) return 0;
        text(op==7?"1/X":"Xln(X)-X+C"); return 1;
    }
    if(parts) {
        if(a!=1 || w->p.c[0]) return 0;
        text(t==0xc2?"-Xcos(X)+sin(X)+C":"Xsin(X)+cos(X)+C"); return 1;
    }
    if((op==7)==(t==0xc4)) a=-a;
    if(a<0) { out('-'); a=-a; }
    if(op==7 && a!=1) num(a);
    text(t==0xc2?"cos(":"sin("); printPoly(&w->p); out(')');
    if(op==8) { if(a!=1) { out('/'); num(a); } text("+C"); }
    return 1;
}
/* Differentiate a separable product P(X)*Y^m with respect to X. */
static U partial(Arena *w,U *s,U n) {
    U j=find(s,n,'Y'),k=j;
    if(j==n || !j) return 0;
    if(s[j-1]==0x82) --k;
    /* A trailing Y multiplies the last term only unless grouped. */
    {
        U i,depth=0;
        for(i=0;i<k;i++) {
            if(s[i]==16) ++depth;
            if(s[i]==17 && depth) --depth;
            if(!depth && (s[i]==0x70 || s[i]==0x71)) return 0;
        }
    }
    if(!parse(w,&w->p,s,k)) return 0;
    diff(&w->p);
    if(j+1!=n && !(j+2==n && s[j+1]==13) &&
       !(j+3==n && s[j+1]==0xf0 && digit(s[j+2]))) return 0;
    if(!deg(&w->p) && !w->p.c[0]) { out('0'); return 1; }
    out('('); printPoly(&w->p); text(")Y");
    if(j+1<n) { out('^'); out(s[j+1]==13?'2':s[j+2]); }
    return 1;
}
static U series(Arena *w,U *s,U n,Z order) {
    U i,start=desk->length;
    Z fac=1;
    if(order<0 || order>6) return 0;
    if(parse(w,&w->p,s,n)) {
        for(i=order+1;i<=DEG;i++) w->p.c[i]=0;
        printPoly(&w->p); return 1;
    }
    if(n!=3 || s[1]!='X' || s[2]!=17 || (s[0]!=0xc2 && s[0]!=0xc4)) return 0;
    for(i=0;i<=order;i++) {
        if(i) fac*=i;
        if((i&1)==(s[0]==0xc2)) term(i&2?-1:1,fac,i,desk->length==start);
    }
    if(start==desk->length) out('0');
    return 1;
}
static U calculus(Arena *w,U *s,U n,U op) {
    U k=find(s,n,0x2b),j=find(s,k,0x83);
    Z x=1,y;
    Poly *p=&w->p;
    if(op==12) return partial(w,s,n);
    if(op==8 && k+1<n && s[k+1]=='X') {
        if(k+2==n) n=k;
        else if(k+3<n && s[k+2]==0x2b) {
            /* Normalize the variable argument for definite integration. */
            U i;
            for(i=k+1;i<n-2;i++) s[i]=s[i+2];
            n-=2; op=9; desk->command=9;
        }
    }
    if(op==9) {
        U v;
        if(k==n || !parse(w,p,s,k)) return 0;
        s+=k+1; n-=k+1; v=find(s,n,0x2b);
        if(v==n || !constant(w,s,v,&x) || !constant(w,s+v+1,n-v-1,&y)) return 0;
        definite(p,x,y); return 1;
    }
    if(op==11 && k+3<n && s[k+1]=='X' && s[k+2]==0x2b) {
        U end=find(s+k+3,n-k-3,0x2b)+k+3;
        if(end<n && (end+2!=n || s[end+1]!='0')) return 0;
        return constant(w,s+k+3,end-k-3,&x) && series(w,s,k,x);
    }
    if(k<n && !constant(w,s+k+1,n-k-1,&x)) return 0;
    if(op==11) return 0;
    if(op==10 && k==n) return 0;
    if(op==8 && k<n) return 0;
    if(j<k) {
        /* Comma arguments have already been read. The slash separates
         * complete expressions, so require grouping for non-atoms. */
        if(!j || j+1==k || (j>1 && !(s[0]==16 && s[j-1]==17)) ||
           (k-j>2 && !(s[j+1]==16 && s[k-1]==17))) return 0;
        if(!parse(w,p,s,j) || !parse(w,&w->q,s+j+1,k-j-1)) return 0;
        if(op==10) {
            while(!(y=value(&w->q,x))) {
                if(!deg(&w->q) || value(p,x) || desk->status) return 0;
                diff(p); diff(&w->q);
            }
            ratio(value(p,x),y); return 1;
        }
        if(op!=8) return 0;
        if(deg(&w->q)==2 && w->q.c[2]==1 && !w->q.c[1] && w->q.c[0]==1 && deg(p)<=1) {
            if(p->c[1]) { ratio(p->c[1],2); text("ln(1+X^2)"); }
            if(p->c[0]) {
                if(p->c[1] && p->c[0]>0) out('+');
                if(p->c[0]!=1) num(p->c[0]);
                text("atan(X)");
            }
            if(!p->c[0] && !p->c[1]) out('0');
            text("+C"); return 1;
        }
        if(deg(p) || deg(&w->q)!=1) return 0;
        if(p->c[0]!=w->q.c[1]) ratio(p->c[0],w->q.c[1]);
        text("ln(abs("); printPoly(&w->q); text("))+C");
        return 1;
    }
    if(!parse(w,p,s,k)) return k==n && (op==7 || op==8) && elementary(w,s,n,op);
    if(op==10) { num(value(p,x)); return 1; }
    if(op==7) {
        if(x<1 || x>9) return 0;
        while(x--) diff(p);
        printPoly(p); return 1;
    }
    if(op==8) { integral(p); text("+C"); return 1; }
    return 0;
}
#endif
