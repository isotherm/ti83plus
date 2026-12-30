; Same address in the Home and typesetter banks. No page switch, graph
; buffers or FPS allocation. Preserve the registers like NewLine.
        org $7f00
advance:
        push af
        ld a,($844b)
        cp 7
        jr z,full
        pop af
        rst $28
        dw $452e
        ret
full:   xor a
        ld ($844c),a
        pop af
        push af
        push bc
        push de
        push hl
        ld hl,$8518
        ld de,$8508
        ld bc,112
        ldir
        ld b,16
        ld a,' '
spaces: ld (de),a
        inc de
        djnz spaces
        ld d,0
        ld e,1
        jr move
        defs $7f30-$,$ff
; TI has already copied scanlines 0..6 on a native edit. Move the
; remaining lines before the next paint, once per textScrolled event.
complete:
        bit 2,(iy+5)
        ret z
        res 2,(iy+5)
        push af
        push bc
        push de
        push hl
        ld de,$0708
move:   ld a,i
        push af
        di
        call ready
        in a,($10)
        and 3
        or 4
        push af
        ld a,7
        out ($10),a
        ; One horizontal LCD row at a time. Dummy read after positioning.
        ld hl,-12
        add hl,sp
        ld sp,hl
copy:   ld a,d
        add a,$88
        call position
        call ready
        in a,($11)
        ld bc,$0c11
read:   in a,($10)
        rlca
        jr c,read
        ini
        jr nz,read
        ld bc,-12
        add hl,bc
        ld a,d
        or $80
        call position
        ld bc,$0c11
write:  in a,($10)
        rlca
        jr c,write
        outi
        jr nz,write
        ld bc,-12
        add hl,bc
        ld a,d
        add a,e
        ld d,a
        cp 56
        jr c,copy
clear:  ld a,d
        or $80
        call position
        ld b,12
zero:   in a,($10)
        rlca
        jr c,zero
        xor a
        out ($11),a
        djnz zero
        ld a,d
        add a,e
        ld d,a
        cp 64
        jr c,clear
        ld hl,12
        add hl,sp
        ld sp,hl
        pop bc
        call ready
        ld a,b
        out ($10),a
        call ready
        pop af
        jp po,restore
        ei
restore:pop hl
        pop de
        pop bc
        pop af
        ret
position:
        ld c,a
        call ready
        ld a,c
        out ($10),a
        call ready
        ld a,$20
        out ($10),a
ready:  in a,($10)
        rlca
        jr c,ready
        ret
