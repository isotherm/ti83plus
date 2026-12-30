; Emulator-only build. Exercise a real OS allocation on a clean image.
        ; CreateTempString clobbers OP1. Save the native real on the CPU stack.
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
        ld hl,6144
        bcall $4324           ; CreateTempString
        ex de,hl
        inc hl
        inc hl
        ld d,h
        ld e,l
        inc de
        ld (hl),$a5
        ld bc,6143
        ldir
probeEnd:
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
