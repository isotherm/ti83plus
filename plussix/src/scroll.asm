; The scan hook paints the new pair from the journal. Keep the native
; text shadow for context changes without moving the upper LCD rows.
noRecord:
        ld a,($9b8b)
        cp $60
        ret nz
        xor a
        ld ($9b8b),a
        ret
incremental:
        ld a,($9b8b)
        cp $61
        ret nz
        ld a,$63
        ld ($9b8b),a
        ret
advance:
        push af
        ld a,(curRow)
        cp 7
        jr nz,oldLine
        ld a,($9b8b)
        cp $60
        jr c,oldLine
        cp $64
        jr nc,oldLine
        push hl
        push de
        push bc
        push ix
        ld hl,$8518
        ld de,$8508
        ld bc,112
        ldir
        ld b,16
        ld a,' '
emptyRow:
        ld (de),a
        inc de
        djnz emptyRow
        xor a
        ld (curCol),a
        bcall $4552
        pop ix
        pop bc
        pop de
        pop hl
        pop af
        ret
oldLine:
        pop af
        push hl
        push ix
        bcall $452e
        pop ix
        pop hl
        ret
