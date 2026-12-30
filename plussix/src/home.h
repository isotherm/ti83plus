/* The editor is open only for requests 3 and 4. Request 2 runs after
 * TI has closed it and normal FPS reservations are available again. */
#define PTR(a) (*(U **)(a))
static void redraw(void) __naked {
    __asm
        push ix
        ld hl,(0x844b)
        push hl
        rst 0x28
        .dw 0x4540
        ld hl,#0x8508
        ld bc,#0
paint_cell:
        ld a,(hl)
        cp #32
        jr z,blank_cell
        ld (0x844b),bc
        push bc
        push hl
        rst 0x28
        .dw 0x4501
        pop hl
        pop bc
blank_cell:
        inc hl
        inc b
        ld a,b
        cp #16
        jr nz,paint_cell
        ld b,#0
        inc c
        ld a,c
        cp #8
        jr nz,paint_cell
        pop hl
        ld (0x844b),hl
        pop ix
        ret
    __endasm;
}
static void savePixels(U *dst) __naked {
    dst;
    __asm
        push ix
        ld bc,#0x4000
        rst 0x28
        .dw 0x4c7b
        pop ix
        ret
    __endasm;
}
static void putPixels(U *src) __naked {
    src;
    __asm
        push ix
        ld bc,#0x4000
        rst 0x28
        .dw 0x4870
        pop ix
        ret
    __endasm;
}
static void restoreScreen(void) {
    if(desk->returned) return;
    if(desk->snap) putPixels(desk->snap);
    else redraw();
    desk->returned=1;
}
static void replaceLine(void) __naked {
    __asm
        push ix
        call _restoreScreen
        rst 0x28
        .dw 0x4762
        ld hl,#_activeDesk+130
        ld b,(hl)
put_token:
        inc hl
        ld e,(hl)
        ld d,#0
        push bc
        push hl
        rst 0x28
        .dw 0x4768
        pop hl
        pop bc
        djnz put_token
        res 5,12(iy)
        pop ix
        ret
    __endasm;
}
static U toLine(void) {
    U i,n=0,neg=1;
    if(!desk->length || desk->length>CAP) return 0;
    for(i=desk->command==5?5:0;i<desk->length;i++) {
        U c=desk->answer[i];
        if(c=='-') c=neg?0xb0:0x71;
        else if(c=='+') c=0x70;
        else if(c=='*') c=0x82;
        else if(c=='/') c=0x83;
        else if(c=='^') c=0xf0;
        else if(c==0x10 && i+1<desk->length && desk->answer[i+1]=='(') {
            c=0xbc; ++i;
        }
        else if(i+3<desk->length && (c=='s' || c=='c') && desk->answer[i+3]=='(') {
            c=c=='s'?0xc2:0xc4; i+=3;
        }
        else if(c=='l' && i+2<desk->length && desk->answer[i+2]=='(') { c=0xbe; i+=2; }
        else if(c=='a' && i+4<desk->length && desk->answer[i+4]=='(') { c=0xc7; i+=4; }
        else if(c=='(') c=16;
        else if(c==')') c=17;
        else if(c=='.') c=0x3a;
        else if(c==0xc4) c=0xac;
        else if((c<'A'||c>'Z') && (c<'0'||c>'9')) return 0;
        desk->equation[n++]=c;
        neg=c==16 || c==0xf0 || c==0x83 || c==0x82;
    }
    desk->edit.n=n;
    for(i=0;i<n;i++) desk->edit.t[i]=desk->equation[i];
    return 1;
}
static void browse(Journal *j) {
    U age=1,result=0,i,k;
    if(!j->count) { wipe(); label(0,25,"History empty"); key(); return; }
    for(;;) {
        Record *r=record(j,age);
        if(!r || !r->in) return;
        desk->age=age;
        draw(r);
        k=key();
        if(k==9 || k==0x40) return;
        if(k==5) {
            U *src=result?VALUE(r):r->t;
            desk->edit.n=result?r->out:r->in;
            for(i=0;i<desk->edit.n && supported(src[i]);i++) desk->edit.t[i]=src[i];
            if(!i || i!=desk->edit.n) { desk->status=1; continue; }
            replaceLine();
            return;
        }
        if(k==3 && age<j->count) ++age;
        if(k==4 && age>1) --age;
        if(k==1 || k==2) result=(k==1);
        desk->argument=result;
        desk->status=0;
        if(k==0x5a && r->out>12) {
            desk->pan+=12;
            if(desk->pan>=r->out) desk->pan=0;
        } else desk->pan=0;
    }
}
/* The OS owns all editing. Down only selects a command. Read the live
 * gap for context, never reinsert the expression to submit it. */
static U editHome(Journal *j) {
    unsigned left=PTR(0x96f6)-PTR(0x96f4),right=PTR(0x96fa)-PTR(0x96f8);
    U k,cmd;
    for(;;) {
        wipe();
        label(0,0,"PlusSix");
        label(52,0,MODE==2?"Approx":MODE?"Exact":"Auto");
        if(left+right>MAXLINE) {
            label(0,23,"Over 128 bytes");
            key(); return 1;
        }
        if(!left && !right) {
            label(0,17,"Y=   Recall curve");
            label(0,27,"MODE   Cycle mode");
            label(0,37,"CLEAR   Return");
        } else {
            label(0,12,"MATH   Algebra");
            label(0,22,"VARS   Calculus");
            label(0,32,"Y=     Graph");
            label(0,42,"ZOOM   Advanced");
            label(0,54,"MODE   Cycle mode");
        }
        k=key();
        if(k==0x45) { MODE=j->mode=(MODE+1)%3; continue; }
        if(k==9 || k==0x40 || k==4) return 1;
        if(!left && !right) {
            if(k==0x49) { recallY(); if(desk->edit.n) replaceLine(); }
            return 1;
        }
        if(k==5) return 5;
        cmd=k==0x2e?advancedMenu():k==0x49?graphMenu():k==0x35?calcMenu():k==0x32?choose():255;
        if(cmd==255) continue;
        j->pending=cmd+1;
        return 5;
    }
}
static void stoAns(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x4abf
        pop ix
        ret
    __endasm;
}
static U scalar(void) {
    U i,*w;
    for(i=0;i<desk->edit.n;i++) {
        U c=desk->edit.t[i];
        if((c<'0'||c>'9') && c!=0xb0 && c!=0x83 && c!=0x3a) return FORMAL;
    }
    w=reserve(1692);
    if(!w) return 0;
    w[0]=1; w[1]=desk->edit.n; *(U **)(w+2)=desk->edit.t;
    if(compute(w) && w[4]) {
        desk->split=w[15];
        for(i=0;i<9;i++) desk->equation[i]=w[i+5];
        release(1692);
        for(i=0;i<9;i++) OP[i]=desk->equation[i];
        stoAns();
        return NUMBER;
    }
    release(1692);
    return FORMAL;
}
/* A bare symbolic answer is a value, even when the polynomial parser
 * cannot operate on its radicals, integration constants or functions. */
static U echoValue(U *p) {
    U i,n=0;
    for(i=0;i<*p;i++) {
        U c=p[i+2];
        const char *str=word(c);
        if(c==0xbc) str="\x10(";
        if(str) {
            while(*str) {
                if(n>=105) return 0;
                desk->answer[n++]=*str++;
            }
        } else {
            if(n>=105) return 0;
            desk->answer[n++]=character(c);
        }
    }
    desk->length=n;
    return 1;
}
static U bind(Journal *j,U name) {
    U i,n=desk->edit.n,*real;
    Record *r;
    unbind(j,name);
    if(j->used+n+12>LIMIT_BYTES || !insert(BINDINGS(j),n+12)) return 0;
    SIZE(j)+=n+12; j->used+=n+12;
    r=(Record*)BINDINGS(j);
    r->kind=128|name; r->in=0; r->out=n;
    real=readReal(name);
    if(!real) { unbind(j,name); return 0; }
    for(i=0;i<n;i++) VALUE(r)[i]=desk->edit.t[i];
    for(i=0;i<9;i++) VALUE(r)[n+i]=real[i];
    return 1;
}
static U action(Journal *j) {
    U i,ok=0,kind=MESSAGE,*p;
    Record *r;
    desk->command=j->handled==27?0:j->handled-1;
    desk->book.fn.n=j->fnLength;
    for(i=0;i<j->fnLength;i++) desk->book.fn.t[i]=FUNCTION(j)[i];
    if(j->handled==28 && j->prepared) ok=echoValue(END(j));
    else if(j->handled && j->handled<=27) {
        p=j->prepared?END(j):submission();
        if(p && !p[1] && *p && *p<=CAP) {
            desk->edit.n=*p;
            for(i=0;i<*p;i++) desk->edit.t[i]=p[i+2];
            ok=numeric();
        }
    }
    if(ok && desk->length) {
        if(toLine()) kind=scalar();
    } else {
        static const char msg[]="Unevaluated";
        desk->length=sizeof(msg)-1; desk->split=0;
        for(i=0;i<desk->length;i++) desk->answer[i]=msg[i];
    }
    j=journal();
    if(!j) return 1;
    if(!kind) { j->handled=0; return 1; }
    if(ok && desk->command==5) {
        U n=desk->book.fn.n,old=j->fnLength;
        if(n>old && (!insert(FUNCTION(j),n-old))) {
            j->handled=0; return 1;
        }
        if(n<old) erase(FUNCTION(j),old-n);
        SIZE(j)=SIZE(j)+n-old;
        j->used=j->used+n-old;
        j->fnLength=n;
        for(i=0;i<j->fnLength;i++) FUNCTION(j)[i]=desk->book.fn.t[i];
    }
    if(j->destination) {
        if(kind==MESSAGE) unbind(j,j->destination);
        else if(!bind(j,j->destination)) { j->handled=0; return 1; }
        j->destination=0;
    }
    if(kind!=MESSAGE) {
        r=append(j,kind,j->original,desk->edit.n);
        if(!r) kind=MESSAGE;
        if(r) {
            for(i=0;i<desk->edit.n;i++) VALUE(r)[i]=desk->edit.t[i];
            if(kind==NUMBER) for(i=0;i<9;i++) j->fingerprint[i]=desk->equation[i];
        }
    }
    /* Event 0 consumes this transient reply and releases the tail. */
    j->prepared=desk->command; /* operation label until event 0 */
    j->handled=kind;
    if(!scratch(j,desk->length+2)) { j->handled=0; return 1; }
    p=END(j); p[0]=desk->length; p[1]=desk->split;
    for(i=0;i<desk->length;i++) p[2+i]=desk->answer[i];
    return 1;
}
static U home(void) {
    Journal *j=journal();
    U result=1;
    if(!j) return 0;
    desk->book.mode=MODE;
    if(REQUEST==2) return action(j);
    j->pending=0;
    if((unsigned)(PTR(0x96f8)-PTR(0x96f6))>=1792) {
        desk->snap=PTR(0x96f6)+128;
        savePixels(desk->snap);
    }
    if(REQUEST==3) browse(j);
    else result=editHome(j);
    restoreScreen();
    return result;
}
