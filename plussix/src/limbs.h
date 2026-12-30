/* PlusSix private integer cells. Least significant block first. The
 * arithmetic loops skip the two tags and process seven BCD bytes per cell. */
typedef struct { U flags, index, d[7]; } Cell;
typedef char cell_size[sizeof(Cell)==9 ? 1 : -1];
#define MORE 0x20
#define SIGN 0x80
#define OPERATOR 0x1f
#define PREFIX 18
#include <stddef.h>
typedef char check_prefix[offsetof(Work,buf)==16 ? 1 : -1];
#define ES_PTR (*(Cell * volatile *)0x9302)

/* Read the operator from EST with the OS copy routine. OP1 is borrowed
 * under the Home hook's save/restore and is never parsed as a real. */
static U topToken(void) __naked {
    __asm
        rst 0x28
        .dw 0x46b4
        ld hl,#0x8478
        ld a,(hl)
        cp #0x1f
        ld a,#0
        jr nz,clear_operator
        ld a,(0x8479)
clear_operator:
        ld b,#9
clear_byte:
        ld (hl),#0
        inc hl
        djnz clear_byte
        ld hl,#0x8479
        ld (hl),#0x80
        ret
    __endasm;
}
static U isDigit(U t) { return t>='0' && t<='9'; }
static U widthFor(U len) { return len/14+1; }

/* HL points at prgm#'s length word. Return reservation size in DE.
 * Two signed integer literals and a single binary operator. */
unsigned frameSize(const U *p) {
    U len=*p, i=0, op;
    p+=2;
    if (len<3 || len>INPUT) return LIMIT;
    if (p[i]==NEG) ++i;
    if (!isDigit(p[i])) return LIMIT;
    while (i<len && isDigit(p[i])) ++i;
    if (i>=len) return LIMIT;
    op=p[i++];
    if (op!=PLUS && op!=MINUS && op!=TIMES && op!=OVER) return LIMIT;
    if (i<len && p[i]==NEG) ++i;
    if (i==len) return LIMIT;
    while (i<len) if (!isDigit(p[i++])) return LIMIT;
    return PREFIX+9+54*widthFor(len);
}
/* n is always positive. Preserve the cell tags even in GCD scratch. */
static void clearCells(Cell *a,U n) __sdcccall(0) __naked {
    a; n;
    __asm
        ld hl,#4
        add hl,sp
        ld b,(hl)
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        ex de,hl
        ld c,#0
clear_cell:
        ld (hl),#0x20
        dec b
        jr nz,clear_more
        ld (hl),#0
clear_more:
        inc hl
        ld (hl),c
        inc c
        ld e,#7
clear_payload:
        inc hl
        ld (hl),#0
        dec e
        jr nz,clear_payload
        inc hl
        ld a,b
        or a
        jr nz,clear_cell
        ret
    __endasm;
}
static void moveCells(Cell *dst,const Cell *src,U n) __sdcccall(0) __naked {
    dst; src; n;
    __asm
        ld hl,#6
        add hl,sp
        ld a,(hl)
        ld c,a
        add a,a
        add a,a
        add a,a
        add a,c
        ld c,a
        ld b,#0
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
        ldir
        ret
    __endasm;
}
/* Start at the high cell's first pair (9*n-7). C counts remaining
 * decimal places, including leading zeros still to inspect. */
static U places(Cell *a,U n) __sdcccall(0) __naked {
    a; n;
    __asm
        ld hl,#4
        add hl,sp
        ld a,(hl)
        ld c,a
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        add a,a
        add a,a
        add a,a
        ld b,a
        add a,c
        sub #7
        ld l,a
        ld h,#0
        add hl,de
        ld a,b
        sub c
        add a,a
        ld c,a
        ld de,#-16
places_cell:
        ld b,#7
places_pair:
        ld a,(hl)
        or a
        jr nz,places_found
        inc hl
        dec c
        dec c
        jr z,places_zero
        djnz places_pair
        add hl,de
        jr places_cell
places_found:
        cp #16
        ld a,c
        sbc a,#0
places_zero:
        ld l,a
        ret
    __endasm;
}
/* Each chain has 1..10 cells. Walk the seven payload bytes directly,
 * skipping both tag bytes. All stack ABI routines return in L. */
static I order(Cell *a,Cell *b,U n) __sdcccall(0) __naked {
    a; b; n;
    __asm
        ld hl,#6
        add hl,sp
        ld a,(hl)
        ld b,a
        add a,a
        add a,a
        add a,a
        add a,b
        sub #7
        ld c,a
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        dec hl
        ld a,(hl)
        dec hl
        ld l,(hl)
        ld h,a
        ld a,b
        ld b,#0
        add hl,bc
        ex de,hl
        add hl,bc
        ld c,a
order_cell:
        ld b,#7
order_pair:
        ld a,(de)
        cp (hl)
        jr nz,order_diff
        inc hl
        inc de
        djnz order_pair
        dec c
        jr z,order_equal
        ld a,c
        ld bc,#-16
        add hl,bc
        ex de,hl
        add hl,bc
        ex de,hl
        ld c,a
        jr order_cell
order_equal:
        ld l,#0
        ret
order_diff:
        sbc a,a
        or #1
        ld l,a
        ret
    __endasm;
}
static U combine(Cell *a,Cell *b,U n,U subtract) __sdcccall(0) __naked {
    a; b; n; subtract;
    __asm
        ld hl,#7
        add hl,sp
        ld c,(hl)
        dec hl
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
        push bc
        ld bc,#8
        add hl,bc
        ex de,hl
        add hl,bc
        pop bc
        or a
combine_cell:
        ; Seven packed bytes per cell. BC stays live across the unrolled
        ; operations. BIT and the pointer decrements preserve carry.
        bit 0,c
        jr nz,combine_sub
combine_add:
        .rept 7
        ld a,(de)
        adc a,(hl)
        daa
        ld (de),a
        dec de
        dec hl
        .endm
        jr combine_next
combine_sub:
        .rept 7
        ld a,(de)
        sbc a,(hl)
        daa
        ld (de),a
        dec de
        dec hl
        .endm
combine_next:
        dec b
        jr z,combine_done
        push af
        push bc
        ld bc,#16
        add hl,bc
        ex de,hl
        add hl,bc
        ex de,hl
        pop bc
        pop af
        jr combine_cell
combine_done:
        ld l,#0
        rl l
        ret
    __endasm;
}
static U timesTen(Cell *a,U n,U incoming) __sdcccall(0) __naked {
    a; n; incoming;
    __asm
        ld hl,#5
        add hl,sp
        ld a,(hl)
        dec hl
        ld c,(hl)
        dec hl
        ld d,(hl)
        dec hl
        ld e,(hl)
        ld hl,#8
        add hl,de
        ld de,#16
shift_cell:
shift_pair:
        .rept 7
        rld
        dec hl
        .endm
        add hl,de
        dec c
        jr nz,shift_cell
        ld l,a
        ret
    __endasm;
}
/* Cells are written from the right, walking the token stream backwards. */
static void packDigits(Cell *a,const U *end,U length) {
    U j=7;
    while (length) {
        U d=*--end-'0';
        if (--length) { d|=(*--end-'0')<<4; --length; }
        a->d[--j]=d;
        if (!j) { ++a; j=7; }
    }
}
/* Avoid two 16-bit library divisions per digit. */
static U atDigit(Cell *a,U place) __sdcccall(0) __naked {
    a; place;
    __asm
        ld hl,#2
        add hl,sp
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld a,(hl)
        ex de,hl
        ld de,#9
digit_cell:
        cp #14
        jr c,digit_pair
        sub #14
        add hl,de
        jr digit_cell
digit_pair:
        ld c,a
        srl a
        ld e,a
        ld a,#8
        sub e
        ld e,a
        add hl,de
        ld a,(hl)
        bit 0,c
        jr z,digit_low
        rrca
        rrca
        rrca
        rrca
digit_low:
        and #15
        ld l,a
        ret
    __endasm;
}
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
static U divmodCells(Cell *q,Cell *r,Cell *a,Cell *b,U n) {
    U i=places(a,n),width=places(b,n),active;
    if (!width) return 0;
    /* r < b after each step. One more digit covers 10r+9. */
    active=widthFor(width);
    if (active>n) active=n;
    if (q) clearCells(q,n);
    /* Equal lengths imply a single quotient digit. Euclid encounters
     * this case frequently, including successive Fibonacci numbers. */
    if (i<=width) {
        U d=0;
        moveCells(r,a,n);
        while (order(r,b,active)>=0) {
            if (++d>9 || combine(r,b,active,1)) return 0;
        }
        if (q) q->d[6]=d;
        return 1;
    }
    clearCells(r,n);
    while (i) {
        U d=0;
        if (timesTen(r,active,atDigit(a,--i))) return 0;
        while (order(r,b,active)>=0) {
            if (++d>9 || combine(r,b,active,1)) return 0;
        }
        if (q && d) {
            U *pair=&q[i/14].d[6-(i%14)/2];
            *pair|=i&1 ? d<<4 : d;
        }
    }
    return 1;
}
/* Round the 14-digit mantissa in place, propagating decimal carry. */
static void roundUp(U *end) __naked {
    end;
    __asm
        ld b,#7
        scf
round_pair:
        ld a,(hl)
        adc a,#0
        daa
        ld (hl),a
        ret nc
        dec hl
        djnz round_pair
        inc (hl)
        inc hl
        ld (hl),#0x10
        ret
    __endasm;
}
/* q and r are dead GCD scratch. Emit quotient digits directly into OP
 * format, keeping one guard digit. No unpacked magnitudes or row copies. */
static U encode(Work *w,Cell *a,Cell *b,Cell *q,Cell *r,U n,U neg) {
    U i=0,j,d=0;
    I exp;
    U *real=w->real;
    for (j=0;j<9;j++) real[j]=0;
    real[1]=128;
    if (!places(a,n)) return 1;
    if (b) {
        if (!divmodCells(q,r,a,b,n)) return 0;
        a=q;
    }
    j=places(a,n);
    if (b) {
        U width=widthFor(places(b,n));
        if (n>width) n=width;
    }
    if (j>100) return 0;
    exp=j-1;
    if (neg) real[0]=SIGN;
    while (i<15) {
        if (j) d=atDigit(a,--j);
        else {
            if (!b || !places(r,n)) { d=0; break; }
            if (timesTen(r,n,0)) return 0;
            d=0;
            while (order(r,b,n)>=0) {
                if (++d>9 || combine(r,b,n,1)) return 0;
            }
            if (!i && !d) {
                if (--exp < -99) return 0;
                continue;
            }
        }
        if (i==14) break;
        real[2+i/2]|=i&1 ? d : d<<4;
        ++i;
    }
    real[1]=128+exp;
    if (i==14 && d>=5) roundUp(real+8);
    return real[1]<=227;
}
static void emit(Work *w,Cell *a,U len) {
    if (!len) { put(w,'0'); return; }
    while (len) put(w,'0'+atDigit(a,--len));
}
/* The top three RPN items are two equal-width chains and a whole
 * operator cell. Four scratch chains below them never cross into OPS. */
U evaluateStack(Work *w) {
    Cell *op=ES_PTR-1;
    U n=widthFor(w->len), left=w->input[0]==NEG, i=left, right, token, neg;
    Cell *b=op-n,*a=b-n,*x=a-n,*y=x-n,*q=y-n,*r=q-n;
    U an,bn=0;
    Cell *den=0;
    if ((U*)r!=(U*)w+PREFIX) return 0;
    while (i<w->len && isDigit(w->input[i])) ++i;
    if (i==w->len) return 0;
    clearCells(a,n); clearCells(b,n); clearCells(op,1);
    packDigits(a,w->input+i,i-left);
    op->flags=OPERATOR; op->index=w->input[i++];
    if (i==w->len) return 0;
    right=w->input[i]==NEG;
    packDigits(b,w->input+w->len,w->len-i-right);
    if (left) a->flags|=SIGN;
    if (right) b->flags|=SIGN;
    token=topToken();
    left=(a->flags&SIGN)!=0; right=(b->flags&SIGN)!=0;
    neg=left^right;

    if (token==PLUS || token==MINUS) {
        if (token==MINUS) right^=1;
        if (left!=right && order(a,b,n)<0) {
            moveCells(x,b,n); b=a; neg=right;
        } else { moveCells(x,a,n); neg=left; }
        if (combine(x,b,n,left!=right)) return 0;
    } else if (token==TIMES) {
        if (!multiplyCells(x,a,b,n)) return 0;
    } else if (token==OVER) {
        U budget=255;
        Cell *scratch=r;
        if (!places(b,n)) return 0;
        if (order(a,b,n)<0) { moveCells(x,b,n); moveCells(y,a,n); }
        else { moveCells(x,a,n); moveCells(y,b,n); }
        /* Euclid needs only remainders. Skip final division by unity. */
        while ((an=places(y,n))!=0) {
            if (an==1 && y->d[6]==1) { x=y; break; }
            if (!budget-- || !divmodCells(0,r,x,y,n)) return 0;
            { Cell *t=x; x=y; y=r; r=t; }
        }
        /* Restore the low scratch chain before encoding and output. */
        if (x==scratch) { moveCells(r,x,n); x=r; }
        r=scratch;
        if (places(x,n)==1 && x->d[6]==1) {
            x=a;
        } else {
            if (!divmodCells(q,r,b,x,n)) return 0;
            moveCells(b,q,n);
            if (!divmodCells(q,r,a,x,n)) return 0;
            moveCells(a,q,n);
            x=a;
        }
        if (places(b,n)!=1 || b->d[6]!=1) den=b;
    } else return 0;
    an=places(x,n);
    if (den) bn=places(den,n);
    if (an>100 || bn>100 || an+bn+neg+(bn!=0)>OUTPUT) return 0;
    w->store=1;
    /* For two short integer literals TI-OS has already done exactly
     * one division on exact inputs. The hook saved its rounded result. */
    if (!(token==OVER && w->len<=14) && !encode(w,x,den,q,r,n,neg)) return 0;
    w->pos=w->split=0;
    if (neg && an) put(w,'-');
    /* At most 14n+2 bytes of text grow into 18n bytes of dead r,q. */
    emit(w,x,an);
    if (den) {
        w->split=w->pos;
        put(w,'/');
        emit(w,den,bn);
    }
    return 1;
}
