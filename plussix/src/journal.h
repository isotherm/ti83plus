/* The stable part of a Home history entry contains no RAM pointers.
 * Lengths count bytes in the native token stream or displayed text. */
#define KEEP 6
#define SHOW 64
#define SLOTS 5
typedef struct { U n,t[40]; } Source;
typedef struct { U n,t[SHOW]; } Result;
typedef struct { Source input; Result output; U split,command; } Record;
typedef struct { U name,real[9]; Result exact; } Hint;
typedef struct {
    U magic[4],count,head,mode;
    Record history[KEEP];
    Hint cache[SLOTS];
    U destination,original,prepared,zero,t[128];
    Source source;
    U pending,handled;
    Source fn;
} Journal;
#define OP ((U *)0x8478)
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
static void journalName(void) {
    OP[0]=0x15; OP[1]='P'; OP[2]='6'; OP[3]='H';
    OP[4]='O'; OP[5]='M'; OP[6]='E'; OP[7]=OP[8]=0;
}
static Journal *journal(void) {
    U *p;
    Journal *j;
    journalName(); p=lookup();
    if(!p || *(unsigned *)p!=sizeof(Journal)) return 0;
    j=(Journal *)(p+2);
    if(j->magic[0]!='P'||j->magic[1]!='6'||j->magic[2]!='J'||j->magic[3]!=1 ||
       j->count>KEEP || j->head>=KEEP) return 0;
    return j;
}
static U supported(U t) {
    return (t>='0' && t<=0x3a) || (t>='A' && t<='Z') ||
        t==0x70 || t==0x71 || t==0x72 || t==0x82 || t==0x83 ||
        t==0xb0 || t==0xf0 || t==16 || t==17 || t==13 || t==0x2b ||
        t==0xac || t==0xbc || t==0xc2 || t==0xc4 || t==0xbe || t==4;
}
