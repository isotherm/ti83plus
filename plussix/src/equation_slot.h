/* TI creates empty equations for the selected graph mode. Search
 * only the slots in that mode, preserving every populated equation. */
static U newEquation(U size) __naked {
    size;
    __asm
        push ix
        push af
        bit 7,2(iy)
        jr nz,graph_fail
        rst 0x28
        .dw 0x42e5
        ld de,#650
        or a
        sbc hl,de
        jr c,graph_fail
        ld a,#0x10
        bit 4,2(iy)
        jr nz,next_y
        ld a,#0x40
        bit 5,2(iy)
        jr nz,next_y
        ld a,#0x20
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
        jr z,slots_full
        cp #0x2c
        jr z,slots_full
        cp #0x46
        jr nz,next_y
slots_full:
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

static U graphSlot(void) {
    U i,mode=*(volatile U*)0x89f2 & 0xf0;
    if(mode!=16 && mode!=32 && mode!=64) return 0;
    if(mode!=16) {
        for(i=0;i<desk->size;i++) if(desk->equation[i]=='X')
            desk->equation[i]=mode==32?0x5b:'T';
    }
    i=newEquation(desk->size);
    if(i>=0x20) {
        desk->length=desk->split=0;
        if(i==255) text(mode==16?"Y SLOTS FULL":"SLOTS FULL");
        else {
            text("SAVED ");
            if(i>=0x40) { out('R'); out('1'+i-0x40); }
            else { out(i&1?'Y':'X'); out('1'+(i-0x20)/2); out('T'); }
        }
    }
    return i;
}
