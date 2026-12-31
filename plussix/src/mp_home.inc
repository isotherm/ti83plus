; English monochrome 2.53MP only. The writer and record layout are
; version-specific. Do not install a single hook on another OS.
mpVersion:
        ld hl,$0064
        ld de,mpOS
        ld b,8
mpCheck:
        ld a,(de)
        cp (hl)
        jr nz,mpWrong
        inc hl
        inc de
        djnz mpCheck
        ; Verify the bank-copy entry used by wide recall as well.
        ld hl,($1881)
        ld de,$eb32
        or a
        sbc hl,de
        ret z
mpWrong:
        pop hl
        bcall $4546
        ld hl,mpWarning
        call print
        jp waitExit
mpOS:   db "2.53MP  "
mpWarning: db "Need OS 2.53MP",0

mpNative:
        push hl
        push de
        push bc
        push ix
        call recordNative
        jp done

mpNoRam:
        ld hl,lowMsg
        ld bc,6
        jr mpMessage
; Numeric workspaces hold transient glyphs. Formal replies marked FF
; already contain the shared journal's token stream.
mpWrite:
        push ix
        pop hl
        ld de,16
        add hl,de
        ld c,(ix+14)
        ld b,0
        ld a,(ix+15)
        cp $ff
        jp z,mpTokens
        ; Plain status messages have no mathematical representation.
        ld a,(hl)
        cp 'X'
        jr nz,mpStatus
        ; A solution is mathematical text. TI reads ASCII '=' as xor.
        ; Recognize real root lists before sending them to the writer.
        ld a,(ix+17)
        cp '='
        jr nz,mpMessage
        push hl
        push bc
        ld b,c
mpRootCheck:
        ld a,(hl)
        cp 'X'
        jr z,mpRootNext
        cp '='
        jr z,mpRootNext
        cp $10                 ; shared radical glyph followed by '('
        jr z,mpRootNext
        cp '('
        jr c,mpRootOther
        cp '9'+1
        jr nc,mpRootOther
mpRootNext:
        inc hl
        djnz mpRootCheck
        pop bc
        pop hl
        jr mpTokens
mpRootOther:
        pop bc
        pop hl
        jr mpMessage
mpStatus:
        cp 'A'
        jr c,mpTokens
        cp 'Z'+1
        jr nc,mpTokens
mpMessage:
        ld a,c
        cp 29
        jr c,mpText
        ld hl,mpUnknown
        ld bc,11
mpText: ld de,$848e
        push bc
        ; The 2.53MP writer treats lowercase ASCII as command tokens.
        ; Stay in the native uppercase alphabet for status messages.
        ld b,c
mpLetter:
        ld a,(hl)
        cp 'a'
        jr c,mpCopy
        cp 'z'+1
        jr nc,mpCopy
        sub 32
mpCopy: ld (de),a
        inc hl
        inc de
        djnz mpLetter
        xor a
        ld (de),a
        pop bc
        jp mpShort
mpUnknown: db "Unevaluated"
mpTokens:
        ld a,c
        or a
        jp z,mpNoRam
        cp 106
        jp nc,mpNoRam
        bit 5,(iy+$44)
        jr nz,mpStructured
        ; Classic prints wrapped text but advances by only one row.
        ; Measure before OP3 becomes the short writer's input.
        push ix
        push hl
        push bc
        ld b,c
        ld d,c
        ld a,(ix+15)
        cp $ff
        jr nz,mpRows
mpWidth:ld a,(hl)
        cp $b2
        jr c,mpCell
        cp $f0
        jr z,mpCell
        push bc
        push de
        push hl
        bcall $4594
        pop hl
        pop de
        ld a,c
        pop bc
        dec a
        add a,d
        ld d,a
mpCell: inc hl
        djnz mpWidth
mpRows: ld a,d
        dec a
        rrca
        rrca
        rrca
        rrca
        and 15
        ld d,a
        jr z,mpReady
mpRoom: ld a,(curRow)
        add a,d
        cp 7
        jr c,mpReady
        ld a,(curRow)
        or a
        jr z,mpReady
        dec a
        push af
        push de
        ld a,7
        ld (curRow),a
        bcall $452e
        pop de
        pop af
        ld (curRow),a
        jr mpRoom
mpReady:pop bc
        pop hl
        pop ix
        push de
        call mpStructured
        pop de
        ld a,(curRow)
        add a,d
        cp 8
        ret nc
        ld (curRow),a
        ret
mpStructured:
        ; $2C is imaginary i as a token but a comma to the short
        ; display writer. Preserve it via TI's token input buffer.
        ld a,(ix+15)
        cp $ff
        jr nz,mpCheckLength
        push bc
        push hl
        ld a,$2c
        cpir
        pop hl
        pop bc
        jp z,mpLong
mpCheckLength:
        ld a,c
        cp 29
        jp nc,mpLong
        ; TI expands each fraction in place. Count the extra bytes
        ; before choosing the fixed OP buffer.
        bit 5,(iy+$44)
        jr z,mpFits
        push hl
        ld b,c
        ld d,c
mpCount:ld a,(hl)
        inc hl
        cp $83
        jr z,mpExtra
        cp '/'
        jr nz,mpNext
mpExtra:inc d
mpNext: djnz mpCount
        pop hl
        ld a,d
        cp 29
        jp nc,mpLong
mpFits: ld de,$848e
        push bc
        call mpEncode
        xor a
        ld (de),a
        pop bc
        ld a,e                  ; radical signs absorbed their '('
        sub $8e
        ld c,a
        ld a,$18
mpShort:
        ld hl,$848e
mpEmit: push ix
        set 2,(iy+$49)
        res 6,(iy+$49)
        bcall $53c8
        res 2,(iy+$49)
        pop ix
        ret

; B selects the length-prefixed representation for wide results.
mpEncode:
        ld a,(ix+15)
        cp $ff
        ld a,(hl)
        jr z,mpDivide
        cp '='
        jr nz,mpComma
        ld a,$6a
        jr mpPut
mpComma:cp ','
        jr nz,mpRadical
        ld a,b
        or a
        ld a,','
        jr z,mpPut
        dec a                   ; long writer takes the comma token
        jr mpPut
mpRadical:
        cp $10
        jr nz,mpClose
        inc hl
        dec c
        ld a,$bc
        jr mpPut
mpClose:cp ')'
        jr nz,mpPlus
        ld a,17
        jr mpPut
mpPlus: cp '+'
        jr nz,mpSign
        ld a,$70
        jr mpPut
mpSign: cp '-'
        jr z,mpNeg
        cp $1a
        jr z,mpNeg
        cp '.'
        jr nz,mpSlash
        ld a,$3a
        jr mpPut
mpNeg:  ld a,$b0
        jr mpPut
mpSlash:cp $c4
        jr nz,mpAscii
        ld a,$ac
        jr mpPut
mpAscii:cp '/'
        jr nz,mpPut
        ld a,$83
mpDivide:
        ; The short writer uses the display comma even for a token list.
        cp $2b
        jr nz,mpDivideToken
        ld a,b
        or a
        ld a,$2b
        jr nz,mpPut
        inc a
        jr mpPut
mpDivideToken:
        cp $83
        jr nz,mpPut
        bit 5,(iy+$44)
        jr z,mpPut
        ld a,b
        or a
        ld a,$f6
        jr z,mpPut
        ld a,$ef
        ld (de),a
        inc de
        ld a,$2e
mpPut:  ld (de),a
        inc hl
        inc de
        dec c
        jp nz,mpEncode
        ret

; TI's long writer consumes raw tokens from a mode-dependent buffer.
; Back up the full range including room for fraction expansion and the
; header used to verify the latest record before enabling recall.
mpBorrow equ 225
mpLong:
        push hl
        push bc
        push ix
        bcall $42e5
        ld de,mpBorrow+512
        or a
        sbc hl,de
        pop ix
        pop bc
        pop hl
        jp c,mpNoRam
        push ix
        push hl
        push bc
        ld hl,mpBorrow
        bcall $43a8
        call mpBase
        push hl
        call mpFrame
        ex de,hl
        pop hl
        push hl
        ld bc,mpBorrow
        ldir
        pop de
        pop bc
        pop hl
        pop ix
        push ix
        push de
        ld b,1
        call mpEncode
        xor a
        ld (de),a
        pop hl
        ex de,hl
        or a
        sbc hl,de
        ld b,h
        ld c,l
        ex de,hl
        push bc
        ld de,($82b3)
        push de
        ld ($82b3),bc
        ld de,($82af)
        push de
        ld de,1
        ld ($82af),de
        ld a,2
        bit 5,(iy+$44)
        jr nz,mpLongWrite
        ; Type 04 reads the payload at $82B5 but clears (HL+30).
        ; Keep the short conversion scratch beyond the longest line.
        ld hl,$82b5+128
        ld a,4
mpLongWrite:
        call mpEmit
        pop hl
        ld ($82af),hl
        pop hl
        ld ($82b3),hl
        pop bc
        call mpRecall
        call mpBase
        push hl
        call mpFrame
        pop de
        ld bc,mpBorrow
        ldir
        ld de,mpBorrow
        bcall $43a2
        pop ix
        ret
mpBase: ld hl,$9891
        bit 5,(iy+$44)
        ret nz
        ld hl,$82b5
        ret
mpFrame:ld hl,($9824)
        ld de,mpBorrow
        or a
        sbc hl,de
        ret
; Type 02 paints but ENTER on the selected row does not insert it.
; 37:7297 copies $86EC to RAM page 83:$577E, newest first.
; Compare header and payload before changing only the recall type.
mpRecall: ld a,($86f3)
        cp 4
        jr z,mpHeader
        cp 2
        ret nz
mpHeader: ld hl,($86f5)
        or a
        sbc hl,bc
        ret nz
        ld a,c
        add a,11             ; checked length up to 210 plus record header
        ld c,a
        push bc
        call mpBase
        ex de,hl
        ld hl,$577e
        call $1881
        pop bc
        call mpBase
        ex de,hl
        ld hl,$86ec
mpCompare: ld a,(de)
        cp (hl)
        ret nz
        inc hl
        inc de
        dec c
        jr nz,mpCompare
        call mpBase
        ld (hl),$18
        ld de,$5785
        ld bc,1
        call $1881
        ret
