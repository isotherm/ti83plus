; Research only. The harness runs these kernels in a private emulator.
        .module multiply
        .area _CODE
        .globl _rows,_normalize,_zeroPairs,_fpdone
_zeroPairs:
        ld b,e
        xor a
clear:
        ld (hl),a
        inc hl
        djnz clear
        ret
_normalize:
        inc hl
        inc hl
        inc hl
        xor a
        rld
        dec hl
        rld
        dec hl
        rld
        dec hl
        rld
        ret

; Copy five significant bytes to OP1 or OP2. Clear all guard digits.
loadop:
        xor a
        ld (de),a
        inc de
        ld bc,#5
        ldir
        .rept 5
        ld (de),a
        inc de
        .endm
        ret

; IX+4 destination, +6 x, +8 y, +10 count x, +11 count y.
; IX-1 row offset in decimal digits, -2 current offset, -3 remaining x.
_rows:
        push ix
        ld ix,#0
        add ix,sp
        ld hl,#0
        push hl
        push hl
; RESOLVE
row:
        ld l,8(ix)
        ld h,9(ix)
        ld a,(hl)
        or a
        jp z,nextrow
        ld a,-1(ix)
        ld -2(ix),a
        ld a,10(ix)
        ld -3(ix),a
        ld l,6(ix)
        ld h,7(ix)
column:
        ld a,(hl)
        or a
        jr nz,nonzero
        ld de,#5
        add hl,de
        jp next
nonzero:
        ld de,#0x8478
        call loadop
        push hl
        ld l,8(ix)
        ld h,9(ix)
        ld de,#0x8483
        call loadop
; MULTIPLY
_fpdone:
        ; If the top digit lands on a low nibble, prepend a zero.
        ; Only the parity of (offset + exponent) matters.
        ld a,(0x8479)
        sub #128
        ld c,a
        xor -2(ix)
        and #1
        jr nz,aligned
        inc c
        ld hl,#0x847a
        ld b,#8
shift:
        rrd
        inc hl
        djnz shift
aligned:
        ld a,-2(ix)
        srl a
        ld l,4(ix)
        ld h,5(ix)
        ld d,#0
        ld e,a
        add hl,de
        ex de,hl
        srl c
        ld b,#0
        ld hl,#0x847a
        add hl,bc
        ld b,c
        inc b
        or a
accumulate:
        ld a,(de)
        adc a,(hl)
        daa
        ld (de),a
        inc de
        dec hl
        djnz accumulate
        jr nc,finished
propagate:
        ld a,(de)
        adc a,#0
        daa
        ld (de),a
        inc de
        jr c,propagate
finished:
        pop hl
next:
        ld a,-2(ix)
        add a,#7
        ld -2(ix),a
        dec -3(ix)
        jp nz,column
nextrow:
        ld l,8(ix)
        ld h,9(ix)
        ld de,#5
        add hl,de
        ld 8(ix),l
        ld 9(ix),h
        ld a,-1(ix)
        add a,#7
        ld -1(ix),a
        dec 11(ix)
        jp nz,row
        ld sp,ix
        pop ix
        ret
