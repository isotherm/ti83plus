/* Reduced rationals. Copy operands before writing so elimination can
 * update a cell in place. Denominators are positive throughout. */
typedef struct { Z n,d; } Rat;
static void set(Rat *r,Z n,Z d) {
    Z g;
    if(!d) { desk->status=1; d=1; }
    g=gcd(n,d);
    if(d<0) g=-g;
    r->n=n/g; r->d=d/g;
}
static void product(Rat *r,const Rat *a,const Rat *b,U divide) {
    Z x=a->n,y=a->d,u=divide?b->d:b->n,v=divide?b->n:b->d;
    Z g,h;
    if(!v) { desk->status=1; return; }
    g=gcd(x,v); h=gcd(u,y);
    set(r,times(x/g,u/h),times(y/h,v/g));
}
static void sum(Rat *r,const Rat *a,const Rat *b,U subtract) {
    Z g=gcd(a->d,b->d),x=b->d/g,y=a->d/g;
    set(r,plus(times(a->n,x),times(subtract?-b->n:b->n,y)),times(a->d,x));
}
static void show(const Rat *r) { ratio(r->n,r->d); }

/* The arguments reside in the unused equation buffer until all parser
 * calls have finished. The augmented matrix then owns the FPS arena. */
static U eliminate(Rat *m,Rat *v,U count,U op) {
    U n,i,j,k,width,r;
    Rat a,b,det;
    for(n=1;n<=4;n++) if(n*(n+(op==20))==count) break;
    if(n>4) return 0;
    width=op==19?2*n:n+(op==20);
    for(i=0;i<n;i++) for(j=0;j<width;j++) {
        if(op==19 && j>=n) set(m+i*width+j,j==i+n,1);
        else m[i*width+j]=*v++;
    }
    set(&det,1,1);
    for(k=0;k<n;k++) {
        Rat *pivot=m+k*width;
        for(r=k;r<n && !m[r*width+k].n;r++);
        if(r==n) {
            if(op!=18) return 0;
            out('0'); return 1;
        }
        if(r!=k) {
            det.n=-det.n;
            for(j=k;j<width;j++) {
                a=pivot[j]; pivot[j]=m[r*width+j]; m[r*width+j]=a;
            }
        }
        a=pivot[k];
        if(op==18) product(&det,&det,&a,0);
        for(j=k;j<width;j++) product(pivot+j,pivot+j,&a,1);
        for(i=op==18?k+1:0;i<n;i++) {
            Rat *row=m+i*width;
            if(i==k || !row[k].n) continue;
            a=row[k];
            for(j=k;j<width;j++) {
                product(&b,&a,pivot+j,0);
                sum(row+j,row+j,&b,1);
            }
        }
        if(desk->status) return 0;
    }
    if(op==18) show(&det);
    else if(op==20) {
        for(i=0;i<n;i++) {
            if(i) text(", ");
            out("XYZW"[i]); out('='); show(m+i*width+n);
        }
    } else {
        out('[');
        for(i=0;i<n;i++) {
            out('[');
            for(j=n;j<width;j++) {
                if(j!=n) out(',');
                show(m+i*width+j);
            }
            out(']');
        }
        out(']');
    }
    return 1;
}
static U gaussian(Rat *v,U op) {
    Rat a,b,x,y,z;
    if(op==22) {
        product(&a,v+2,v+2,0); product(&b,v+3,v+3,0);
        sum(&z,&a,&b,0);
        if(!z.n) return 0;
        v[3].n=-v[3].n;
    }
    product(&a,v,v+2,0); product(&b,v+1,v+3,0);
    sum(&x,&a,&b,1);
    product(&a,v,v+3,0); product(&b,v+1,v+2,0);
    sum(&y,&a,&b,0);
    if(op==22) { product(&x,&x,&z,1); product(&y,&y,&z,1); }
    if(x.n || !y.n) show(&x);
    if(y.n) {
        if(y.n>0 && x.n) out('+');
        if(absz(y.n)!=1) num(y.n);
        else if(y.n<0) out('-');
        out('i');
        if(y.d!=1) { out('/'); num(y.d); }
    }
    return 1;
}
