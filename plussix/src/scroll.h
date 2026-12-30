/* Coordinates are relative to a common horizontal axis. The editor
 * stays in the last eight scanlines, outside the clipped frame. */
static void showFrame(U *p) __naked {
    p;
    __asm
        push ix
        ld bc,#0x3800
        rst 0x28
        .dw 0x4870
        pop ix
        ret
    __endasm;
}
static U stacked(U *s,U n) {
    U i,d=0;
    for(i=0;i<n;i++) {
        U t=s[i];
        if(t==0xbb && i+1<n) { if(!lowerLetter(s[++i])) ++d; }
        else if(t==16 || t==0xbc || (t!=0x72 && word(t))) ++d;
        else if(t==17 && d) --d;
        else if(!d && t==0x83) return 1;
    }
    return 0;
}
static U shape(Record *r,U result,U *axis) {
    U *s=result?VALUE(r):r->t,n=result?r->out:r->in;
    U up=lift(s,n),lo,hi,end;
    if(!result) {
        if(derivativeInput(r)) { *axis=7; return 15; }
        if(limits(r,&lo,&hi,&end)) { *axis=10; return 21; }
        if(r->kind==INTEGRAL) { *axis=up>2?up+3:5; return *axis+5; }
    }
    if(stacked(s,n)) {
        U bottom=0,top=0,i;
        for(i=0;i<n;i++) if(s[i]==0x83) {
            top=lift(s,i);
            bottom=lift(s+i+1,n-i-1);
            break;
        }
        *axis=7+top;
        return *axis+8+bottom;
    }
    *axis=3+up;
    return 7+up;
}
static U pairHeight(Record *r) {
    U a,h=shape(r,0,&a);
    return h+shape(r,1,&a);
}
static int integral(Record *r,U y) {
    U i,lo,hi,end,*s=r->t,v='X';
    int x=7;
    if(limits(r,&lo,&hi,&end)) {
        int a=span(s+hi,end-hi,5,y-7),b=span(s+lo,hi-lo-1,5,y+7);
        x+=a>b?a:b;
        i=lo-3;
    } else {
        for(i=2;i<r->in && s[i]!=0x2b;i++);
        if(i+1<r->in && letter(s[i+1])) v=s[i+1];
        end=r->in;
    }
    bar(3,y-1,2); bar(4,y,1); stem(2,y,y+5);
    bar(0,y+5,1); bar(0,y+6,2);
    if(i>2) x+=span(s+2,i-2,x,y);
    x+=2;
    x+=letterAt('d',x,y);
    x+=letterAt(v,x,y);
    if(end<r->in && end+1<r->in) x+=span(s+end+1,r->in-end-1,x+1,y)+1;
    return x;
}
static int derivative(Record *r,U y) {
    U v=r->t[r->in-2],d=pixels('d'),w=d+pixels(v)+1;
    int x=w+2;
    letterAt('d',(w-d+1)/2,y-4);
    bar(0,y+3,w);
    letterAt('d',1,y+4); letterAt(v,1+d,y+4);
    x+=letterAt('(',x,y);
    x+=span(r->t+2,r->in-5,x,y);
    return x+letterAt(')',x,y);
}
static int viewLine(Record *r,int top,U selected,U result) {
    U *s=result?VALUE(r):r->t,n=result?r->out:r->in,axis;
    U h=shape(r,result,&axis),y=16+axis-3;
    int w,i,end=top+h,saved=desk->xoff;
    if(end<=0 || top>=56) return end;
    if(!selected) desk->xoff=0;
    desk->yoff=top-16;
    if(!result && derivativeInput(r)) w=derivative(r,y);
    else if(!result && isCall(r) && (r->kind==INTEGRAL || (h==21 && (s[1]==0x6d || s[1]==0xe3)))) w=integral(r,y);
    else {
        w=result?formula(s,n,0,0):0;
        w=formula(s,n,result && w<94?95-w:1,y);
    }
    if(selected) {
        desk->wide=w>94?w-94:0;
        if(top<0) top=0;
        if(end>56) end=56;
        for(i=top*12;i<end*12;i++) desk->frame[i]^=255;
    }
    desk->xoff=saved;
    return top+h;
}
static void viewport(Journal *j,Record *sel) {
    U age=desk->age;
    int top=56-pairHeight(sel)+desk->fine;
    Record *r=sel;
    if(!desk->argument && top<0) top=0;
    zero(desk->frame,672);
    while(top>0 && age<j->count) {
        r=record(j,++age);
        if(!r) return;
        top-=pairHeight(r);
    }
    while(top<56 && r) {
        U selected=REQUEST==3 && age==desk->age;
        top=viewLine(r,top,selected && !desk->argument,0);
        top=viewLine(r,top,selected && desk->argument,1);
        if(!--age) break;
        r=record(j,age);
    }
    showFrame(desk->frame);
}

/* SaveDisp always reads 768 bytes. Move the surviving scanlines
 * inside that temporary frame without touching the live entry row. */
static void shiftFrame(U *frame,unsigned bytes) __naked {
    frame;bytes;
    __asm
        push hl
        add hl,de
        pop bc
        push hl
        ld hl,#672
        or a
        sbc hl,de
        push bc
        ld b,h
        ld c,l
        pop de
        pop hl
        ldir
        ret
    __endasm;
}
static void appendView(Record *r) {
    U h=pairHeight(r);
    int top=56-h;
    if(top>0) {
        savePixels(desk->frame);
        shiftFrame(desk->frame,12*h);
    } else top=0;
    zero(desk->frame+12*top,672-12*top);
    top=viewLine(r,top,0,0);
    viewLine(r,top,0,1);
    showFrame(desk->frame);
}
