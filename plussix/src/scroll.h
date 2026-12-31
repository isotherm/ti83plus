/* Coordinates are relative to a common horizontal axis. The editor
 * stays in the last eight scanlines, outside the clipped frame. */
/* HL points into the open editor gap. DE=0 writes the history area.
 * A nonzero E reads just the rows surviving an upward move. */
static void lcdRows(U *frame,unsigned first) __naked {
    frame;first;
    __asm
        ld a,i
        push af
        di
        call rows_ready
        in a,(#0x10)
        and #3
        or #4
        push af
        ld a,#7
        out (#0x10),a
        ld d,e
rows_next:
        call rows_ready
        ld a,d
        or #0x80
        out (#0x10),a
        call rows_ready
        ld a,#0x20
        out (#0x10),a
        ld bc,#0x0c11
        ld a,e
        or a
        jr z,rows_write
        call rows_ready
        in a,(#0x11)
rows_read:
        in a,(#0x10)
        rlca
        jr c,rows_read
        ini
        jr nz,rows_read
        jr rows_done
rows_write:
        in a,(#0x10)
        rlca
        jr c,rows_write
        outi
        jr nz,rows_write
rows_done:
        inc d
        ld a,d
        cp #56
        jr c,rows_next
        pop bc
        call rows_ready
        ld a,b
        out (#0x10),a
        call rows_ready
        pop af
        jp po,rows_return
        ei
rows_return:
        ret
rows_ready:
        in a,(#0x10)
        rlca
        jr c,rows_ready
        ret
    __endasm;
}
static int integral(Record *r,U y) {
    U i,lo,hi,end,*s=r->t,v='X';
    int x=7;
    if(limits(r,&lo,&hi,&end)) {
        int a=span(s+hi,end-hi,5,y-7),b=span(s+lo,hi-lo-1,5,y+7);
        x+=a>b?a:b;
        i=lo-3;
    } else {
        for(i=2;i<r->in && s[i]!=0x2b;i++);
        if(i+1<r->in && letter(s[i+1])) v=s[i+1];
        end=r->in;
    }
    bar(3,y-1,2); bar(4,y,1); stem(2,y,y+5);
    bar(0,y+5,1); bar(0,y+6,2);
    if(i>2) x+=span(s+2,i-2,x,y);
    x+=2;
    x+=letterAt('d',x,y);
    x+=letterAt(v,x,y);
    if(end<r->in && end+1<r->in) x+=span(s+end+1,r->in-end-1,x+1,y)+1;
    return x;
}
static int derivative(Record *r,U y) {
    U v=r->t[r->in-2],d=pixels('d'),w=d+pixels(v)+1;
    int x=w+2;
    letterAt('d',(w-d+1)/2,y-4);
    bar(0,y+3,w);
    letterAt('d',1,y+4); letterAt(v,1+d,y+4);
    x+=letterAt('(',x,y);
    x+=span(r->t+2,r->in-5,x,y);
    return x+letterAt(')',x,y);
}
/* The function buffer is idle in the editor. Reuse it for measurements
 * of the visible pairs. Pointers stay valid until the editor changes. */
typedef struct { int width; U rise,h; } LineBox;
typedef struct { Record *record; LineBox line[2]; } PairBox;
#define boxes ((PairBox*)desk->book.fn.t)
#define nextBox desk->answer[3]
typedef char fits_boxes[sizeof(PairBox)*6<=CAP?1:-1];

#include "matrix_view.h"
static int layout(Record *r,U result,U y,int x) {
    U *s=result?VALUE(r):r->t,n=result?r->out:r->in,lo,hi,end;
    if(!result && n>3 && s[n-2]==7) {
        int width=matrixInput(s,n,x,y);
        if(width) return width;
    }
    if(result && n>3 && s[0]==6 && s[1]==6) return matrixView(s,n,x,y);
    if(result && r->kind==MESSAGE && !n) {
        const char *p="Unevaluated";
        int start=x;
        while(*p) x+=letterAt(*p++,x,y);
        return x-start;
    }
    if(!result && derivativeInput(r)) return derivative(r,y);
    if(!result && isCall(r) && (r->kind==INTEGRAL || limits(r,&lo,&hi,&end)))
        return integral(r,y);
    /* Literal digits all occupy four pixels. Avoid walking a long
     * integer through the expression parser on every history append. */
    if(n>=16) {
        U i;
        for(i=0;i<n && s[i]>='0' && s[i]<='9';i++);
        if(i==n) {
            if(!measuring) {
                for(i=0;i<n && x-desk->xoff<96;i++,x+=4)
                    if(x-desk->xoff>=-4) letterAt(s[i],x,y);
            }
            return 4*n;
        }
    }
    return formula(s,n,x,y);
}
static PairBox *measure(Record *r) {
    U i;
    PairBox *b=boxes;
    for(i=0;i<6;i++,b++) if(b->record==r) return b;
    b=&boxes[nextBox];
    if(++nextBox==6) nextBox=0;
    b->record=r;
    measuring=1;
    for(i=0;i<2;i++) {
        LineBox *l=b->line+i;
        firstRow=16; pastRow=23;
        l->width=layout(r,i,16,0);
        l->rise=16-firstRow;
        l->h=pastRow-firstRow;
    }
    measuring=0;
    return b;
}
static U pairHeight(PairBox *b) {
    return b->line[0].h+b->line[1].h;
}
static void paintPair(PairBox *b,int top,U focus) {
    U i;
    for(i=0;i<2;i++) {
        LineBox *l=b->line+i;
        int end=top+l->h,w=l->width;
        if(top>=0 && end<=56) {
            U selected=focus && i==desk->argument;
            int saved=desk->xoff;
            if(!selected) desk->xoff=0;
            desk->yoff=top-16;
            layout(b->record,i,16+l->rise,i && w<94?95-w:1);
            desk->xoff=saved;
            if(selected) {
                int k;
                desk->wide=w>94?w-94:0;
                for(k=top*12;k<end*12;k++) desk->frame[k]^=255;
            }
        }
        top=end;
    }
}
/* Bottom-align the current pair. Fit earlier pairs as units. If only
 * the result fits, keep the whole result and omit its input. */
static void viewport(Journal *j,Record *sel) {
    U age=desk->age,append=REQUEST==6 && *(volatile U*)0x9b8b==0x63;
    PairBox *b=measure(sel);
    int h=pairHeight(b),top=56-h;
    if(append && top>0) {
        lcdRows(desk->frame,h);
        zero(desk->frame+12*top,12*h);
    } else zero(desk->frame,672);
    if(top<0 && !desk->argument) top=0;
    paintPair(b,top,REQUEST==3);
    while(top>=7 && age<j->count) {
        Record *r=record(j,++age);
        if(!r) break;
        b=measure(r);
        if(b->line[1].h>top) break;
        top-=pairHeight(b);
        if(!append) paintPair(b,top,0);
        if(top<0) { top+=b->line[0].h; break; }
    }
    if(append && top>0) zero(desk->frame,12*top);
    lcdRows(desk->frame,0);
}
