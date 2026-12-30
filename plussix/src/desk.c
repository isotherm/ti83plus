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
static U measure(U pos,U count) {
    U width=0;
    while(count--) width+=pixels(desk->answer[pos++]);
    return width;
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
/* Menu labels are zero-terminated strings in Flash. Keep the final
 * empty string as a sentinel so short menus require no padding. */
static U menu(const char *labels) {
    U y=0;
    wipe();
    while(*labels) {
        at(0,y);
        while(*labels) put(*labels++);
        ++labels;
        y+=8;
    }
    return key();
}
#include "graph.h"
static U numeric(void) {
    U *w,ok=0,i;
    unsigned size=desk->command?270:1692;
    for(i=0;i<desk->edit.n;i++) {
        U t=desk->edit.t[i];
        if(t=='X' || t=='Y' || t==0xbc) size=270;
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
    case 0xc5:return 0x72; case 0x8a:return 4;
    case 0xb4:return 'X'; case 0xbd:return 13; case 0xbe:return 0xbc;
    case 0xb7:return 0xc2; case 0xb9:return 0xc4; case 0xbf:return 0xbe;
    default:return 0;
    }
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
static void drawTokens(void) {
    U i,first=desk->cursor>14 ? desk->cursor-14 : 0,raised=0,t;
    at(1,16);
    if (first) put('<');
    for(i=first;i<=desk->edit.n && COL<90;i++) {
        if(i==desk->cursor) put('|');
        if(i==desk->edit.n) break;
        t=desk->edit.t[i];
        if(t==0xf0 && i+1<desk->edit.n && desk->edit.t[i+1]>='0' &&
           desk->edit.t[i+1]<='9') { raised=1; continue; }
        if(t==0x72) { label(COL,16,"Ans"); continue; }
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
    while(count--) {
        U t=desk->answer[start++];
        if(t=='^' && count && desk->answer[start]>='0' && desk->answer[start]<='9') {
            ROW=y-5;
            continue;
        }
        if(t<'0' || t>'9') ROW=y;
        put(t);
    }
}
/* Show the live fraction below the caret line. Only split an unambiguous
 * quotient. A sum such as 1/2+3 must never appear as 1/(2+3). */
static void preview(void) {
    U i,n=desk->edit.n,slash=0,depth=0;
    desk->length=desk->split=0;
    if(n<3 || n>29) return;
    for(i=0;i<n;i++) {
        U t=desk->edit.t[i];
        if(t==16) ++depth;
        else if(t==17) { if(!depth) return; --depth; }
        else if(t==0x83 && !depth && !slash) slash=i;
        else if((t>='0' && t<=0x3a) || (t>='A' && t<='Z') || t==0xb0 || t==0xf0) {}
        else if(!depth || (t!=0x70 && t!=0x71 && t!=0x82 && t!=0x83)) return;
        desk->answer[i]=character(t);
    }
    if(!depth && slash && slash+1<n && slash<=14 && n-slash<=15) {
        desk->length=n; desk->split=slash;
    }
}
static void draw(void) {
    if(REQUEST==4) preview();
    U n=desk->split,len=desk->length,d=len-n-1,width=n>d?n:d,i;
    wipe();
    label(0,0,"PlusSix");
    label(42,0,desk->book.mode==2?"Approx":desk->book.mode?"Exact":"Auto");
    if(desk->age) { at(82,0); put('0'+desk->age); }
    drawTokens();
    if(!desk->edit.n && !desk->status) {
        label(0,28,REQUEST?"Type here   MODE cycles":"Up recall  MODE settings");
        label(0,37,REQUEST?"Y= recall   Down edit":"Y= graph  ZOOM more");
        label(0,46,"CLEAR exit");
    } else if(desk->status) label(1,35,REQUEST==3?"Cannot insert":"Unevaluated");
    else if(n && width<=14) {
        U top=measure(0,n),bottom=measure(n+1,d);
        width=top>bottom?top:bottom;

        i=90-width;
        segment(i+(width-top)/2,26,0,n);
        at(i,32);
        while(COL<90) { U last=COL; put('-'); if(COL<=last) break; }
        segment(i+(width-bottom)/2,38,n+1,d);
    } else if(len) {
        if(len<=15) segment(90-measure(0,len),34,0,len);
        else {
            segment(1,29,desk->pan,15);
            if(len>desk->pan+15) segment(1,42,desk->pan+15,len-desk->pan-15);
        }
    }
    if(REQUEST==3) label(0,55,desk->argument?"   Input     > Result":"> Input       Result");
    else if(REQUEST==4) label(0,55,"MATH   VARS   Y=   ZOOM");
    else label(0,55,len>30?"TRACE more   Up recall":"MATH algebra VARS calc");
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
    k=menu("Advanced\0"
           "1 Det 2x2 or 3x3\0"
           "2 Inverse 2x2\0"
           "3 Solve 2x3\0"
           "4 Complex product\0"
           "5 Complex quotient\0"
           "6 Y'=aY+b, Y(0)=c\0"
           "CLEAR cancel\0");
    return k>=0x8f && k<=0x94 ? k-0x8f+18 : 255;
}
static U calcMenu(void) {
    U k;
    k=menu("Calculus\0"
           "1 Derivative P[,n]\0"
           "2 Integral\0"
           "3 Definite P,a,b\0"
           "4 Limit P,x\0"
           "5 Maclaurin P,n\0"
           "6 Partial d/dX\0"
           "CLEAR cancel\0");
    return k>=0x8f && k<=0x94 ? k-0x8f+7 : 255;
}
static U choose(void) {
    U k;
    k=menu("Algebra\0"
           "1 Expand / collect\0"
           "2 Factor\0"
           "3 Solve = 0\0"
           "4 Divide P,Q\0"
           "5 Value P,x\0"
           "6 Define F(X)\0"
           "7 Evaluate F at x\0");
    return k>=0x8f && k<=0x95 ? k-0x8f : 255;
}
#include "home.h"
U entry(void) {
    Book *b;
    U k,t,i;
    zero((U*)desk,sizeof(Desk));
    if(REQUEST) return home();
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
        else if(k==0x5a && desk->length>30) {
            desk->pan+=15;
            if(desk->pan+15>=desk->length) desk->pan=0;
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
    return 0;
}
