#include "desk.h"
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
        .dw 0x4546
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
static void at(U x,U y) { COL=x; ROW=y; }
static void put(U c) { if (COL<=90) glyph(c); }
static void label(U x,U y,const char *s) {
    at(x,y);
    while (*s) put(*s++);
}
static void zero(U *p,unsigned n) { while(n--) *p++=0; }
/* Only this active app uses the backup screen. Save the book to a
 * versioned AppVar on exit. An archived book remains read-only. */
static Book *storage(U create) __naked {
    create;
    __asm
        push ix
        push af
        ld hl,#book_name
        ld de,#0x8478
        ld bc,#9
        ldir
        rst 0x28
        .dw 0x42f1
        jr c,missing_book
        pop af
        ld a,b
        or a
        jr nz,no_book
        ex de,hl
        ld a,(hl)
        cp #39
        jr nz,no_book
        inc hl
        ld a,(hl)
        dec a
        jr nz,no_book
        inc hl
        ld de,#signature
        ld b,#4
check_book:
        ld a,(de)
        cp (hl)
        jr nz,no_book
        inc hl
        inc de
        djnz check_book
        ld de,#-4
        add hl,de
        ex de,hl
        pop ix
        ret
missing_book:
        pop af
        or a
        jr z,no_book
        rst 0x28
        .dw 0x42e5
        ld de,#850
        or a
        sbc hl,de
        jr c,no_book
        ld hl,#book_name
        ld de,#0x8478
        ld bc,#9
        ldir
        ld hl,#295
        rst 0x28
        .dw 0x4e6a
        inc de
        inc de
        pop ix
        ret
no_book:
        ld de,#0
        pop ix
        ret
book_name:
        .db 0x15
        .ascii "PLUS6H"
        .db 0,0
signature:
        .ascii "P6H1"
    __endasm;
}
static U *reserve(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x42e5
        ld de,#2204
        or a
        sbc hl,de
        ld de,#0
        jr c,not_enough
        ld hl,(0x9824)
        push hl
        ld hl,#1692
        rst 0x28
        .dw 0x43a8
        pop de
not_enough:
        pop ix
        ret
    __endasm;
}
static void release(void) __naked {
    __asm
        push ix
        ld de,#1692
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
static U algebra(U *w) __naked {
    w;
    __asm
        ex de,hl
        ld a,#2
        jp 0x9872
    __endasm;
}
#include "graph.h"
static U numeric(void) {
    U *w=reserve(),ok,i;
    if (!w) return 0;
    w[0]=desk->book.mode; w[1]=desk->edit.n;
    *(U **)(w+2)=desk->edit.t;
    ok=desk->command ? 0 : compute(w);
    if (ok) {
        desk->length=w[14]; desk->split=w[15];
        for (i=0;i<desk->length;i++) desk->answer[i]=w[16+i];
    }
    if(!ok) ok=algebra(w);
    release();
    if(ok && ((desk->command>=13 && desk->command<=16) || desk->command>=24)) ok=exportGraph();
    return ok;
}
static U token(U k) {
    if (k>=0x8e && k<=0x97) return k-0x8e+'0';
    if (k>=0x9a && k<=0xb3) return k-0x9a+'A';
    switch(k) {
    case 0x80:return 0x70; case 0x81:return 0x71;
    case 0x82:case 0x83:return k;
    case 0x84:return 0xf0; case 0x85:return 16; case 0x86:return 17;
    case 0x8b:return 0x2b; case 0x8c:return 0xb0; case 0x8d:return 0x3a;
    case 0xb4:return 'X'; case 0xbd:return 13; case 0xbe:return 0xbc;
    case 0xb7:return 0xc2; case 0xb9:return 0xc4; case 0xbf:return 0xbe;
    default:return 0;
    }
}
static U character(U t) {
    switch(t) {
    case 0x70:return '+'; case 0x71:case 0xb0:return '-';
    case 0x82:return '*'; case 0x83:return '/';
    case 0xf0:return '^'; case 16:return '('; case 17:return ')';
    case 0x3a:return '.'; case 0x2b:return ','; case 13:return '2';
    case 0xbc:return 0x10;
    default:return t;
    }
}
static void drawTokens(void) {
    U i,first=desk->cursor>14 ? desk->cursor-14 : 0,raised=0,t;
    at(1,16);
    if (first) put('<');
    for(i=first;i<=desk->edit.n && COL<90;i++) {
        if(i==desk->cursor) put('|');
        if(i==desk->edit.n) break;
        t=desk->edit.t[i];
        if(t==0xf0) { raised=1; continue; }
        if(t==0xbc) { put(0x10); put('('); continue; }
        if(t==0xc2 || t==0xc4 || t==0xbe) {
            label(COL,16,t==0xc2?"sin(":t==0xc4?"cos(":"ln(");
            continue;
        }
        if(t==13 || raised) ROW=10;
        put(character(t));
        ROW=16;
        if(i+1==desk->edit.n || desk->edit.t[i+1]<'0' || desk->edit.t[i+1]>'9') raised=0;
    }
}
static void segment(U x,U y,U start,U count) {
    at(x,y);
    while(count--) put(desk->answer[start++]);
}
static void draw(void) {
    U n=desk->split,len=desk->length,d=len-n-1,width=n>d?n:d,i;
    wipe();
    label(0,0,"PlusSix");
    label(42,0,desk->book.mode?"Exact":"Auto");
    if(desk->age) { at(82,0); put('0'+desk->age); }
    drawTokens();
    if(desk->status) label(1,35,"Unevaluated");
    else if(n && width<=16) {
        U left=92-width*5;
        segment(left+(width-n)*2,26,0,n);
        at(left,32);
        for(i=0;i<width;i++) put('-');
        segment(left+(width-d)*2,38,n+1,d);
    } else if(len) {
        if(len<=17) segment(92-5*len,34,0,len);
        else {
            segment(1,28,desk->pan,18);
            if(len>desk->pan+18) segment(1,37,desk->pan+18,len-desk->pan-18);
        }
    }
    label(0,55,len>36?"TRACE more   Up recall":"MATH algebra VARS calc");
}
static void recall(U age) {
    if(age>desk->book.count) return;
    desk->age=age;
    if(age) desk->edit=desk->book.history[age-1];
    else desk->edit.n=0;
    desk->cursor=desk->edit.n;
    desk->length=desk->split=desk->status=desk->pan=0;
}
static void remember(void) {
    U i;
    if(desk->age) return;
    if(desk->book.count<HISTORY) ++desk->book.count;
    for(i=desk->book.count-1;i;i--) desk->book.history[i]=desk->book.history[i-1];
    desk->book.history[0]=desk->edit;
    desk->age=1;
}
static U advancedMenu(void) {
    U k;
    wipe();
    label(0,0,"Advanced");
    label(0,8,"1 Det 2x2 or 3x3");
    label(0,16,"2 Inverse 2x2");
    label(0,24,"3 Solve 2x3");
    label(0,32,"4 Complex product");
    label(0,40,"5 Complex quotient");
    label(0,48,"6 Y'=aY+b, Y(0)=c");
    label(0,56,"CLEAR cancel");
    k=key();
    return k>=0x8f && k<=0x94 ? k-0x8f+18 : 255;
}
static U calcMenu(void) {
    U k;
    wipe();
    label(0,0,"Calculus");
    label(0,8,"1 Derivative P[,n]");
    label(0,16,"2 Integral");
    label(0,24,"3 Definite P,a,b");
    label(0,32,"4 Limit P,x");
    label(0,40,"5 Maclaurin P,n");
    label(0,48,"6 Partial d/dX");
    label(0,56,"CLEAR cancel");
    k=key();
    return k>=0x8f && k<=0x94 ? k-0x8f+7 : 255;
}
static U choose(void) {
    U k;
    wipe();
    label(0,0,"Algebra");
    label(0,8,"1 Expand / collect");
    label(0,16,"2 Factor");
    label(0,24,"3 Solve = 0");
    label(0,32,"4 Divide P,Q");
    label(0,40,"5 Value P,x");
    label(0,48,"6 Define F(X)");
    label(0,56,"7 Evaluate F at x");
    k=key();
    return k>=0x8f && k<=0x95 ? k-0x8f : 255;
}
void entry(void) {
    Book *b;
    U k,t,i;
    zero((U*)desk,sizeof(Desk));
    desk->book.mode=1;
    b=storage(0);
    if(b && b->mode<=1 && b->count<=HISTORY && b->fn.n<=CAP) {
        for(i=0;i<b->count && b->history[i].n<=CAP;i++);
        if(i==b->count) desk->book=*b;
    }
    desk->book.magic[0]='P'; desk->book.magic[1]='6';
    desk->book.magic[2]='H'; desk->book.magic[3]='1';
    for(;;) {
        draw();
        k=key();
        if(k==0x40 || (k==9 && !desk->edit.n)) break;
        if(k==0x49 && !desk->edit.n) { recallY(); continue; }
        if(k==0x45) desk->book.mode^=1;
        else if(k==0x5a && desk->length>36) {
            desk->pan+=18;
            if(desk->pan+18>=desk->length) desk->pan=0;
        }
        else if(k==9) recall(0);
        else if(k==3) recall(desk->age+1);
        else if(k==4 && desk->age) recall(desk->age-1);
        else if(k==1 && desk->cursor<desk->edit.n) ++desk->cursor;
        else if(k==2 && desk->cursor) --desk->cursor;
        else if((k==5 || k==0x2e || k==0x49 || k==0x32 || k==0x35) && desk->edit.n) {
            desk->command=k==5?0:k==0x2e?advancedMenu():k==0x49?graphMenu():k==0x35?calcMenu():choose();
            if(desk->command==255) continue;
            desk->split=desk->length=desk->pan=0;
            desk->status=!numeric();
            remember();
        } else if(k==10 && desk->edit.n) {
            if(desk->cursor==desk->edit.n) --desk->cursor;
            --desk->edit.n;
            for(i=desk->cursor;i<desk->edit.n;i++) desk->edit.t[i]=desk->edit.t[i+1];
            desk->age=desk->length=desk->split=desk->status=0;
        } else if((t=token(k)) && desk->edit.n<CAP) {
            for(i=desk->edit.n;i>desk->cursor;i--) desk->edit.t[i]=desk->edit.t[i-1];
            desk->edit.t[desk->cursor++]=t;
            ++desk->edit.n;
            desk->age=desk->length=desk->split=desk->status=0;
        }
    }
    b=storage(1);
    if(b) *b=desk->book;
    else { wipe(); label(0,24,"History not saved"); key(); }
}
