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
        ld a,e
        cp #0xbb
        jr nz,put_single
        ld d,a
        inc hl
        ld e,(hl)
        dec b
put_single:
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
#include "scroll.h"
static U browse(Journal *j) {
    U age=1,result=0,i,k;
    if(!j->count) return 1;
    for(;;) {
        Record *r=record(j,age);
        if(!r || !r->in) return 1;
        desk->age=age;
        if(!desk->frame && (r->in>15 || r->out>15 || desk->pan) &&
           (unsigned)(PTR(0x96f8)-PTR(0x96f6))>=2560) {
            desk->frame=desk->snap+768;
            for(i=0;i<96;i++) desk->frame[672+i]=desk->snap[672+i];
        }
        if(desk->frame) viewport(j,r);
        else drawHistory(j,r);
        k=key();
        if(k>=0x2c && k<=0x49) return k;
        if(k==9 || (k==4 && age==1)) return 1;
        if(k==5) {
            U *src=result?VALUE(r):r->t;
            desk->edit.n=result?r->out:r->in;
            for(i=0;i<desk->edit.n;i++) {
                if(src[i]==0xbb && i+1<desk->edit.n && src[i+1]>=0xdb && src[i+1]<=0xf4) {
                    desk->edit.t[i]=0xbb; ++i;
                } else if(!supported(src[i]) && src[i]!=0x6a) break;
                desk->edit.t[i]=src[i];
            }
            if(!i || i!=desk->edit.n) { desk->status=1; continue; }
            replaceLine();
            return 1;
        }
        if(k==0x80 || k==0x81) {
            desk->pan=1;
            if(k==0x80 && age<j->count) {
                desk->fine+=4;
                if(desk->fine>=pairHeight(r)) {
                    desk->fine-=pairHeight(r);
                    ++age;
                }
            } else if(k==0x81) {
                if(desk->fine<4 && age>1) {
                    Record *next=record(j,--age);
                    if(!next) return 1;
                    desk->fine+=pairHeight(next);
                }
                if(desk->fine>=4) desk->fine-=4;
                else desk->fine=0;
            }
            continue;
        }
        if(k==1 && desk->xoff<desk->wide) {
            desk->xoff+=8;
            continue;
        }
        if(k==2 && desk->xoff) {
            desk->xoff=desk->xoff>8?desk->xoff-8:0;
            continue;
        }
        if(k==3 && age<j->count) ++age;
        if(k==4 && age>1) --age;
        if(k==1 || k==2) result=(k==1);
        if(k==0x5a) { result=!result; desk->pan=1; }
        desk->argument=result;
        desk->xoff=desk->fine=0;
        desk->status=0;
    }
}
/* Recall is an editor action. Every mathematical item inserts a
 * token in the key hook and waits for a physical ENTER. */
static U editHome(void) {
    *(volatile U*)0x9bc3=0;
    desk->returned=1;
    recallY(0);
    if(desk->edit.n) replaceLine();
    else redraw();
    return 1;
}
static U home(void) {
    Journal *j=journal();
    U run,exitKey;
    if(REQUEST==8) {
        U choice=*(volatile U*)0x9b8b;
        *(volatile U*)0x9b8b=0;
        if(!j || choice<16 || choice>73) return 0;
        recallY(0x8e+(choice&15));
        if(!desk->edit.n) return 0;
        desk->returned=1;
        replaceLine();
        choice>>=4;
        j->pending=choice==2?8:choice==3?3:choice==4?15:0;
        return j->pending?5:1;
    }
    if(!j) {
        if(REQUEST==4) { *(volatile U*)0x9bc3=0; return 1; }
        return 0;
    }
    desk->book.mode=MODE;

    j->pending=0;
    if(REQUEST==4) return editHome();
    if(!j->count) return 1;
    if((unsigned)(PTR(0x96f8)-PTR(0x96f6))>=1792) {
        desk->snap=PTR(0x96f6)+128;
        savePixels(desk->snap);
    }
    run=*(volatile U*)0x8a02 & 1;
    *(volatile U*)0x8a02 &= 0xfe;
    exitKey=browse(j);
    if(run) *(volatile U*)0x8a02 |= 1;
    restoreScreen();
    return exitKey;
}
