; PlusSix for the TI-83 Plus. Pasmo, Home, editor and algebra banks.
        org $4000
        db $80,$0f,0,0,0,0
        db $80,$12,1,4
        db $80,$21,1,$80,$31,5
        db $80,$47,"PlusSix"
        if defined NATIVE_MP
contextBank equ 1
gateArg equ $9896
        else
contextBank equ 2
gateArg equ $9890
        endif
        db $80,$81,contextBank+5,$80,$90
        db 3,$26,9,4,4,$6f,$1b,$80
        db 2,$0d,$40
        defs 64,0
        db $80,$7f,0,0,0,0

bcall   macro selector
        rst $28
        dw selector
        endm

        include "build/core.inc"
mode    equ $9b8f             ; fourth byte of our Home hook slot
homePtr equ $9b8c
curRow  equ $844b
curCol  equ $844c
op1     equ $8478

; An active hook belongs to us only if both address and page match.
; Port 6 identifies the executing app bank even after relocation.
start:
        if defined NATIVE_MP
        call mpVersion
        endif
        bcall $4546           ; ClrScrnFull
        ld hl,0
        ld (curRow),hl
        bit 4,(iy+$34)
        jr z,install
        ld hl,(homePtr)
        ld de,hook
        or a
        sbc hl,de
        jr nz,busy
        ld a,(homePtr+2)
        ld b,a
        in a,(6)
        cp b
        jr nz,busy
        jr menu
busy:   ld hl,busyMsg
        call print
        jp waitExit
install:
        in a,(6)
        ld hl,hook
        bcall $4fab
        if defined PROBE
        xor a
        else
        bit 6,(iy+$36)
        jr nz,noMenu
        in a,(6)
        ld hl,menuHook
        bcall $5083
        xor a
        ld ($9bc3),a
        if not defined NATIVE_MP
        bit 5,(iy+$36)
        jr nz,noMenu
        in a,(6)
        ld hl,redisp
        bcall $506b
        xor a
        ld ($9bbf),a
        endif
noMenu: bit 2,(iy+$36)
        jr nz,skipChange
        in a,(6)
        sub contextBank
        ld hl,$7c00
        bcall $502c
skipChange:
        call initTokens
        bit 0,(iy+$34)
        jr nz,initSettings
        in a,(6)
        sub contextBank
        ld hl,$7100
        bcall $4f7b
        xor a
        ld ($9b8b),a
initSettings: call initHome
        endif
        if defined NATIVE_MP
        and 3
        endif
        ld (mode),a
menu:   bcall $4546
        ld hl,0
        ld (curRow),hl
        ld hl,title
        call print
        ld a,(mode)
        and 3
        ld hl,autoMsg
        or a
        jr z,show
        ld hl,exactMsg
        dec a
        jr z,show
        ld hl,approxMsg
show:   call print
        ld hl,choices
        ld b,5
nextMsg:
        push bc
        push hl
        bcall $452e
        pop hl
        call print
        inc hl
        pop bc
        djnz nextMsg
        bcall $452e
        ld hl,exitMsg
        call print
waitKey:
        bcall $4972
        cp 5
        jr z,quit
        cp 9
        jr z,quit
        sub $8f
        cp 3
        jr z,disable
        jr nc,waitKey
        ld (mode),a
        call saveMode
        jr menu
disable:
        call freeTokens
        call clearKeys
        call clearMenus
        bcall $4fae
        bcall $4546
        ld hl,0
        ld (curRow),hl
        ld hl,offMsg
        call print
waitExit:
        bcall $452e
        ld hl,exitMsg
        call print
waitAgain:
        bcall $4972
        cp 5
        jr z,quit
        cp 9
        jr nz,waitAgain
quit:   call $0050
        dw $4027
; PutS would read a banked pointer with the OS page mapped.
print:  ld a,(hl)
        or a
        ret z
        inc hl
        push hl
        bcall $4504
        pop hl
        jr print
title:  db "PlusSix ",0
autoMsg: db "Auto",0
exactMsg: db "Exact",0
approxMsg: db "Approx",0
choices: db "1 Auto",0,"2 Exact",0,"3 Approx",0,"4 Disable",0
        if defined NATIVE_MP
        db "Native 2.53MP",0
        else
        db "MODE twice",0
        endif
exitMsg: db "ENTER for Home",0
offMsg: db "PlusSix off",0
busyMsg: db "Home hook busy",0

; Normal ENTER goes through TI-OS. Formal commands consume event 2.
; Only handle full-screen results. The hook slot holds the live mode.
hook:   db $83
        if defined NATIVE_MP
        cp 3
        jp z,onSubmit
        bit 0,(iy+20)
        jp nz,pass
        endif
        if not defined PROBE
        push hl
        ld hl,mode
        bit 6,(hl)
        pop hl
        jp nz,pass
        cp 1
        jp z,onKey
        cp 2
        jp z,onSubmit
        endif
        or a
        jp nz,pass
        bit 0,(iy+20)
        jp nz,pass
        ld a,(mode)
        bit 7,a
        jp nz,reply
        ld a,(op1)
        and $7f
        if defined NATIVE_MP
        jr z,mpReal
        cp $18
        jp nz,mpNative
mpReal:
        else
        jp nz,pass
        endif
        push hl
        push de
        push bc
        push ix
        ; Save all of OP1, including the guard digits. No private RAM.
        ld hl,(op1)
        push hl
        ld hl,(op1+2)
        push hl
        ld hl,(op1+4)
        push hl
        ld hl,(op1+6)
        push hl
        ld hl,(op1+8)
        push hl
        ld a,(op1+10)
        push af
        ld a,(mode)
        cp 2
        jp nc,miss
        ld hl,$2305           ; prgm# is still current at display time
        ld (op1),hl
        ld hl,0
        ld (op1+2),hl
        bcall $42f1
        ex de,hl
checkEntry:
        jp c,miss
        ld a,b
        or a
        jp nz,miss
        ld c,(hl)
        inc hl
        ld a,(hl)
        or a
        jp nz,miss
        ld a,c
        dec a
        cp 128
        jp nc,miss
        dec hl                ; prgm# length word
        if not defined PROBE
        call substitute
        ld a,d
        or e
        jp z,rootResult
        ex de,hl
        ld c,(hl)
        ld b,0
        endif
        push hl
        push bc
        if defined PROBE
        ld de,workspace
        else
        call frameSize        ; DE = required multiple of nine
        endif
sizeChosen:
        push de
        bcall $42e5
memResult:
        pop de
        ld bc,512
        or a
        sbc hl,bc
        jr c,shortage
        sbc hl,de
shortage:
        pop bc
        pop hl
        jp c,miss
        inc hl
        inc hl
        push de               ; balanced by release
        push hl
        push bc
        if defined PROBE
        ld hl,workspace
        bcall $4324
        include "tests/probe.inc"
        inc de
        inc de
        else
        ld hl,($9824)         ; base of this temporary FPS reservation
        push hl
        ld h,d
        ld l,e
        bcall $43a8
        pop de
        endif
        push de
        pop ix
        ld a,(mode)
        ld (de),a
        inc de
        pop bc
        ld a,c
        ld (de),a
        inc de
        pop hl
        ld (ix+2),l          ; live prgm# token stream, no input copy
        ld (ix+3),h
        ; Original real was saved as five words, high offsets first.
        ld hl,12
        add hl,sp
        push ix
        pop de
        ld bc,5
        ex de,hl
        add hl,bc
        ex de,hl
        ld bc,$0410
saveReal:
        ldi
        ldi
        dec hl
        dec hl
        dec hl
        dec hl
        djnz saveReal
        ld a,(hl)
        ld (de),a
        pop de
        push de
        if not defined PROBE
        ld hl,workspace
        or a
        sbc hl,de
        jr z,general
        ld hl,($9302)
        push hl
        bcall $4294           ; set ES to FPS for this frame only
        push ix
        pop hl
        call evaluateStack
        pop hl
        ld ($9302),hl
        jr evaluated
        endif
general:
        push ix
        pop hl
        call evaluate
evaluated:
        or a
        jr z,release
render: call drawResult
        if not defined PROBE
        push ix
        pop hl
        call publish
        call incremental
        push de
        pop ix
        endif
        ld a,1
release:
        if defined PROBE
        pop de
        else
        ; Stage the rounded value in OP1 while the frame is still ours.
        ; A=0 passes through, 1 displays only, 2 also updates native Ans.
        or a
        jr z,free
        push ix
        pop hl
        ld de,4
        add hl,de
        ld a,(hl)
        inc a
        cp 2
        jr nz,free
        inc hl
        ld de,op1
        ld bc,9
        ldir
free:   pop de
        push af
        bcall $43a2           ; DeallocFPS1 on success and fallback
        pop af
        cp 2
        jr nz,noStore
        bcall $4abf           ; StoAns, only for pure numeric expressions
        ld a,1
noStore:
        endif
        ld c,a
        jr restore
miss:   ld c,0
restore:
        pop af
        ld (op1+10),a
        pop hl
        ld (op1+8),hl
        pop hl
        ld (op1+6),hl
        pop hl
        ld (op1+4),hl
        pop hl
        ld (op1+2),hl
        pop hl
        ld (op1),hl
        ld a,c
        or a
        if not defined PROBE
        call z,recordNative
        if defined NATIVE_MP
        jr z,done
        res 5,(iy+0)
        endif
        endif
done:   pop ix
        pop bc
        pop de
        pop hl
        ret
pass:   cp a
        ret
        if defined PROBE
workspace equ 6144
        else
workspace equ 1692
        endif
; IX+14 = byte length, IX+15 = numerator length or zero.
; Stream the flat result. An oversized fraction retains its slash.
        if defined NATIVE_MP
drawResult: jp mpWrite
        else
drawResult:
        push ix
        pop hl
        ld de,16
        add hl,de
        ld a,(ix+15)
        or a
        jr z,flat
        cp 16
        jr nc,flat
        ld b,a
        ld a,(ix+14)
        sub b
        dec a
        cp 16
        jr nc,flat
        ld c,a
        cp b
        jr nc,gotWidth
        ld a,b
gotWidth:
        ld d,a
        push de
        push bc
        call centered
        pop bc
        pop de
        inc hl
        push de
        push bc
        ld b,d
        ld a,15
        sub d
        ld (curCol),a
bar:    ld a,'-'
        call glyph
        djnz bar
        call newline
        pop bc
        pop de
        ld b,c
        push de
        call centered
        pop de
        jp fractionRule
centered:
        ld a,d
        sub b
        srl a
        add a,15
        sub d
        jr chunk
flat:   ld c,(ix+14)
        ld a,15
        sub c
        ld b,c
        jr nc,chunk
wrap:   ld b,15
        ld a,c
        sub b
        jr c,lastRow
        jr z,lastRow
        ld c,a
        push bc
        xor a
        call chunk
        pop bc
        jr wrap
lastRow:
        ld b,c
        xor a
chunk:  ld (curCol),a
chars:  ld a,(hl)
        inc hl
        call glyph
        djnz chars
newline:jp advance
glyph:  jp drawCell
        endif
oldCell:push bc
        push hl
        push ix
        bcall $4504
        pop ix
        pop hl
        pop bc
        ret
        defs $4400-$,0
        incbin "build/core.bin"
        include "src/gate.inc"
recordNative:
        ld hl,op1
        ld b,6
saveNative:
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz saveNative
        call nativeHistory
        ld hl,op1+11
        ld b,6
restoreNative:
        pop de
        ld (hl),d
        dec hl
        ld (hl),e
        dec hl
        djnz restoreNative
        xor a
        ret
; Up selects retained entries. Native menu choices arrive as tagged keys.
onKey:
        bit 0,(iy+20)
        jp nz,pass
        bit 2,(iy+1)
        jp z,pass
        if defined NATIVE_MP
        ld a,b
        cp $40
        jr z,overlay
        else
        push bc
        push de
        push hl
        call ownKeys
        pop hl
        pop de
        pop bc
        jp nz,pass
        res 2,(iy+5)
        ld a,b
        cp 5
        call z,makeRoom
        ld a,b
        cp $0d
        call z,recallPaint
        ld a,b
        cp $40
        jr z,overlay
        cp 3
        jr z,overlay
        endif
        cp $9a
        jp c,editorKey
        cp $b5
        jp nc,editorKey
        bit 6,(iy+$36)
        jp z,editorKey
        ld a,($9bc0)
        cp low menuHook
        jp nz,editorKey
        ld a,($9bc1)
        cp high menuHook
        jp nz,editorKey
        ld a,($9bc2)
        push bc
        ld b,a
        in a,(6)
        cp b
        pop bc
        jp nz,editorKey
        ld a,($9bc3)
        add a,$99
        cp b
        jp nz,editorKey
overlay:
        ld a,1
onSubmit:

        push af
        push bc
        push de
        push hl
        push ix
        ld c,a
        ld hl,op1
        ld b,6
saveSubmission:
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz saveSubmission
        ld a,c
        if defined NATIVE_MP
        cp 3
        jr nz,mpSubmission
        ld a,18
        call smallGate
        xor a
        jp finishAction
mpSubmission:
        endif
        cp 1
        jp nz,submit
        ld hl,19
        add hl,sp
        ld a,(hl)
        cp $40
        jp z,graphHome
        cp $9a
        jp c,normalKey
        ld a,($9bc3)
        cp 27
        jp z,openView
        cp 14
        jr nc,longName
        ld hl,unusedCodes-1
        ld e,a
        ld d,0
        add hl,de
        ld e,(hl)
        ld d,$bb
        call insertCall
        jr named
longName:
        call spellName
        jr named
spellName:
        dec a
        ld b,a
        ld hl,menuStrings
nextLabel:
        ld a,(hl)
        inc hl
        or a
        jr nz,nextLabel
        djnz nextLabel
nextChar:
        ld a,(hl)
        inc hl
        or a
        ret z
        ld d,0
        cp '('
        jr nz,notOpen
        ld a,16
notOpen:
        cp 'a'
        jr c,single
        ld d,$bb
        add a,$b0-'a'
        cp $bb
        jr c,single
        inc a
single: ld e,a
        push hl
        call insertCall
        pop hl
        jr nextChar
unusedCodes:
        db $5c,$5d,$5e,$5f,$60,$61,$62,$63,$6d,$7e,$aa,$ef,$bb
named:  call refreshCall
        ld a,1
        jp finishAction
refreshCall:
        xor a
        ld ($9bc3),a
        ; Menu calls wrap the following expression. Never overwrite
        ; its first token when inserting a function before it.
        if defined NATIVE_MP
        bit 5,(iy+$44)
        jr z,refreshed
        bcall $5353
refreshed:
        else
        call field
        endif
        res 5,(iy+12)
        ret
insertCall:
        bcall $4909
        if defined NATIVE_MP
        bit 5,(iy+$44)
        ret nz
        bcall $4903
        bcall $4942
        endif
        ret
        if defined NATIVE_MP
openView:
normalKey: xor a
        jp finishAction
        else
normalKey:
        cp $40
        jr nz,openView
        call ownKeys
        jr nz,repair
        ld a,($9b8b)
        or a
        jr nz,openView
repair: ld a,$61
        call requestPaint
        xor a
        jp finishAction
openView:
        ld hl,($96f8)
        ld de,($96f6)
        or a
        sbc hl,de
        ld de,1024
        or a
        sbc hl,de
        jr nc,spaceForView
        call ownKeys
        jp nz,ignoreAction
        xor a
        ld ($9b8b),a
        jp ignoreAction
spaceForView:
        ld hl,($96f8)
        ld de,896            ; leave CAP bytes for recalling across the gap
        or a
        sbc hl,de
        push hl
        ex de,hl
        ld hl,$9872
        ld bc,768
        ldir
        ld hl,21             ; saved B after six OP words and five pushes
        add hl,sp
        ld a,(hl)
        cp 3
        jr z,historyKey
        cp $40
        ld a,8
        jr z,historyKey
        ld a,4
historyKey:
        ld hl,($86d7)
        push hl
        call dispatch
        pop hl
        ld ($86d7),hl
        pop hl
        push af
        ld de,$9872
        ld bc,768
        ldir
        ld a,($9b8b)
        cp $62
        call z,field
        pop af
        jp finishAction
        endif
submit:
        ld a,5
        call smallGate
        jr submitReady
initHome: ld a,10
        jr smallGate
saveMode: ld a,11
        jr smallGate
substitute: ld a,12
        jr smallGate
publish: ld a,13
        jr smallGate
answerPtr: ld a,14
        jr smallGate
finishReply: ld a,15
        jr smallGate
nativeHistory: ld a,16
smallGate:
        push ix
        push hl
        pop ix
        ld c,a
        ; The pre-parser only needs the 46-byte RAM bank gate. Preserve
        ; its old contents on the hardware stack, even under pressure.
        ld hl,$9872
        ld b,23
saveGate:
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz saveGate
        ld a,c
        ld (gateArg),ix
        call dispatch
        ld ix,(gateArg)
        ld hl,$989f
        ld b,23
restoreGate:
        pop de
        ld (hl),d
        dec hl
        ld (hl),e
        dec hl
        djnz restoreGate
        push ix
        pop de
        pop ix
        ret
submitReady:
        or a
        jp z,finishAction
        call closedAction
        jr c,commandShort
        or a
        jr z,finishAction
        jr noWorkspace
closedAction:
        bcall $42e5
        ld de,1648
        or a
        sbc hl,de
        ret c
        ld hl,774
        bcall $43a8
        call backupPtr
        ex de,hl
        ld hl,$9872
        ld bc,768
        ldir
        if defined NATIVE_MP
        ; The 83+ viewport dispatcher also clears activeDesk before
        ; a closed-editor action. Here the saved screen is all scratch.
        ld hl,$98a0
        ld de,$98a1
        ld bc,$9b72-$98a1
        ld (hl),0
        ldir
        endif
        ld a,2
        call dispatch
        push af
        call backupPtr
        ld de,$9872
        ld bc,768
        ldir
        ld de,774
        bcall $43a2
        pop af
        or a
        ret
commandShort:
        call finishReply
noWorkspace:
        ld a,1
        ld hl,mode
        set 7,(hl)
        jp finishAction
ignoreAction:
        xor a
finishAction:
        ld c,a
        ld hl,op1+11
        ld b,6
restoreSubmission:
        pop de
        ld (hl),d
        dec hl
        ld (hl),e
        dec hl
        djnz restoreSubmission
        ld a,c
        pop ix
        pop hl
        pop de
        pop bc
        or a
        jr z,noAction
        cp 5
        jr c,consume
        jr z,enterKey
        push hl
        push de
        push bc
        ld c,a
        call ownKeys
        ld a,c
        pop bc
        pop de
        pop hl
        jr nz,consume
        or $80
        ld ($9b8b),a
        jr consume
enterKey:
        if not defined NATIVE_MP
        ; A graph tool can synthesize ENTER while a recalled line is
        ; awaiting a repaint. Arm the same publication state as ENTER.
        call makeRoom
        endif
        ld b,5
noAction:
        pop af
        cp a
        ret
consume:
        pop af
        or a
        ret
backupPtr:
        ld hl,($9824)
        ld de,774
        or a
        sbc hl,de
        ret
rootResult:
        call closedAction
        jp c,miss
        call answerPtr
        ld a,d
        or e
        jp z,miss
        call paintAnswer
        call finishReply
        ld c,1
        jp restore
reply:
        push af
        and $7f
        ld (mode),a
        push hl
        push de
        push bc
        push ix
        ld hl,op1
        ld b,6
saveReply:
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz saveReply
        call answerPtr
        ld a,d
        or e
        jr nz,replyDraw
        call noRecord
        if defined NATIVE_MP
        call mpNoRam
        jr replyEnd
        else
        ld hl,lowMsg
        call print
        call newline
        jr replyEnd
        endif
replyDraw:
        call paintAnswer
        jr replyEnd
paintAnswer:
        call noRecord
        call incremental
        ld ix,-14
        add ix,de
        call drawResult
        ret
replyEnd:
        if defined NATIVE_MP
        res 5,(iy+0)
        endif
        call finishReply
        ld c,1
        ld hl,op1+11
        ld b,6
        jp restoreSubmission
lowMsg: db "No RAM",0
initTokens:
        bit 1,(iy+$36)
        jr nz,parserReady
        in a,(6)
        sub contextBank
        ld hl,$7800
        bcall $5026
parserReady:
        bit 0,(iy+$35)
        ret nz
        in a,(6)
        sub contextBank
        ld hl,$7600
        bcall $4f99
        ret
freeTokens:
        ld hl,($9bac)
        ld de,$7800
        or a
        sbc hl,de
        jr nz,skipParser
        ld a,($9bae)
        ld b,a
        in a,(6)
        sub contextBank
        cp b
        jr nz,skipParser
        bcall $5029
skipParser:
        ld hl,($9bc8)
        ld de,$7600
        or a
        sbc hl,de
        ret nz
        ld a,($9bca)
        ld b,a
        in a,(6)
        sub contextBank
        cp b
        ret nz
        bcall $4f9c
        ret
ownKeys:
        bit 0,(iy+$34)
        jr z,foreign
        ld hl,($9b88)
        ld de,$7100
        or a
        sbc hl,de
        ret nz
        ld a,($9b8a)
        ld b,a
        in a,(6)
        sub contextBank
        cp b
        ret
foreign:ld a,1
        or a
        ret
clearKeys:
        call ownKeys
        ret nz
        bcall $4f7e
        ret
clearMenus:
        ld hl,($9bb0)
        ld de,$7c00
        or a
        sbc hl,de
        jr nz,clearMath
        ld a,($9bb2)
        ld b,a
        in a,(6)
        sub contextBank
        cp b
        jr nz,clearMath
        bcall $502f
clearMath:
        ld hl,($9bc0)
        ld de,menuHook
        or a
        sbc hl,de
        jr nz,clearRedisp
        ld a,($9bc2)
        ld b,a
        in a,(6)
        cp b
        jr nz,clearRedisp
        bcall $5086
clearRedisp:
        ld hl,($9bbc)
        ld de,redisp
        or a
        sbc hl,de
        jr nz,skipMenu
        ld a,($9bbe)
        ld b,a
        in a,(6)
        cp b
        jr nz,skipMenu
        bcall $506e
skipMenu:
        ret
redisp: db $83
        push af
        ld a,($9bbf)
        or a
        jr z,noRestore
        xor a
        ld ($9bbf),a
        pop af
        cp $40
        jr nz,normalDisp
        push hl
        push de
        push bc
        push ix
        call menuBuffer
        jr c,skipPixels
        ld a,(hl)
        cp $36
        jr nz,skipPixels
        inc hl
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld (curRow),de
        inc hl
        ld bc,$4000
        bcall $4870
        pop ix
        pop bc
        pop de
        pop hl
        ld a,1
        or a
        ret
skipPixels:
        pop ix
        pop bc
        pop de
        pop hl
normalDisp:
        cp a
        ret
noRestore:
        pop af
        cp a
        ret
menuBuffer:
        ld hl,($96f8)
        ld de,($96f6)
        or a
        sbc hl,de
        ld bc,1024
        or a
        sbc hl,bc
        ret c
        ld hl,160
        add hl,de
        ret
        if defined NATIVE_MP
editorKey equ pass
noRecord:
incremental:
        ret
        include "src/menu.inc"
        include "src/mp_home.inc"
        else
recallPaint:
        ld a,$62
requestPaint:
        push hl
        push de
        push bc
        push af
        call ownKeys
        jr nz,notOurScan
        pop af
        ld ($9b8b),a
        push af
notOurScan:
        pop af
        pop bc
        pop de
        pop hl
        ret
; ENTER at the bottom would scroll before the submission callback.
; An empty ENTER repeats without advancing, so leave it alone.
makeRoom:
        push de
        push hl
        ld hl,($96f8)
        ld de,($96f6)
        or a
        sbc hl,de
        ld de,1600
        or a
        sbc hl,de
        pop hl
        pop de
        ld a,$60
        call nc,requestPaint
        ld a,(curRow)
        cp 7
        ret nz
        push hl
        push de
        ld hl,($96f6)
        ld de,($96f4)
        or a
        sbc hl,de
        jr nz,room
        ld hl,($96fa)
        ld de,($96f8)
        or a
        sbc hl,de
        jr z,noRoom
room:   push ix
        push bc
        bcall $4933
        jr z,atEnd
        bcall $4921
        call field
atEnd:  pop bc
        pop ix
        ld hl,(curRow)
        call advance
        dec l
        ld (curRow),hl
noRoom: pop de
        pop hl
        ret
        include "src/entry.inc"
        include "src/menu.inc"
fractionRule:
        call readState
        cp $60
        ret z
        cp $63
        ret z
        ; Keep the native shadow for OS scroll/ENTRY, but draw a single
        ; uninterrupted rule after NewLine has completed any scrolling.
        ld a,(curRow)
        add a,a
        add a,a
        add a,a
        sub 13
        ld h,a
        ld a,d
        add a,a
        add a,d
        add a,a
        ld l,a
        ld a,90
        sub l
        ld l,a
        ld d,h
        ld e,89
        push ix
        bcall $4d62
        pop ix
        ret
drawCell:
        push af
        call readState
        cp $63
        jr nz,regularCell
        pop af
        push hl
        ld hl,$844c
        push af
        ld a,(hl)
        inc (hl)
        add a,$78
        ld l,a
        ld h,$85
        pop af
        ld (hl),a
        pop hl
        ret
regularCell:
        pop af
        jp oldCell
        include "src/scroll.asm"
        endif
        include "src/graph.inc"
        defs $8000-$,$ff
        if defined NATIVE_MP
        incbin "build/poly.bin"
        defs $b100-$,$ff
        incbin "build/mp-contexts.bin"
        defs $c000-$,$ff
        else
        incbin "build/desk.bin"

        defs $c000-$,$ff
        incbin "build/poly.bin"

        defs $f100-$,$ff
        incbin "build/contexts.bin"
        if $ < $f100
        .error Context bank overflow
        endif
        defs 0-$,$ff ; fourth bank appended by Make after address wrap
        endif
