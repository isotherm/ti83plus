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
static void recallY(U k) {
    U i,*p;
    if(!k) {
        wipe();
        label(0,16,"Recall Y1 to Y0");
        label(0,32,"Press 1 to 9 or 0");
        k=key();
    }
    if(k<0x8e || k>0x97) return;
    p=lookupY(k==0x8e?0x19:k-0x8f+0x10);
    desk->status=1;
    if(!p || p[1] || !p[0] || p[0]>CAP) return;
    for(i=0;i<p[0];i++) {
        U t=p[2+i];
        if((t<'0'||t>'9') && (t<'A'||t>'Z') && t!=0x70 && t!=0x71 && t!=0x82 &&
           t!=0x83 && t!=0xf0 && t!=16 && t!=17 && t!=13 && t!=0xb0 &&
           t!=0xbc && t!=0xbe && t!=0xbf && t!=0xc2 && t!=0xc4) return;
        desk->edit.t[i]=t;
    }
    desk->cursor=desk->edit.n=p[0]; desk->status=0;
}
