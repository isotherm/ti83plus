/* Compact base-100 quarter squares. See multiply.asm for the table
 * and register allocation. All lengths here are nonzero. */
void indices(U *dst,const U *src,U digits) __sdcccall(0);
void zeroPairs(U *dst,unsigned count);
void rows(U *dst,const U *x,const U *y,U m,U n) __sdcccall(0);

/* 128 token bytes permit <=127 input digits on ES. General mul
 * permits <=101 before the final capacity test. Round each input up. */
static void qs(U *p,const U *a,const U *b,U m,U n) {
    U x[65],k=(m+1)>>1;
    indices(x,a,m);
    indices(x+k,b,n);
    rows(p,x,x+k,k,(n+1)>>1);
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
