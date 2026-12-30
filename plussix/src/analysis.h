/* CALC uses the same rational/radical field as solve(). Its work area
 * is the ordinary 1692-byte sparse frame. All degrees refer to X. */
static U changeDegree(Sum *s,U integral) {
    U i;
    if(!integral && s->n && !s->t[s->n-1].degree) --s->n;
    for(i=0;i<s->n;i++) {
        Term *t=s->t+i;
        if(integral) {
            if(t->degree==DEG) return 0;
            t->v[t->degree++]='X';
            scale(t,1,t->degree);
        } else {
            scale(t,t->degree,1);
            --t->degree;
        }
    }
    return !desk->status;
}
static U graphTokens(Sum *p) {
    U i,n=0,neg=1;
    for(i=0;i<p->n;i++) if(p->t[i].r!=1) return 0;
    show(p);
    if(desk->status) return 0;
    for(i=0;i<desk->length;i++) {
        U c=desk->answer[i];
        if(c=='-') c=neg?0xb0:0x71;
        else if(c=='+') c=0x70;
        else if(c=='/') c=0x83;
        else if(c=='^') c=0xf0;
        neg=0;
        desk->equation[n++]=c;
    }
    desk->size=n;
    return n!=0;
}
static U coordinate(Work *w,U kind) {
    if(kind==1) text("min ");
    if(kind==2) text("max ");
    out('('); show(&w->arg); out(',');
    if(!parse(w,&w->stack[0],desk->edit.t,desk->edit.n,'X')) return 0;
    show(&w->stack[0]); out(')');
    return !desk->status;
}
/* Arc primitive for y=ax²+bx+c, u=2ax+b. Use odd symmetry to
 * keep the exact result small for intervals about the vertex. */
static void arcTerm(Z u) {
    Z r;
    if(!u) { out('0'); return; }
    r=plus(1,times(u,u));
    if(desk->status) return;
    if(u!=1) num(u);
    out(0x10); out('('); num(r); text(")+asinh("); num(u); out(')');
}
static U measure(Work *w,Sum *p,U arc) {
    Z a=(I)desk->age,b=(I)desk->argument,d=b-a;
    Sum *q=&w->stack[0];
    if(!d) { text("0"); return 1; }
    if(arc && p->n && p->t->degree>=2) {
        Z m,h=0,x,y;
        if(p->t->degree!=2 || !changeDegree(p,0)) return 0;
        if(p->n>2 || p->t->d!=1 || p->t->r!=1) return 0;
        m=p->t->n;
        if(p->n==2) {
            if(p->t[1].degree || p->t[1].d!=1 || p->t[1].r!=1) return 0;
            h=p->t[1].n;
        }
        x=plus(times(m,a),h); y=plus(times(m,b),h);
        if(x>y) { Z z=x; x=y; y=z; }
        if(desk->status) return 0;
        out('(');
        if(y) { if(y<0) text("-(");
            arcTerm(absz(y));
            if(y<0) out(')'); }
        if(x) {
            if(y || x>0) out(x<0?'+':'-');
            out('('); arcTerm(absz(x)); out(')');
        }
        text(")/"); num(times(2,absz(m)));
        return !desk->status;
    }
    constant(&w->arg,a);
    if(!parse(w,p,desk->edit.t,desk->edit.n,'X')) return 0;
    constant(&w->arg,b);
    if(!parse(w,q,desk->edit.t,desk->edit.n,'X')) return 0;
    negate(q);
    if(!add(p,q) || !multiply(w,p,p)) return 0;
    constant(q,times(d,d));
    if(!add(p,q) || !root(w,p)) return 0;
    show(p);
    return !desk->status;
}
static U analyze(Work *w,U op) {
    Sum *p=&w->q;
    U degree,sign,two;
    if(!parse(w,p,desk->edit.t,desk->edit.n,0) || !univariate(p)) return 0;
    if(op>=8) return measure(w,p,op==9);
    if(op==2) {
        if(!parse(w,&w->arg,desk->book.fn.t,desk->book.fn.n,0) ||
           !univariate(&w->arg)) return 0;
        negate(&w->arg);
        if(!add(p,&w->arg)) return 0;
    }
    if(op>=3 && !changeDegree(p,op==6)) return 0;
    if(op==5 || op==6) return graphTokens(p);
    if(op==4 && !changeDegree(p,0)) return 0;
    if(!p->n || !p->t->degree) {
        if(op==2 && !p->n) text("Same curve");
        else if(op==1 && !p->n) text("All real X");
        else text("None");
        return 1;
    }
    degree=p->t->degree;
    sign=p->t->n<0;
    if(degree>2) return 0;
    /* Classifying a turning point by its sign requires a single
     * leading coefficient. Do not infer it from one term of a sum. */
    if(op>=3 && p->n>1 && p->t[1].degree==degree) return 0;
    if(!roots(w,p,0)) {
        Sum *d=&w->stack[3];
        if(!desk->status && degree==2 && d->n==1 && d->t->r==1 && d->t->n<0) {
            desk->length=0; text("None"); return 1;
        }
        return 0;
    }
    if(op==1) return 1;
    desk->length=0;
    two=degree==2 && w->stack[3].n;
    if(degree==2 && !two && op>=3) { text("None"); return 1; }
    /* The +sqrt branch has positive first derivative at its root,
     * irrespective of the leading coefficient. Save the other root
     * outside the parser stack before substituting the first one. */
    if(two) *p=w->stack[5];
    w->arg=w->stack[degree==1?0:4];
    if(!coordinate(w,op==3?(degree==1?1+sign:1):0)) return 0;
    if(two) {
        out(10); w->arg=*p;
        if(!coordinate(w,op==3?2:0)) return 0;
    }
    return 1;
}
