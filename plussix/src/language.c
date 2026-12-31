#include "desk.h"
__at (0x98a0) Desk activeDesk;
#include "journal.h"
#include "journal.c"
#define REQUEST (*(volatile U *)0x989e)
static U symbolic(void *scratch) __naked {
    scratch;
    __asm
        ex de,hl
        ld a,#2
        jp 0x9872
    __endasm;
}
static U differentiate(void *scratch) __naked {
    scratch;
    __asm
        ex de,hl
        ld a,#5
        jp 0x9872
    __endasm;
}
static U extended(void *scratch) __naked {
    scratch;
    __asm
        ex de,hl
        ld a,#3
        jp 0x9872
    __endasm;
}
static U advancedBank(void *scratch) __naked {
    scratch;
    __asm
        ex de,hl
        ld a,#6
        jp 0x9872
    __endasm;
}
static U *reserve(unsigned size) __naked {
    size;
    __asm
        push ix
        push hl
        rst 0x28
        .dw 0x42e5
        pop de
        ld bc,#512
        or a
        sbc hl,bc
        jr nc,check_size
        ld hl,#0
check_size:
        or a
        sbc hl,de
        jr nc,available_space
        ld de,#0
        jr not_enough
available_space:
        ld hl,(0x9824)
        push hl
        ex de,hl
        rst 0x28
        .dw 0x43a8
        pop de
not_enough:
        pop ix
        ret
    __endasm;
}
static void release(unsigned size) __naked {
    size;
    __asm
        push ix
        ex de,hl
        rst 0x28
        .dw 0x43a2
        pop ix
        ret
    __endasm;
}
static U compute(U *w) __naked {
    w;
    __asm
        ex de,hl
        xor a
        jp 0x9872
    __endasm;
}
#include "export.h"
static U numeric(void) {
    U *w,ok=0,i;
    unsigned size=desk->command?360:1692;
    for(i=0;i<desk->edit.n;i++) {
        U t=desk->edit.t[i];
        if((desk->command>=13 && desk->command<=16) || desk->command>=24) {
            U mode=*(volatile U*)0x89f2;
            if((t==0x5b && (mode&32)) || (t=='T' && (mode&64))) desk->edit.t[i]='X';
        }
        if(t=='X' || t=='Y' || t==0xbc) size=360;
    }
    desk->size=0;
    w=reserve(size);
    if (!w) return 0;
    w[0]=desk->book.mode; w[1]=desk->edit.n;
    *(U **)(w+2)=desk->edit.t;
    if(size==1692) ok=compute(w);
    if (ok) {
        desk->length=w[14]; desk->split=w[15];
        for (i=0;i<desk->length;i++) desk->answer[i]=w[16+i];
    }
    if(desk->command>=18 && desk->command<=23) ok=advancedBank(w);
    else if(!ok) ok=(desk->command>=7 && desk->command<=12)?differentiate(w):symbolic(w);
    if(!ok && desk->command==14) {
        desk->command=7;
        ok=differentiate(w);
        desk->command=14;
    }
    if(!ok && desk->command==8) ok=advancedBank(w);
    release(size);
    if(!ok && (desk->command<=8 || desk->command==12)) {
        w=reserve(1692);
        if(!w) return 0;
        ok=extended(w);
        release(1692);
    }
    if(ok && ((desk->command>=13 && desk->command<=16) || desk->command>=24)) ok=exportGraph();
    return ok;
}
#include "glyphs.h"
#ifdef NATIVE_MP
#include "mp_input.h"
static U printMode(void) __naked {
    __asm
        ld a,0x44(iy)
        and #0x20
        ret
    __endasm;
}
#endif
#include "prepare.h"
static U toLine(void) {
    U i,n=0,neg=1;
    if(!desk->length || desk->length>CAP) return 0;
    for(i=desk->command==5?5:0;i<desk->length;i++) {
        U c=desk->answer[i];
        if(c=='-') c=neg?0xb0:0x71;
        else if((desk->command==2 || desk->command==27 || (desk->command>=18 && desk->command<=23)) && (c=='=' || c==',')) {
            c=c=='='?0x6a:0x2b;
        }
        else if(c==' ' && desk->command==20) continue;
        else if(c=='[') c=6;
        else if(c==']') c=7;
        else if(c=='i') c=0x2c;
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
        else if(c=='e' && i+2<desk->length && desk->answer[i+1]=='^' && desk->answer[i+2]=='(') { c=0xbf; i+=2; }
        else if(c=='l' && i+2<desk->length && desk->answer[i+2]=='(') { c=0xbe; i+=2; }
        else if(c=='a' && i+3<desk->length && desk->answer[i+1]=='b' && desk->answer[i+3]=='(') { c=0xb2; i+=3; }
        else if(c=='a' && i+4<desk->length && desk->answer[i+4]=='(') { c=0xc7; i+=4; }
        else if(c=='(') c=16;
        else if(c==')') c=17;
        else if(c=='.') c=0x3a;
        else if(c==0xc4) c=0xac;
        else if((c<'A'||c>'Z') && (c<'0'||c>'9')) return 0;
        desk->equation[n++]=c;
        neg=c==6 || c==0x2b || c==0x6a || c==16 || c==0xf0 || c==0x83 || c==0x82;
    }
    desk->edit.n=n;
    for(i=0;i<n;i++) desk->edit.t[i]=desk->equation[i];
    return 1;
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
        /* A decimal slope is already formatted. The scalar evaluator
         * reduces decimals to fractions internally for native Ans. */
        desk->split=desk->command==17?0:w[15];
        for(i=0;i<9;i++) desk->equation[i]=w[i+5];
        release(1692);
        for(i=0;i<9;i++) OP[i]=desk->equation[i];
        if(REQUEST!=9) stoAns();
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
#include "calls.h"
static U action(Journal *j) {
    U i,ok=0,kind=MESSAGE,*p;
    Record *r;
    desk->command=j->handled==27?0:j->handled-1;
    desk->book.fn.n=j->fnLength;
    for(i=0;i<j->fnLength;i++) desk->book.fn.t[i]=FUNCTION(j)[i];
    if(j->handled==30) { p=j->prepared?END(j):submission(); if(p) ok=calls(p); }
    else if(j->handled==28 && j->prepared) ok=echoValue(END(j));
    else if(j->handled && j->handled<=27) {
        p=j->prepared?END(j):submission();
        if(p && !p[1] && *p && *p<=CAP) {
            desk->edit.n=*p;
            for(i=0;i<*p;i++) desk->edit.t[i]=p[i+2];
            ok=numeric();
        }
    }
    if(ok && desk->length) {
        if(toLine()) kind=desk->edit.n>1 && desk->edit.t[1]==0x6a?SOLUTION:scalar();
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
        U tag=kind;
        if(kind==FORMAL && desk->command==8) tag=INTEGRAL;
        if(kind==FORMAL && desk->command==11) tag=TAYLOR;
        r=append(j,tag,j->original,desk->edit.n,desk->length+2);
        if(!r) kind=MESSAGE;
        if(r) {
            for(i=0;i<desk->edit.n;i++) VALUE(r)[i]=desk->edit.t[i];
            if(kind==FORMAL || kind==SOLUTION) {
                j->fingerprint[0]=255;
#ifdef NATIVE_MP
                j->fingerprint[1]=printMode();
#endif
            }
            if(kind==NUMBER) for(i=0;i<9;i++) j->fingerprint[i]=desk->equation[i];
        }
    }
#ifndef NATIVE_MP
    else {
        /* Read-only feedback belongs beside its input. Unevaluated
         * needs only its tag. Preserve other notices as TI tokens. */
        U n=0;
        if(ok) for(i=0;i<desk->length;i++) {
            U c=desk->answer[i];
            if(n>=MAXLINE-1) { n=0; break; }
            if(c>='a' && c<='z') {
                desk->edit.t[n++]=0xbb;
                c+=0xb0-'a'+(c>='l');
            } else if(c=='=') c=0x6a;
            else if(c==',') c=0x2b;
            else if(c=='+') c=0x70;
            else if(c=='(') c=16;
            else if(c==')') c=17;
            else if(c=='[') c=6;
            else if(c==']') c=7;
            else if(c==' ') c=0x29;
            else c=token(c);
            desk->edit.t[n++]=c;
        }
        r=append(j,MESSAGE,j->original,n,desk->length+2);
        if(r) for(i=0;i<n;i++) VALUE(r)[i]=desk->edit.t[i];
    }
#endif
    /* Event 0 consumes this transient reply and releases the tail. */
    j->prepared=desk->command; /* operation label until event 0 */
    j->handled=kind;
    if(kind==MESSAGE && !scratch(j,desk->length+2)) { j->handled=0; return 1; }
#ifdef NATIVE_MP
    /* Reuse the exact tokens already produced for the journal. */
    if(kind!=MESSAGE) {
        p=END(j); p[0]=desk->edit.n; p[1]=255;
        for(i=0;i<desk->edit.n;i++) p[2+i]=desk->edit.t[i];
        return 1;
    }
#endif
    p=END(j); p[0]=desk->length; p[1]=desk->split;
    for(i=0;i<desk->length;i++) p[2+i]=desk->answer[i];
    return 1;
}

/* Programs pass the formula as a TI token string. Leave assignment of
 * Ans to TI. A formal result is a native temporary string, not a VAT
 * binding or a side effect on Home history. */
static U *tempString(unsigned n) __naked {
    n;
    __asm
        push ix
        rst 0x28
        .dw 0x4324
        ; CreateTempString returns a VAT descriptor in OP1. Convert
        ; its name back to the parser operand form (type, $, lo, hi).
        ld hl,(0x847e)
        ld (0x8479),hl
        ld a,(0x8480)
        ld (0x847b),a
        xor a
        ld (0x847c),a
        pop ix
        ret
    __endasm;
}
static U basic(void) {
    U *p=*(U**)desk,i,n=*p,*q;
    desk->command=((U*)desk)[2];
    desk->book.mode=1;
    desk->edit.n=n;
    if(!p[1] && n && n<=CAP) {
        for(i=0;i<n;i++) desk->edit.t[i]=p[i+2];
        if(normalize() && numeric() && toLine()) {
            if(scalar()==NUMBER) return 1;
            n=desk->edit.n;
            q=tempString(n);
            for(i=0;i<n;i++) q[i+2]=desk->edit.t[i];
            return 1;
        }
    }
    q=tempString(1); q[2]=0xaf;
    return 1;
}
U entry(void) {
    Journal *j;
    /* The temporary gate holds the argument and result during this call. */
#ifdef NATIVE_MP
    U **arg=(U**)0x9896; /* past the five-page dispatcher's longer gate */
#else
    U **arg=(U**)0x9890;
#endif
    switch(REQUEST) {
#ifdef NATIVE_MP
    case 18:
        /* A mode change resets TI history, even across two switches
         * with no ENTER. Drop only the bare formal Ans overlay. */
        j=journal();
        if(j && j->fingerprint[0]==255 && j->fingerprint[1]!=printMode())
            j->fingerprint[0]=254;
        return 0;
#endif
    case 10: return initHome();
    case 11: saveMode(MODE); return 0;
    case 12: *arg=substitute(*arg); return 0;
    case 13: *arg=publish(*arg); return 0;
    case 14: *arg=answerPtr(); return 0;
    case 15: finishReply(); return 0;
    case 16: nativeHistory(); return 0;
    case 17: {
        U age=*(U*)0x989c;
        void **dest=(void**)0x989a;
        *dest=age?(void*)record(*dest,age):(void*)journal();
        return 0;
    }
    }
    if(REQUEST==9) return basic();
    if(REQUEST==5) {
#ifdef NATIVE_MP
        mpInput();
#endif
        return prepareLine();
    }
    j=journal();
    if(!j) return 0;
    desk->book.mode=MODE;
    return action(j);
}
