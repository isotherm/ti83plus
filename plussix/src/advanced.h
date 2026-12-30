/* Small exact systems, Gaussian arithmetic and first-order ODEs.
 * Inputs are comma-separated constant expressions in row-major order. */
static Z det2(Z a,Z b,Z c,Z d) { return plus(times(a,d),-times(b,c)); }
static U advanced(Arena *w,U *s,U n,U op) {
    Z m[9],a,b,c,d,x,y,z;
    U i=0,k;
    while(n) {
        k=find(s,n,0x2b);
        if(i>=9 || !constant(w,s,k,&m[i++]) || k+1==n) return 0;
        if(k==n) break;
        s+=k+1; n-=k+1;
    }
    if(i==3 && op==23) {
        /* y' = a y + b, y(0) = c */
        a=m[0]; b=m[1]; c=m[2];
        text("Y=");
        if(!a) {
            clear(&w->p); w->p.c[0]=c; w->p.c[1]=b;
            printPoly(&w->p); return 1;
        }
        x=plus(times(a,c),b);
        if(!x) { num(c); return 1; }
        out('('); ratio(x,a); text(")e^("); num(a); text("X)");
        if(b) { text("+("); ratio(-b,a); out(')'); }
        return 1;
    }
    if(i<4) return 0;
    a=m[0]; b=m[1]; c=m[2]; d=m[3];
    if(i==9 && op==18) {
        x=times(a,det2(m[4],m[5],m[7],m[8]));
        y=times(b,det2(d,m[5],m[6],m[8]));
        z=times(c,det2(d,m[4],m[6],m[7]));
        num(plus(plus(x,-y),z)); return 1;
    }
    if(op==20 && i==6) {
        /* aX+bY=c, dX+eY=f */
        z=det2(a,b,d,m[4]);
        if(!z) return 0;
        text("X="); ratio(det2(c,b,m[5],m[4]),z);
        text(", Y="); ratio(det2(a,c,d,m[5]),z);
        return 1;
    }
    if(i!=4) return 0;
    if(op==18 || op==19) {
        z=det2(a,b,c,d);
        if(op==18) { num(z); return 1; }
        if(!z) return 0;
        text("[["); ratio(d,z); out(','); ratio(-b,z);
        text("]["); ratio(-c,z); out(','); ratio(a,z); text("]]");
        return 1;
    }
    if(op==21 || op==22) {
        z=1;
        if(op==22) {
            z=plus(times(c,c),times(d,d));
            if(!z) return 0;
            d=-d;
        }
        x=det2(a,b,d,c);
        y=plus(times(a,d),times(b,c));
        ratio(x,z);
        if(y) {
            if(y>0) out('+');
            ratio(y,z); out('i');
        }
        return 1;
    }
    return 0;
}
/* Divide by qX-p if possible. Candidates are small coprime integers.
 * Work on a copy so an inexact trial never damages the polynomial. */
static U linearFactor(Poly *p,Poly *trial,Z q,Z root) {
    U i=deg(p);
    Z x=0;
    clear(trial);
    while(i) {
        x=plus(p->c[i],times(x,root));
        if(desk->status) return 0;
        if(x && !(x=exactQuotient(x,q))) return 0;
        trial->c[--i]=x;
    }
    return plus(p->c[0],times(x,root))==0 && !desk->status;
}
