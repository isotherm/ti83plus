/* Layout in pixels on the TI LCD. All coordinates are measured before
 * painting. A result wider than the display keeps the wrapped OS text. */
#define CUR (*(volatile U*)0x844b)
static void ink(unsigned from,unsigned to) __naked {
    from;to;
    __asm
        push ix
        rst 0x28
        .dw 0x4d62
        pop ix
        ret
    __endasm;
}
/* Temporary gate words, covered by smallGate's save. Reserve at most
 * four bands on the FPS after TI has closed the editor. Keep the
 * direct path for editor callbacks, MODE repair and low memory. */
#define STRIP (*(U**)0x9892)
#define BIAS (*(U**)0x9894)
static void reserveStrip(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x42e5
        ld de,#899
        or a
        sbc hl,de
        jr c,strip_none
        ld hl,(0x9824)
        ld (0x9892),hl
        ld hl,#387
        rst 0x28
        .dw 0x43a8
strip_none:
        pop ix
        ret
    __endasm;
}
static void freeStrip(void) __naked {
    __asm
        push ix
        ld de,#387
        rst 0x28
        .dw 0x43a2
        pop ix
        ret
    __endasm;
}
/* Whole scanlines only. TI uses eight-bit transfers. Preserve the
 * controller's increment direction and the caller's interrupt state. */
static void transfer(unsigned from,unsigned to) __naked {
    from;to;
    __asm
        push ix
        ld ix,(0x9892)
        ld a,i
        push af
        di
        call lcd_ready
        in a,(#0x10)
        and #3
        or #4
        push af
        ld a,#7
        out (#0x10),a
lcd_row:
        call lcd_ready
        ld a,h
        or #0x80
        out (#0x10),a
        call lcd_ready
        ld a,#0x20
        out (#0x10),a
        ld b,#12
        ld a,(0x9893)
        or a
        jr nz,lcd_byte
lcd_clear:
        in a,(#0x10)
        rlca
        jr c,lcd_clear
        xor a
        out (#0x11),a
        djnz lcd_clear
        jr lcd_next
lcd_byte:
        in a,(#0x10)
        rlca
        jr c,lcd_byte
        ld a,0(ix)
        out (#0x11),a
        inc ix
        djnz lcd_byte
lcd_next:
        inc h
        ld a,d
        cp h
        jr nc,lcd_row
lcd_done:
        pop de
        pop bc
        pop ix
lcd_exit:
        call lcd_ready
        ld a,d
        out (#0x10),a
        call lcd_ready
        push bc
        pop af
        jp po,lcd_return
        ei
lcd_return:
        ret
lcd_ready:
        in a,(#0x10)
        rlca
        jr c,lcd_ready
        ret
    __endasm;
}
static void blank(unsigned from,unsigned to) {
    if(!STRIP) { transfer(from,to); return; }
    BIAS=STRIP-12*(from>>8);
    zero(STRIP,12*(1+(to>>8)-(from>>8)));
}
static void nextRow(void) __naked {
    __asm
        push ix
        call 0x7f00
        pop ix
        ret
    __endasm;
}
static void rule(U x,U y,U width) {
    unsigned a=((unsigned)y<<8)+x;
    if(!width || x+width>96) return;
    if(!STRIP) ink(a,a+width-1);
    else {
        U *p=BIAS+12*y;
        while(width--) {
            U mask=128>>(x&7);
            volatile U *dst=p+(x>>3);
            *dst|=mask;
            ++x;
        }
    }
}
#include "viewport.h"
#include "names.h"
static const char *callName(U code) {
    static const char *const names[]={
        "expand(","factor(","solve(","divide(","value(","define(","F(",
        "d(","\x08(","defInt(","limit(","taylor(","partial(",
        "plot(","plotD(","tangent(","shift(","slope(",
        "det(","inv(","linear(","prod(","quot(","deSol(","mirror(","even("
    };
    U id=shortCode(code),c=lowerLetter(code);
    if(id) return names[id-1];
    if(c) {
        static const char letters[]="a\0b\0c\0d\0e\0f\0g\0h\0i\0j\0k\0l\0m\0n\0o\0p\0q\0r\0s\0t\0u\0v\0w\0x\0y\0z\0";
        return letters+2*(c-'a');
    }
    return code>=0xdb && code<=0xf4?names[code-0xdb]:"?(";
}
static U isCall(Record *r) { return r->in>=2 && r->t[0]==0xbb; }
static U hasPower(U *s,U n) {
    while(n--) {
        U t=*s++;
        if(t==13 || t==0xf0 || t==0xbf) return 1;
    }
    return 0;
}
/* y=0 is a measuring pass. Draw radical roofs across the radicand,
 * and move a complete literal exponent above its base. */
static int span(U *s,U n,int x,U y) {
    int origin=x,start[3];
    U i,up=0,roots=0,depth=0,level[3],roof[3];
    for(i=0;i<n;i++) {
        U c=s[i];
        const char *name=word(c);
        if(c==0xbb && i+1<n) name=callName(s[++i]);
        /* A single level of exponents fits Home. Keep parentheses
         * when the argument itself needs another level of layout. */
        if(c==0xbf) {
            U j=i+1;
            while(j<n && (letter(s[j]) || (s[j]>='0' && s[j]<='9') ||
                          s[j]==0xb0 || s[j]==0x70 || s[j]==0x71)) ++j;
            if(j>i+1 && j<n && s[j]==17) {
                x+=letterAt('e',x,y);
                while(++i<j) x+=powerAt(character(s[i]),x,y);
                up=0;
                continue;
            }
        }
        if(c==0xf0 && i+1<n && s[i+1]>='0' && s[i+1]<='9') { up=1; continue; }
        if(c<'0'||c>'9') up=0;
        if(c==13) up=1;
        if(c==0xbc) {
            U j=i+1,h=1,d=1;
            if(roots==3) return 96;
            /* Reserve two pixels per nested bar and clear superscripts. */
            while(j<n && d) {
                U t=s[j++];
                if(t==0xbc || t==16 || word(t)) ++d;
                if(t==17) --d;
                if(t==0xbc && h<5) h+=2;
                if((t==13 || t==0xf0 || t==0xbf) && h<3) h=3;
            }
            if(y) {
                if(h>y) h=1;
                bar(x,y+3,2);
                bar(x+1,y+4,2);
                stem(x+3,y-h,y+4);
                bar(x+2,y+5,2);
            }
            roof[roots]=y-h; start[roots]=x+3; level[roots++]=++depth;
            x+=5;
            continue;
        } else if(c==16 || (name && c!=0x72)) ++depth;
        else if(c==17 && depth) {
            if(roots && depth==level[roots-1]) {
                --depth; --roots;
                if(y) bar(start[roots],roof[roots],x-start[roots]);
                continue;
            }
            --depth;
        }
        if(c==0x70 || c==0x71) ++x;
        if(name) {
            while(*name) x+=letterAt(*name++,x,y);
        } else if(up) x+=powerAt(character(c),x,y);
        else x+=letterAt(character(c),x,y);
        if(x>94 && !BUFFERED) return 96;
        if(s[i]==13) up=0;
    }
    while(y && roots) { --roots; bar(start[roots],roof[roots],x-start[roots]); }
    return x-origin;
}
/* A raised denominator needs its own clearance below the bar.
 * Reserve the same depth across a sum to keep all bars level. */
static U deepBottom(U *s,U n) {
    U i,below=0,depth=0;
    for(i=0;i<n;i++) {
        U t=s[i];
        if(t==0x83) below=1;
        if(t==16) ++depth;
        if(t==17 && depth) --depth;
        if(!depth && (t==0x70 || t==0x71)) below=0;
        if(below && (t==13 || t==0xf0 || t==0xbf || t==0xbc)) return 1;
    }
    return 0;
}
/* A term beside a stacked fraction sits closer to its bar. Keep
 * every unstacked term on the same baseline and leave space when
 * one of them needs a superscript of its own. */
static U termRow(U *s,U n,U y) {
    U i,start=0,frac=0,stacked=0,depth=0;
    if(!y) return 0;
    for(i=0;i<n;i++) {
        U t=s[i];
        if(t==0xbc) return y;
        if(t==16 || (t!=0x72 && word(t))) ++depth;
        if(t==17 && depth) --depth;
        if(!depth && t==0x83) frac=stacked=1;
        if(!depth && (t==0x70 || t==0x71)) {
            if(!frac && hasPower(s+start,i-start)) return y;
            start=i+1;
            frac=0;
        }
    }
    return stacked && (frac || !hasPower(s+start,n-start))?y-2:y;
}
/* A top-level sum is a sequence of terms. Each term can carry its own
 * fraction. Parentheses and function arguments protect internal signs. */
static int formula(U *s,U n,int x,U y) {
    /* One baseline for the whole sum, even across a fraction. */
    U i=0,a,b,depth,line=termRow(s,n,y);
    int top,bottom,w,origin=x;
    while(i<n) {
        a=i; depth=b=0;
        do {
            U t=s[i];
            if(t==0xbb && i+1<n) { if(!lowerLetter(s[++i])) ++depth; }
            else if(t==16 || t==0xbc || (t!=0x72 && word(t))) ++depth;
            if(t==17 && depth) --depth;
            if(!depth && t==0x83) { if(b) return BUFFERED?span(s,n,origin,y):96; b=i; }
            ++i;
        } while(i<n && (depth || (s[i]!=0x70 && s[i]!=0x71)));
        if(!b || b+1==i) {
            w=span(s+a,i-a,x,line);
            if(x+w>94 && !BUFFERED) return 96;
            x+=w;
        } else {
            if(s[a]==0x70 || s[a]==0x71) {
                x+=span(s+a,1,x,line); ++a;
            }
            top=span(s+a,b-a,0,0);
            bottom=span(s+b+1,i-b-1,0,0);
            w=(top>bottom?top:bottom)+2;
            if(x+w>94 && !BUFFERED) return 96;
            if(y) {
                span(s+a,b-a,x+(w-top)/2,y-8);
                bar(x,y-1,w);
                span(s+b+1,i-b-1,x+(w-bottom)/2,
                     y+(deepBottom(s+b,i-b)?8:0));
            }
            x+=w;
        }
    }
    return x-origin;
}
static U hasRoot(Record *r) {
    U i;
    for(i=0;i<r->in;i++) if(r->t[i]==0xbc) return 1;
    return 0;
}
/* Locate literal integration bounds without confusing the commas of
 * an inner function for the outer argument list. */
static U limits(Record *r,U *low,U *high,U *end) {
    U i=2,depth=0,*t=r->t;
    if(!isCall(r) || (t[1]!=0x6d && t[1]!=0xe3)) return 0;
    for(;i<r->in;i++) {
        U c=t[i];
        if(c==0xbb || c==0x72) return 0;
        if(c==16 || c==0xbc || word(c)) ++depth;
        if(c==17) { if(!depth) return 0; --depth; }
        if(!depth && c==0x2b) break;
    }
    if(i+6>=r->in || t[i+1]!='X' || t[i+2]!=0x2b) return 0;
    *low=i+3;
    for(i=*low;i<r->in && t[i]>='0' && t[i]<='9';i++);
    if(i==*low || i>=r->in || t[i]!=0x2b) return 0;
    *high=++i;
    if(i<r->in && t[i]==0xac) ++i;
    else for(;i<r->in && t[i]>='0' && t[i]<='9';i++);
    *end=i;
    return i>*high && i<r->in && t[i]==17;
}
/* A complete first derivative can be set as a stacked d/dv.
 * Keep the call notation when it is embedded in a longer equation. */
static U derivativeInput(Record *r) {
    U *s=r->t,n=r->in,i,depth=0;
    if(n<6 || s[0]!=0xbb || s[1]!=0x63 || s[n-3]!=0x2b ||
       !letter(s[n-2]) || s[n-1]!=17) return 0;
    for(i=2;i<n-3;i++) {
        U t=s[i];
        if(t==0xbb || t==0x2b) return 0;
        if(t==16 || t==0xbc || (t!=0x72 && word(t))) ++depth;
        if(t==17 && !depth--) return 0;
    }
    return !depth;
}
static U inputCells(Record *r);
static U inputRows(Record *r) {
    U lo,hi,end;
    if(derivativeInput(r)) return 2;
    if(limits(r,&lo,&hi,&end)) return 3;
    if(isCall(r)) {
        U i;
        for(i=2;i<r->in;i++) {
            if(r->t[i]==0xbb) { ++i; continue; }
            if(r->t[i]==0xbc) return 2;
        }
        if(inputCells(r)>16) return 2;
    }
    if(hasRoot(r)) return 2;
    return 1;
}
static U resultRows(Record *r) {
    U i,frac=0,root=hasRoot(r);
    for(i=0;i<r->out;i++) {
        U t=VALUE(r)[i];
        if(t==0x83) frac=1;
        if(t==0xbc) root=1;
    }
    if(frac) {
        if(!ISFORMAL(r->kind) && !root && !isCall(r)) return 3;
        return (root?3:2)+deepBottom(VALUE(r),r->out);
    }
    return root?2:1;
}
/* The bottom hook descends onto the eighth scanline. */
static void integralSign(U y) {
    static const U sign[]={5,3,5,4,4,4,4,20};
    stamp((unsigned)y<<8,sign);
    rule(0,y+7,2);
}
static void mathPut(U c) { COL+=letterAt(c,COL,ROW); }
static void mathLabel(U x,U y,const char *s) {
    at(x,y);
    while(*s) mathPut(*s++);
}
static void inputMath(Record *r,U y) {
    U i=0,x,lo,hi,end;
    if(derivativeInput(r)) {
        U v=r->t[r->in-2],d=pixels('d'),w=d+pixels(v)+1;
        /* Glyph advances include the blank column on their right. */
        powerAt('d',(w-d+1)/2,y+2);
        rule(0,y+7,w);
        mathLabel(1,y+8,"d"); mathPut(v);
        x=w+2;
        x+=letterAt('(',x,y+9);
        x+=span(r->t+2,r->in-5,x,y+9);
        letterAt(')',x,y+9);
        return;
    }
    if(limits(r,&lo,&hi,&end)) {
        U *t=r->t;
        int a=span(t+hi,end-hi,5,y+1);
        int b=span(t+lo,hi-lo-1,5,y+17);
        integralSign(y+8);
        x=7+(a>b?a:b);
        x+=span(t+2,lo-5,x,y+9);
        mathLabel(x+2,y+9,"dX");
        if(end+1<r->in) span(t+end+1,r->in-end-1,COL+2,y+9);
        return;
    }
    if(isCall(r) && r->kind!=INTEGRAL) {
        span(r->t,r->in,1,y+(inputRows(r)==2?9:1));
        return;
    }
    while(i<r->in && r->t[i]!=0x2b) ++i;
    if(r->kind==INTEGRAL) {
        if(inputRows(r)==2) y+=8;
        integralSign(y);
        x=isCall(r)?2:0;
        x=7+span(r->t+x,i-x-(x && i==r->in),7,y+1);
        at(x+3,y+1); mathPut('d');
        mathPut(i+1<r->in && letter(r->t[i+1])?r->t[i+1]:'X');
    } else if(r->kind==TAYLOR) {
        mathLabel(0,y+1,"taylor(");
        x=COL; x+=span(r->t,r->in,x,y+1);
        at(x,y+1); mathPut(')');
    } else span(r->t,r->in,1,y+9);
}
static void resultMath(Record *r,U end,U rows,U w) {
    U y=end*8-7;
    if(rows>=3 && deepBottom(VALUE(r),r->out)) y-=8;
    formula(VALUE(r),r->out,93-w,y);
}
/* Count the cells the TI editor actually emitted, including multi-
 * character function names. Never clear an unrelated preceding row. */
static U inputCells(Record *r) {
    U i,n=0;
    for(i=0;i<r->in && n<=32;i++) {
        U c=r->t[i];
        const char *name=word(c);
        if(c==0xbb && i+1<r->in) name=callName(r->t[++i]);
        if(name) while(*name++) ++n;
        else n+=c==0xbc?2:1;
    }
    return n;
}
static U matches(U *s,U n,U *row,U result,U width);
static void pretty(void) {
    Journal *j=journal();
    Record *r;
    U w,rows,need,in,decorate,cells,power;
    if(!j || (j->handled!=FORMAL && j->handled!=NUMBER) ||
       !(r=record(j,1)) || (ISFORMAL(r->kind)?FORMAL:r->kind)!=j->handled) return;
    need=resultRows(r);
    in=inputRows(r);
    decorate=in==2 || r->kind==TAYLOR || isCall(r);
    power=hasPower(VALUE(r),r->out);
    if(!decorate && (j->handled==NUMBER || (need==1 && !power))) return;
    if(!(w=formula(VALUE(r),r->out,0,0)) || w>93) return;
    rows=END(j)[1]?3:(END(j)[0]+14)/15;
    if(rows>3) return;
    while(rows<need) { nextRow(); ++rows; }
    if(CUR<rows) return;
    reserveStrip();
    cells=inputCells(r);
    if(decorate && (cells<=15 || (cells>16 && cells<=30 && in>=2)) &&
       CUR>=rows+(cells>16?2:1) &&
       /* Empty ENTER repeats without printing the input. */
       matches(r->t,r->in,(U*)0x8508+16*(CUR-rows-(cells>16?2:1)),0,cells>16?31:15) &&
       span(r->t,r->in,0,0)<=(r->kind==TAYLOR?62:r->kind==INTEGRAL?73:92)) {
        U y;
        if(in>=2 && cells<=15) nextRow();
        if(in==3) nextRow();
        y=(CUR-rows-in)*8;
        blank((unsigned)y<<8,((unsigned)((CUR-rows)*8-1)<<8)+95);
        inputMath(r,y);
        if(STRIP) transfer((unsigned)y<<8,((unsigned)((CUR-rows)*8-1)<<8)+95);
    }
    if(need==1 && !power && (!decorate || in==1)) goto done;
    blank((unsigned)(CUR-rows)<<11,((unsigned)(CUR*8-1)<<8)+95);
    resultMath(r,CUR,need,w);
    if(STRIP) transfer((unsigned)(CUR-rows)<<11,((unsigned)(CUR*8-1)<<8)+95);
done:
    if(STRIP) freeStrip();
}
/* TI restores the character shadow after leaving MODE. Reconnect visible
 * fraction bars whose shadow consists of a right-aligned dash run. */
static void restoreRules(void) {
    U row,col,*p;
    for(row=1;row<7;row++) {
        p=(U*)0x8508+16*row;
        if(p[14]!='-' || p[15]!=' ') continue;
        col=15;
        while(col && p[col-1]=='-') --col;
        if(col && p[col-1]!=' ') continue;
        rule(col*6,row*8+3,(15-col)*6);
    }
}

/* QUIT may reconstruct Home from textShadow alone. Only paint over
 * a matching pair. TI leaves the expanded result's spare rows blank. */
static U matches(U *s,U n,U *row,U result,U width) {
    U i=0,col=0;
    if(result) while(col<15 && row[col]==' ') ++col;
    while(i<n && col<width) {
        U c=s[i++];
        const char *p=word(c);
        if(c==0xbb && i<n) p=callName(s[i++]);
        if(c==0xbf && !result) p="\xdb^(";
        if(c==0xbc) p="\x10(";
        if(p) {
            while(*p) if(col>=width || row[col++]!=*p++) return 0;
        } else if(row[col++]!=(!result && c==13?0x12:character(c))) return 0;
    }
    if(i<n || (result && col!=15)) return 0;
    while(col<=width) if(row[col++]!=' ') return 0;
    return 1;
}
static void repairMath(void) {
    Journal *j=journal();
    U age=1,end=CUR;
    if(!j || end>7) return;
    while(end && age<=j->count) {
        Record *r=record(j,age++);
        U in,out,start,w,i,*row,lines;
        if(!r || !r->in || !r->out || r->out>15) return;
        in=inputRows(r); out=resultRows(r);
        if(in+out>end) return;
        start=end-in-out;
        row=(U*)0x8508+16*start;
        lines=inputCells(r)>16?2:1;
        if(lines>in || !matches(r->t,r->in,row,0,16*lines-1)) return;
        if(!ISFORMAL(r->kind) && !hasRoot(r) && !isCall(r)) {
            end=start;
            continue;
        }
        if(!matches(VALUE(r),r->out,row+16*lines,1,15)) return;
        for(i=16*(lines+1);i<16*(in+out);i++) if(row[i]!=' ') return;
        w=formula(VALUE(r),r->out,0,0);
        if(!w || w>93) return;
        if(in==2 || r->kind==TAYLOR || isCall(r)) {
            if(inputCells(r)>15*lines || span(r->t,r->in,0,0)>(r->kind==TAYLOR?62:r->kind==INTEGRAL?73:92)) return;
            blank((unsigned)start<<11,((unsigned)(start+in)*8-1)*256+95);
            inputMath(r,start*8);
        }
        if(out>1 || in>1 || hasPower(VALUE(r),r->out)) {
            blank((unsigned)(end-out)<<11,((unsigned)end*8-1)*256+95);
            resultMath(r,end,out,w);
        }
        end=start;
    }
}
