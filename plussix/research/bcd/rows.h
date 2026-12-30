/* Test-only Z80 schoolbook multiplication. RADIX=10 uses one unpacked
 * digit, 100 uses binary pair indices, 256 keeps packed BCD indices.
 * Q is always packed decimal. All inputs and results are LS unit first. */
#ifndef RADIX
#error select a table layout
#endif
#if RADIX != 256
static void indices(U *dst,const U *src,U digits) __sdcccall(0) __naked {
    dst; src; digits;
    __asm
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
#if RADIX == 10
        ld (hl),a
        inc hl
#else
        ld c,a
#endif
        ld a,(de)
        and #240
        rrca
        rrca
        rrca
#if RADIX == 10
        rrca
#else
        ; 2*tens + ones + 8*tens
        push de
        ld e,a
        add a,a
        add a,a
        add a,e
        add a,c
        pop de
#endif
        ld (hl),a
        inc hl
        inc de
        djnz qs_convert
        ret
    __endasm;
}
#endif

static void rows(U *dst,const U *x,const U *y,U m,U n) __sdcccall(0) __naked {
    dst; x; y; m; n;
    __asm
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
        push bc
        ld a,(de)
        ld b,a
        add a,c
#if RADIX == 256
        daa
#endif
        ld e,a
        ld d,#0
#if RADIX == 256
        rl d
#endif
        ld hl,#qs_table
        add hl,de
#if RADIX != 10
        add hl,de
#endif
        ld a,b
        sub c
        jr nc,qs_diff
        ld a,c
        sub b
qs_diff:
#if RADIX == 256
        daa
        ld d,#0
#endif
        ld e,a
        ld c,(hl)
#if RADIX != 10
        inc hl
        ld b,(hl)
#endif
        ld hl,#qs_table
        add hl,de
#if RADIX != 10
        add hl,de
#endif
        ld a,c
        sub (hl)
        daa
        ld e,a
#if RADIX != 10
        inc hl
        ld a,b
        sbc a,(hl)
        daa
        ld d,a
#endif
        pop bc
        pop af
        pop hl
        add a,e
        daa
#if RADIX != 10
        ld e,a
        ld a,d
        adc a,#0
        daa
        ld d,a
        ld a,e
#endif
        add a,(hl)
        daa
#if RADIX == 10
        ; Maximum 81+9+9=99, so the carry is the high nibble.
        ld e,a
        and #15
        ld (hl),a
        ld a,e
        and #240
        rrca
        rrca
        rrca
        rrca
#else
        ld (hl),a
        ld a,d
        adc a,#0
        daa
#endif
        pop de
        inc hl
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
qs_table:
#include "quarters.inc"
    __endasm;
}

#if RADIX == 10
static void repack(U *dst,const U *src,U count) __sdcccall(0) __naked {
    dst; src; count;
    __asm
        ld hl,#6
        add hl,sp
        ld b,(hl)
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        dec hl
        ld a,(hl)
        dec hl
        ld l,(hl)
        ld h,a
qs_pack:
        ld a,(de)
        ld c,a
        inc de
        ld a,(de)
        inc de
        rlca
        rlca
        rlca
        rlca
        or c
        ld (hl),a
        inc hl
        djnz qs_pack
        ret
    __endasm;
}
#endif

/* 128 token bytes permit <=127 input digits on ES. General mul
 * permits <=101 before the final capacity test. Round each input up. */
static void qs(U *p,const U *a,const U *b,U m,U n) {
#if RADIX == 10
    U x[130],z[130];
    indices(x,a,m);
    indices(x+m,b,n);
    rows(z,x,x+m,m,n);
    z[m+n]=0;
    repack(p,z,(m+n+1)>>1);
#elif RADIX == 100
    U x[65],k=(m+1)>>1;
    indices(x,a,m);
    indices(x+k,b,n);
    rows(p,x,x+k,k,(n+1)>>1);
#else
    rows(p,a,b,(m+1)>>1,(n+1)>>1);
#endif
}

/* A nonzero m by n digit product has m+n or m+n-1 digits. Inspect
 * the candidate leading nibble before copying into the bounded Big. */
static U finishQS(Big *dst,U *pairs,U len) __sdcccall(0) __naked {
    dst; pairs; len;
    __asm
        ld hl,#6
        add hl,sp
        ld b,(hl)
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        dec hl
        ld a,(hl)
        dec hl
        ld l,(hl)
        ld h,a
        push hl
        ld a,b
        dec a
        srl a
        ld l,a
        ld h,#0
        add hl,de
        ld a,(hl)
        bit 0,b
        jr nz,qs_odd
        and #240
        jr qs_test
qs_odd:
        and #15
qs_test:
        jr nz,qs_length
        dec b
qs_length:
        pop hl
        ld a,b
        cp #101
        jr nc,qs_full
        ld (hl),a
        inc hl
        ex de,hl
        inc a
        srl a
        ld c,a
        ld b,#0
        ldir
        ld l,#1
        ret
qs_full:
        ld l,#0
        ret
    __endasm;
}
