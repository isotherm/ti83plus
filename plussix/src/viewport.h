/* The layout pass runs the same glyph and rule placements as painting.
 * The answer workspace is unused while Home has the edit gap open. */
#define measuring desk->answer[0]
#define firstRow desk->answer[1]
#define pastRow desk->answer[2]
static void extent(U first,U past) {
    if(first<firstRow) firstRow=first;
    if(past>pastRow) pastRow=past;
}
/* Use the OS small font without writing to plotSScreen. A clipped glyph
 * can straddle either edge, even in a numerator or under a radical. */
static U font(U c) __naked {
    c;
    __asm
        push ix
        ld l,a
        ld h,#0
        add hl,hl
        add hl,hl
        add hl,hl
        rst 0x28
        .dw 0x4783
        ld a,(hl)
        pop ix
        ret
    __endasm;
}
static void dot(int x,int y) {
    if((unsigned)x<96 && (unsigned)y<56)
        desk->frame[y*12+(x>>3)]|=128>>(x&7);
}
static U letterAt(U c,int x,U y) {
    U w,i,shift;
    int row;
    if(!y) return pixels(c);
    if(measuring) { extent(y,y+7); return pixels(c); }
    x-=desk->xoff;
    if(x<=-8 || x>=96) return pixels(c);
    w=font(c);
    if(!w || w>8) return 0;
    shift=16-w-(x&7);
    row=desk->yoff+y;
    for(i=0;i<7;i++,row++) {
        if((unsigned)row<56) {
            unsigned v=(unsigned)((const U*)0x8463)[i]<<shift;
            U *p=desk->frame+row*12+(x>>3);
            if(x>=0) *p|=v>>8;
            if(x<88) p[1]|=v;
        }
    }
    return w;
}
static U powerAt(U c,int x,U y) {
    return letterAt(c,x,y?y-2:0);
}
static void bar(int x,U y,int length) {
    int end;
    if(measuring) { extent(y,y+2); return; }
    x-=desk->xoff;
    end=x+length;
    if(x<0) x=0;
    while(x<end && x<96) dot(x++,desk->yoff+y);
}
static void stem(int x,U top,U bottom) {
    if(measuring) { extent(top,bottom+1); return; }
    while(top<=bottom) dot(x-desk->xoff,desk->yoff+top++);
}
