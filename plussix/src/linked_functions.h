/* Reuse the calculus bank for elementary functions. Convert only the
 * grammar emitted by elementary(), omitting the integration constant. */
static U linkedFunction(Arena *w,U *s,U n,U action) {
    U i=0,k=0,negative=s[0]==0xb0,ok,op=action==5?7:8;
    U old=desk->command;
    /* A referenced curve is grouped by the equation compiler. */
    if(n>=3 && s[0]==16 && s[n-1]==17) {
        ++s; n-=2;
        negative=s[0]==0xb0;
    }
    if(negative) { ++s; --n; }
    if(!n) return 0;
    desk->command=op;
    ok=elementary(w,s,n,op);
    desk->command=old;
    if(!ok || desk->status) return 0;
    n=desk->length;
    s=desk->answer;
    if(op==8) {
        if(n<3 || s[n-1]!='C' || s[n-2]!='+') return 0;
        n-=2;
    }
    if(negative) {
        desk->equation[k++]=0xb0;
        desk->equation[k++]=16;
    }
    for(;i<n;i++) {
        U c=s[i];
        if(c=='(') c=16;
        else if(c==')') c=17;
        else if(c=='-') c=(!i || s[i-1]=='(' || s[i-1]=='/')?0xb0:0x71;
        else if(c=='+') c=0x70;
        else if(c=='/') c=0x83;
        else if(c=='^') c=0xf0;
        else if(c=='s' || c=='c') { c=c=='s'?0xc2:0xc4; i+=3; }
        else if(c=='l') { c=0xbe; i+=2; }
        else if(c!='X' && !digit(c)) return 0;
        desk->equation[k++]=c;
    }
    if(negative) desk->equation[k++]=17;
    desk->size=k;
    return k!=0;
}
