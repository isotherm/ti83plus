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
        ld hl,#_activeDesk+295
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
static U loadLine(void) {
    U *p=PTR(0x96f4),*q=PTR(0x96f8),i=0;
    while(p<PTR(0x96f6)) {
        if(i==CAP || !supported(*p)) return 0;
        desk->edit.t[i++]=*p++;
    }
    desk->cursor=i;
    while(q<PTR(0x96fa)) {
        if(i==CAP || !supported(*q)) return 0;
        desk->edit.t[i++]=*q++;
    }
    desk->edit.n=i;
    return 1;
}
static U toLine(void) {
    U i,n=0,neg=1;
    if(!desk->length || desk->length>CAP) return 0;
    for(i=0;i<desk->length;i++) {
        U c=desk->answer[i];
        if(c=='-') c=neg?0xb0:0x71;
        else if(c=='+') c=0x70;
        else if(c=='*') c=0x82;
        else if(c=='/') c=0x83;
        else if(c=='^') c=0xf0;
        else if(c==0x10 && i+1<desk->length && desk->answer[i+1]=='(') {
            c=0xbc; ++i;
        }
        else if(c=='(') c=16;
        else if(c==')') c=17;
        else if(c=='.') c=0x3a;
        else if(c==0xc4) c=0xac;
        else if(c!='X' && c!='Y' && (c<'0'||c>'9')) return 0;
        desk->equation[n++]=c;
        neg=c==16 || c==0xf0 || c==0x83 || c==0x82;
    }
    desk->edit.n=n;
    for(i=0;i<n;i++) desk->edit.t[i]=desk->equation[i];
    return 1;
}
static void browse(Journal *j) {
    U age=0,result=0,i,k;
    if(!j->count) { wipe(); label(0,25,"History empty"); key(); return; }
    for(;;) {
        Record *r=j->history+(j->head+age)%KEEP;
        if(r->input.n>CAP || r->output.n>SHOW || r->split>=r->output.n) return;
        desk->cursor=desk->edit.n=r->input.n;
        for(i=0;i<desk->edit.n;i++) desk->edit.t[i]=r->input.t[i];
        desk->length=r->output.n; desk->split=r->split;
        for(i=0;i<desk->length;i++) desk->answer[i]=r->output.t[i];
        desk->age=age+1;
        draw();
        k=key();
        if(k==9 || k==0x40) return;
        if(k==5) {
            if(result && !toLine()) { desk->status=1; continue; }
            for(i=0;i<desk->edit.n;i++) if(!supported(desk->edit.t[i])) break;
            if(i!=desk->edit.n) { desk->status=1; continue; }
            if(desk->edit.n) replaceLine();
            return;
        }
        if(k==3 && age+1<j->count) ++age;
        if(k==4 && age) --age;
        if(k==1 || k==2) result=(k==1);
        desk->argument=result;
        desk->status=0;
        if(k==0x5a && desk->length>30) {
            desk->pan+=15;
            if(desk->pan+15>=desk->length) desk->pan=0;
        } else desk->pan=0;
    }
}
static U editHome(Journal *j) {
    U k,t,i,changed=0;
    if(!loadLine()) return 0;
    for(;;) {
        draw();
        k=key();
        if(k==9 || k==0x40) return 1;
        if(k==0x49 && !desk->edit.n) { recallY(); changed=1; continue; }
        if(k==0x45) {
            desk->book.mode=MODE=j->mode=(MODE+1)%3;
            continue;
        }
        if(k==1 && desk->cursor<desk->edit.n) ++desk->cursor;
        else if(k==2 && desk->cursor) --desk->cursor;
        else if((k==5 || k==0x2e || k==0x49 || k==0x32 || k==0x35 || k==4) && desk->edit.n) {
            if(k!=5 && k!=4) {
                U cmd=k==0x2e?advancedMenu():k==0x49?graphMenu():k==0x35?calcMenu():choose();
                if(cmd==255) continue;
                j->pending=cmd+1;
            }
            if(changed) replaceLine();
            return k==4?1:5;
        } else if(k==10 && desk->edit.n) {
            if(desk->cursor==desk->edit.n) --desk->cursor;
            --desk->edit.n;
            for(i=desk->cursor;i<desk->edit.n;i++) desk->edit.t[i]=desk->edit.t[i+1];
            changed=1;
        } else if((t=token(k)) && desk->edit.n<CAP) {
            for(i=desk->edit.n;i>desk->cursor;i--) desk->edit.t[i]=desk->edit.t[i-1];
            desk->edit.t[desk->cursor++]=t;
            ++desk->edit.n;
            changed=1;
        }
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
    if(!toLine()) return 1;
    for(i=0;i<desk->edit.n;i++) {
        U c=desk->edit.t[i];
        if((c<'0'||c>'9') && c!=0xb0 && c!=0x83) return 1;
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
        Journal *j=journal();
        if(j) {
            Hint *h=j->cache;
            h->name=0;
            for(i=0;i<9;i++) h->real[i]=desk->equation[i];
            h->exact.n=desk->length;
            for(i=0;i<desk->length;i++) h->exact.t[i]=desk->answer[i];
            h->name=0x72;
        }
    } else release(1692);
    return 1;
}
static U action(Journal *j) {
    U i,ok;
    Record *r;
    desk->command=j->handled-1;
    j->handled=0;
    if(!j->source.n || j->source.n>CAP || j->fn.n>CAP) return 0;
    desk->edit.n=j->source.n;
    for(i=0;i<desk->edit.n;i++) desk->edit.t[i]=j->source.t[i];
    desk->book.fn.n=j->fn.n;
    for(i=0;i<j->fn.n;i++) desk->book.fn.t[i]=j->fn.t[i];
    ok=numeric();
    if(ok && desk->length) {
        if(!scalar()) { j->handled=1; return 1; }
    }
    else {
        static const char msg[]="Unevaluated";
        desk->length=sizeof(msg)-1; desk->split=0;
        for(i=0;i<desk->length;i++) desk->answer[i]=msg[i];
    }
    j=journal(); /* Y export and StoAns can move RAM objects */
    if(!j) return 0;
    if(ok && desk->command==5) j->fn=j->source;
    j->t[0]=desk->length; j->t[1]=desk->split;
    for(i=0;i<desk->length;i++) j->t[2+i]=desk->answer[i];
    j->handled=1;
    if(desk->length<=SHOW) {
        j->head=j->head?j->head-1:KEEP-1;
        if(j->count<KEEP) ++j->count;
        r=j->history+j->head;
        r->input=j->source; r->output.n=desk->length;
        r->split=desk->split; r->command=desk->command+1;
        for(i=0;i<desk->length;i++) r->output.t[i]=desk->answer[i];
    }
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
