/* Termwise calculus in the exact multivariate ring. The sorted letter
 * run doubles as the exponent, so no second expression tree is needed. */
static U partials(Work *w,U *s,U n,U k,U op) {
    U i,j,var='X',order=1,integrate=op==8;
    Sum *p=&w->q,*result=&w->rem;
    if(k<n) {
        U a=k+1;
        if(a>=n) return 0;
        if(s[a]>='A' && s[a]<='Z') {
            var=s[a++];
            if(a<n && (s[a++]!=0x2b || a==n)) return 0;
        }
        if(a<n) {
            if(integrate || a+1!=n || s[a]<'1' || s[a]>'9') return 0;
            order=s[a]-'0';
        }
    }
    if(!parse(w,p,s,k,0)) return 0;
    result->n=0;
    for(i=0;i<p->n;i++) {
        Term t; t=p->t[i];
        U begin=0,end,count;
        while(begin<t.degree && t.v[begin]<var) ++begin;
        end=begin;
        while(end<t.degree && t.v[end]==var) ++end;
        count=end-begin;
        if(integrate) {
            if(t.degree==DEG) return 0;
            for(j=t.degree;j>begin;--j) t.v[j]=t.v[j-1];
            t.v[begin]=var; ++t.degree;
            scale(&t,1,count+1);
        } else {
            if(count<order) continue;
            for(j=0;j<order;j++) scale(&t,count-j,1);
            t.degree-=order;
            for(j=begin;j<t.degree;j++) t.v[j]=t.v[j+order];
        }
        if(!collect(result,&t)) return 0;
    }
    show(result);
    if(integrate) text("+C");
    return 1;
}
