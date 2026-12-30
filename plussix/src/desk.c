#include "desk.h"
__at (0x98a0) Desk activeDesk;
#define HISTORY_VIEW
#include "journal.h"
#define REQUEST (*(volatile U *)0x989e)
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
static U fontWidth(U c) __naked {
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
/* TI-83 Plus 1.16 and 1.19 use a four-pixel advance for all
 * decimal digits and capitals. Ask TI for variable-width glyphs. */
static U pixels(U c) {
    if((c>='0' && c<='9') || (c>='A' && c<='Z')) return 4;
    return fontWidth(c);
}
static void at(U x,U y) { COL=x; ROW=y; }
static void put(U c) { if (COL<=90) glyph(c); }
static void label(U x,U y,const char *s) {
    at(x,y);
    while (*s) put(*s++);
}
/* Both the desk and the clipped history viewport exceed one byte. */
static void zero(U *p,unsigned n) __naked {
    p;n;
    __asm
        ld b,d
        ld c,e
        dec bc
        ld (hl),#0
        ld d,h
        ld e,l
        inc de
        ldir
        ret
    __endasm;
}
#include "graph.h"
#include "glyphs.h"
#include "typeset.h"
#include "home.h"
static U language(void) __naked {
    __asm
        ld a,#4
        jp 0x9872
    __endasm;
}
U entry(void) {
    STRIP=0;
    if(REQUEST==9) return language();
    if(REQUEST==7) { restoreRules(); repairMath(); return 0; }
    if(REQUEST==6) { pretty(); return 1; }
    if(REQUEST==5) return language();
    zero((U*)desk,sizeof(Desk));
    if(REQUEST==2) return language();
    return home();
}
