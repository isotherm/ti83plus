; Link first at $4400. For 0 <= x,y <= 99 the sum and absolute
; difference have the same parity, so Q(x+y)-Q(|x-y|) = x*y exactly.
; Both indices are binary. All products and carries stay packed BCD.
        .module multiply
        .area _CODE
        .globl _indices,_zeroPairs,_rows,_qs_low,_qs_high
_qs_low:
        .include "build/low.inc"

; The 57 bytes before the next page hold two multiplication helpers.
; Convert packed pairs to binary indices, least significant pair first.
_indices:
        ld hl,#6
        add hl,sp
        ld a,(hl)
        inc a
        srl a
        ld b,a
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        dec hl
        ld a,(hl)
        dec hl
        ld l,(hl)
        ld h,a
qs_convert:
        ld a,(de)
        and #15
        ld c,a
        ld a,(de)
        and #240
        rrca
        rrca
        rrca
        ; 2*tens + ones + 8*tens
        push de
        ld e,a
        add a,a
        add a,a
        add a,e
        add a,c
        pop de
        ld (hl),a
        inc hl
        inc de
        djnz qs_convert
        ret

_zeroPairs:
        ld b,e
        xor a
qs_clear:
        ld (hl),a
        inc hl
        djnz qs_clear
        ret

        .rept 256-(.-_qs_low)
        .db 0
        .endm
_qs_high:
        .include "build/high.inc"

; Stack arguments after saving IX: destination, x, y, pair counts m,n.
; Skip zero rows. BC holds the column count and multiplier throughout.
; Use only primary registers so TI-OS interrupts can run at any point.
_rows:
        push ix
        ld ix,#0
        add ix,sp
        ld l,4(ix)
        ld h,5(ix)
        push hl
        ld a,10(ix)
        add a,11(ix)
        ld b,a
        xor a
qs_zero:
        ld (hl),a
        inc hl
        djnz qs_zero
        pop hl
        ld e,8(ix)
        ld d,9(ix)
qs_row:
        ld a,(de)
        inc de
        or a
        jr z,qs_skip
        push de
        push hl
        ld c,a
        ld e,6(ix)
        ld d,7(ix)
        ld b,10(ix)
        xor a
qs_col:
        push de
        push hl
        push af
        ld a,(de)
        ld d,a
        add a,c
        ld l,a
        ld h,#0x44
        ld a,d
        sub c
        jr nc,qs_diff
        ld a,c
        sub d
qs_diff:
        ld e,(hl)
        inc h
        ld d,(hl)
        ld l,a
        dec h
        ld a,e
        sub (hl)
        daa
        ld e,a
        inc h
        ld a,d
        sbc a,(hl)
        daa
        ld d,a
        pop af
        pop hl
        add a,e
        daa
        ; High pair <= 98. INC can leave a low nibble of A.
        ; ADC below adds at most one more, then DAA corrects both.
        jr nc,qs_store
        inc d
qs_store:
        add a,(hl)
        daa
        ld (hl),a
        inc hl
        ld a,d
        adc a,#0
        daa
        pop de
        inc de
        djnz qs_col
        ld (hl),a
        pop hl
        pop de
qs_skip:
        inc hl
        dec 11(ix)
        jp nz,qs_row
        pop ix
        ret
