/* Little-endian packed BCD, unlike the big-endian payload of each ES
 * cell. A live odd-length number has a zero unused high nibble. digit
 * clears each newly exposed byte, and divide clears the quotient top. */
static void copy(Big *to,const Big *a) __naked {
    to; a;
    __asm
        ex de,hl
        ld a,(hl)
        inc a
        srl a
        inc a
        ld c,a
        ld b,#0
        ldir
        ret
    __endasm;
}
static I cmp(const Big *a,const Big *b) __naked {
    a; b;
    __asm
        ld a,(de)
        ld c,a
        ld a,(hl)
        sub c
        ret nz
        ld a,c
        or a
        ret z
        inc a
        srl a
        ld c,a
        ld b,#0
        add hl,bc
        ex de,hl
        add hl,bc
        ld b,c
big_cmp:
        ld a,(de)
        cp (hl)
        jr nz,big_diff
        dec hl
        dec de
        djnz big_cmp
        xor a
        ret
big_diff:
        sbc a,a
        or #1
        ret
    __endasm;
}
static U digit(Big *a,U d) __sdcccall(0) __naked {
    a; d;
    __asm
        ld hl,#4
        add hl,sp
        ld a,(hl)
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        ex de,hl
        ld c,a
        or (hl)
        jr z,big_ok
        ld a,(hl)
        cp #100
        jr z,big_full
        inc (hl)
        inc hl
        srl a
        ld b,a
        ld a,c
        jr c,big_odd
        inc b
        jr big_count
big_shift:
        rld
        inc hl
big_count:
        djnz big_shift
        ld (hl),a
        jr big_ok
big_odd:
        inc b
big_odd_shift:
        rld
        inc hl
        djnz big_odd_shift
big_ok:
        ld l,#1
        ret
big_full:
        ld l,#0
        ret
    __endasm;
}
/* a >= b. Run borrow only as far as necessary. Trim whole zero
 * pairs, then inspect the high nibble once. */
static void sub(Big *a,const Big *b) __naked {
    a; b;
    __asm
        ld a,(de)
        or a
        ret z
        inc a
        srl a
        ld b,a
        push hl
        ex de,hl
        or a
big_sub:
        inc hl
        inc de
        ld a,(de)
        sbc a,(hl)
        daa
        ld (de),a
        djnz big_sub
        jr nc,big_trim
big_borrow:
        inc de
        ld a,(de)
        sbc a,#0
        daa
        ld (de),a
        jr c,big_borrow
big_trim:
        pop hl
        ld a,(hl)
        inc a
        srl a
        ld c,a
        ld b,#0
        ld d,h
        ld e,l
        add hl,bc
        ld b,c
big_top:
        ld a,(hl)
        or a
        jr nz,big_length
        dec hl
        djnz big_top
big_length:
        ld c,a
        ld a,b
        add a,a
        jr z,big_store
        ld b,a
        ld a,c
        cp #16
        ld a,b
        sbc a,#0
big_store:
        ld (de),a
        ld a,#1
        ret
    __endasm;
}
/* Extend the shorter destination with zeros. B counts source pairs,
 * C counts remaining destination pairs. */
static U add(Big *a,const Big *b) __naked {
    a; b;
    __asm
        ld a,(de)
        or a
        jr z,big_success
        inc a
        srl a
        ld b,a
        push hl
        ld a,(hl)
        inc a
        srl a
        ld c,a
        cp b
        jr nc,big_ready
        push de
        ld e,c
        ld d,#0
        add hl,de
        sub b
        neg
        ld c,b
big_pad:
        inc hl
        ld (hl),#0
        dec a
        jr nz,big_pad
        pop de
        pop hl
        push hl
big_ready:
        or a
big_add:
        inc hl
        inc de
        ld a,(de)
        adc a,(hl)
        daa
        ld (hl),a
        dec c
        djnz big_add
        jr nc,big_sum
big_carry:
        inc c
        dec c
        jr z,big_grow
        inc hl
        ld a,(hl)
        adc a,#0
        daa
        ld (hl),a
        dec c
        jr c,big_carry
big_sum:
        ld a,c
        or a
        jr nz,big_unchanged
        pop de
        ld a,l
        sub e
        ld b,a
        ld a,(hl)
        jp big_length
big_grow:
        pop de
        ld a,l
        sub e
        cp #50
        jr z,big_overflow
        inc hl
        ld (hl),#1
        add a,a
        inc a
        ld (de),a
        jr big_success
big_unchanged:
        pop hl
big_success:
        ld a,#1
        ret
big_overflow:
        xor a
        ret
    __endasm;
}
