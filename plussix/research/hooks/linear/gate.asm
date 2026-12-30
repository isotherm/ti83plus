; Emulator diagnostics only. The driver selects known keypad cases and
; assembles this gate in disposable bank-0 padding. No package is emitted.
        org $7a80
        if SWITCH
        bit 5,(iy+$44)
        jr z,linear
        if RECORD
        or a
        jp z,native
        endif
        jp pass
linear:
        endif
        cp 1
        jr nz,notKey
        if KEYS
        jp onKey
        else
        jp pass
        endif
notKey: cp 2
        jr nz,other
        if SUBMIT
        jp onSubmit
        else
        jp pass
        endif
other:  or a
        jp nz,pass
        if DISPLAY
        if PENDING
        push hl
        ld hl,$9b8f
        bit 7,(hl)
        pop hl
        if RECORD
        jr z,native
        else
        jp z,pass
        endif
        endif
        call original
        ret z
        if CLEAR
        res 5,(iy+0)
        endif
        ret
        else
        jp pass
        endif
native: ld a,($8478)
        if INVALIDATE
        cp $18
        jr z,saveState
        endif
        and $7f
        jp nz,pass
saveState:
        push hl
        push de
        push bc
        push ix
        if INVALIDATE
        call forget
        else
        call recordNative
        endif
        pop ix
        pop bc
        pop de
        pop hl
        cp a
        ret
original:
        push hl
        ld hl,$9b8f
        jp $41f8
write:
        ; Only bounded, known answers in the study. IX+14 = length,
        ; IX+16 = live 4.9 display bytes. This is not a general codec.
        ld a,(ix+14)
        or a
        ret z
        cp 30
        ret nc
        push ix
        push ix
        pop hl
        ld de,16
        add hl,de
        ld c,(ix+14)
        ld b,0
        push bc
        ld de,$848e
convert:ld a,(hl)
        cp '+'
        jr nz,power
        ld a,$70
        jr store
power:  cp '^'
        jr nz,slash
        ld a,$f0
        jr store
slash:  cp '/'
        jr nz,store
        ld a,$83
store:  ld (de),a
        inc hl
        inc de
        dec c
        jr nz,convert
        xor a
        ld (de),a
        pop bc
        ld hl,$848e
        set 2,(iy+$49)
        res 6,(iy+$49)
        ld a,$18
        rst $28
        dw $53c8
        res 2,(iy+$49)
        pop ix
        ret

; Adapt the v3 journal check in ca4f617 contexts.asm:persist.
; Mark bare Ans native without replacing indexed history or saved mode.
forget: ld hl,$8478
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
        rst $28
        dw $42f1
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
        ld de,7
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
name:   db $15,"P6HIST",0,0
magic:  db "P6J",3
