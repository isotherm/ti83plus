#include "desk.h"
__at (0x98a0) Desk activeDesk;
#include "journal.h"
#define REQUEST (*(volatile U *)0x989e)
static U symbolic(void *scratch) __naked {
    scratch;
    __asm
        ex de,hl
        ld a,#2
        jp 0x9872
    __endasm;
}
static U extended(void *scratch) __naked {
    scratch;
    __asm
        ex de,hl
        ld a,#3
        jp 0x9872
    __endasm;
}
#define COL (*(volatile U *)0x86d7)
#define ROW (*(volatile U *)0x86d8)
static U key(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x4972
        pop ix
        ret
    __endasm;
}
static void wipe(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x4540
        pop ix
        ret
    __endasm;
}
static void glyph(U c) __naked {
    c;
    __asm
        push ix
        rst 0x28
        .dw 0x455e
        pop ix
        ret
    __endasm;
}
/* SFont_Len indexes the font by 8*glyph and returns pixels in B. */
static U pixels(U c) __naked {
    c;
    __asm
        push ix
        ld l,a
        ld h,#0
        add hl,hl
        add hl,hl
        add hl,hl
        rst 0x28
        .dw 0x4786
        ld a,b
        pop ix
        ret
    __endasm;
}
static void at(U x,U y) { COL=x; ROW=y; }
static void put(U c) { if (COL<=90) glyph(c); }
static void label(U x,U y,const char *s) {
    at(x,y);
    while (*s) put(*s++);
}
static void zero(U *p,unsigned n) { while(n--) *p++=0; }
static U *reserve(unsigned size) __naked {
    size;
    __asm
        push ix
        push hl
        rst 0x28
        .dw 0x42e5
        pop de
        ld bc,#512
        or a
        sbc hl,bc
        jr nc,check_size
        ld hl,#0
check_size:
        or a
        sbc hl,de
        jr nc,available_space
        ld de,#0
        jr not_enough
available_space:
        ld hl,(0x9824)
        push hl
        ex de,hl
        rst 0x28
        .dw 0x43a8
        pop de
not_enough:
        pop ix
        ret
    __endasm;
}
static void release(unsigned size) __naked {
    size;
    __asm
        push ix
        ex de,hl
        rst 0x28
        .dw 0x43a2
        pop ix
        ret
    __endasm;
}
static U compute(U *w) __naked {
    w;
    __asm
        ex de,hl
        xor a
        jp 0x9872
    __endasm;
}
#include "graph.h"
static U numeric(void) {
    U *w,ok=0,i;
    unsigned size=desk->command?360:1692;
    for(i=0;i<desk->edit.n;i++) {
        U t=desk->edit.t[i];
        if(t=='X' || t=='Y' || t==0xbc) size=360;
    }
    w=reserve(size);
    if (!w) return 0;
    w[0]=desk->book.mode; w[1]=desk->edit.n;
    *(U **)(w+2)=desk->edit.t;
    if(size==1692) ok=compute(w);
    if (ok) {
        desk->length=w[14]; desk->split=w[15];
        for (i=0;i<desk->length;i++) desk->answer[i]=w[16+i];
    }
    if(!ok) ok=symbolic(w);
    release(size);
    if(!ok && desk->command<=6) {
        w=reserve(1692);
        if(!w) return 0;
        ok=extended(w);
        release(1692);
    }
    if(ok && ((desk->command>=13 && desk->command<=16) || desk->command>=24)) ok=exportGraph();
    return ok;
}
static U character(U t) {
    switch(t) {
    case 4:return 0x1c;
    case 0x70:return '+'; case 0x71:case 0xb0:return '-';
    case 0x82:return '*'; case 0x83:return '/';
    case 0xf0:return '^'; case 16:return '('; case 17:return ')';
    case 0x3a:return '.'; case 0x2b:return ','; case 13:return '2';
    case 0xac:return 0xc4; case 0xbc:return 0x10;
    default:return t;
    }
}
#include "typeset.h"
#include "home.h"
U entry(void) {
    if(REQUEST==7) { restoreRules(); repairMath(); return 0; }
    if(REQUEST==6) { pretty(); return 1; }
    if(REQUEST==5) return extended(0);
    zero((U*)desk,sizeof(Desk));
    return home();
}
