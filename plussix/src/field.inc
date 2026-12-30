; A 16-cell window on TI's gap. The OS field editor mismeasures hooked
; two-byte names. Ask its token service for the actual printable bytes.
; Keep the last 15 cells to the left and fill the remainder from the tail.
field:
        ld a,7
        ld ($844b),a
        ld hl,$8578
        ld de,$8579
        ld bc,15
        ld (hl),' '
        ldir
        ld hl,($96f4)
        ld bc,0                ; B=left overflow, C=visible count
fieldLeft:
        ld de,($96f6)
        or a
        sbc hl,de
        jr z,fieldMiddle
        jr nc,fieldMiddle
        add hl,de
        call fieldToken
        push hl
        ld hl,$848e
leftByte:
        ld a,(hl)
        or a
        jr z,leftEnd
        push hl
        push af
        ld a,c
        cp 15
        jr c,leftFits
        ld hl,$8579
        ld de,$8578
        ld bc,14
        ldir
        ld bc,$010e
leftFits:
        ld hl,$8578
        ld e,c
        ld d,0
        add hl,de
        pop af
        ld (hl),a
        inc c
        pop hl
        inc hl
        jr leftByte
leftEnd:pop hl
        jr fieldLeft
        ; Only slide a mid-line cursor if the suffix really overflows.
trimLeft:
        sub 11
        ld e,a
        ld d,0
        ld hl,$8578
        add hl,de
        ld de,$8578
        ld bc,11
        ldir
        ld hl,$8583
        ld b,5
clearRight:
        ld (hl),' '
        inc hl
        djnz clearRight
        ld bc,$010b
fieldMiddle:
        ld a,b
        or a
        jr z,fieldRight
        ld a,$ce
        ld ($8578),a
fieldRight:
        ld a,c
        ld ($844c),a
        ld hl,($96f8)
fieldTail:
        ld de,($96fa)
        or a
        sbc hl,de
        jr z,fieldPaint
        jr nc,fieldPaint
        add hl,de
        call fieldToken
        push hl
        ld hl,$848e
rightByte:
        ld a,(hl)
        or a
        jr z,rightEnd
        ld a,c
        cp 16
        jr nc,rightMore
        ld e,a
        ld d,0
        push hl
        ld a,(hl)
        ld hl,$8578
        add hl,de
        ld (hl),a
        pop hl
        inc hl
        inc c
        jr rightByte
rightMore:
        pop hl
        ld a,($844c)
        cp 12
        jp nc,trimLeft
        ld a,$ce
        ld ($8587),a
        jr fieldPaint
rightEnd:
        pop hl
        jr fieldTail
fieldPaint:
        ld hl,($844b)
        push hl
        ld hl,$8578
        ld b,16
fieldCell:
        ld a,16
        sub b
        ld ($844c),a
        ld a,(hl)
        push bc
        push hl
        bcall $4501
        pop hl
        pop bc
        inc hl
        djnz fieldCell
        pop hl
        ld ($844b),hl
        ret
fieldToken:
        push bc
        push hl
        bcall $4594
        pop hl
        call tokenLast
        inc hl
        pop bc
        ret
tokenLast:
        ld a,(hl)
        bcall $42a3
        ret nz
        inc hl
        ret
