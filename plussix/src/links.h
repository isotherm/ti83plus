/* P6LINK holds a version byte and a creation-ordered list of
 * (source, operation, destination, length, exact destination tokens).
 * A target is always empty at creation, so parents precede children.
 * Reacquire all VAT and FPS pointers after moving TI variables. */
typedef struct { U from,op,to,n,t[1]; } Link;
#define LINKSIZE(p) (*(unsigned*)(p))
#define LINKEND(p) ((p)+2+LINKSIZE(p))
#define LINKAT(p,k) ((Link*)((p)+(k)))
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
        ld (hl),#1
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
static U validLinks(U *p) {
    U *end;
    unsigned seen=0;
    if(!p || LINKSIZE(p)<4 || LINKSIZE(p)>985 ||
       p[2]!='P' || p[3]!='6' || p[4]!='L' || p[5]!=1) return 0;
    end=LINKEND(p);
    p+=6;
    while(p<end) {
        Link *r=(Link*)p;
        if(end-p<4 || r->from>9 || r->to>9 || r->from==r->to ||
           (r->op!=5 && r->op!=6) || !r->n || r->n>105 ||
           (seen&(1u<<r->to))) return 0;
        seen|=1u<<r->to;
        p+=4+r->n;
    }
    return p==end;
}
static U loadCurve(U digit,Line *l) {
    U *p=curve(digit),i;
    if(!p || !*p || p[1] || *p>CAP) return 0;
    l->n=*p;
    for(i=0;i<l->n;i++) l->t[i]=p[2+i];
    return 1;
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
static void resizeLink(U *p,unsigned off,U old,U n) {
    U *at=p+off;
    if(old<n) growAt(at+old,n-old);
    else if(old>n) shrinkAt(at+n,old-n);
    LINKSIZE(p)=LINKSIZE(p)+n-old;
}
static U generate(U from,U op) {
    Work *w=(Work*)(*(unsigned*)0x9824-1692);
    desk->status=desk->length=0;
    return loadCurve(from,&desk->edit) && analyze(w,op) && !desk->status;
}
static void storeLink(U *p,unsigned off,U old,U from,U op,U to) {
    U i,n=desk->size;
    Link *r;
    resizeLink(p,off,old,4+n);
    r=LINKAT(p,off);
    r->from=from; r->op=op; r->to=to; r->n=n;
    for(i=0;i<n;i++) r->t[i]=desk->equation[i];
    replaceCurve(to,n);
}
static U links(U action) {
    U *p,*q,from=desk->cursor,to=desk->age,i;
    unsigned off=6;
    desk->status=desk->length=0;
    if(action && (action<=4 || action>=8)) {
        if(action==2 && !loadCurve(to,&desk->book.fn)) return 0;
        return generate(from,action);
    }
    if(action==5 || action==6) {
        if(!generate(from,action)) return 0;
        for(i=1;i<=10;i++) {
            to=i==10?0:i;
            q=curve(to);
            if(q && !LINKSIZE(q)) break;
        }
        desk->length=0;
        if(i>10) { text("Y slots full"); return 1; }
        p=linkFile(1);
        if(!validLinks(p)) return 0;
        for(off=6;off<LINKSIZE(p)+2;off+=4+LINKAT(p,off)->n)
            if(LINKAT(p,off)->to==to || LINKAT(p,off)->from==to) return 0;
        storeLink(p,off,0,from,action,to);
        out('Y'); out('0'+to);
        text(action==5?"=d(Y":"=int(Y");
        out('0'+from); text(",X)");
        return 2;
    }
    p=linkFile(0);
    if(!validLinks(p)) return 0;
    while(off<LINKSIZE(p)+2) {
        Link *r=LINKAT(p,off);
        U old=4+r->n;
        to=r->to;
        if(action==7) {
            if(to==from) {
                resizeLink(p,off,old,0);
                text("Unlinked Y"); out('0'+from);
                return 1;
            }
        } else {
            q=curve(to);
            if(!sameCurve(q,r->t,r->n)) {
                resizeLink(p,off,old,0);
                continue;
            }
            if(!generate(r->from,r->op)) {
                resizeLink(p,off,old,0);
                replaceCurve(to,0);
                p=linkFile(0);
                continue;
            }
            if(!sameCurve(q,desk->equation,desk->size)) {
                storeLink(p,off,old,r->from,r->op,to);
                old=4+desk->size;
                p=linkFile(0);
            }
        }
        off+=old;
    }
    if(action) text("No link");
    return 1;
}
