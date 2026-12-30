static U *curve(U digit) __naked {
    digit;
    __asm
        push ix
        or a
        jr nz,curve_num
        ld a,#10
curve_num:
        add a,#15
        ld hl,#0x5e03
        ld (0x8478),hl
        ld l,a
        ld h,#0
        ld (0x847a),hl
        rst 0x28
        .dw 0x42f1
        pop ix
        jr c,no_curve
        ld a,b
        or a
        ret z
no_curve:
        ld de,#0
        ret
    __endasm;
}
static U loadCurve(U digit,Line *l) {
    U *p=curve(digit),i;
    if(!p || !*p || p[1] || *p>CAP) return 0;
    l->n=*p;
    for(i=0;i<l->n;i++) l->t[i]=p[2+i];
    return 1;
}
