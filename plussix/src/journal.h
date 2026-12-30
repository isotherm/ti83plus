/* Records contain native tokens. The newest record starts directly
 * after the header. A letter store adds its nine-byte VAT fingerprint. */
#define KEEP 99
#define MAXLINE 128
#define LIMIT_BYTES 8192
#define FORMAL 1
#define INTEGRAL 5
#define TAYLOR 6
#define ISFORMAL(k) ((k)==FORMAL || (k)==INTEGRAL || (k)==TAYLOR)
#define NUMBER 2
#define APPROX 3
#define MESSAGE 4
typedef struct {
    U magic[4],count,mode,pending,handled,destination,prepared,original;
    U fingerprint[9],fnLength;
    unsigned used;
} Journal;
typedef struct { U kind,in,out,t[1]; } Record;
#define FUNCTION(j) ((U *)(j)+sizeof(Journal))
#define BINDINGS(j) (FUNCTION(j)+(j)->fnLength)
#define FIRST(j) bindings(j,0)
#define END(j) ((U *)(j)+(j)->used)
#define SIZE(j) (((unsigned *)(j))[-1])
#define VALUE(r) ((r)->t+(r)->in)
#define WIDTHOF(r) (3u+(r)->in+(r)->out+((r)->kind>='A'?9:0))
#define OP ((U *)0x8478)
static U letter(U c) { return c>='A' && c<='Z'; }
#ifdef HISTORY_VIEW
/* Keep a single copy of VAT validation and age traversal in bank 4.
 * The short gate saves these parameter bytes even on a redraw. */
static void *view(Journal *j,unsigned age) __naked {
    j;age;
    __asm
        ld (0x989a),hl
        ld a,e
        ld (0x989c),a
        ld a,(0x989e)
        push af
        ld a,#17
        ld (0x989e),a
        ld a,#4
        call 0x9872
        pop af
        ld (0x989e),a
        ld de,(0x989a)
        ret
    __endasm;
}
#define journal() ((Journal*)view(0,0))
#define record(j,age) ((Record*)view(j,age))
#else
/* Pinned assignments precede the evictable pairs. Their high bit
 * distinguishes them from existing v2 records. No empty table cost. */
static U *bindings(Journal *j,U name) {
    U *p=BINDINGS(j);
    while(p<END(j) && (*p&128)) {
        Record *r=(Record*)p;
        if(p+3>END(j) || r->in || !r->out || r->out>MAXLINE ||
           p+WIDTHOF(r)>END(j)) return 0;
        if((*p&127)==name) return p;
        p+=WIDTHOF(r);
    }
    return name?0:p;
}
static U *lookup(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x42f1
        pop ix
        jr c,no_object
        ld a,b
        or a
        ret z
no_object:
        ld de,#0
        ret
    __endasm;
}
static U *readReal(U name) {
    U *p;
    OP[0]=0; OP[1]=name; OP[2]=OP[3]=0;
    if(name==0x72) {
        __asm
            push ix
            rst 0x28
            .dw 0x4b52
            pop ix
        __endasm;
    }
    p=lookup();
    if(!p || (p[0]&31)) return 0;
    return p;
}
static U same(U *a,U *b) {
    U i;
    for(i=0;i<9;i++) if(a[i]!=b[i]) return 0;
    return 1;
}
static void journalName(void) {
    OP[0]=0x15; OP[1]='P'; OP[2]='6'; OP[3]='H';
    OP[4]='I'; OP[5]='S'; OP[6]='T'; OP[7]=OP[8]=0;
}
static Journal *journal(void) {
    U *p;
    Journal *j;
    journalName(); p=lookup();
    if(!p || *(unsigned *)p<sizeof(Journal) || *(unsigned *)p>LIMIT_BYTES+256) return 0;
    j=(Journal *)(p+2);
    if(j->magic[0]!='P'||j->magic[1]!='6'||j->magic[2]!='J'||j->magic[3]!=2 ||
       j->count>KEEP || j->fnLength>MAXLINE || j->used<sizeof(Journal)+j->fnLength || j->used>SIZE(j) || !FIRST(j)) return 0;
    return j;
}
#endif
static U supported(U t) {
    return (t>='0' && t<=0x3a) || (t>='A' && t<='Z') ||
        t==0x70 || t==0x71 || t==0x72 || t==0x82 || t==0x83 ||
        t==0xb0 || t==0xf0 || t==16 || t==17 || t==13 || t==0x2b ||
        t==0xb2 || t==0xbf || t==0xc7 || t==0xac || t==0xbc || t==0xc2 || t==0xc4 || t==0xbe || t==4;
}
#ifndef HISTORY_VIEW
static U *submission(void) {
    OP[0]=5; OP[1]='#'; OP[2]=OP[3]=0;
    return lookup();
}
static Record *record(Journal *j,U age) {
    U *p=FIRST(j);
    if(!age || age>j->count) return 0;
    for(;;) {
        Record *r=(Record *)p;
        if(p+3>END(j) || r->in>MAXLINE || r->out>MAXLINE ||
           p+WIDTHOF(r)>END(j)) return 0;
        if(!--age) return r;
        p+=WIDTHOF(r);
    }
}
/* SDCC passes pointer in HL, byte count in DE. No live pointers into
 * movable RAM may be retained across these calls. */
static U insert(U *at,unsigned n) __naked {
    at;n;
    __asm
        push ix
        push hl
        push de
        rst 0x28
        .dw 0x42e5
        pop de
        ld bc,#512
        or a
        sbc hl,bc
        jr c,full
        sbc hl,de
        jr c,full
        pop hl
        ex de,hl
        rst 0x28
        .dw 0x42f7
        pop ix
        ld a,#1
        ret
full:
        pop hl
        pop ix
        xor a
        ret
    __endasm;
}
static void erase(U *at,unsigned n) __naked {
    at;n;
    __asm
        push ix
        rst 0x28
        .dw 0x4357
        pop ix
        ret
    __endasm;
}
static void unbind(Journal *j,U name) {
    Record *r=(Record*)bindings(j,name);
    if(r) {
        unsigned size=WIDTHOF(r);
        erase((U*)r,size);
        SIZE(j)-=size; j->used-=size;
    }
}
static U scratch(Journal *j,U n) {
    unsigned old=SIZE(j),want=j->used+n;
    if(old<want && !insert((U*)j+old,want-old)) return 0;
    if(old>want) erase((U*)j+want,old-want);
    SIZE(j)=want;
    return 1;
}
static void moveRecords(U *dest,U *src,unsigned n) __naked {
    dest;src;n;
    __asm
        ex de,hl
        pop af
        pop bc
        push af
        ld a,b
        or c
        ret z
        ldir
        ret
    __endasm;
}
static Record *append(Journal *j,U kind,U n,U len,U tail) {
    unsigned bytes=3u+n+len+(kind>='A'?9:0);
    U i,*p;
    Record *r;
    if(!n || n>MAXLINE || len>MAXLINE) return 0;
    while(j->count>=KEEP || j->used+bytes>LIMIT_BYTES) {
        r=record(j,j->count);
        if(!r) return 0;
        j->used-=WIDTHOF(r);
        --j->count;
    }
    if(!scratch(j,0)) return 0;
    r=(Record*)FIRST(j);
    /* Reserve the reply in the same move. Its bytes settle after the
     * last record when the following submission has been relocated. */
    if(!insert((U*)r,bytes+tail)) return 0;
    if(tail) {
        U *src=(U*)r+bytes+tail;
        moveRecords((U*)r+bytes,src,END(j)-(U*)r);
    }
    SIZE(j)+=bytes+tail;
    j->used+=bytes;
    p=submission();
    if(!p || p[0]!=n || p[1]) {
        if(tail) erase(END(j),tail);
        erase((U*)r,bytes);
        SIZE(j)-=bytes+tail; j->used-=bytes;
        return 0;
    }
    r->kind=kind; r->in=n; r->out=len;
    for(i=0;i<n;i++) r->t[i]=p[i+2];
    ++j->count;
    return r;
}
#endif
