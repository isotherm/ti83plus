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
/* HL = (row << 8) | pixel column, DE = width followed by seven
 * right-aligned font bytes. Split into two interleaved columns on
 * the stack. Only the affected LCD bytes are read and merged. */
static void stamp(unsigned pos,const U *glyph) __naked {
    pos;glyph;
    __asm
        push ix
        push hl
        ld a,l
        and #7
        ld c,a
        ld a,(de)
        add a,c
        ld c,a
        ld a,#16
        sub c
        ld c,a
        ld hl,#7
        add hl,de
        ld b,#7
stamp_split:
        push bc
        ld e,(hl)
        dec hl
        ld d,#0
        ld b,c
        inc b
        jr stamp_test
stamp_shift:
        sla e
        rl d
stamp_test:
        djnz stamp_shift
        pop bc
        push de
        djnz stamp_split
        ld ix,#0
        add ix,sp
        ld h,15(ix)
        ld a,14(ix)
        rrca
        rrca
        rrca
        and #15
        ld e,a
        ld a,(0x9893)
        or a
        jr z,stamp_lcd
        ld d,#0
        ld l,h
        ld h,#0
        add hl,hl
        add hl,hl
        ld b,h
        ld c,l
        add hl,hl
        add hl,bc
        add hl,de
        ld de,(0x9894)
        add hl,de
        ld de,#11
        ld b,#7
stamp_row:
        ld a,1(ix)
        or (hl)
        ld (hl),a
        inc hl
        ld a,0(ix)
        or (hl)
        ld (hl),a
        add hl,de
        inc ix
        inc ix
        djnz stamp_row
        jr stamp_pop
stamp_lcd:
        ld a,e
        or #0x20
        ld l,a
        ld a,i
        push af
        di
        call lcd_ready
        in a,(#0x10)
        and #3
        or #4
        push af
        ld a,#5
        out (#0x10),a
        inc ix
        call stamp_column
        ld a,c
        cp #8
        jr nc,stamp_finish
        dec ix
        inc l
        call stamp_column
stamp_finish:
        pop de
        pop bc
        call lcd_exit
stamp_pop:
        ld hl,#16
        add hl,sp
        ld sp,hl
        pop ix
        ret
stamp_position:
        call lcd_ready
        ld a,h
        or #0x80
        out (#0x10),a
        call lcd_ready
        ld a,l
        out (#0x10),a
        ret
stamp_column:
        call stamp_position
        call lcd_ready
        in a,(#0x11)
        push ix
        ld b,#7
stamp_read:
        call lcd_ready
        in a,(#0x11)
        or 0(ix)
        ld 0(ix),a
        inc ix
        inc ix
        djnz stamp_read
        pop ix
        call stamp_position
        push ix
        ld b,#7
stamp_write:
        call lcd_ready
        ld a,0(ix)
        out (#0x11),a
        inc ix
        inc ix
        djnz stamp_write
        pop ix
        ret
    __endasm;
}
#define BUFFERED (REQUEST==3 && desk->frame)
static void dot(int x,int y) {
    if((unsigned)x<96 && (unsigned)y<56)
        desk->frame[y*12+(x>>3)]|=128>>(x&7);
}
/* Four rows of ink put the foot of a power just above TI's
 * skipped separator. Widths match the small decimal digits. */
static const U raised[10][8]={
    {4,0,0,14,10,10,14,0},{4,0,0,4,12,4,14,0},
    {4,0,0,12,2,4,14,0},{4,0,0,14,6,2,14,0},
    {4,0,0,10,10,14,2,0},{4,0,0,14,12,2,12,0},
    {4,0,0,6,8,14,14,0},{4,0,0,14,2,4,4,0},
    {4,0,0,14,14,10,14,0},{4,0,0,14,14,2,12,0}
};
static U drawGlyph(U c,int x,U y,const U *data) {
    U w,i,shift;
    int row;
    if(!y || !BUFFERED) {
        if(y && y<=57 && (unsigned)x<96) {
            w=data?4:font(c);
            if(w && w<=8 && x+w<=96) stamp(((unsigned)y<<8)+x,data?data:(U*)0x8462);
            return w;
        }
        return pixels(c);
    }
    x-=desk->xoff;
    if(x<=-8 || x>=96) return pixels(c);
    w=data?4:font(c);
    if(!w || w>8) return 0;
    shift=16-w-(x&7);
    row=desk->yoff+y;
    for(i=0;i<7;i++,row++) {
        if((unsigned)row<56) {
            unsigned v=(unsigned)(data?data+1:(const U*)0x8463)[i]<<shift;
            U *p=desk->frame+row*12+(x>>3);
            if(x>=0) *p|=v>>8;
            if(x<88) p[1]|=v;
        }
    }
    return w;
}
static U letterAt(U c,int x,U y) { return drawGlyph(c,x,y,0); }
static U script(U c,int x,U y) { return drawGlyph(c,x,y,raised[c-'0']); }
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
    } else if(STRIP) {
        while(top<=bottom) rule(x,top++,1);
    } else if((unsigned)x<96) ink(((unsigned)top<<8)+x,((unsigned)bottom<<8)+x);
}
