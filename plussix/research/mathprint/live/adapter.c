/* PlusSix algebra, linked into the second page of the test application. */
#define entry evaluateSurds
#include "surds.c"
#undef entry

/* First page supplies current VAT pointers after reserving the FPS frame. */
#define INPUT (*(U **)0x9898)
#define STATE (*(U **)0x989a)
#define BOUND_X (*(volatile U *)0x989c)
#define LAST 0
#define LIMIT CAP
#define SIGN (LIMIT+1)
#define NEXT (SIGN+3)

/* Normalize native tokens in the edit buffer. Only the current line can
 * name Ans. Z is a private placeholder, never accepted from the keypad. */
static U prepare(U *p,unsigned n,U saved) {
    unsigned i;
    U enabled=saved;
    if(!n || (saved && n>LIMIT)) return 0;
    desk->edit.n=0;
    for(i=0;i<n;i++) {
        U c=p[i];
        if(c==0xef && i+1<n && p[i+1]==0x2e) { ++i; c=0x83; }
        if(c=='X' && !saved && BOUND_X) return 0;
        if(c==0x72 && !saved) { enabled=2; c='Z'; }
        else if(c=='X' || c==0xbc || c==0x83) enabled|=1;
        else if(!digit(c) && c!=16 && c!=17 && c!=0x70 && c!=0x71 &&
                c!=0xb0 && c!=0xf0 && c!=0x82 && c!=13) return 0;
        if(desk->edit.n==CAP) {
            if(!saved && enabled) STATE[NEXT]=255;
            return 0;
        }
        desk->edit.t[desk->edit.n++]=c;
    }
    return enabled;
}

/* Type 02 consumes native tokens directly, including two-byte fractions. */
static U encode(U *next) {
    U i,k=0;
    for(i=0;i<desk->length;i++) {
        U c=desk->answer[i];
        if(c=='+') c=0x70;
        else if(c=='-') c=i?0x71:0xb0;
        else if(c=='^') c=0xf0;
        else if(c=='/') {
            if(k+2>LIMIT) return 0;
            next[++k]=0xef; c=0x2e;
        } else if(c==16 && i+1<desk->length && desk->answer[i+1]=='(') {
            c=0xbc; ++i;
        } else if(c==')') c=17;
        else if(c!='X' && !digit(c)) return 0;
        if(k>=LIMIT) return 0;
        next[++k]=c;
    }
    /* Reserve the last three bytes for an optional signed integer.
     * The surds bank bounds coefficients to +/-30000. */
    next[SIGN]=0;
    if(k) {
        unsigned v=0;
        i=next[1]==0xb0?2:1;
        while(i<=k && digit(next[i])) v=10*v+(next[i++]-'0');
        if(i>k) {
            next[SIGN]=next[1]==0xb0?2:1;
            next[SIGN+1]=(U)v;
            next[SIGN+2]=(U)(v>>8);
        }
    }
    return next[0]=k;
}

U entry(void *work) {
    U *state=STATE,*p=INPUT;
    unsigned i,n=*(unsigned *)p;
    /* Don't silently use an unrelated native real on unsupported Ans
     * chains. An integer shadow already has an equivalent TI value. */
    if(state[LAST] && !state[SIGN]) {
        for(i=0;i<n;i++) if(p[2+i]==0x72) { state[NEXT]=255; break; }
    }
    U mode=prepare(p+2,n,0);
    if(!mode || ((mode&2) && !state[LAST])) return 0;
    state[NEXT]=255;
    Work *w=work;
    desk->length=desk->split=desk->status=0;
    if(mode&2) {
        /* Parse once, then substitute the value at each reference. Reload
         * the input because the two parser passes share the edit buffer. */
        if(!prepare(state+1,state[LAST],1) ||
           !parse(w,&w->arg,desk->edit.t,desk->edit.n,0)) return 0;
        prepare(p+2,n,0);
    }
    if(!parse(w,&w->q,desk->edit.t,desk->edit.n,'Z')) return 0;
    show(&w->q);
    if(desk->status) return 0;
    return encode(state+NEXT);
}
