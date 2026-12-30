/* Reverse the seven-byte cell payloads into the three dead chains
 * below out. Never touch the two tagged inputs. */
static void flatten(U *dst,Cell *src,U n) __sdcccall(0) __naked {
    dst; src; n;
    __asm
        ld hl,#6
        add hl,sp
        ld c,(hl)
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        dec hl
        ld a,(hl)
        dec hl
        ld l,(hl)
        ld h,a
        ex de,hl
        push bc
        ld bc,#8
        add hl,bc
        pop bc
qs_flat:
        ld b,#7
qs_read:
        ld a,(hl)
        ld (de),a
        dec hl
        inc de
        djnz qs_read
        ld a,c
        ld bc,#16
        add hl,bc
        ld c,a
        dec c
        jr nz,qs_flat
        ret
    __endasm;
}
static void scatter(Cell *dst,U *src,U n) __sdcccall(0) __naked {
    dst; src; n;
    __asm
        ld hl,#6
        add hl,sp
        ld c,(hl)
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        dec hl
        ld a,(hl)
        dec hl
        ld l,(hl)
        ld h,a
        push bc
        ld bc,#8
        add hl,bc
        pop bc
qs_scatter:
        ld b,#7
qs_write:
        ld a,(de)
        ld (hl),a
        dec hl
        inc de
        djnz qs_write
        ld a,c
        ld bc,#16
        add hl,bc
        ld c,a
        dec c
        jr nz,qs_scatter
        ret
    __endasm;
}
static void zeroPairs(U *dst,unsigned count) __naked {
    dst; count;
    __asm
        ld b,e
        xor a
qs_clear:
        ld (hl),a
        inc hl
        djnz qs_clear
        ret
    __endasm;
}
static U multiplyCells(Cell *out,Cell *a,Cell *b,U n) {
    U i=places(b,n),j=places(a,n);
    U stride=9*n,k=7*n;
    U *p=(U*)out-stride, *x=p-stride, *y=x-stride;
    clearCells(out,n);
    if (!i || !j) return 1;
    if (i>j) { Cell *t=a; a=b; b=t; U k=i; i=j; j=k; }
    flatten(x,a,n);
    flatten(y,b,n);
    /* Sum of input lengths <=14n-1. Rounded pair counts fit 7n. */
    zeroPairs(p,k);
    qs(p,x,y,j,i);
    scatter(out,p,n);
    return 1;
}
