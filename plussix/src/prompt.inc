; Subtract whole printed lines to the left of the cursor. StringWidth
; measures token spellings in Home cells, including two-byte calls.
promptRow:
        ld hl,($96f4)
        ld de,($96f6)
        or a
        sbc hl,de
        ld a,($844b)
        ret z
        add hl,de
        bcall $49db
        ld a,d
        or a
        jr nz,offTop
        ld a,e
        and $f0
        rrca
        rrca
        rrca
        rrca
        ld e,a
        ld a,($844b)
        sub e
        ret nc
offTop: xor a
        ret
