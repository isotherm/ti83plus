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
        cp $44
        jp z,checkCalc
        cp $49
        jp z,yMath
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
        cp 28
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
        cp 27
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
        if defined NATIVE_MP
        db 8,10,7,6,8,6,9,7,7
        else
        db 8,10,7,6,9,6,9,7,7
        endif
        db $35,$35,$35,$35,$35,$3b,$25,$43
        db 0,$c3,$fe,$18,$fe,$16,$fe,$17,$fe,$15,0,$f1,0,$f2,0,$c7,0,$c8,0,$54
        db 0,$9a,0,$9b,0,$9c,0,$9d,0,$9e,0,$9f,0,$a0
        db 0,$a1,0,$a2,0,$a3,0,$a4,0,$a5,0,$a6
        db 0,$a7,0,$a8,0,$a9,0,$aa,0,$ab,0,$9c,0,$b2,0,$b3
        if not defined NATIVE_MP
        db 0,$b4
        endif
        db 0,$ac,0,$ad,0,$ae,0,$af,0,$b0,0,$b1
        db $fe,9,$fe,$1d,$fe,$1e,$fe,$1f,$fe,$20,$fe,$34,$fe,$35,$fc,$32,$fc,$33
        db $fc,$2f,$fc,$30,$fc,$83,$fc,$31,$fe,9,$fc,$37,$fc,$36
        db $fe,$21,$fe,$22,$fe,$23,$fe,$24,$fc,$34,$fc,$35,$fc,$91
mathEnd:
menuStrings:
        db "expand(",0,"factor(",0,"solve(",0,"divide(",0,"value(",0,"define(",0,"F(",0
        db "d(",0,8,"(",0,"defInt(",0,"limit(",0,"taylor(",0,"partial(",0
        db "plot(",0,"plotD(",0,"tangent(",0,"shift(",0,"slope(",0
        db "det(",0,"inv(",0,"linear(",0,"prod(",0,"quot(",0,"deSol(",0
        db "mirror(",0,"even(",0,"Recall Y",0

; The function-mode CALC menu is $11 on all target OS images. TI
; consumes its table in RAM while the app page is switched out.
checkCalc:
        call ownKeys
        jp nz,menuPass
        ld a,($85de)
        cp $11
        jp nz,menuPass
        bit 4,(iy+2)
        jp z,menuPass
        bit 0,(iy+20)
        jp nz,menuPass
        pop af
        pop bc
        pop de
        pop hl
        or a
        jr z,calcTable
        cp 2
        jr z,calcHeaders
        cp 1
        jr z,calcItem
        cp 3
        jp nz,menuNormal
        ld a,b
        cp $9a
        jp c,menuNormal
        ld ($9bc3),a
        ld b,$44                ; let TI close its menu back to GRAPH
        xor a
        ret
calcTable:
        push bc
        push de
        ld hl,calcData
        ld de,$9872
        ld bc,calcEnd-calcData
        ldir
        ld hl,$9872
        pop de
        pop bc
        ld a,1
        or a
        ret
calcHeaders:
        push bc
        push hl
        push de
        ld hl,calcTitle
        ld bc,0
        jp writeMenu
calcItem:
        ld a,e
        cp $9a
        jp c,menuNormal
        push bc
        push hl
        push de
        ld a,e
        sub $9a
        cp 11
        jp nc,customDone
        ld hl,calcText
        push af
        ld a,($85df)
        or a
        jr z,calcFirst
        pop af
        cp 2
        jr nc,calcLabel
        ld hl,shortExact
        jr calcLabel
calcFirst:
        pop af
calcLabel:
        or a
        jp z,itemFound
        ld b,a
        jp findLabel
calcTitle: db 1,"CALC",32,2,"EXACT",0
calcData:
        db 2,10,10,$22,$22
        db 0,$75,0,$79,0,$7d,0,$7e,0,$76,0,$77,0,$78,0,$9a,0,$9c,0,$9b
        db 0,$9e,0,$9a,0,$a3,0,$a4,0,$9b,0,$9f,0,$a0,0,$9d,0,$a1,0,$a2
calcEnd:
shortExact: db "Zeros",0,"Intersect",0
calcText:
        db "Exact zeros",0,"Exact intrsct",0,"Exact extrema",0,"Inflection",0
        db "Value",0,"dy/dx",0,8,"f(x)dx",0,"Distance",0,"Arc length",0
        db "Minimum",0,"Maximum",0
; Native Y= menu uses the same edit gap as Home. The extra column
; queues the selection until TI has closed the menu.
yMath:
        call ownKeys
        jp nz,menuPass
        bit 0,(iy+$35)
        jp z,menuPass
        ld hl,($9bc8)
        ld de,$7600
        or a
        sbc hl,de
        jp nz,menuPass
        in a,(6)
        sub contextBank
        ld hl,$9bca
        cp (hl)
        jp nz,menuPass
        ld a,($85de)
        cp 8
        jp nz,menuPass
        bit 4,(iy+2)
        jp z,menuPass
        bit 2,(iy+$36)
        jp z,menuPass
        ld hl,($9bb0)
        ld de,$7c00
        or a
        sbc hl,de
        jp nz,menuPass
        in a,(6)
        sub contextBank
        ld hl,$9bb2
        cp (hl)
        jp nz,menuPass
        ld hl,($96f8)
        ld de,($96f6)
        or a
        sbc hl,de
        ld de,1024
        or a
        sbc hl,de
        jp c,menuPass
        pop af
        pop bc
        pop de
        pop hl
        or a
        jr z,yMathTable
        cp 2
        jr z,yHeaders
        push af
        ld a,($85df)
        dec a
        cp 2
        jr c,yOption
        pop af
        jp menuNormal
yOption:
        pop af
        cp 1
        jr z,yMathItem
        cp 3
        jp nz,menuNormal
        ld a,b
        ld ($9bc3),a
        ld b,0
        xor a
        ret
yMathTable:
        push bc
        push de
        ld hl,($96f6)
        push hl
        ex de,hl
        ld hl,yData
        ld bc,yMathEnd-yData
        ldir
        pop hl
        pop de
        pop bc
        ld a,1
        or a
        ret
yHeaders:
        push bc
        push hl
        push de
        ld a,c
        cp 5
        jp nz,customDone
        ld hl,yTitle
        ld a,($85df)
        cp 3
        jr c,yHeading
        ld hl,yTitle2
yHeading:
        ld bc,0
        jp writeMenu
yMathItem:
        push bc
        push hl
        push de
        ld hl,yNames
        ld a,e
        sub $9a
        or a
        jp z,itemFound
        ld b,a
        jp findLabel
yTitle: db 1,"MATH",32,2,"CALC",32,3,"Y-VARS",0
yTitle2: db 4,"NUM",32,5,"CPX",32,6,"PRB",0
yNames: db "d(",0,8,"(",0,"Y",$81,0,"Y",$82,0,"Y",$83,0,"Y",$84,0,"Y",$85,0
        db "Y",$86,0,"Y",$87,0,"Y",$88,0,"Y",$89,0,"Y",$80,0
yData:
        db 6,10,2,10,9,7,7,$35,$35,$35,$3b,$25,$43
        db 0,$c3,$fe,$18,$fe,$16,$fe,$17,$fe,$15,0,$f1,0,$f2,0,$c7,0,$c8,0,$54
        db 0,$9a,0,$9b
        db 0,$9c,0,$9d,0,$9e,0,$9f,0,$a0,0,$a1,0,$a2,0,$a3,0,$a4,0,$a5
        db $fe,9,$fe,$1d,$fe,$1e,$fe,$1f,$fe,$20,$fe,$34,$fe,$35,$fc,$32,$fc,$33
        db $fc,$2f,$fc,$30,$fc,$83,$fc,$31,$fe,9,$fc,$37,$fc,$36
        db $fe,$21,$fe,$22,$fe,$23,$fe,$24,$fc,$34,$fc,$35,$fc,$91
yMathEnd:
