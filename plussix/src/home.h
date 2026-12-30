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
static void replaceLine(void) __naked {
    __asm
        push ix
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
        else if(c!='X' && c!='Y' && c!='C' && (c<'0'||c>'9')) return 0;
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
        desk->cursor=desk->edit.n=r->in;
        for(i=0;i<r->in;i++) desk->edit.t[i]=r->t[i];
        desk->length=r->out; desk->split=0;
        for(i=0;i<r->out;i++) {
            U t=VALUE(r)[i];
            if(t==0x83) desk->split=i;
            desk->answer[i]=character(t);
        }
        desk->age=age;
        draw();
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
        if(k==0x5a && desk->length>30) {
            desk->pan+=15;
            if(desk->pan+15>=desk->length) desk->pan=0;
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
static U action(Journal *j) {
    U i,ok=0,kind=MESSAGE,*p;
    Record *r;
    desk->command=j->handled==27?0:j->handled-1;
    desk->book.fn.n=j->fnLength;
    for(i=0;i<j->fnLength;i++) desk->book.fn.t[i]=j->fn[i];
    if(j->handled && j->handled<=27) {
        p=j->prepared?END(j):submission();
        if(p && !p[1] && *p && *p<=CAP) {
            desk->edit.n=*p;
            for(i=0;i<*p;i++) desk->edit.t[i]=p[i+2];
            if(desk->command!=5 || *p<=40) ok=numeric();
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
    if(!j || !kind) return 1;
    if(ok && desk->command==5) {
        j->fnLength=desk->book.fn.n;
        for(i=0;i<j->fnLength;i++) j->fn[i]=desk->book.fn.t[i];
    }
    if(kind!=MESSAGE) {
        r=append(j,kind,j->original,desk->edit.n);
        if(r) {
            for(i=0;i<desk->edit.n;i++) VALUE(r)[i]=desk->edit.t[i];
            if(kind==NUMBER) for(i=0;i<9;i++) j->fingerprint[i]=desk->equation[i];
        }
    }
    /* Event 0 consumes this transient reply and releases the tail. */
    j->prepared=0;
    j->handled=1;
    if(!scratch(j,desk->length+2)) return 1;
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
    if(REQUEST==3) browse(j);
    else result=editHome(j);
    redraw();
    return result;
}
