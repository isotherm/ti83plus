/* The open editor already holds a pixel snapshot for cancellation. For
 * visible entries, reuse it verbatim and only invert the selected rows.
 * Reconstruct older entries from packed tokens, never cached bitmaps. */
static void invert(unsigned from,unsigned to) __naked {
    from;to;
    __asm
        push ix
        rst 0x28
        .dw 0x4d5f
        pop ix
        ret
    __endasm;
}
static void highlight(U start,U end) {
    invert((unsigned)start<<11,((unsigned)(end*8-1)<<8)+95);
}
static U height(Record *r) { return inputRows(r)+resultRows(r); }
static U visibleRows(Journal *j,U age) {
    U i=1,end=CUR;
    if(!desk->snap || end>7 || desk->pan) return 0;
    while(i<=age) {
        Record *r=record(j,i);
        U h,first;
        if(!r || !r->in || r->in>15 || r->out>15) return 0;
        h=height(r);
        if(h>end) return 0;
        first=isCall(r)?callName(*(r->t+1))[0]:character(r->t[0]);
        if(first==0x72) first='A';
        if(((U*)0x8508)[(end-h)*16]!=first) return 0;
        if(i==age) return end;
        end-=h; ++i;
    }
    return 0;
}
/* PutMap uses the same six-pixel cells as TI's edit line. Draw only
 * to the LCD, keeping the live cursor and text shadow available. */
static void cell(U c) __naked {
    c;
    __asm
        push ix
        rst 0x28
        .dw 0x4501
        pop ix
        ret
    __endasm;
}
#define COLUMN (*(volatile U*)0x844c)
static void large(U *s,U n,U col,U row) {
    U i,oldRow=CUR,oldCol=COLUMN;
    CUR=row;
    for(i=0;i<n && col<16;i++) {
        U t=s[i];
        const char *p=word(t);
        if(p) {
            while(*p && col<16) { COLUMN=col++; cell(*p++); }
        } else {
            COLUMN=col++;
            cell(t==13?0x12:character(t));
        }
    }
    COLUMN=oldCol; CUR=oldRow;
}
static void olderResult(Record *r,U end,U rows) {
    U *s=VALUE(r),n=r->out,w,i;
    if(rows==1 && n<=15) {
        large(s,n,15-n,end-1);
        return;
    }
    if(rows==3 && !ISFORMAL(r->kind) && !hasRoot(r)) {
        for(i=0;i<n && s[i]!=0x83;i++);
        if(i && i<=15 && i+1<n && n-i-1<=15) {
            U tail=n-i-1;
            w=i>tail?i:tail;
            large(s,i,15-w+(w-i)/2,end-3);
            rule(90-6*w,8*end-13,6*w);
            large(s+i+1,tail,15-w+(w-tail)/2,end-1);
            return;
        }
    }
    w=formula(s,n,0,0);
    if(w<=93) resultMath(r,end,rows,w);
    else span(s,n,1,end*8-7);
}
static void drawHistory(Journal *j,Record *sel) {
    U age=desk->age,end=visibleRows(j,age),start,mid,h;
    if(desk->snap) putPixels(desk->snap);
    if(end) {
        mid=end-resultRows(sel); start=mid-inputRows(sel);
    } else {
        /* Keep the working line below the list. Scroll by whole pairs. */
        U used=height(sel),bottom=7;
        Record *r;
        while(age>1 && (r=record(j,age-1)) && used+height(r)<=7) {
            used+=height(r); --age;
        }
        blank(0,0x375f);
        start=mid=0;
        while((r=record(j,age)) && (h=height(r))<=bottom) {
            U y=bottom-h,rows=resultRows(r);
            if(age==desk->age) {
                start=y; mid=bottom-rows; end=bottom;
            }
            if(inputRows(r)==2 || r->kind==TAYLOR || isCall(r)) inputMath(r,y*8);
            else large(r->t,r->in,0,y);
            olderResult(r,bottom,rows);
            bottom=y;
            ++age;
        }
    }
    if(desk->argument) highlight(mid,end);
    else highlight(start,mid);
}

/* A pair has a fixed pixel height independent of horizontal position.
 * Reserve a full band above and below each fraction for powers/roots. */
static U bands(U *s,U n) {
    U h=0,f=0,deep=deepBottom(s,n);
    while(n--) {
        U t=*s++;
        if(t==0xbb && n) { ++s; --n; continue; }
        if(t==0x83) f=1;
        if(t==13 || t==0xf0 || t==0xbf || t==0xbc) h=1;
    }
    return f?(deep?32:h?24:17):(h?14:9);
}
static U pairHeight(Record *r) {
    return bands(r->t,r->in)+bands(VALUE(r),r->out);
}
static void viewLine(U *s,U n,int top,U selected,U result) {
    U h=bands(s,n);
    int w=formula(s,n,0,0),i,end=top+h;
    if(selected) {
        desk->wide=w>94?w-94:0;
        if(desk->xoff>desk->wide) desk->xoff=desk->wide;
    }
    if(end>0 && top<56) {
        int saved=desk->xoff;
        if(!selected) desk->xoff=0;
        desk->yoff=top-16;
        formula(s,n,result && w<94?95-w:1,16+(h>=24?16:h==17?9:h==14?8:1));
        desk->xoff=saved;
        if(selected) {
            if(top<0) top=0;
            if(end>56) end=56;
            for(i=top*12;i<end*12;i++) desk->frame[i]^=255;
        }
    }
    return;
}
static void viewport(Journal *j,Record *sel) {
    U age=desk->age;
    int top=56-pairHeight(sel)+desk->fine;
    Record *r=sel;
    if(desk->argument==0 && top<0) top=0;
    zero(desk->frame,672);
    while(top>0 && age<j->count) {
        r=record(j,++age);
        if(!r) return;
        top-=pairHeight(r);
    }
    while(top<56 && r) {
        U selected=age==desk->age;
        viewLine(r->t,r->in,top,selected && !desk->argument,0);
        top+=bands(r->t,r->in);
        viewLine(VALUE(r),r->out,top,selected && desk->argument,1);
        top+=bands(VALUE(r),r->out);
        if(!--age) break;
        r=record(j,age);
    }
    putPixels(desk->frame);
}
