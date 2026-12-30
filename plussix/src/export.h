/* Native function export. Always allocate a new equation after the
 * algebra frame is released. No graph/editor hooks or existing Y slots
 * are taken. Return the Y token, FF for no slot, or zero on failure. */
static U newEquation(U size) __naked {
    size;
    __asm
        push ix
        push af
        bit 4,2(iy)
        jr z,graph_fail
        rst 0x28
        .dw 0x42e5
        ld de,#650
        or a
        sbc hl,de
        jr c,graph_fail
        ld a,#0x10
next_y:
        push af
        ld hl,#0x5e03
        ld (0x8478),hl
        ld l,a
        ld h,#0
        ld (0x847a),hl
        rst 0x28
        .dw 0x42f1
        jr c,used_y
        ld a,b
        or a
        jr nz,used_y
        ld a,(de)
        or a
        jr nz,used_y
        inc de
        ld a,(de)
        or a
        jr z,free_y
used_y:
        pop af
        inc a
        cp #0x1a
        jr c,next_y
        pop af
        pop ix
        ld a,#0xff
        ret
graph_fail:
        pop af
        pop ix
        xor a
        ret
free_y:
        set 5,(hl)
        pop af
        pop bc
        push af
        push bc
        inc de
        ld l,b
        ld h,#0
        rst 0x28
        .dw 0x42f7
        pop bc
        dec de
        dec de
        ld a,b
        ld (de),a
        inc de
        inc de
        ld c,b
        ld b,#0
        ld hl,#_activeDesk+395
        ldir
        rst 0x28
        .dw 0x4c00
        pop af
        pop ix
        ret
    __endasm;
}
static U toLine(void);
static U exportGraph(void) {
    U k;
    /* Graphable symbolic output uses the same token converter as Ans.
     * A validated native formula already occupies equation[]. */
    if(!desk->size) {
        if(!toLine()) return 0;
        desk->size=desk->edit.n;
    }
    k=newEquation(desk->size);
    if(!k) return 0;
    if(k==255) {
        static const char full[]="Y SLOTS FULL";
        for(k=0;k<sizeof(full)-1;k++) desk->answer[k]=full[k];
        desk->length=k;
        return 1;
    }
    desk->answer[0]='Y'; desk->answer[1]=k==0x19?'0':'1'+k-0x10;
    desk->answer[2]=' '; desk->answer[3]='O'; desk->answer[4]='K'; desk->length=5;
    return 1;
}
