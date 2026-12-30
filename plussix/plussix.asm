; PlusSix for the TI-83 Plus. Pasmo, single Flash page.
        org $4000
        db $80,$0f,0,0,0,0
        db $80,$12,1,4
        db $80,$21,1,$80,$31,0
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
        bcall $4fae
        ld hl,offMsg
        jr report
busy:   ld hl,busyMsg
        jr report
install:
        in a,(6)
        ld hl,hook
        bcall $4fab
        ld hl,onMsg
report: call print
        bcall $452e
        ld hl,exitMsg
        call print
waitKey:
        bcall $4972
        cp 5
        jr z,quit
        cp 9
        jr nz,waitKey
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
onMsg:  db "PlusSix enabled",0
offMsg: db "PlusSix off",0
busyMsg: db "Home hook busy",0
exitMsg: db "ENTER for Home",0

; TI-OS skips the marker. Pass every event except full-screen display.
; Never suppress submission. TI-OS owns evaluation, errors and Ans.
hook:   db $83
        or a
        jp nz,pass
        bit 0,(iy+20)         ; grfSplit
        jp nz,pass
        push hl
        push de
        push bc
        ; Avoid even a VAT lookup unless OP1 is the expected native real.
        ld hl,op1
        ld de,expected
        ld b,9
        call compare
        jp nz,miss
        ; Look up prgm# by name. ENTRY still describes the previous line.
        ; Borrow four bytes of OP1 and restore them even on carry.
        ld hl,(op1)
        push hl
        ld hl,(op1+2)
        push hl
        ld hl,$2305
        ld (op1),hl
        ld hl,0
        ld (op1+2),hl
        bcall $42f1           ; ChkFindSym
        pop hl
        ld (op1+2),hl
        pop hl
        ld (op1),hl
        ex de,hl
checkEntry:
        jp c,miss
        ld a,b                ; refuse archived data
        or a
        jp nz,miss
        ld de,third
        ld b,5
        call compare
        jp nz,miss
render:
        if defined PROBE
        include "probe.inc"
        endif
        ; Use text cells so Home scrolls and restores the fraction.
        ld a,'1'
        call line
        ld a,'-'
        call line
        ld a,'3'
        call line
        ld a,1
        or a                  ; NZ suppresses only this decimal display
        jr done
miss:   xor a
done:   pop bc
        pop de
        pop hl
        ret
pass:   cp a
        ret
line:   ld hl,curCol
        ld (hl),14
        bcall $4504           ; PutC
        bcall $452e           ; NewLine, including after the denominator
        ret
compare:
        ld a,(de)
        cp (hl)
        ret nz
        inc hl
        inc de
        djnz compare
        ret
expected: db 0,$7f,$33,$33,$33,$33,$33,$33,$33
third:  db 3,0,'1',$83,'3'
