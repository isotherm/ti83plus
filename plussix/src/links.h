/* P6LINK v2 records contain (row, source length, native length)
 * followed by both token streams. Never keep a VAT pointer over a move.
 * Version 1 (5.5) is expanded back to the corresponding editor call. */
#define LINKSIZE(p) (*(unsigned*)(p))
static U *linkFile(U create) __naked {
    create;
    __asm
        push ix
        push af
        call name_links
        rst 0x28
        .dw 0x42f1
        jr nc,links_found
        pop af
        or a
        jr z,links_none
        call name_links
        ld hl,#4
        rst 0x28
        .dw 0x4e6a
        ld hl,#2
        add hl,de
        ld (hl),#0x50
        inc hl
        ld (hl),#0x36
        inc hl
        ld (hl),#0x4c
        inc hl
        ld (hl),#2
        pop ix
        ret
links_found:
        pop af
        ld a,b
        or a
        jr nz,links_none
        pop ix
        ret
links_none:
        pop ix
        ld de,#0
        ret
name_links:
        ld hl,#link_name
        ld de,#0x8478
        ld bc,#9
        ldir
        ret
link_name:
        .db 0x15
        .ascii "P6LINK"
        .db 0,0
    __endasm;
}
static void growAt(U *p,unsigned n) __naked {
    p;n;
    __asm
        push ix
        ex de,hl
        rst 0x28
        .dw 0x42f7
        pop ix
        ret
    __endasm;
}
static void shrinkAt(U *p,unsigned n) __naked {
    p;n;
    __asm
        push ix
        rst 0x28
        .dw 0x4357
        pop ix
        ret
    __endasm;
}
static void refreshPlot(U select) __naked {
    select;
    __asm
        push ix
        or a
        jr z,redraw_curves
        rst 0x28
        .dw 0x42f1
        jr c,redraw_curves
        set 5,(hl)
redraw_curves:
        rst 0x28
        .dw 0x4c00
        pop ix
        ret
    __endasm;
}
static U sameCurve(U *p,U *t,U n) {
    U i;
    if(!p || LINKSIZE(p)!=n) return 0;
    for(i=0;i<n;i++) if(p[2+i]!=t[i]) return 0;
    return 1;
}
static void replaceCurve(U to,U n) {
    U *p=curve(to),old=*p,i;
    if(old<n) growAt(p+2+old,n-old);
    else if(old>n) shrinkAt(p+2+n,old-n);
    p=curve(to);
    *p=n;
    for(i=0;i<n;i++) p[i+2]=desk->equation[i];
    refreshPlot(!old);
}
static U validLinks(U *p) {
    U *end,v;
    unsigned seen=0;
    if(!p || LINKSIZE(p)<4 || LINKSIZE(p)>2134 ||
       p[2]!='P' || p[3]!='6' || p[4]!='L') return 0;
    v=p[5];
    if(v!=1 && v!=2) return 0;
    end=p+2+LINKSIZE(p);
    p+=6;
    while(p<end) {
        U to,n;
        if(end-p<4) return 0;
        if(v==1) {
            if(p[0]>9 || (p[1]!=5 && p[1]!=6)) return 0;
            to=p[2]; n=p[3]; p+=4;
        } else {
            to=*p++;
            if(!*p || *p>105) return 0;
            n=p[1]; p+=2+*p;
        }
        if(to>9 || !n || n>105 || (seen&(1u<<to))) return 0;
        seen|=1u<<to;
        p+=n;
    }
    return p==end;
}
static U restoreSources(void) {
    U *p=linkFile(0),*r,i,n,m,to;
    unsigned off=6;
    if(!validLinks(p)) return 0;
    while(off<LINKSIZE(p)+2) {
        r=p+off;
        if(p[5]==1) {
            U *t=desk->equation;
            to=r[2]; m=r[3]; n=7;
            t[0]=0xbb; t[1]=r[1]==5?0x63:0x6d;
            t[2]=0x5e; t[3]=r[0]?15+r[0]:25;
            t[4]=0x2b; t[5]='X'; t[6]=17;
            off+=4+m;
        } else {
            to=r[0]; n=r[1]; m=r[2];
            for(i=0;i<n;i++) desk->equation[i]=r[3+i];
            off+=3+n+m;
        }
        if(sameCurve(curve(to),p+off-m,m)) {
            replaceCurve(to,n);
            p=linkFile(0);
        }
    }
    if(off>6) shrinkAt(p+6,off-6);
    LINKSIZE(p)=4; p[5]=2;
    return 1;
}
static U compileRow(void *w) __naked {
    w;
    __asm
        ex de,hl
        ld a,#3
        jp 0x9872
    __endasm;
}
/* Resolve ready rows in passes. Failed calls keep their literal tokens
 * for correction. Never feed the previous result into a new dependency. */
static U compileSources(void *w) {
    U *p=linkFile(0),*q,to,n,i,progress;
    unsigned pending=0;
    if(p && (!validLinks(p) || LINKSIZE(p)!=4)) return 0;
    for(to=0;to<10;to++) {
        q=curve(to);
        if(!q || LINKSIZE(q)>105) continue;
        for(i=2;i<*q+1;i++) if(q[i]==0xbb && (q[i+1]==0x63 || q[i+1]==0x6d)) {
            pending|=1u<<to;
            break;
        }
    }
    while(pending) {
        progress=0;
        for(to=0;to<10;to++) {
            unsigned off;
            if(!(pending&(1u<<to)) || !loadCurve(to,&desk->book.fn)) continue;
            desk->command=0x9e;
            if(!compileRow(w)) continue;
            n=desk->size;
            if(!p) p=linkFile(1);
            if(!p) return 0;
            q=curve(to);
            off=LINKSIZE(p)+2;
            growAt(p+off,3+*q+n);
            q=curve(to);
            LINKSIZE(p)+=3+*q+n;
            p+=off;
            *p++=to; *p++=*q; *p++=n;
            for(i=0;i<*q;i++) *p++=q[i+2];
            for(i=0;i<n;i++) *p++=desk->equation[i];
            replaceCurve(to,n);
            p=linkFile(0);
            pending&=~(1u<<to);
            progress=1;
        }
        if(!progress) break;
    }
    desk->command=0x90;
    return !pending;
}
