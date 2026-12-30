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
#define BUFFERED (REQUEST==3 && desk->frame)
static void dot(int x,int y) {
    if((unsigned)x<96 && (unsigned)y<56)
        desk->frame[y*12+(x>>3)]|=128>>(x&7);
}
static U letterAt(U c,int x,U y) {
    U w,i,shift;
    int row;
    if(!y || !BUFFERED) {
        if(y && (unsigned)x<=90) { at(x,y); put(c); }
        return pixels(c);
    }
    x-=desk->xoff;
    if(x<=-8 || x>=96) return pixels(c);
    w=font(c);
    if(!w || w>8) return 0;
    shift=16-w-(x&7);
    row=desk->yoff+y;
    for(i=0;i<7;i++,row++) {
        if((unsigned)row<56) {
            unsigned v=(unsigned)((U*)0x8463)[i]<<shift;
            U *p=desk->frame+row*12+(x>>3);
            if(x>=0) *p|=v>>8;
            if(x<88) p[1]|=v;
        }
    }
    return w;
}
static void bar(int x,U y,int length) {
    if(BUFFERED) {
        int end;
        x-=desk->xoff;
        end=x+length;
        if(x<0) x=0;
        while(x<end && x<96) dot(x++,desk->yoff+y);
    } else if((unsigned)x<96 && length<=96) rule(x,y,length);
}
static void stem(int x,U top,U bottom) {
    if(BUFFERED) {
        while(top<=bottom) dot(x-desk->xoff,desk->yoff+top++);
    } else if((unsigned)x<96) ink(((unsigned)top<<8)+x,((unsigned)bottom<<8)+x);
}
