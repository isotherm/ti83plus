/* PlusSix private integer cells. Least significant block first. Only the
 * seven packed bytes go to TI arithmetic. The tags never describe TI reals. */
typedef struct { U flags, index, d[7]; } Cell;
typedef char cell_size[sizeof(Cell)==9 ? 1 : -1];
#define MORE 0x20
#define SIGN 0x80
#define OPERATOR 0x1f
#define PREFIX 18
#include <stddef.h>
typedef char check_prefix[offsetof(Work,buf)==16 ? 1 : -1];
#define ES_PTR (*(Cell * volatile *)0x9302)

/* Native RST 28h wrappers. Explicit stack ABI, byte return in L.
 * HL and DE point at the rightmost packed bytes. SUB14D computes DE-HL. */
static U block(U subtract, U carry, U *dst, U *src) __sdcccall(0) __naked {
    subtract; carry; dst; src;
    __asm
        ld hl,#2
        add hl,sp
        ld b,(hl)
        inc hl
        ld a,(hl)
        inc hl
        ld e,(hl)
        inc hl
        ld d,(hl)
        inc hl
        ld c,(hl)
        inc hl
        ld h,(hl)
        ld l,c
        rra
        bit 0,b
        jr nz,bcsub
        rst 0x28
        .dw 0x41fe
        jr carryout
bcsub:
        rst 0x28
        .dw 0x4204
carryout:
        ld l,#0
        rl l
        ret
    __endasm;
}
static U shift14(U digitIn, U *end) __sdcccall(0) __naked {
    digitIn; end;
    __asm
        ld hl,#2
        add hl,sp
        ld a,(hl)
        inc hl
        ld c,(hl)
        inc hl
        ld h,(hl)
        ld l,c
        rst 0x28
        .dw 0x41e9
        ld l,a
        ret
    __endasm;
}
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
static void clearCells(Cell *a,U n) {
    U i,j;
    for (i=0;i<n;++i) {
        a[i].flags=i+1<n ? MORE : 0;
        a[i].index=i;
        for (j=0;j<7;++j) a[i].d[j]=0;
    }
}
static void moveCells(Cell *dst,const Cell *src,U n) {
    while (n--) *dst++=*src++;
}
static U nonzero(Cell *a,U n) {
    U j;
    while (n--) for (j=0;j<7;++j) if (a[n].d[j]) return 1;
    return 0;
}
static I order(Cell *a,Cell *b,U n) {
    U j;
    while (n--) for (j=0;j<7;++j) {
        U x=a[n].d[j], y=b[n].d[j];
        if (x!=y) return x>y ? 1 : -1;
    }
    return 0;
}
static U combine(Cell *a, Cell *b,U n,U subtract) {
    U carry=0;
    while (n--) {
        carry=block(subtract,carry,&a->d[6],&b->d[6]);
        ++a; ++b;
    }
    return carry;
}
static U timesTen(Cell *a,U n,U incoming) {
    while (n--) { incoming=shift14(incoming,&a->d[6]); ++a; }
    return incoming;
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
static U places(Cell *a,U n) {
    while (n) {
        U j;
        --n;
        for (j=0;j<7;++j) {
            U v=a[n].d[j];
            if (v) return 14*(n+1)-2*j-(v<16);
        }
    }
    return 0;
}
/* Decimal Horner multiplication and long division. The extra digit
 * reserved by widthFor covers the shift before the next subtraction. */
static U multiplyCells(Cell *out,Cell *a,Cell *b,U n) {
    U i=places(b,n);
    clearCells(out,n);
    while (i) {
        U d=atDigit(b,--i);
        if (timesTen(out,n,0)) return 0;
        while (d--) if (combine(out,a,n,0)) return 0;
    }
    return 1;
}
static U divmodCells(Cell *q,Cell *r,Cell *a,Cell *b,U n) {
    U i=places(a,n),width=places(b,n),active;
    if (!width) return 0;
    /* r < b after each step. One more digit covers 10r+9. */
    active=widthFor(width);
    if (active>n) active=n;
    if (q) clearCells(q,n);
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
    if (!nonzero(a,n)) return 1;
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
            if (!b || !nonzero(r,n)) { d=0; break; }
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
        if (!nonzero(b,n)) return 0;
        if (order(a,b,n)<0) { moveCells(x,b,n); moveCells(y,a,n); }
        else { moveCells(x,a,n); moveCells(y,b,n); }
        /* Euclid needs only remainders. Skip final division by unity. */
        while (nonzero(y,n)) {
            if (places(y,n)==1 && y->d[6]==1) { x=y; break; }
            if (!budget-- || !divmodCells(0,r,x,y,n)) return 0;
            moveCells(x,y,n); moveCells(y,r,n);
        }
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
