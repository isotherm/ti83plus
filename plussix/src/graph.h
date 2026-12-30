/* Native function export. Always allocate a new equation after the
 * algebra frame is released. No graph/editor hooks or existing Y slots
 * are taken. Return the selected Y token, zero on failure. */
static U newEquation(U size) __naked {
    size;
    __asm
        push ix
        push af
        bit 4,2(iy)
        jr z,graph_fail
        rst 0x28
        .dw 0x42e5
        ld de,#650
        or a
        sbc hl,de
        jr c,graph_fail
        ld a,#0x10
next_y:
        push af
        ld hl,#0x5e03
        ld (0x8478),hl
        ld l,a
        ld h,#0
        ld (0x847a),hl
        rst 0x28
        .dw 0x42f1
        jr c,used_y
        ld a,b
        or a
        jr nz,used_y
        ld a,(de)
        or a
        jr nz,used_y
        inc de
        ld a,(de)
        or a
        jr z,free_y
used_y:
        pop af
        inc a
        cp #0x1a
        jr c,next_y
graph_fail:
        pop af
        pop ix
        xor a
        ret
free_y:
        set 5,(hl)
        pop af
        pop bc
        push af
        push bc
        inc de
        ld l,b
        ld h,#0
        rst 0x28
        .dw 0x42f7
        pop bc
        dec de
        dec de
        ld a,b
        ld (de),a
        inc de
        inc de
        ld c,b
        ld b,#0
        ld hl,#_activeDesk+452
        ldir
        rst 0x28
        .dw 0x4c00
        pop af
        pop ix
        ret
    __endasm;
}
static U exportGraph(void) {
    U i,k;
    if(!desk->length || desk->length>105) return 0;
    for(i=0;i<desk->length;i++) {
        U t=desk->answer[i];
        if(t=='-') t=i?0x71:0xb0;
        else if(t=='+') t=0x70;
        else if(t=='^') t=0xf0;
        else if(t!='X' && (t<'0'||t>'9')) return 0;
        desk->equation[i]=t;
    }
    k=newEquation(desk->length);
    if(!k) return 0;
    desk->answer[0]='Y'; desk->answer[1]=k==0x19?'0':'1'+k-0x10;
    desk->answer[2]=' '; desk->answer[3]='O'; desk->answer[4]='K'; desk->length=5;
    return 1;
}
static U graphMenu(void) {
    U k;
    wipe();
    label(0,0,"Graph  /  free Y slot");
    label(0,8,"1 Send polynomial");
    label(0,16,"2 Send derivative");
    label(0,24,"3 Tangent P,x");
    label(0,32,"4 Shift P(X+a),a");
    label(0,40,"5 Slope P,x");
    label(0,48,"6 Roots");
    label(0,56,"7 Mirror   8 Even part");
    k=key();
    if(k==0x95 || k==0x96) return k-0x95+24;
    if(k==0x94) return 2;
    return k>=0x8f && k<=0x93 ? k-0x8f+13 : 255;
}
static U *lookupY(U token) __naked {
    token;
    __asm
        push ix
        ld hl,#0x5e03
        ld (0x8478),hl
        ld l,a
        ld h,#0
        ld (0x847a),hl
        rst 0x28
        .dw 0x42f1
        pop ix
        jr c,missing_y
        ld a,b
        or a
        ret z
missing_y:
        ld de,#0
        ret
    __endasm;
}
static void recallY(void) {
    U k,i,*p;
    wipe();
    label(0,16,"Recall Y1 to Y0");
    label(0,32,"Press 1 to 9 or 0");
    k=key();
    if(k<0x8e || k>0x97) return;
    p=lookupY(k==0x8e?0x19:k-0x8f+0x10);
    desk->status=1;
    if(!p || p[1] || !p[0] || p[0]>CAP) return;
    for(i=0;i<p[0];i++) {
        U t=p[2+i];
        if((t<'0'||t>'9') && t!='X' && t!=0x70 && t!=0x71 && t!=0x82 &&
           t!=0x83 && t!=0xf0 && t!=16 && t!=17 && t!=13 && t!=0xb0) return;
        desk->edit.t[i]=t;
    }
    desk->cursor=desk->edit.n=p[0]; desk->status=0;
}
