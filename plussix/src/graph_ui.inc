; Signed two-digit endpoint entry. BC is preserved by the caller.
endpoint:
        ld (row),de
        call text
        ld bc,0
endpointKey:
        push bc
        bcall $4972
        pop bc
        cp 5
        jr z,endEntered
        cp $8c
        jr z,endMinus
        cp $81
        jr z,endMinus
        sub $8e
        cp 10
        jr nc,endCancelled
        bit 1,b
        jr nz,endpointKey
        ld e,a
        ld a,c
        add a,a
        ld c,a
        add a,a
        add a,a
        add a,c
        add a,e
        ld c,a
        inc b
        ld a,e
        add a,'0'
        jr endEcho
endMinus:
        ld a,b
        or a
        jr nz,endpointKey
        set 7,b
        ld a,'-'
endEcho:
        push bc
        bcall $4501
        ld hl,row+1
        inc (hl)
        pop bc
        jr endpointKey
endEntered:
        ld a,b
        and 3
        jr z,endpointKey
        ld a,c
        bit 7,b
        ret z
        neg
        or a
        ret
endCancelled:
        scf
        ret
startPoint: db "X1=",0
endPoint: db "X2=",0

; AppChange runs after TI closes the editor, before the next graph.
        defs $7c00-$,$ff
        db $83
        push af
        and $7f
        cp $49
        jr z,changeEditor
        ld a,b
        and $7f
        cp $49
        jr nz,returnChange
        xor a
changeEditor:
        bit 4,(iy+2)
        jr z,returnChange
        ld a,(mode)
        bit 6,a
        jr nz,returnChange
        push hl
        push bc
        push de
        push ix
        ld a,($859a)
        ld bc,0
        cp $49
        jr nz,editorService
        ld c,10
editorService:
        ld d,b
        call graphService
        pop ix
        pop de
        pop bc
        pop hl
returnChange:
        pop af
        ret

; Enter only after the native monitor has finished closing CALC.
calcAction:
        bit 6,(iy+$36)
        ret z
        ld a,($9bc2)
        ld b,a
        in a,(6)
        if defined NATIVE_MP
        inc a
        else
        add a,2
        endif
        cp b
        ret nz
        ld a,($859a)
        cp $44
        ret nz
        ld a,($85de)
        or a
        ret nz
        ld a,($9bc3)
        sub $99
        ld c,a
        xor a
        ld ($9bc3),a
        ld a,$ff
        ld (state),a
        push ix
        ld hl,(row)
        push hl
        ld a,(iy+13)
        push af
        res 1,(iy+13)
        push bc
        call clear
        pop bc
        push bc
        ld hl,calcNames
        ld b,c
        dec b
        jr z,calcNamed
nextName:
        ld a,(hl)
        inc hl
        or a
        jr nz,nextName
        djnz nextName
calcNamed:
        call header
        ld a,1
        ld de,2
        call selectCurve
        pop bc
        jr c,calcDone
        ld b,a
        ld d,0
        ld a,c
        cp 8
        jr c,checkPair
        push bc
        ld de,$0003
        ld hl,startPoint
        call endpoint
        pop bc
        jr c,calcDone
        push bc
        push af
        ld de,$0903
        ld hl,endPoint
        call endpoint
        pop de
        pop bc
        jr c,calcDone
        ld e,a
        jr runAnalysis
checkPair:
        cp 2
        jr nz,calcRun
        push bc
        ld a,b
        cp 1
        ld a,1
        jr nz,secondCurve
        inc a
secondCurve:
        ld de,3
        call selectCurve
        pop bc
        jr c,calcDone
        ld d,a
calcRun:
        ld a,c
        cp 5
        jr c,runAnalysis
        bit 2,(iy+$36)
        jr z,noChange
        ld hl,($9bb0)
        ld a,h
        cp $7c
        jr nz,noChange
        ld a,l
        or a
        jr nz,noChange
        ld a,($9bb2)
        ld e,a
        in a,(6)
        cp e
        jr z,runAnalysis
noChange:
        ld hl,4
        ld (row),hl
        ld hl,busyText
        call text
        jr waitCalc
runAnalysis:
        call graphService
waitCalc:
        ld a,(state)
        push af
        ld a,$ff
        ld (state),a
        bcall $4972
        pop af
        ld (state),a
calcDone:
        pop af
        ld (iy+13),a
        pop hl
        ld (row),hl
        bcall $486a
        ld a,(state)
        cp $5f
        jr z,leaveCalc
        xor a
        ld (state),a
leaveCalc:
        pop ix
        ret

; Left/right with wrapping and ENTER, or a direct digit.
selectCurve:
        push de
        push af
        ld (row),de
        ld hl,curvePrompt
        call text
        pop af
        pop de
        jr chooseCurve
drawCurve:
        push af
        ld d,2
        ld (row),de
        add a,$80
        bcall $4501
        pop af
        jp curvePreview
chooseCurve:
        push de
        push af
        call drawCurve
        bcall $4972
        pop bc
        pop de
        cp 5
        jr z,useCurve
        cp 1
        jr z,nextCurve
        cp 2
        jr z,priorCurve
        sub $8e
        cp 10
        ccf
        ret c
        push af
        call drawCurve
        pop af
        ret
useCurve:
        ld a,b
        or a
        ret
priorCurve:
        ld a,b
        or a
        jr nz,decCurve
        ld a,10
decCurve:
        dec a
        jr chooseCurve
nextCurve:
        ld a,b
        inc a
        cp 10
        jr c,chooseCurve
        xor a
        jr chooseCurve
curvePrompt: db "<Y >            ",0
calcNames: db "Exact zero",0,"Intersect",0,"Extrema",0,"Inflection",0
        db "Link derivative",0,"Link integral",0,"Unlink",0,"Distance",0,"Arc length",0

; Preserve OP1 and appBackUpScreen, even if the VAT moves. Allow
; headroom for nine replacements of both tokens and link snapshots.
graphService:
        push bc
        push de
        ld hl,$8478
        ld b,6
saveGraphOp:
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz saveGraphOp
        ld a,c
        cp 10
        jr nz,graphReserve
        ld hl,linkName
        ld de,$8478
        ld bc,9
        ldir
        bcall $42f1
        jp c,graphRestore
        ld a,b
        or a
        jp nz,graphRestore
graphReserve:
        bcall $42e5
        ld de,5050
        or a
        sbc hl,de
        jr nc,graphRoom
        ld hl,14
        add hl,sp
        ld a,(hl)
        or a
        jp z,graphRestore
        cp 10
        jp z,graphRestore
        ld hl,4
        ld (row),hl
        ld hl,ramText
        call text
        jr graphRestore
graphRoom:
        ld hl,2466
        bcall $43a8
        call graphBackup
        ex de,hl
        ld hl,$9872
        ld bc,768
        ldir
        ld hl,12
        add hl,sp
        ld a,(hl)
        ld ($9a2a),a
        inc hl
        ld a,(hl)
        ld ($99a4),a
        inc hl
        ld a,(hl)
        add a,$90
        ld ($9a27),a
        inc hl
        ld a,(hl)
        ld ($99a3),a
        ld a,$55
        call dispatch
        ld b,a
        ld a,($9a27)
        cp $90
        jr z,graphRelease
        cp $9a
        jr z,graphRelease
        ld hl,4
        ld (row),hl
        ld a,b
        or a
        jr nz,graphReply
        ld hl,unsupportedText
        call text
        jr graphRelease
graphReply:
        dec b
        jr z,noPlotKey
        ld a,$5f
        ld (state),a
noPlotKey:
        call showAnalysis
graphRelease:
        call graphBackup
        ld de,$9872
        ld bc,768
        ldir
        ld de,2466
        bcall $43a2
graphRestore:
        ld hl,$8483
        ld b,6
restoreGraphOp:
        pop de
        ld (hl),d
        dec hl
        ld (hl),e
        dec hl
        djnz restoreGraphOp
        pop de
        pop bc
        ret
graphBackup:
        ld hl,($9824)
        ld de,-2466
        add hl,de
        ret
showAnalysis:
        ld a,($99a5)
        or a
        ret z
        ld b,a
        ld hl,$99a7
graphLetter:
        ld a,(hl)
        inc hl
        cp 10
        jr z,graphBreak
        push hl
        push bc
        bcall $4501
        pop bc
        pop hl
        ld a,(row+1)
        inc a
        ld (row+1),a
        cp 16
        jr c,graphNext
graphBreak:
        ld a,(row)
        inc a
        cp 8
        jr c,nextResultRow
        ld a,b
        dec a
        ret z
        push hl
        push bc
        bcall $4972
        call clear
        pop bc
        pop hl
        xor a
nextResultRow:
        ld (row),a
        xor a
        ld (row+1),a
graphNext:
        djnz graphLetter
        ret
linkName: db $15,"P6LINK",0,0
ramText: db "No RAM",0
unsupportedText: db "Unavailable",0

busyText: db "Hook busy",0
curvePreview:
        or a
        jr nz,previewSlot
        ld a,10
previewSlot:
        add a,15
        ld hl,$5e03
        ld ($8478),hl
        ld l,a
        ld h,0
        ld ($847a),hl
        bcall $42f1
        ret c
        ld a,b
        or a
        ret nz
        ex de,hl
        ld b,(hl)
        inc hl
        ld a,(hl)
        or a
        ret nz
        inc hl
        ld c,4
        ld a,'='
        call previewCell
previewToken:
        ld a,b
        or a
        jr z,previewPad
        push bc
        push hl
        bcall $4594
        pop hl
        pop bc
        push hl
        ld hl,$848e
previewChar:
        ld a,(hl)
        or a
        jr z,previewNext
        inc hl
        call previewCell
        ld a,c
        cp 16
        jr c,previewChar
        pop hl
        ret
previewNext:
        pop hl
        push bc
        ld a,(hl)
        bcall $42a3
        pop bc
        jr nz,previewSingle
        dec b
        ret z
        inc hl
previewSingle:
        inc hl
        dec b
        jr previewToken
previewPad:
        ld a,' '
        call previewCell
        ld a,c
        cp 16
        jr c,previewPad
        ret
previewCell:
        push hl
        push bc
        ld hl,row+1
        ld (hl),c
        bcall $4501
        pop bc
        pop hl
        inc c
        ret
