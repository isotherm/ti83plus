/* Native values are authoritative. Exact forms are reusable only while
 * their nine-byte native fingerprints agree with the OS objects. */
/* Included by language.c so both paths use one set of VAT routines. */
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
    Journal *j=findJournal(1);
    U *p;
    unsigned i;
    if(j) {
        if(j->magic[3]==2 && !upgradeHistory(j)) return 0;
        j->pending=j->handled=0;
        if(j->fingerprint[0]!=254) j->fingerprint[0]=255;
        scratch(j,0);
        return (j->mode&0xbf)<=2?j->mode:0;
    }
    journalName();
    p=create(sizeof(Journal));
    if(p) {
        for(i=0;i<sizeof(Journal);i++) p[i]=0;
        p[0]='P'; p[1]='6'; p[2]='J'; p[3]=3; ((Journal*)p)->used=sizeof(Journal);
    }
    return 0;
}
void saveMode(U m) {
    Journal *j=journal();
    if(j) j->mode=m;
}
U *substitute(U *src) {
    Journal *j=journal();
    if(j && j->handled==29 && *src==j->original) { j->handled=1; return 0; }
    if(!j || !j->prepared || j->original!=*src || SIZE(j)<j->used+130) return src;
    return END(j);
}
/* Only replace an existing, unarchived real after a successful TI store.
 * The full three-byte name is important. A dirty third byte can create
 * another VAT entry and relocate the live arithmetic frame. */
static void correctStore(U name) __naked {
    name;
    __asm
        push ix
        push af
        rst 0x28
        .dw 0x43ba
        pop af
        ld h,a
        ld l,#0
        ld (0x8478),hl
        ld h,l
        ld (0x847a),hl
        rst 0x28
        .dw 0x4ad4
        pop ix
        ret
    __endasm;
}
/* Convert the evaluator's transient glyph stream once, at the boundary. */
static U token(U c) {
    if(c=='-') return 0xb0;
    if(c=='/') return 0x83;
    if(c=='^') return 0xf0;
    if(c=='.') return 0x3a;
    if(c==0xc4) return 0xac;
    if(c==0x1a) return 0xb0;
    return c;
}
#define FPS (*(U **)0x9824)
U *publish(U *w) {
    Journal *j=journal();
    U i,dest,len=w[14],*p;
    unsigned frame=FPS-w;
    Record *r;
    if(!j) return w;
    dest=j->destination;
    j->prepared=j->destination=0;
    if(letter(dest)) {
        unbind(j,dest);
        w=FPS-frame;
    }
    if(w[4] && letter(dest)) {
        p=readReal(dest);
        if(p && !same(p,w+5)) {
            for(i=0;i<9;i++) OP[i]=w[i+5];
            correctStore(dest);
        }
    }
    j->fingerprint[0]=255;
    for(i=0;i<len;i++) if(!supported(token(w[16+i]))) return w;
    r=append(j,dest?dest:NUMBER,j->original,len,0);
    w=FPS-frame;
    if(r) {
        for(i=0;i<len;i++) VALUE(r)[i]=token(w[16+i]);
        for(i=0;i<9;i++) {
            j->fingerprint[i]=w[i+5];
            if(dest) VALUE(r)[len+i]=w[i+5];
        }
    }
    return w;
}
U *answerPtr(void) {
    Journal *j=journal();
    if(!j || !j->handled || SIZE(j)<j->used+2 || END(j)[0]>105 ||
       !END(j)[0] || SIZE(j)<j->used+2+END(j)[0]) return 0;
    return END(j);
}
void finishReply(void) {
    Journal *j=journal();
    if(j) { j->handled=0; scratch(j,0); }
}
void nativeHistory(void) {
    U i,*text=(U*)0x848e,*p;
    Journal *j;
    Record *r;
#ifdef NATIVE_MP
    /* A native fraction, complex value or list supersedes bare symbolic
     * Ans too. Do not send a non-real through the real formatter. */
    if(OP[0]&127) {
        j=journal();
        if(j) j->fingerprint[0]=254;
        return;
    }
#endif
    __asm
        push ix
        ld a,#14
        rst 0x28
        .dw 0x4999
        pop ix
    __endasm;
    j=journal();
    if(!j) return;
#ifdef NATIVE_MP
    /* A program result can be real but have no journalable input. */
    j->fingerprint[0]=254;
#else
    j->fingerprint[0]=255;
#endif
    scratch(j,0);
    p=submission();
    if(!p || !j->original || *p!=j->original) return;
    for(i=0;i<j->original;i++) if(!supported(p[i+2])) return;
    for(i=0;i<14 && text[i];i++) if(!supported(token(text[i]))) return;
    r=append(j,APPROX,j->original,i,0);
    if(r) while(i) { --i; VALUE(r)[i]=token(text[i]); }
}
