/* Native values are authoritative. Exact forms are reusable only while
 * their nine-byte native fingerprints agree with the OS objects. */
typedef unsigned char U;
#include "journal.h"
static U *create(unsigned bytes) __naked {
    bytes;
    __asm
        push ix
        push hl
        rst 0x28
        .dw 0x42f1
        pop hl
        jr nc,skip_create
        push hl
        call _journalName
        rst 0x28
        .dw 0x42e5
        pop de
        or a
        sbc hl,de
        jr c,skip_create
        ld bc,#1024
        sbc hl,bc
        jr c,skip_create
        ex de,hl
        rst 0x28
        .dw 0x4e6a
        inc de
        inc de
        pop ix
        ret
skip_create:
        ld de,#0
        pop ix
        ret
    __endasm;
}
U initHome(void) {
    Journal *j=journal();
    U *p;
    unsigned i;
    if(j) {
        j->pending=j->handled=0;
        for(i=0;i<SLOTS;i++) j->cache[i].name=0;
        return j->mode<=2?j->mode:0;
    }
    journalName();
    p=create(sizeof(Journal));
    if(p) {
        for(i=0;i<sizeof(Journal);i++) p[i]=0;
        p[0]='P'; p[1]='6'; p[2]='J'; p[3]=1;
    }
    return 0;
}
void saveMode(U m) {
    Journal *j=journal();
    if(j) j->mode=m;
}
static U letter(U c) { return c>='A' && c<='Z'; }
static U match(Hint *h) {
    U *p,i;
    OP[0]=0; OP[1]=h->name; OP[2]=OP[3]=0;
    if(h->name==0x72) {
        __asm
            push ix
            rst 0x28
            .dw 0x4b52
            pop ix
        __endasm;
    }
    p=lookup();
    if(!p || (p[0]&31)) return 0;
    for(i=0;i<9;i++) if(h->real[i]!=p[i]) return 0;
    return 1;
}
static U convert(U t) {
    switch(t) {
        case '-':return 0xb0;
        case '/':return 0x83;
        default:return t>='0' && t<='9'?t:0;
    }
}
static U expand(Journal *j,U name,U pos) {
    U k,i;
    for(k=0;k<SLOTS;k++) {
        Hint *h=j->cache+k;
        if(h->name!=name) continue;
        if(!match(h)) { h->name=0; return 0; }
        if(!h->exact.n || h->exact.n>SHOW || pos+h->exact.n+2>128) return 0;
        j->t[pos++]=16;
        for(i=0;i<h->exact.n;i++) {
            U t=convert(h->exact.t[i]);
            if(!t) return 0;
            j->t[pos++]=t;
        }
        j->t[pos++]=17;
        return pos;
    }
    return 0;
}
/* Capture dependencies before TI replaces Ans or the store destination. */
U prepareLine(void) {
    Journal *j=journal();
    U *p,n,i,pos=0,dest=0,changed=0;
    if(!j) return 0;
    U cmd=j->pending;
    j->pending=0;
    j->original=j->prepared=j->destination=j->handled=0;
    j->source.n=0;
    OP[0]=5; OP[1]='#'; OP[2]=OP[3]=0;
    p=lookup();
    if(!p || p[1] || !*p || *p>128) return 0;
    n=j->original=*p; p+=2;
    if(n<=40) {
        j->source.n=n;
        for(i=0;i<n;i++) j->source.t[i]=p[i];
    }
    if(cmd && cmd<=26 && n<=40) { j->handled=cmd; return 1; }
    if(n>2 && p[n-2]==4 && letter(p[n-1])) {
        dest=p[n-1]; n-=2; changed=1;
    }
    for(i=0;i<n;i++) {
        U t=p[i];
        if(pos>=128) return 0;
        if(letter(t) || t==0x72) {
            pos=expand(j,t,pos);
            if(!pos) return 0;
            changed=1;
        } else if((t>='0' && t<=0x3a) || t==16 || t==17 || t==0xb0 ||
                  t==0x70 || t==0x71 || t==0x82 || t==0x83 || t==0xf0 ||
                  t==12 || t==13 || t==15) j->t[pos++]=t;
        else return 0;
    }
    if(changed) {
        j->destination=dest;
        j->zero=0; j->prepared=pos;
    }
    return 0;
}
U *substitute(U *src) {
    Journal *j=journal();
    if(!j || !j->prepared || j->prepared>128 || j->original!=*src) return src;
    return &j->prepared;
}
static void cache(Hint *h,U name,U *real,Result *v) {
    U i;
    h->name=0;
    if(!v->n) return;
    for(i=0;i<9;i++) h->real[i]=real[i];
    h->exact=*v;
    h->name=name;
}
void publish(U *w) {
    Journal *j=journal();
    U i,dest;
    Record *r;
    if(!j) return;
    dest=j->destination;
    j->prepared=j->destination=0;
    j->head=j->head?j->head-1:KEEP-1;
    if(j->count<KEEP) ++j->count;
    r=&j->history[j->head];
    r->input=j->source; r->command=0;
    r->split=w[15];
    r->output.n=w[14]<=SHOW?w[14]:0;
    for(i=0;i<r->output.n;i++) r->output.t[i]=w[16+i];
    j->cache[0].name=0;
    if(!w[4]) return;
    cache(&j->cache[0],0x72,w+5,&r->output);
    if(dest && letter(dest)) {
        U slot=1;
        for(i=1;i<SLOTS;i++) {
            if(j->cache[i].name==dest) { slot=i; break; }
            if(!j->cache[i].name) slot=i;
        }
        OP[0]=0; OP[1]=dest; OP[2]=OP[3]=0;
        U *p=lookup();
        j->cache[slot].name=0;
        if(!p) return;
        for(i=0;i<9;i++) if(p[i]!=w[i+5]) return;
        cache(j->cache+slot,dest,p,&r->output);
    }
}
U *answerPtr(void) {
    Journal *j=journal();
    if(!j || !j->handled || !j->t[0] || j->t[0]>105) return 0;
    j->handled=0;
    return j->t;
}
