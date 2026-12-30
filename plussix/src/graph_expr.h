/* A graph is allowed to retain scalar parameters and native functions
 * which cannot be expanded as integer polynomials. Accept one complete
 * numeric expression only. Never copy STORE, commands, lists, strings,
 * Y references, or the second byte of a token into an equation. */
static U graphExpression(const U *s,U n) {
    U i,depth=0,need=1;
    if(!n || n>105) return 0;
    for(i=0;i<n;i++) {
        U c=s[i];
        if(digit(c) || (c>='A' && c<='Z') || c==0xac) {
            need=0;
        } else if(c==16 || c==0xbc || c==0xb2 || c==0xbe || c==0xbf ||
                  c==0xc2 || c==0xc4 || c==0xc7) {
            ++depth; need=1;
        } else if(c==0xb0 && need) {
            continue;
        } else if(need) return 0;
        else if(c==17) {
            if(!depth) return 0;
            --depth;
        } else if(c==0x70 || c==0x71 || c==0x82 || c==0x83 || c==0xf0) {
            need=1;
        } else if(c!=13) return 0;
    }
    if(need || depth) return 0;
    for(i=0;i<n;i++) desk->equation[i]=s[i];
    desk->size=n;
    return 1;
}
