; A second Y= or GRAPH has returned to an open Home editor via QUIT.
; Consume our descriptor only once. A foreign scan hook owns its byte.
graphHome:
        call ownKeys
        jp nz,ignoreAction
        ld a,($9b8b)
        if not defined NATIVE_MP
        cp $50
        ld a,$40
        jp c,normalKey
        ld a,($9b8b)
        endif
        cp $6a
        jr c,ordinaryY
        cp $70
        jp c,setParameter
        cp $7a
        jp nc,setParameter
ordinaryY:
        ld c,a
        and $f0
        cp $10
        jp c,ignoreAction
        cp $60
        jp z,ignoreAction
        cp $80
        jp nc,ignoreAction
        xor a
        ld ($9b8b),a
        ld a,c
        and 15
        jp z,graphZero
        dec a
        cp 9
        jp nc,ignoreAction
        jr graphIndex
graphZero:
        ld a,9
graphIndex:
        add a,$10
        ld hl,$5e03
        ld (op1),hl
        ld l,a
        ld h,0
        ld (op1+2),hl
        push bc
        bcall $42f1
        ld a,b
        pop bc
        jp c,ignoreAction
        or a
        jp nz,ignoreAction
        ld hl,($96f8)
        push de
        ld de,($96f6)
        or a
        sbc hl,de
        ld de,1024
        or a
        sbc hl,de
        pop hl
        jp c,ignoreAction
        ld a,(hl)
        dec a
        cp 106
        jp nc,ignoreAction
        inc a
        ld b,a
        inc hl
        ld a,(hl)
        or a
        jp nz,ignoreAction
        inc hl
        ; Only single-token function expressions. A prefix or string
        ; must never leave a half-inserted call in the OS gap.
        push hl
        push bc
checkY:
        ld a,(hl)
        call validY
        jr nc,invalidY
        inc hl
        djnz checkY
        pop bc
        pop hl
        ld a,c
        and $f0
        push af
        push hl
        push bc
        cp $10
        jr z,copyY
        ld e,8
        cp $20
        jr z,startY
        ld e,3
        cp $30
        jr z,startY
longY:  ld e,15                 ; plotD(
        cp $40
        jr z,startY
        inc e                   ; tangent(
        cp $50
        jr z,startY
        ld e,18                 ; slope(
startY: ld a,e
        call spellName
copyY:  pop bc
        pop hl
copyToken:
        ld e,(hl)
        ld d,0
        inc hl
        push hl
        push bc
        call insertCall
        pop bc
        pop hl
        djnz copyToken
        pop af
        cp $10
        jp z,named
        cp $50
        jr nc,pointY
closeY:
        ld de,17
        call insertCall
        call refreshCall
        ld a,5
        jp finishAction
pointY: ld de,$2b
        call insertCall
        jp named
invalidY:
        pop bc
        pop hl
        jp ignoreAction
validY: cp '0'
        jr c,ySpecial
        cp $3b
        ret c
        cp 'A'
        jr c,ySpecial
        cp 'Z'+1
        ret c
ySpecial:
        push bc
        push hl
        ld hl,yOps
        ld bc,yEnd-yOps
        cpir
        pop hl
        pop bc
        scf
        ret z
        or a
        ret
yOps:   db 13,16,17,$70,$71,$82,$83,$b0,$bc,$be,$bf,$c2,$c4,$f0
yEnd:

; Enter an ordinary TI assignment through Home so native Ans and the
; CAS binding follow exactly the same path as a hand-entered store.
setParameter:
        cp $80
        jp nc,ignoreAction
        push af
        xor a
        ld ($9b8b),a
        pop af
        cp $7e
        jr nc,stepParameter
        cp $7a
        jr c,digitParameter
        sub 10
digitParameter:
        sub $6a-'0'
        jr assignA
stepParameter:
        push af
        ld hl,$4100
        ld (op1),hl
        xor a
        ld (op1+2),a
        ld (op1+3),a
        bcall $42f1
        ld de,'A'
        jr nc,haveA
        ld e,'0'
haveA:  call insertCall
        pop af
        ld de,$70
        cp $7f
        jr z,addA
        inc e
addA:   call insertCall
        ld a,'1'
assignA:ld d,0
        ld e,a
        call insertCall
        ld de,4
        call insertCall
        ld de,'A'
        call insertCall
        call refreshCall
        ld a,5
        jp finishAction
