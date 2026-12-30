/* PlusSix algebra, linked into the second page of the test application. */
#define entry evaluateSurds
#include "surds.c"
#undef entry

/* First page supplies current VAT pointers after reserving the FPS frame. */
#define INPUT (*(U **)0x9898)
#define STATE (*(U **)0x989a)
#define LAST 0
#define NEXT 32
#define LIMIT 28

static U append(U c) {
    if(desk->edit.n>=CAP) return 0;
    desk->edit.t[desk->edit.n++]=c;
    return 1;
}

static U prepare(U *p,U *last) {
    U i,j,n=p[0],enabled=0;
    if(!n || n>CAP || p[1]) return 0;
    p+=2;
    desk->edit.n=0;
    for(i=0;i<n;i++) {
        U c=p[i];
        if(c==0x72) {
            if(!last[0] || last[0]>LIMIT || !append(16)) return 0;
            for(j=1;j<=last[0];j++)
                if(!append(last[j]==0xf6?0x83:last[j])) return 0;
            if(!append(17)) return 0;
            enabled=1;
            continue;
        }
        if(c==0xef && i+1<n && p[i+1]==0x2e) { ++i; c=0x83; }
        if(c=='X' || c==0xbc || c==0x83) enabled=1;
        else if(!digit(c) && c!=16 && c!=17 && c!=0x70 && c!=0x71 &&
                c!=0xb0 && c!=0xf0 && c!=0x82 && c!=13) return 0;
        if(!append(c)) return 0;
    }
    return enabled;
}

/* Convert complete answers only. Count the extra byte the OS inserts for F6. */
static U encode(U *next) {
    U i,k=0,extra=0;
    for(i=0;i<desk->length;i++) {
        U c=desk->answer[i];
        if(c=='+') c=0x70;
        else if(c=='-') c=i?0x71:0xb0;
        else if(c=='^') c=0xf0;
        else if(c=='/') { c=0xf6; ++extra; }
        else if(c==16 && i+1<desk->length && desk->answer[i+1]=='(') {
            c=0xbc; ++i;
        } else if(c==')') c=17;
        else if(c!='X' && !digit(c)) return 0;
        if(k+extra>=LIMIT) return 0;
        next[++k]=c;
    }
    /* Reserve the last three bytes for an optional signed integer.
     * The surds bank bounds coefficients to +/-30000. */
    next[29]=0;
    if(k) {
        unsigned v=0;
        i=next[1]==0xb0?2:1;
        while(i<=k && digit(next[i])) v=10*v+(next[i++]-'0');
        if(i>k) {
            next[29]=next[1]==0xb0?2:1;
            next[30]=(U)v;
            next[31]=(U)(v>>8);
        }
    }
    return next[0]=k;
}

U entry(void *work) {
    U *state=STATE,*p=INPUT;
    unsigned i,n=*(unsigned *)p;
    /* Don't silently use an unrelated native real on unsupported Ans
     * chains. An integer shadow already has an equivalent TI value. */
    if(state[LAST] && !state[29]) {
        for(i=0;i<n;i++) if(p[2+i]==0x72) { state[NEXT]=255; break; }
    }
    desk->command=0;
    if(!prepare(p,state+LAST)) return 0;
    /* Errors in a recognized exact expression must not print TI's
     * numeric projection as though that were a symbolic answer. */
    state[NEXT]=255;
    if(!evaluateSurds(work)) return 0;
    return encode(state+NEXT);
}
