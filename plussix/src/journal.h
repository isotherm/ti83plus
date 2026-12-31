/* Token records grow backwards from END. Offsets count bytes back
 * from END, so changing a definition or relocating the AppVar cannot
 * invalidate them. Logical order is head..0 then wrap..tail when
 * wrapped, otherwise head..tail. A pair never straddles the seam. */
#define KEEP 99
#define MAXLINE 128
#define LIMIT_BYTES 8192
#define FORMAL 1
#define INTEGRAL 5
#define TAYLOR 6
#define SOLUTION 7
#define ISFORMAL(k) ((k)==FORMAL || (k)==INTEGRAL || (k)==TAYLOR)
#define NUMBER 2
#define APPROX 3
#define MESSAGE 4
typedef struct {
    U magic[4],count,mode,pending,handled,destination,prepared,original;
    U fingerprint[9],fnLength;
    unsigned used,head,tail,wrap;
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
static U *scanBindings(Journal *j,U name,U *p) {
    while(p<END(j) && (*p&128)) {
        Record *r=(Record*)p;
        if(p+3>END(j) || r->in || !r->out || r->out>MAXLINE ||
           p+WIDTHOF(r)>END(j)) return 0;
        if((*p&127)==name) return p;
        p+=WIDTHOF(r);
    }
    return name?0:p;
}
#define bindings(j,k) scanBindings(j,k,BINDINGS(j))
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
static Journal *findJournal(U upgrade) {
    U *p;
    Journal *j;
    journalName(); p=lookup();
    U *base;
    unsigned cap;
    if(!p || *(unsigned *)p<23 || *(unsigned *)p>LIMIT_BYTES+256) return 0;
    j=(Journal *)(p+2);
    if(j->magic[0]!='P'||j->magic[1]!='6'||j->magic[2]!='J'||
       j->count>KEEP || j->fnLength>MAXLINE || j->used>SIZE(j)) return 0;
    if(upgrade && j->magic[3]==2 && j->used>=23+j->fnLength) return j;
    if(j->magic[3]!=3 || j->used<sizeof(Journal)+j->fnLength) return 0;
    base=FIRST(j);
    if(!base) return 0;
    cap=END(j)-base;
    if(j->head>cap || j->wrap>cap ||
       (j->wrap?(j->tail>=j->wrap || j->head>j->tail):j->tail>j->head)) return 0;
    return j;
}
#define journal() findJournal(0)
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
/* Traverse once for either an age or the newest store to a letter. */
static Record *seek(Journal *j,U age,U name) {
    unsigned at=j->head,n;
    U left=j->count;
    if(!age || age>left) return 0;
    while(left--) {
        Record *r=(Record*)(END(j)-at);
        if(at<3 || !r->in || r->in>MAXLINE || r->out>MAXLINE) return 0;
        n=WIDTHOF(r);
        if(n>at) return 0;
        if(name?r->kind==name:!--age) return r;
        at-=n;
        if(!at) at=j->wrap;
    }
    return 0;
}
#define record(j,k) seek(j,k,0)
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
/* Reuse small replies between callbacks. A substitution or long
 * reply gives its temporary space back immediately after use. */
static U scratch(Journal *j,unsigned n) {
    unsigned old=SIZE(j),want=j->used+n;
    if(old>=want && old-j->used<=16) return 1;
    if(old<want && !insert((U*)j+old,want-old)) return 0;
    if(old>want) erase((U*)j+want,old-want);
    SIZE(j)=want;
    return 1;
}
static U evict(Journal *j) {
    Record *r;
    if(j->count<=1) {
        j->count=0;
        j->head=j->tail=j->wrap=0;
        return 1;
    }
    r=record(j,j->count-1);
    if(!r) return 0;
    j->tail=END(j)-(U*)r-WIDTHOF(r);
    if(j->wrap && !j->tail) j->wrap=0;
    --j->count;
    return 1;
}
/* Keep the old contiguous v2 records in place relative to END. */
static U upgradeHistory(Journal *j) {
    U *base=scanBindings(j,0,(U*)j+23+j->fnLength);
    unsigned span;
    if(!base) return 0;
    span=END(j)-base;
    if(!insert((U*)j+23,6)) return 0;
    SIZE(j)+=6; j->used+=6;
    j->head=span;
    j->tail=j->wrap=0;
    j->magic[3]=3;
    return 1;
}
static Record *append(Journal *j,U kind,U n,U len,U reply) {
    unsigned bytes=3u+n+len+(kind>='A'?9:0),cap,room,grow,extra;
    U i,*p,*base,turn=0;
    Record *r;
    if(!n || n>MAXLINE || len>MAXLINE || !(base=FIRST(j))) return 0;
    cap=END(j)-base;
    /* Reserve the first pair and reply together. Reuse any
     * substitution tail before asking TI to move the heap. */
    if(!cap) {
        if(j->used+bytes>LIMIT_BYTES || !scratch(j,bytes+reply)) return 0;
        j->used+=bytes;
        cap=bytes;
        *base=0;
    } else if(!scratch(j,reply)) return 0;
    if(j->count==KEEP && !evict(j)) return 0;
    for(;;) {
        room=(j->wrap?j->tail:cap)-j->head;
        if(bytes<=room) break;
        if(!j->wrap && bytes<=j->tail) {
            turn=1;
            break;
        }
        /* Insert before the high segment only on growth. A full ring
         * can reuse the oldest slots with no VAT relocation. */
        grow=bytes-room;
        if(j->used+grow<=LIMIT_BYTES) {
            extra=grow;
            if(cap && grow<48 && j->used+48<=LIMIT_BYTES) extra=48;
            if(!insert(END(j)-j->head,extra)) {
                if(extra==grow || !insert(END(j)-j->head,grow)) return 0;
                extra=grow;
            }
            SIZE(j)+=extra;
            j->used+=extra;
            if(j->wrap) { j->wrap+=extra; j->tail+=extra; }
            else *base=0;
            break;
        }
        if(!j->count || !evict(j)) return 0;
    }
    p=submission();
    if(!p || p[0]!=n || p[1]) return 0;
    if(turn) { j->wrap=j->head; j->head=0; }
    j->head+=bytes;
    r=(Record*)(END(j)-j->head);
    r->kind=kind; r->in=n; r->out=len;
    for(i=0;i<n;i++) r->t[i]=p[i+2];
    ++j->count;
    /* Only request a refresh for a successful Home submission. */
    if(*(volatile U*)0x9b8b==0x60 && *(volatile unsigned*)0x9b88==0x7100 &&
       *(volatile U*)0x9b8a+2==*(volatile U*)0x9b8e) *(volatile U*)0x9b8b=0x61;
    return r;
}
#endif
