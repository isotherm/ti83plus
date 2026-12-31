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
