; TI monitor menu 8, Home context only. Keep the four OS columns and
; their key codes, adding four columns immediately to the right of MATH.
; Materialize the table only while the native edit gap is available.
menuHook: db $83
        push hl
        ld hl,mode
        bit 6,(hl)
        pop hl
        jp nz,menuNormal
        push hl
        push de
        push bc
        push af
        cp 4
        jr nz,checkMath
        ld hl,($9bbc)
        ld de,redisp
        or a
        sbc hl,de
        jp nz,menuPass
        ld a,($9bbe)
        ld c,a
        in a,(6)
        cp c
        jp nz,menuPass
        xor a
        ld ($9bbf),a
        ld a,b
        cp 8
        jp nz,menuPass
        ld a,($859a)
        cp $40
        jp nz,menuPass
        ld a,($85de)
        or a
        jp nz,menuPass
        call menuBuffer
        jr c,menuPass
        ld (hl),$36
        ld de,(curRow)
        inc hl
        ld (hl),e
        inc hl
        ld (hl),d
        inc hl
        ld bc,$4000
        push ix
        bcall $4c7b
        pop ix
        ld a,1
        ld ($9bbf),a
        jr menuPass
checkMath:
        ld a,($859a)
        cp $40
        jp nz,menuPass
        ld a,($85de)
        cp 8
        jp nz,menuPass
        ld hl,($96f8)
        ld de,($96f6)
        or a
        sbc hl,de
        ld de,1024
        or a
        sbc hl,de
        jr c,menuPass
        pop af
        pop bc
        pop de
        pop hl
        or a
        jr z,menuTable
        cp 2
        jr z,headers
        cp 1
        jr z,items
        cp 3
        jr nz,menuNormal
        ld a,($85df)
        dec a
        cp 4
        jr nc,menuNormal
        ld a,b
        sub $99
        cp 27
        jr nc,menuNormal
        ld ($9bc3),a
menuNormal:
        cp a
        ret
menuPass:
        pop af
        pop bc
        pop de
        pop hl
        cp a
        ret
menuTable:
        push bc
        push de
        ld hl,($96f6)
        push hl
        ex de,hl
        ld hl,mathTable
        ld bc,mathEnd-mathTable
        ldir
        pop hl
        pop de
        pop bc
        ld a,1
        or a
        ret
headers:
        push bc
        push hl
        push de
        ld a,c
        cp 7
        jp nz,customDone
        ld a,($85df)
        cp 3
        ld hl,head1
        jr c,headDraw
        cp 5
        ld hl,head2
        jr c,headDraw
        ld hl,head3
headDraw:
        ld b,0
        ld c,0
        jr writeMenu
items:
        ld a,($85df)
        dec a
        cp 4
        jr nc,menuNormal
        push bc
        push hl
        push de
        ld a,e
        sub $9a
        cp 26
        jr nc,customDone
        ld hl,menuStrings
        or a
        jr z,itemFound
        ld b,a
findLabel:
        ld a,(hl)
        inc hl
        or a
        jr nz,findLabel
        djnz findLabel
itemFound:
        ld a,(curRow)
        ld c,a
        ld b,2
writeMenu:
        ld de,(curRow)
        push de
writeChar:
        ld a,(hl)
        or a
        jr z,menuEnd
        inc hl
        cp 32
        jr nz,notSpace
        res 3,(iy+5)
notSpace:
        cp 9
        jr nc,visible
        dec a
        ld d,a
        ld a,($85df)
        res 3,(iy+5)
        cp d
        jr nz,writeChar
        set 3,(iy+5)
        jr writeChar
visible:
        ld (curRow),bc
        push bc
        push hl
        bcall $4501
        pop hl
        pop bc
        inc b
        jr writeChar
menuEnd:
        res 3,(iy+5)
        pop de
        ld d,b
        ld (curRow),de
customDone:
        pop de
        pop hl
        pop bc
        ld a,1
        or a
        ret
head1: db 1,"MATH",32,2,"ALG",32,3,"CALC",32,">",0
head2: db "< ",4,"GRAPH",32,5,"ADV",32,">",0
head3: db "< ",6,"NUM",32,7,"CPX",32,8,"PRB",0
mathTable:
        db 8,10,7,6,8,6,9,7,7
        db $35,$35,$35,$35,$35,$3b,$25,$43
        db 0,$c3,$fe,$18,$fe,$16,$fe,$17,$fe,$15,0,$f1,0,$f2,0,$c7,0,$c8,0,$54
        db 0,$9a,0,$9b,0,$9c,0,$9d,0,$9e,0,$9f,0,$a0
        db 0,$a1,0,$a2,0,$a3,0,$a4,0,$a5,0,$a6
        db 0,$a7,0,$a8,0,$a9,0,$aa,0,$ab,0,$9c,0,$b2,0,$b3
        db 0,$ac,0,$ad,0,$ae,0,$af,0,$b0,0,$b1
        db $fe,9,$fe,$1d,$fe,$1e,$fe,$1f,$fe,$20,$fe,$34,$fe,$35,$fc,$32,$fc,$33
        db $fc,$2f,$fc,$30,$fc,$83,$fc,$31,$fe,9,$fc,$37,$fc,$36
        db $fe,$21,$fe,$22,$fe,$23,$fe,$24,$fc,$34,$fc,$35,$fc,$91
mathEnd:
menuStrings:
        db "Expand",0,"Factor",0,"Solve = 0",0,"Divide P,Q",0,"Value",0,"Define F(X)",0,"Evaluate F",0
        db "Derivative",0,"Integral P,X",0,"Defint P,a,b",0,"Limit P,x",0,"Taylor P,X,n",0,"Partial d/dX",0
        db "Send/Recall Y",0,"Derivative Y=",0,"Tangent",0,"Shift",0,"Slope",0
        db "Determinant",0,"Inverse",0,"Linear system",0,"Complex prod",0,"Complex div",0,"Y'=aY+b",0
        db "Mirror",0,"Even part",0
