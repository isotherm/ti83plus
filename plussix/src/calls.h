/* Reduce the innermost call first. One bounded line lives in the spare
 * part of the borrowed screen, independent of expression depth. Keep #
 * intact for ENTRY and history. No recursive frames on the Z80 stack. */
#define workLine ((Line*)0x9ad0)
typedef char fits_line[sizeof(Desk)<=0x9ad0-0x98a0 && 0x9ad0+sizeof(Line)<=0x9b72?1:-1];

static U argumentEnd(U *s,U n,U i) {
    U depth=0;
    for(;i<n;i++) {
        U c=s[i];
        if(!depth && c==0x2b) break;
        if(c==16 || c==0xbc || (c!=0x72 && word(c))) ++depth;
        if(c==17 && depth) --depth;
    }
    return i;
}
/* Convert visible TI-89 argument lists to the kernels' conventions.
 * d(P,X,n), limit(P,X,a), solve(P=Q,X) and integration all bind X. */
static U normalize(void) {
    U *s=desk->edit.t,n=desk->edit.n,op=desk->command;
    U k=argumentEnd(s,n,0),i;
    if(!k || k+1==n) return 0;
    if(op==2) {
        if(k<n && (k+2!=n || s[k+1]!='X')) return 0;
        n=k;
        for(i=0;i<n && s[i]!=0x6a;i++);
        if(i<n) {
            if(!i || i+1>=n || n>CAP-2) return 0;
            if(i+2==n && s[i+1]=='0') n=i;
            else {
                U j=n;
                while(--j>i) s[j+1]=s[j];
                s[i]=0x71; s[i+1]=16; s[++n]=17; ++n;
            }
        }
    } else if((op==7 || op==10 || op==12) && k+1<n && s[k+1]=='X') {
        if(k+2<n && s[k+2]!=0x2b) return 0;
        for(i=k;i+2<n;i++) s[i]=s[i+2];
        n-=2;
    }
    desk->edit.n=n;
    return 1;
}
static U calls(U *source) {
    U *s=workLine->t,n=*source,i,a,b,op,depth,remaining;
    if(!n || n>CAP || source[1]) return 0;
    /* Collapse names in scratch only. ENTRY retains native spellings. */
    for(i=0,a=0;i<n;) {
        if(source[2+i]==0xbb) {
            U width,code=nameAt(source+2+i,n-i,&width);
            if(!code) return 0;
            s[a++]=0xbb; s[a++]=code; i+=width;
        } else s[a++]=source[2+i++];
    }
    n=a;
    for(;;) {
        for(a=n;a && s[a-1]!=0xbb;--a);
        if(!a) {
            desk->command=0;
            desk->edit.n=n;
            for(i=0;i<n;i++) desk->edit.t[i]=s[i];
            return numeric();
        }
        if(a>=n || !s[a] || s[a]>26) return 0;
        op=s[a]-1;
        --a;
        depth=0;
        for(b=a+2;b<n;b++) {
            U t=s[b];
            if(t==16 || t==0xbc || (t!=0x72 && word(t))) ++depth;
            if(t==17) {
                if(!depth) break;
                --depth;
            }
        }
        if(b==n || b==a+2) return 0;
        remaining=n-(b+1-a);
        if(remaining && (op==5 || (op>=13 && op<=16) || op>=24)) return 0;
        desk->command=op;
        desk->edit.n=b-a-2;
        for(i=0;i<desk->edit.n;i++) desk->edit.t[i]=s[a+2+i];
        if(!normalize() || !numeric()) return 0;
        if(!remaining) return 1;
        if(!toLine() || remaining+desk->edit.n+2>CAP) return 0;
        /* Parenthesize every intermediate, including negative scalars. */
        depth=desk->edit.n+2;
        if(a+depth>b+1) {
            for(i=n;i>b+1;i--) s[a+depth+i-b-2]=s[i-1];
        } else {
            for(i=b+1;i<n;i++) s[a+depth+i-b-1]=s[i];
        }
        n=remaining+depth;
        s[a++]=16;
        for(i=0;i<desk->edit.n;i++) s[a++]=desk->edit.t[i];
        s[a]=17;
    }
}
