/* Work on a copy in book.fn. Reduce the innermost call first.
 * Parentheses protect precedence on either side of a substitution. */
static U splice(U start,U end,U *src,U n) {
    Line *l=&desk->book.fn;
    U wrap=start || end<l->n,i,after=start+n+2*wrap;
    if(!n || after+l->n-end>105) return 0;
    if(after>end) {
        for(i=l->n;i>end;i--) l->t[after+i-end-1]=l->t[i-1];
    } else for(i=end;i<l->n;i++) l->t[after+i-end]=l->t[i];
    l->n=after+l->n-end;
    if(wrap) l->t[start++]=16;
    for(i=0;i<n;i++) l->t[start++]=src[i];
    if(wrap) l->t[start]=17;
    return 1;
}
static U compileCurve(Work *w) {
    Line *l=&desk->book.fn;
    U *s=l->t,i,j,at,op,depth,order,limit=32;
    while(limit--) {
        at=255;
        for(i=0;i<l->n;i++) {
            if(s[i]==0xbb) {
                if(++i>=l->n || (s[i]!=0x63 && s[i]!=0x6d)) return 0;
                at=i-1;
            } else if(s[i]==0x5e) {
                U *q;
                if(++i>=l->n || s[i]<16 || s[i]>25) return 0;
                q=curve(s[i]==25?0:s[i]-15);
                if(!q || (*(unsigned*)q)>105 || (i+1<l->n && s[i+1]==16)) return 0;
                for(j=0;j<*q;j++) if(q[j+2]==0xbb) return 0;
                if(!splice(i-1,i+1,q+2,*q)) return 0;
                goto expanded;
            }
        }
        if(at==255) {
            for(i=0;i<l->n;i++) desk->equation[i]=s[i];
            desk->size=l->n;
            return 1;
        }
        op=s[at+1]==0x63?5:6;
        depth=0;
        for(i=at+2;i<l->n;i++) {
            U c=s[i];
            if(c==16 || c==0xbc || c==0xc2 || c==0xc4 || c==0xbe) ++depth;
            if(c==17) {
                if(!depth) break;
                --depth;
            }
        }
        j=i;
        order=1;
        if(op==5 && j>=at+7 && s[j-4]==0x2b && s[j-3]=='X' &&
           s[j-2]==0x2b && s[j-1]>='1' && s[j-1]<='9') {
            order=s[j-1]-'0';
            j-=2;
        }
        if(j>=at+4 && s[j-2]==0x2b && s[j-1]=='X') j-=2;
        if(j<=at+2 || depth) return 0;
        desk->edit.n=j-at-2;
        for(j=0;j<desk->edit.n;j++) desk->edit.t[j]=s[at+2+j];
        if(order>1) {
            U n=desk->edit.n;
            desk->edit.t[n]=0x2b;
            desk->edit.t[n+1]='0'+order;
            if(!partials(w,desk->edit.t,n+2,n,7) || desk->status) return 0;
            desk->length=0;
            if(!graphTokens(&w->rem)) return 0;
        } else if(!analyze(w,op) || desk->status) return 0;
        if(!splice(at,i+(i<l->n),desk->equation,desk->size)) return 0;
expanded: ;
    }
    return 0;
}
