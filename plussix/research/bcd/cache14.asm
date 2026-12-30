; Emulator experiment. Save ten bytes of appBackUpScreen for three
; JP instructions, then borrow 30 stack bytes for the descriptor span.
_evaluateStack::
        push hl
        push ix
        ld hl,#0x9872
        ld b,#5
save14:
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        push de
        djnz save14
        ld hl,#-30
        add hl,sp
        ld sp,hl
        push hl
        pop ix
        ex de,hl
        ld hl,#0x41e9
        ld a,#0x1b
        ld bc,#30
        rst 0x28
        .dw 0x5017
        ; SHL14, ADD14D and SUB14D must all be on fixed page zero.
        ld a,2(ix)
        or 23(ix)
        or 29(ix)
        jr nz,unsupported
        ld a,1(ix)
        or 22(ix)
        or 28(ix)
        and #0xc0
        jr nz,unsupported
        ld a,#0xc3
        ld (0x9872),a
        ld (0x9875),a
        ld (0x9878),a
        ld l,0(ix)
        ld h,1(ix)
        ld (0x9873),hl
        ld l,21(ix)
        ld h,22(ix)
        ld (0x9876),hl
        ld l,27(ix)
        ld h,28(ix)
        ld (0x9879),hl
        ld l,42(ix)
        ld h,43(ix)
        ld de,#30
        add ix,de
        ld sp,ix
        call run14
        jr restore14
unsupported:
        ld hl,#30
        add hl,sp
        ld sp,hl
        xor a
restore14:
        ld hl,#0x987b
        ld b,#5
back14:
        pop de
        ld (hl),d
        dec hl
        ld (hl),e
        dec hl
        djnz back14
        pop ix
        pop hl
        ret
run14:
