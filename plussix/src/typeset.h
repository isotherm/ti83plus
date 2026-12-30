/* Layout in pixels on the TI LCD. All coordinates are measured before
 * painting. A result wider than the display keeps the wrapped OS text. */
#define CUR (*(volatile U*)0x844b)
static void ink(unsigned from,unsigned to) __naked {
    from;to;
    __asm
        push ix
        rst 0x28
        .dw 0x4d62
        pop ix
        ret
    __endasm;
}
static void blank(unsigned from,unsigned to) __naked {
    from;to;
    __asm
        push ix
        rst 0x28
        .dw 0x4d5c
        pop ix
        ret
    __endasm;
}
static void nextRow(void) __naked {
    __asm
        push ix
        rst 0x28
        .dw 0x452e
        pop ix
        ret
    __endasm;
}
static void rule(U x,U y,U width) {
    unsigned a=((unsigned)y<<8)+x;
    if(width && x+width<=96) ink(a,a+width-1);
}
static const char *word(U t) {
    switch(t) {
    case 0xc2:return "sin(";
    case 0xc4:return "cos(";
    case 0xc7:return "atan(";
    case 0xbe:return "ln(";
    case 0x72:return "Ans";
    default:return 0;
    }
}
/* y=0 is a measuring pass. Draw radical roofs across the radicand,
 * and move a complete literal exponent above its base. */
static U span(U *s,U n,U x,U y) {
    U i,origin=x,up=0,roots=0,depth=0,start[3],level[3],roof[3];
    for(i=0;i<n;i++) {
        U c=s[i];
        const char *name=word(c);
        if(c==0xf0 && i+1<n && s[i+1]>='0' && s[i+1]<='9') { up=1; continue; }
        if(c<'0'||c>'9') up=0;
        if(c==13) up=1;
        if(c==0xbc) {
            U j=i+1,h=1,d=1;
            if(roots==3) return 96;
            /* Reserve two pixels per nested bar and clear superscripts. */
            while(j<n && d) {
                U t=s[j++];
                if(t==0xbc || t==16 || word(t)) ++d;
                if(t==17) --d;
                if(t==0xbc && h<5) h+=2;
                if(t==13 || t==0xf0) h=7;
            }
            if(y) {
                if(h>y) h=1;
                rule(x,y+3,2);
                rule(x+1,y+4,2);
                ink(((unsigned)(y-h)<<8)+x+3,((unsigned)(y+4)<<8)+x+3);
                rule(x+2,y+5,2);
            }
            roof[roots]=y-h; start[roots]=x+3; level[roots++]=++depth;
            x+=5;
            continue;
        } else if(c==16 || word(c)) ++depth;
        else if(c==17 && depth) {
            if(roots && depth==level[roots-1]) {
                --depth; --roots;
                if(y) rule(start[roots],roof[roots],x-start[roots]);
                continue;
            }
            --depth;
        }
        if(c==0x70 || c==0x71) ++x;
        if(y) at(x,up?y-5:y);
        if(name) {
            while(*name) {
                if(y) put(*name);
                x+=pixels(*name++);
            }
        } else {
            c=character(c);
            if(y) put(c);
            x+=pixels(c);
        }
        if(x>94) return 96;
        if(s[i]==13) up=0;
    }
    while(y && roots) { --roots; rule(start[roots],roof[roots],x-start[roots]); }
    return x-origin;
}
/* A top-level sum is a sequence of terms. Each term can carry its own
 * fraction. Parentheses and function arguments protect internal signs. */
static U formula(U *s,U n,U x,U y) {
    U i=0,a,b,depth,top,bottom,w,origin=x;
    while(i<n) {
        a=i; depth=b=0;
        do {
            U t=s[i];
            if(t==16 || t==0xbc || word(t)) ++depth;
            if(t==17 && depth) --depth;
            if(!depth && t==0x83) { if(b) return 96; b=i; }
            ++i;
        } while(i<n && (depth || (s[i]!=0x70 && s[i]!=0x71)));
        if(!b || b+1==i) {
            w=span(s+a,i-a,x,y);
            if(x+w>94) return 96;
            x+=w;
        } else {
            if(s[a]==0x70 || s[a]==0x71) {
                x+=span(s+a,1,x,y); ++a;
            }
            top=span(s+a,b-a,0,0);
            bottom=span(s+b+1,i-b-1,0,0);
            w=(top>bottom?top:bottom)+2;
            if(x+w>94) return 96;
            if(y) {
                span(s+a,b-a,x+(w-top)/2,y-5);
                rule(x,y+2,w);
                span(s+b+1,i-b-1,x+(w-bottom)/2,y+4);
            }
            x+=w;
        }
    }
    return x-origin;
}
static U hasRoot(Record *r) {
    U i;
    for(i=0;i<r->in;i++) if(r->t[i]==0xbc) return 1;
    return 0;
}
/* Augment the completed input on the LCD only. ENTRY remains the
 * exact flat token sequence the user typed. */
static void operation(Record *r,U cmd,U rows) {
    U i=0,w,y;
    if(!r->in || r->in>12 || CUR<=rows) return;
    if(cmd!=8 && cmd!=11 && !hasRoot(r)) return;
    while(i<r->in && r->t[i]!=0x2b) ++i;
    w=span(r->t,i,0,0);
    if(w>(cmd==11?44:cmd==8?73:92)) return;
    y=(CUR-rows-1)*8;
    if(cmd!=11) {
        U x;
        if(i!=r->in) return;
        /* Reserve two rows for a roof or a tall integral. */
        nextRow();
        y=(CUR-rows-2)*8;
        blank((unsigned)y<<8,((unsigned)(y+15)<<8)+95);
        if(cmd!=8) { span(r->t,i,1,y+7); return; }
        rule(4,y+1,3); rule(3,y+2,2);
        ink(((unsigned)(y+3)<<8)+3,((unsigned)(y+11)<<8)+3);
        rule(2,y+12,2); rule(0,y+13,3);
        x=9+span(r->t,i,9,y+7);
        label(x+3,y+7,"dX");
    } else if(i+1<r->in) {
        U x;
        if(!y) {
            U k;
            for(k=0;k<i;k++) if(r->t[k]==13 || r->t[k]==0xf0) return;
        }
        blank((unsigned)y<<8,((unsigned)(y+7)<<8)+95);
        label(0,y+1,"taylor(");
        x=COL; x+=span(r->t,i,x,y+1);
        x+=span(r->t+i,r->in-i,x,y+1);
        at(x,y+1); put(')');
    }
}
static void pretty(void) {
    Journal *j=journal();
    Record *r;
    U *s,i,w,rows,need=2,shape=0;
    if(!j || (j->handled!=FORMAL && j->handled!=NUMBER) ||
       !(r=record(j,1)) || r->kind!=j->handled) return;
    if(hasRoot(r) || j->prepared==8) shape=1;
    if(!shape && j->handled==NUMBER) return;
    s=VALUE(r);
    for(i=0;i<r->out;i++) {
        if(s[i]==0x83) { need=3; shape=1; }
        if(s[i]==0xf0 || s[i]==0xbc) shape=1;
    }
    if(!(w=formula(s,r->out,0,0)) || w>93) return;
    rows=END(j)[1]?3:(END(j)[0]+14)/15;
    if(rows>3) return;
    if(!shape) { operation(r,j->prepared,rows); return; }
    while(rows<need) { nextRow(); ++rows; }
    if(CUR<rows) return;
    operation(r,j->prepared,rows);
    blank((unsigned)(CUR-rows)<<11,((unsigned)(CUR*8-1)<<8)+95);
    formula(s,r->out,93-w,CUR*8-(rows==3?13:9));
}

/* TI restores the character shadow after leaving MODE. Reconnect visible
 * fraction bars whose shadow consists of a right-aligned dash run. */
static void restoreRules(void) {
    U row,col,*p;
    for(row=1;row<7;row++) {
        p=(U*)0x8508+16*row;
        if(p[14]!='-' || p[15]!=' ') continue;
        col=15;
        while(col && p[col-1]=='-') --col;
        if(col && p[col-1]!=' ') continue;
        rule(col*6,row*8+3,(15-col)*6);
    }
}
