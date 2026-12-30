; TI's monitor supplies translated events and owns blink/shift timing.
; PlusSix controls token editing in the live gap. Use lower-level OS
; cursor and display services so a two-byte call is one editing unit.
editorKey:
        push hl
        push de
        push bc
        push ix
        ld a,b
        cp 1
        jr z,stepRight
        cp 2
        jr z,stepLeft
        cp 10
        jr z,deleteNext
        cp $80
        jr c,delegateKey
        cp $c6
        jr nc,delegateKey
        ; At a fresh prompt TI handles automatic Ans, graph-mode X,
        ; token translations and the first digit of a new expression.
        ld hl,($96f6)
        ld de,($96f4)
        or a
        sbc hl,de
        jr z,delegateKey
        ; InsDisp takes a translated key in A and wraps like Home.
        ; finsDisp is for single-line fields and scrolls horizontally.
        ld a,b
        bcall $494e
        res 5,(iy+12)
        jr keyDone
stepRight:
        bcall $4933
        jr z,delegateKey
        bcall $4942
        jr moved
stepLeft:
        bcall $4930
        jr z,delegateKey
        bcall $493f
moved:  res 4,(iy+5)
        jr keyDone
deleteNext:
        bcall $4933
        jr z,delegateKey
        bcall $475f
keyDone:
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
