/* Build normalized TI mantissas once per seven-digit chunk. Keep the
 * exponent and four leading bytes. Exponent zero marks a zero chunk. */
void zeroPairs(U *dst,unsigned count);
void normalize(U *p);
void rows(U *dst,const U *x,const U *y,U m,U n) __sdcccall(0);
static U chunks(U *dst,const U *src,U n) {
    U count=0;
    while (n) {
        U odd=count&1;
        U size=n>7 ? 7 : n;
        U i=(size+odd+1)>>1;
        U e=135-odd;
        U *p=dst+4;
        *p=odd ? (*src++&240) : *src++;
        while (--i) *--p=*src++;
        while (p>dst+1) *--p=0;
        if (!odd && size==7) { *p&=15; --src; }
        if (!(p[0]|p[1]|p[2]|p[3])) e=0;
        else {
            while (!p[0]) {
                p[0]=p[1]; p[1]=p[2]; p[2]=p[3]; p[3]=0;
                e-=2;
            }
            if (p[0]<16) { normalize(p); --e; }
        }
        *dst=e; dst+=5;
        n-=size;
        ++count;
    }
    return count;
}
static void qs(U *p,const U *a,const U *b,U m,U n) {
    /* ceil(m/7)+ceil(n/7) <= 20 when m+n <= 127. */
    U x[100],i=chunks(x,a,m);
    U *y=x+5*i;
    U j=chunks(y,b,n);
    zeroPairs(p,(m+n+1)>>1);
    rows(p,x,y,i,j);
}
