; Bank 2. Leave translated keys (Symbolic) and graph contexts (Graph3)
; alone. A second press in the same context opens the continuation.
        org $7100
bcall   macro selector
        rst $28
        dw selector
        endm
state   equ $9b8b
mode    equ $9b8f
row     equ $844b
        db $83
        cp $1b
        jp nz,beforeScan
        ld a,b
        cp $32
        jr z,consider
        cp $31
        jr z,consider
        cp $35
        jr z,consider
        if defined NATIVE_MP
        jr normal
        else
        cp $37
        jr nz,normal
        endif
consider:
        ld a,(state)
        cp $ff
        ld a,b
        jr z,normal
        push hl
        push de
        push bc
        push ix
        ld hl,(row)
        push hl
        ld a,(iy+13)
        push af
        res 1,(iy+13)
        call handle
        pop bc
        ld (iy+13),b
        pop hl
        ld (row),hl
        cp $ff
        jr nz,complete
        bcall $45c4
        xor a
complete:
        pop ix
        pop bc
        pop de
        pop hl
normal: cp $ff                 ; NZ even for a consumed scan
        ret
handle: ld a,($85de)
        or a
        jr nz,pass
        ld a,(iy+18)
        and $78
        jr nz,pass
        if not defined NATIVE_MP
        ld a,($859a)
        cp $45
        jp z,settings
        endif
        ld a,(mode)
        bit 6,a
        jr nz,pass
        bit 0,(iy+20)
        jr nz,pass
        bit 4,(iy+2)
        jr z,pass
        ld a,($859a)
        cp $44
        jr z,graph
        cp $49
        jr nz,pass
        ld a,b
        cp $35
        jr z,tools
pass:   ld a,b
        ret
graph:  ld a,b
        cp $32
        jp z,traceTools
        cp $31
        jr nz,pass
tools:  ld a,($859a)
        cp $49
        jr nz,graphSource
        bit 2,(iy+1)
        jr z,pass
        ld hl,($96f8)
        ld de,($96f6)
        or a
        sbc hl,de
        ld bc,1024
        or a
        sbc hl,bc
        ld a,$35
        ret c
        bcall $45be
        call pixels
        bcall $4c7b
        ; editSym points to the active VAT entry even for wrapped
        ; MathPrint rows. Validate the Y token before using its suffix.
        ld hl,($9706)
        ld de,-6
        add hl,de
        ld a,(hl)
        cp $5e
        jr nz,graphSource
        dec hl
        ld a,(hl)
        sub $10
        cp 10
        jr nc,graphSource
        inc a
        jr selectSource
graphSource:
        ld a,1
selectSource:
        cp 10
        jr c,sourceOK
        xor a
sourceOK:
        push af
        xor a
graphOption:
        cp 7
        jr c,optionOK
        xor a
optionOK:
        push af
        call clear
        ld hl,graphTitle
        call header
        ld hl,options
        call lines
        pop bc
        pop af
        push af
        push bc
        add a,$80
        ld hl,$0c00
        ld (row),hl
        set 3,(iy+5)
        bcall $4501
        res 3,(iy+5)
        pop af
        push af
        inc a
        ld (row),a
        xor a
        ld (row+1),a
        ld a,(row)
        add a,'0'
        set 3,(iy+5)
        bcall $4501
        res 3,(iy+5)
        call readKey
        pop bc
        pop de                  ; D = source digit, B = action
        cp 1
        jr z,rightSource
        cp 2
        jr z,leftSource
        cp 3
        jr z,previous
        cp 4
        jr z,following
        cp 5
        jr z,choose
        sub $8f
        cp 7
        jp nc,cancel
        ld b,a
choose: ld a,b
        cp 6
        jr z,parameter
        cp 5
        jr nz,encode
        inc a                   ; $60..$63 belong to the 83+ viewport
encode: inc a
        rlca
        rlca
        rlca
        rlca
        or d
        ld (state),a
        jp quit
leftSource:
        ld a,d
        or a
        jr nz,decrement
        ld a,10
decrement:
        dec a
        jr redrawSource
rightSource:
        ld a,d
        inc a
        cp 10
        jr c,redrawSource
        xor a
redrawSource:
        push af
        ld a,b
        jp graphOption
previous:
        push de
        ld a,b
        or a
        jr nz,prior
        ld a,7
prior:  dec a
        jp graphOption
following:
        push de
        ld a,b
        inc a
        jp graphOption
; The unused low nibbles in the two high action ranges carry
; a digit or step direction without allocating any persistent RAM.
parameter:
        ld de,7
        ld (row),de
        bcall $4552
        ld hl,adjust
        call header
        call readKey
        cp $80
        jr z,raiseA
        cp $81
        jr z,lowerA
        sub $8e
        cp 10
        jr nc,cancel
        add a,$6a
        cp $70
        jr c,commitA
        add a,10
        jr commitA
raiseA: ld a,$7f
        jr commitA
lowerA: ld a,$7e
commitA:ld (state),a
        jp quit
cancel: ld a,($859a)
        cp $49
        jr nz,plot
        call pixels
        bcall $4870
        ld a,$ff
        ret
plot:   bcall $486a
        xor a
        ret
pixels: ld hl,($96f6)
        ld de,128
        add hl,de
        ld bc,$4000
        ret
quit:   set 3,(iy+18)
        ld a,$37
        ret
        if not defined NATIVE_MP
settings:
        ld a,b
        cp $37
        jp nz,pass
        ld a,(mode)
        and $43
select: push af
        call clear
        ld hl,title
        call header
        ld hl,settingsText
        call lines
        pop af
        push af
        bit 6,a
        ld hl,casText
        ld de,$0001
        jr z,homeChosen
        ld hl,classicText
        ld de,$0901
homeChosen:
        ld (row),de
        call header
        pop af
        push af
        and 3
        ld hl,autoText
        ld de,$0003
        jr z,chosen
        dec a
        ld hl,exactText
        ld de,$0503
        jr z,chosen
        ld hl,approxText
        ld de,$0b03
chosen: ld (row),de
        call header
        pop af
        push af
        bit 5,a
        ld hl,$0e02
        jr z,marker
        ld hl,$0e04
marker: ld (row),hl
        ld a,'<'
        bcall $4501
        call readKey
        pop bc
        cp 5
        jr z,accept
        cp 3
        jr z,focus
        cp 4
        jr z,focus
        bit 5,b
        jr z,chooseHome
        cp 1
        jr z,nextMode
        cp 2
        jr z,prevMode
chooseHome:
        cp 1
        jr z,classic
        cp 2
        jr z,cas
        cp $8f
        jr z,cas
        cp $90
        jr z,classic
        sub $91
        cp 3
        jr nc,back
        ld c,a
        ld a,b
        and $40
        or $20
        or c
        jp select
focus:  ld a,b
        xor $20
        jp select
nextMode:
        ld a,b
        inc a
        bit 0,a
        jp z,select
        bit 1,a
        jp z,select
        and $60
        jp select
prevMode:
        ld a,b
        and 3
        ld a,b
        jr nz,decMode
        add a,3
decMode:dec a
        jp select
back:   ld a,$37
        ret
cas:    ld a,b
        res 6,a
        jp select
classic:ld a,b
        set 6,a
        jp select
accept: ld a,b
        and $43
        ld (mode),a
        call persist
        jp quit
; Preserve the current operand while locating the resident AppVar.
persist:
        ld hl,$8478
        ld b,6
save:   ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz save
        ld hl,name
        ld de,$8478
        ld bc,9
        ldir
        bcall $42f1
        jr c,restore
        ld a,b
        or a
        jr nz,restore
        ex de,hl
        ld c,(hl)
        inc hl
        ld b,(hl)
        inc hl
        ld a,b
        or a
        jr nz,check
        ld a,c
        cp 29
        jr c,restore
check:  ld de,magic
        ld b,4
match:  ld a,(de)
        cp (hl)
        jr nz,restore
        inc hl
        inc de
        djnz match
        inc hl
        ld a,(mode)
        ld (hl),a
        bit 6,a
        jr z,restore
        ld de,6                 ; fingerprint[0], retain indexed history
        add hl,de
        ld (hl),$fe
restore:ld hl,$8483
        ld b,6
load:   pop de
        ld (hl),d
        dec hl
        ld (hl),e
        dec hl
        djnz load
        ret
        endif
readKey:
        ld a,$ff
        ld (state),a
        bcall $4972
        push af
        xor a
        ld (state),a
        pop af
        ret
clear:  bcall $4540
        ld hl,0
        ld (row),hl
        ret
header: set 3,(iy+5)
        call text
        res 3,(iy+5)
        ret
lines:  ld de,1
more:   ld (row),de
        push de
        call text
        pop de
        inc e
        ld a,(hl)
        or a
        jr nz,more
        ret
text:   ld a,(hl)
        inc hl
        or a
        ret z
        push hl
        bcall $4501
        pop hl
        ld a,(row+1)
        inc a
        ld (row+1),a
        jr text
        if not defined NATIVE_MP
name:   db $15,"P6HIST",0,0
magic:  db "P6J",3
title:  db "MODE       2/2  ",0
settingsText: db "CAS Home Classic",0,"1        2",0,"Auto Exact Apprx",0,"3    4     5",0," ",0,"ENTER Save",0,"CLEAR Cancel",0,0
casText:db "CAS Home",0
classicText:db "Classic",0
autoText:db "Auto",0
exactText:db "Exact",0
approxText:db "Apprx",0
        endif
graphTitle: db "GRAPH    < Y  > ",0
options:db "1:Copy to Home",0,"2:Derivative",0,"3:Zeros",0,"4:Plot deriv.",0,"5:Tangent at",0,"6:Slope at",0,"7:Adjust A",0,0
adjust: db "A: 0-9 or + / - ",0

; The monitor handles context keys before Home sees a translated key.
; Replay one translated key after the history callback has unwound.
beforeScan:
        ld a,($859a)
        cp $49
        jp z,yPending
        ld a,($9bc3)
        sub $9a
        cp 9
        jr nc,otherScan
        push hl
        push bc
        push de
        call calcAction
        pop de
        pop bc
        pop hl
        ld a,(state)
        cp $5f
        jr nz,otherScan
        xor a
        ld (state),a
        ld a,$44
        cp a
        ret
otherScan:
        if not defined NATIVE_MP
        call pin
        ld a,(state)
        cp $ff
        jr z,scan
        bit 7,a
        jr z,scan
        push hl
        ld hl,state
        ld (hl),0
        and $7f
        pop hl
        cp a
        ret
        endif
scan:   ld a,$1a
        or a
        ret

; CAS Home and Y= use extended character tokens as function keys.
; Token strings have a length byte. TI pages our code out on return.
        defs $7600-$,$ff
        db $83
        ld a,($859a)
        cp $49
        jr z,tokenContext
        cp $40
        ret nz
tokenContext:
        ld a,(mode)
        bit 6,a
        ret nz
        push bc
        push de
        push hl
        ld a,d
        or a
        jr nz,lowIndex
        ld a,e
        cp 12
        jr nz,notOurs
        ld d,b
        ld e,c
lowIndex:
        ld hl,indices
        ld b,0
matchIndex:
        ld a,(hl)
        inc hl
        cp e
        jr nz,skipIndex
        ld a,(hl)
        cp d
        jr z,indexFound
skipIndex:
        inc hl
        inc b
        ld a,b
        cp 13
        jr c,matchIndex
notOurs:
        pop hl
        pop de
        pop bc
        ret
indices:
        dw $462,$464,$466,$468,$46a,$46c,$46e,$470,$484,$4a6,$4fe,$588,$520
indexFound:
        pop hl
        ld a,b
        or a
        ld hl,spellings
        jr z,found
skipName:
        ld e,(hl)
        ld d,0
        inc hl
        add hl,de
        djnz skipName
found:  ld c,(hl)
        ld b,0
        inc c
        ld de,$9d66
        ldir
        ld hl,$9d65
        ld (hl),0
        pop de
        pop bc
        ret
spellings:
        db 7,"expand(",7,"factor(",6,"solve(",7,"divide(",6,"value(",7,"define(",2,"F("
        db 2,"d(",2,8,"(",7,"defInt(",6,"limit(",7,"taylor(",8,"partial("
; Do this after the menu restores its saved screen. Earlier insertion
; changes the buffer but leaves invisible tokens in the Classic editor.
yPending:
        bit 6,(iy+$36)
        jp z,otherScan
        ld a,($9bc2)
        push bc
        ld b,a
        in a,(6)
        if defined NATIVE_MP
        inc a
        else
        add a,2
        endif
        cp b
        pop bc
        jp nz,otherScan
        ld a,($9bc3)
        sub $9a
        cp 12
        jp nc,otherScan
        ld a,($85de)
        or a
        jp nz,otherScan
        bit 2,(iy+1)
        jp z,otherScan
        push hl
        push de
        push ix
        push bc
        ld hl,$9bc3
        ld a,(hl)
        ld (hl),0
        sub $9a
        ld de,$bb63
        jr z,yMathInsert
        ld e,$6d
        dec a
        jr z,yMathInsert
        add a,15
        ld e,a
        ld d,$5e
yMathInsert:
        bcall $4909
        if defined NATIVE_MP
        bit 5,(iy+$44)
        jr z,yClassic
        bcall $5353
        jr yFresh
yClassic:
        endif
        bcall $4903
        bcall $4942
yFresh:
        pop bc
        pop ix
        pop de
        pop hl
        jp otherScan
        include "src/basic.inc"
        if not defined NATIVE_MP

; The monitor has reopened the native editor. $61 rebuilds from
; journal tokens, $62 also restores a recalled field, and $63 moves
; surviving pixels and appends one new pair. $60 awaits publication.
pin:
        ld a,($859a)
        cp $40
        ret nz
        ld a,(mode)
        and $40
        ret nz
        ld a,($85de)
        or a
        ret nz
        bit 0,(iy+20)
        ret nz
        bit 2,(iy+1)
        ret z
        ld a,(state)
        cp $63
        jr z,paintPrompt
        cp $61
        jr z,paintPrompt
        cp $62
        jr z,paintPrompt
        ld a,(row)
        cp 7
        ret z
paintPrompt:
        push hl
        push bc
        push de
        push ix
        ld hl,$8478
        ld b,6
pinSave:
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz pinSave
        ld hl,($86d7)
        push hl
        bcall $45be
        ld a,7
        ld (row),a
        ld a,(state)
        cp $62
        jr nz,noField
        call field
noField:
        ld a,(state)
        cp $63
        jr z,reflow
        cp $61
        jr z,reflow
        cp $62
        jr nz,pinDone
reflow:
        ld hl,($96f8)
        ld de,($96f6)
        or a
        sbc hl,de
        ld bc,1472
        or a
        sbc hl,bc
        jr c,dropPaint
        ld hl,704
        add hl,de
        push hl
        ex de,hl
        ld hl,$9872
        ld bc,768
        ldir
        ld a,6
        call dispatch
        pop hl
        ld de,$9872
        ld bc,768
        ldir
dropPaint:
        xor a
        ld (state),a
pinDone:
        bcall $45c4
        pop hl
        ld ($86d7),hl
        ld hl,$8483
        ld b,6
pinRestore:
        pop de
        ld (hl),d
        dec hl
        ld (hl),e
        dec hl
        djnz pinRestore
        pop ix
        pop de
        pop bc
        pop hl
        ret
        include "src/field.inc"
        endif

; Native function TRACE has a current equation and X. Never intercept
; the initial TRACE, numeric entry, the free cursor or a stat plot.
traceTools:
        ld a,(iy+2)
        and 5
        cp 5
        jp nz,pass
        bit 2,(iy+1)
        jp nz,pass
        ld a,($8d1b)
        dec a
        cp 10
        jp nc,pass
        push af
        ld hl,$9872
        ld bc,$4000
        bcall $4c7b
        ld hl,0
        ld (row),hl
        ld hl,traceLabel
        call header
        call readKey
        pop bc
        cp $8f
        jr z,traceTangent
        cp $90
        jr z,traceSlope
traceCancel:
        ld hl,$9872
        ld bc,$4000
        bcall $4870
        xor a
        ret
; Free action codes 01..0F and 1A..1E, curve index 0..9.
traceSlope:
        ld a,b
        add a,11
        cp 16
        jr c,traceCommit
        add a,10
        jr traceCommit
traceTangent:
        ld a,b
        inc a
traceCommit:
        ; Decimal evaluation supports exponents -12..4. Bound the
        ; generated token count before abandoning the current trace.
        push af
        bcall $4ae0
        ld a,($847a)
        or a
        jr z,traceReady
        ld a,($8479)
        sub $74
        cp 17
        jr c,traceReady
        pop af
        ld hl,0
        ld (row),hl
        ld hl,traceRange
        call header
        call readKey
        jr traceCancel
traceReady:
        pop af
        ld (state),a
        jp quit
traceRange: db "X OUT OF RANGE  ",0
traceLabel: db "1:Tang.  2:Slope",0

        include "src/graph_ui.inc"
