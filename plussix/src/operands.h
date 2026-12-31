/* Native bracketed matrices and a+bi literals inside explicit commands.
 * Read constants directly so a second operand can share the FPS arena.
 * Never reinterpret a TI matrix variable or an ordinary Home expression. */
static U literal(const U *s,U n,Rat *v,U imaginary) {
    U i=0,negative=n && s[0]==0xb0;
    Z a=0,b=1;
    if(negative) i++;
    if(i<n && digit(s[i])) {
        do { a=plus(times(a,10),s[i++]-'0'); } while(i<n && digit(s[i]));
    } else if(imaginary) a=1;
    else return 0;
    if(imaginary && i<n && s[i]==0x2c) { ++i; imaginary=0; }
    if(i<n && s[i]==0x83) {
        ++i; b=0;
        while(i<n && digit(s[i])) b=plus(times(b,10),s[i++]-'0');
    }
    if(imaginary && i<n && s[i]==0x2c) { ++i; imaginary=0; }
    if(i!=n || imaginary || !b || desk->status) return 0;
    set(v,negative?-a:a,b);
    return 1;
}
static U rectangular(U *s,U n,Rat *v) {
    U i=0,j=0;
    if(n>=2 && s[0]==16 && s[n-1]==17) { ++s; n-=2; }
    if(!n) return 0;
    set(v,0,1); set(v+1,0,1);
    for(i=0;i<n && s[i]!=0x2c;i++);
    if(i==n) return literal(s,n,v,0);
    for(i=0;i<n && s[i]!=0x70 && s[i]!=0x71;i++);
    if(i<n) {
        if(!literal(s,i,v,0)) return 0;
        j=s[i]==0x71;
        ++i;
    } else i=0;
    if(!literal(s+i,n-i,v+1,1)) return 0;
    if(j) v[1].n=-v[1].n;
    return 1;
}
static U matrix(U *s,U n,Rat *v,U *rows,U *cols) {
    U i=1,start,width;
    if(n>=2 && s[0]==16 && s[n-1]==17) { ++s; n-=2; }
    if(n<5 || *s!=6) return 0;
    *rows=*cols=0;
    while(i<n && s[i]==6) {
        ++i;
        if(++*rows>4) return 0;
        width=0;
        for(;;) {
            start=i;
            while(i<n && s[i]!=0x2b && s[i]!=7) ++i;
            if(i==n || ++width>5 || !literal(s+start,i-start,v++,0)) return 0;
            if(s[i++]==7) break;
        }
        if(*cols && width!=*cols) return 0;
        *cols=width;
    }
    return *rows && i+1==n && s[i]==7;
}
static U matrixCommand(Arena *w,U *s,U n,U op) {
    U i,j,k,a,b,c,d,comma=n,depth=0;
    Rat *left=(Rat*)desk->equation,*right=(Rat*)w,t,z;
    if(op==21) {
        for(i=0;i<n;i++) {
            if(s[i]==6) ++depth;
            if(s[i]==7 && depth) --depth;
            if(!depth && s[i]==0x2b) { comma=i; break; }
        }
    }
    if(!matrix(s,comma,left,&a,&b)) return 0;
    if(op<=20) return b==a+(op==20) && eliminate(right,left,a*b,op);
    if(op!=21 || comma==n || !matrix(s+comma+1,n-comma-1,right,&c,&d) || b!=c || d>4) return 0;
    out('[');
    for(i=0;i<a;i++) {
        out('[');
        for(j=0;j<d;j++) {
            set(&z,0,1);
            for(k=0;k<b;k++) {
                product(&t,left+i*b+k,right+k*d+j,0);
                sum(&z,&z,&t,0);
            }
            if(j) out(',');
            show(&z);
        }
        out(']');
    }
    out(']');
    return 1;
}
