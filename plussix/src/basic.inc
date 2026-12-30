; TI-BASIC real(61..66,"arguments"). Only recognize exact two-digit
; selectors followed by a string. OP1 holds the string, FPS the selector.
        defs $7800-$,$ff
        db $83
        cp 1
        jr nz,ordinary
        ld a,b
        cp $8a
        jr nz,ordinary
        cp c
        jr nz,ordinary
        ld a,l
        cp 2
        jr nz,ordinary
        ld a,($8478)
        cp 4
        jr nz,ordinary
        push hl
        push de
        push bc
        push ix
        ld hl,($9824)
        ld de,-9
        add hl,de
        ld a,(hl)
        or a
        jr nz,reject
        inc hl
        ld a,(hl)
        cp $81
        jr nz,reject
        inc hl
        ld a,(hl)
        sub $61
        cp 6
        jr nc,reject
        ld c,a
        ld b,6
digits: inc hl
        ld a,(hl)
        or a
        jr nz,reject
        djnz digits
        push bc
        bcall $42e5
        pop bc
        ld de,3200
        or a
        sbc hl,de
        jr nc,caller
reject: pop ix
        pop bc
        pop de
        pop hl
ordinary:
        xor a
        ret
caller: push bc
        bcall $42f1
        ld a,b
        pop bc
        jr c,reject
        or a
        jr nz,reject
        ; Locate the string before popping its numeric selector.
        push de
        push bc
        bcall $4390
        ld hl,774
        bcall $43a8
        call basicBackup
        ex de,hl
        ld hl,$9872
        ld bc,768
        ldir
        pop bc
        pop hl
        ld ($98a0),hl
        ld a,c
        add a,7
        ld ($98a2),a
        ld a,9
        call dispatch
        push af
        call basicBackup
        ld de,$9872
        ld bc,768
        ldir
        ld de,774
        bcall $43a2
        pop af
        pop ix
        pop bc
        pop de
        pop hl
        ld a,1
        or a
        ret
basicBackup:
        ld hl,($9824)
        ld de,-774
        add hl,de
        ret
BASIC_GATE equ 1
        include "build/core.inc"
        include "src/gate.inc"
