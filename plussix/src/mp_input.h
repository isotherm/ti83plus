/* Home event 2 exposes the closed temporary program, never an active
 * MathPrint child field. Validate the whole line before compacting any
 * n/d separators. Keep TI's grouping. Leave foreign tokens untouched. */
static void mpInput(void) {
    U *p=submission();
    unsigned n,i,k;
    if(!p || p[1] || MODE==2) return;
    n=*p;
    for(k=i=0;i<n;i++,k++) {
        U c=p[2+i];
        if(c==0xef || c==0xbb) {
            if(++i==n) return;
            if(c==0xef && p[2+i]!=0x2e) return;
            if(c==0xbb) ++k;
        } else if(!supported(c) && c!=0x6a && c!=6 && c!=7 && c!=0x2c) return;
    }
    if(k==n || k>MAXLINE) return;
    for(k=i=0;i<n;i++) {
        U c=p[2+i];
        if(c==0xef) { c=0x83; ++i; }
        p[2+k++]=c;
        if(c==0xbb) p[2+k++]=p[2+(++i)];
    }
    *p=k;
    erase(p+2+k,n-k);
}
