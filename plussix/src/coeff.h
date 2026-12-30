/* SDCC register ABI: HL, DE -> DE. Leave IX and TI-OS IY untouched.
 * Shared helpers below use only AF, BC, DE and HL. */
#include <stddef.h>
typedef char coeff_limits[BOUND==30000 && offsetof(Desk,status)==392 ? 1:-1];
static Z gcd(Z x,Z y) __naked {
    x; y;
    __asm
        call coeff_abs
        ex de,hl
        call coeff_abs
        ld a,h
        or l
        ret z
        ld a,d
        or e
        jr z,gcd_done
        ld b,#0
gcd_common:
        ld a,l
        or e
        rra
        jr c,gcd_left
        inc b
        srl d
        rr e
        srl h
        rr l
        jr gcd_common
gcd_left:
        bit 0,l
        jr nz,gcd_right
        srl h
        rr l
        jr gcd_left
gcd_right:
        bit 0,e
        jr nz,gcd_odd
        srl d
        rr e
        jr gcd_right
gcd_odd:
        or a
        sbc hl,de
        jr z,gcd_equal
        jr nc,gcd_left
        add hl,de
        ex de,hl
        or a
        sbc hl,de
        jr gcd_left
gcd_equal:
        ex de,hl
        inc b
        jr gcd_count
gcd_restore:
        add hl,hl
gcd_count:
        djnz gcd_restore
gcd_done:
        ex de,hl
        ret
coeff_abs:
        bit 7,h
        ret z
coeff_neg:
        xor a
        sub l
        ld l,a
        ld a,#0
        sbc a,h
        ld h,a
        ret
    __endasm;
}

/* Shift the smaller magnitude right. If doubling overflows with
 * multiplier bits remaining, even the next term exceeds the bound. */
static Z times(Z a,Z b) __naked {
    a; b;
    __asm
        ld a,h
        xor d
        push af
        call coeff_abs
        ex de,hl
        call coeff_abs
        or a
        sbc hl,de
        add hl,de
        jr c,mul_small
        ex de,hl
mul_small:
        ; Two magnitudes >= 256 always exceed 30000 when multiplied.
        ld a,h
        or a
        jr nz,mul_error
        ld b,l
        ld hl,#0
        ld a,b
        or a
        jr z,mul_done
mul_bit:
        srl b
        jr nc,mul_next
        add hl,de
        jr c,mul_error
mul_next:
        ld a,b
        or a
        jr z,mul_done
        sla e
        rl d
        jr nc,mul_bit
mul_error:
        pop af
        jr coeff_error
mul_done:
        ld de,#30000
        ex de,hl
        or a
        sbc hl,de
        jr c,mul_error
        pop af
        ret p
        ex de,hl
        call coeff_neg
        ex de,hl
        ret
    __endasm;
}
static Z plus(Z a,Z b) __naked {
    a; b;
    __asm
        ; Use byte ADC for signed overflow. TilEm 2.0 adc16 shifts
        ; the overflow bit into H instead of P/V.
        ld a,l
        add a,e
        ld l,a
        ld a,h
        adc a,d
        ld h,a
        jp pe,coeff_error
        ld d,h
        ld e,l
        ld bc,#30000
        add hl,bc
        ld bc,#60001
        or a
        sbc hl,bc
        ret c
coeff_error:
        ld a,#1
        ld (_activeDesk+392),a
        ld de,#0
        ret
    __endasm;
}

/* Decimal output by subtraction. Negative powers let ADD report
 * success in carry. B records whether a previous digit was printed. */
static void num(Z n) __naked {
    n;
    __asm
        bit 7,h
        jr z,num_positive
        call coeff_neg
        push hl
        ld a,#45
        call _out
        pop hl
num_positive:
        ld a,h
        or a
        jr nz,num_many
        ld a,l
        cp #10
        jr c,num_units
num_many:
        ld b,#0
        ld de,#-10000
        call num_place
        ld de,#-1000
        call num_place
        ld de,#-100
        call num_place
        ld de,#-10
        call num_place
        ld a,l
num_units:
        add a,#48
        jp _out
num_place:
        ld c,#-1
num_take:
        inc c
        add hl,de
        jr c,num_take
        sbc hl,de
        ld a,b
        or c
        ret z
        ld a,c
        add a,#48
        push hl
        call _out
        pop hl
        ld b,#1
        ret
    __endasm;
}

/* HL = remaining radicand, DE = trial square, B = root, C = factor.
 * SDCC 4.2 __divuint gives both quotient (DE) and remainder (HL).
 * After 2, test odd roots only. The last trial fits (175^2). */
static Z squareFactors(Z *value) __naked {
    value;
    __asm
        push hl
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        ld bc,#0x0201
        ld de,#4
square_trial:
        or a
        sbc hl,de
        add hl,de
        jr c,square_done
        push bc
        push de
        push hl
        call __divuint
        ld a,h
        or l
        jr nz,square_miss
        pop hl
        ex de,hl
        pop de
        pop bc
        push bc
        xor a
square_product:
        add a,c
        djnz square_product
        pop bc
        ld c,a
        jr square_trial
square_miss:
        pop hl
        pop de
        pop bc
        ld a,b
        cp #2
        jr nz,square_odd
        inc b
        ld e,#9
        jr square_trial
square_odd:
        ex de,hl
        inc b
        push bc
        ld c,b
        ld b,#0
        add hl,bc
        add hl,bc
        add hl,bc
        add hl,bc
        pop bc
        inc b
        ex de,hl
        jr square_trial
square_done:
        ex de,hl
        pop hl
        ld (hl),e
        inc hl
        ld (hl),d
        ld e,c
        ld d,#0
        ret
    __endasm;
}
