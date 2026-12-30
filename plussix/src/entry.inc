; Keep the native gap, overwrite/insert mode, cursor and key translation.
editorKey:
        push hl
        push de
        push bc
        push ix
        ld a,b
        cp 1
        jp z,stepRight
        cp 2
        jp z,stepLeft
        cp 10
        jp z,deleteNext
        cp 9
        jp z,clearLine
        cp $80
        jp c,delegateKey
        cp $c6
        jp nc,delegateKey
        bcall $4930
        jr nz,insertKey
        bcall $4933
        jp z,delegateKey         ; native Ans and first-token translations
insertKey:
        ; A single digit at the end needs no token walk or reflow.
        ld a,b
        cp $8e
        jr c,translate
        cp $98
        jr nc,translate
        bcall $4933
        jr nz,translate
        ld a,(curCol)
        cp 15
        jr z,slideDigit
        ld a,b
        bcall $494e
        res 5,(iy+12)
        jp accepted
slideDigit:
        ld a,b
        bcall $4a02
        push de
        bcall $4909
        ld hl,$8579
        ld de,$8578
        ld bc,14
        ldir
        pop de
        ld a,e
        ld ($8586),a
        ld a,$ce
        ld ($8578),a
        ld a,' '
        ld ($8587),a
        call fieldPaint
        res 5,(iy+12)
        jp accepted
translate:
        ld a,b
        bcall $4a02
        bit 4,(iy+5)
        jr nz,insertOnly
        bcall $490f
        jr typed
insertOnly:
        bcall $4909
typed:  res 5,(iy+12)
        jp changed
stepRight:
        bcall $4933
        jp z,delegateKey
        bcall $4906
        jr moved
stepLeft:
        bcall $4930
        jp z,delegateKey
        ; BufLeft can see BB 5D 58 as BB followed by list 5D 58.
        ; Locate the final complete token from the unambiguous side.
        ld hl,($96f4)
leftWalk:
        push hl
        call tokenLast
        inc hl
        ld de,($96f6)
        or a
        sbc hl,de
        pop bc
        jr z,leftFound
        add hl,de
        jr c,leftWalk
        jp delegateKey
leftFound:
        ld ($96f6),bc
        ex de,hl
        push hl
        or a
        sbc hl,bc
        ld b,h
        ld c,l
        pop hl
        ld de,($96f8)
        dec hl
        dec de
        lddr
        inc de
        ld ($96f8),de
moved:  res 4,(iy+5)
        jp changed
clearLine:
        bcall $4930
        jr nz,erase
        bcall $4933
        jp z,delegateKey
erase:  bcall $4936
        jr moved
deleteNext:
        bcall $4933
        jp z,delegateKey
        bcall $4912
changed:
        call field
accepted:
        ld a,1
        or a
        jr returnKey
delegateKey:
        ld a,1
        cp a
returnKey:
        pop ix
        pop bc
        pop de
        pop hl
        ret
        include "src/field.inc"
