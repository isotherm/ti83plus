; PlusSix for the TI-83 Plus. Pasmo, single Flash page.
        org $4000
        db $80,$0f,0,0,0,0
        db $80,$12,1,4
        db $80,$21,1,$80,$31,5
        db $80,$47,"PlusSix"
        db $80,$81,1,$80,$90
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
start:  bcall $4546           ; ClrScrnFull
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
        jr waitExit
install:
        in a,(6)
        ld hl,hook
        bcall $4fab
        xor a
        ld (mode),a
menu:   bcall $4546
        ld hl,0
        ld (curRow),hl
        ld hl,title
        call print
        ld a,(mode)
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
        jr menu
disable:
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
exitMsg: db "ENTER for Home",0
offMsg: db "PlusSix off",0
busyMsg: db "Home hook busy",0

; Pass all submissions through TI-OS. Only override display of real
; results on full-screen Home. Keep mode local to our registered slot.
hook:   db $83
        or a
        jp nz,pass
        bit 0,(iy+20)
        jp nz,pass
        ld a,(mode)
        cp 2
        jp nc,pass
        ld a,(op1)
        and $7f
        jp nz,pass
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
        ldir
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
        push ix
render: ld de,130             ; Work.lines after mode, len, input[128]
        add ix,de
        ld b,(ix+0)
        inc ix
drawRow:
        push bc
        ld a,(ix+0)
        ld (curCol),a
        push ix
        inc ix
drawChar:
        ld a,(ix+0)
        or a
        jr z,endRow
        push ix
        bcall $4504
        pop ix
        inc ix
        jr drawChar
endRow: pop ix
        push ix
        bcall $452e
        pop ix
        pop bc
        djnz drawMore
        pop ix
        ld a,1
        jr release
drawMore:
        ld de,17
        add ix,de
        jr drawRow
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
        ld de,250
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
workspace equ 4104
        endif
        defs $4400-$,0
        incbin "build/core.bin"
