// Isolated smoke tests against the calculator's own Classic and MathPrint RAM.
// No routine may alter the OS image used by the next test.
#define main stock_main
#include "trace.c"
#undef main
static byte rom[1048576],snap[131072],before[131072];
static void setup(unsigned id,unsigned arg) {
    memcpy(c->mem,rom,sizeof rom);
    tilem_calc_reset(c);
    c->hw.z80_out(c,4,6); c->hw.z80_out(c,6,1); c->hw.z80_out(c,7,0x81);
    memcpy(c->ram,snap,sizeof snap);
    c->z80.r.im=1;
    c->hw.z80_out(c,3,0);
    R(pc)=0x9d8a; R(sp)=0xff00; R(iy)=0x89f0;
    R(hl)=0xa000; R(de)=0xa100; R(ix)=0xa200; R(bc)=3;
    R(af)=arg<<8;
    M(0x9d8a)=0xef;M(0x9d8b)=id;M(0x9d8c)=id>>8;
}
static void report(unsigned k,unsigned arg){
    memcpy(before,c->ram,sizeof before);
    unsigned instructions=0,elapsed=0;
    printf("%04X %02X",k,arg);
    while(R(pc)!=0x9d8d && instructions<400000 && !c->z80.halted) {
        unsigned pc=R(pc),page=c->hw.mem_ltop(c,pc)>>14;
        if(instructions && pc>=0x8000)break;
        if(pc==0x27f2 || pc==0x4f9 || pc==0x786) break;
        if(pc<32768 && page<64 && targets[page][pc] && elapsed++<15)
            printf(" %04X",targets[page][pc]);
        tilem_z80_run(c,1,NULL);
        instructions++;
    }
    printf(" | %04X %04X %04X %04X %04X %04X %04X %d |",R(pc),R(sp),R(af),R(bc),R(de),R(hl),R(ix),instructions);
    if(k==0x53ec){
        assert(R(pc)==0x9d8d && R(sp)==0xff00 && !(M(0x89fc)&0x80));
        assert(getword(0x844b)==0x0401 && (M(0x89f1)&4) && getword(0x96f8)==0xfcb5);
    }
    if(k==0x52de){
        assert(R(pc)==0x9d8d && R(sp)==0xff00);
        for(int i=0;i<3;i++)assert(!M(0x92ca+i*17) && M(0x92cf+i*17)==1 && M(0x92d4+i*17)==0x31);
        assert(getword(0x8da7)==0x577e && !getword(0x8e29) && M(0x8a34)&32);
        assert(M(0x92b5)==0 && M(0x92be)==0x10);
    }
    int count=0;
    for(unsigned a=0x8000;a<0xfe00;a++){
        unsigned offset=(a-0x8000)^16384;
        if(before[offset]!=c->ram[offset] && ++count<25)
            printf(" %04X:%02X",a,c->ram[offset]);
    }
    printf(" | %d\n",count);
}
#include "editor.h"
#include "numeric.h"
#include "display.h"
#include "lists.h"
#include "plots.h"
#include "scroll.h"
#include "focused.h"
#include "state.h"
#include "layout.h"
#include "menu_query.h"
#include "archive.h"
int main(int argc,char **argv) {
    assert(argc==3);
    c=tilem_calc_new('4');
    FILE *f=fopen(".cache/84/os.bin","rb");
    assert(f && fread(rom,1,sizeof rom,f)==sizeof rom);fclose(f);
    f=fopen(argv[1],"rb");
    assert(f && fread(snap,1,sizeof snap,f)==sizeof snap);fclose(f);
    for(unsigned k=0x4000;k<=0x5449;k+=3){
        byte *d=rom+58*16384+k;
        targets[d[2]&63][d[0]+256*d[1]]=k;
    }
    setup(0x476e,1);
    unsigned limit=1500000;
    while(--limit && R(pc)!=0x9d8d)tilem_z80_run(c,1,NULL);
    assert(limit && R(sp)==0xff00 && !(M(0x89f1)&4));
    memcpy(snap,c->ram,sizeof snap);
    scroll();
    focused();
    states();
    layout();
    matrix();
    plots();
    editor();
    numeric();
    display();
    lists();
    f=fopen(argv[2],"wb");assert(f && fwrite(snap,1,sizeof snap,f)==sizeof snap);fclose(f);
    unsigned id,arg;
    while(scanf("%x%x",&id,&arg)==2) {
        setup(id,arg);
        if(id==0x5266)R(bc)=0x2a03;  /* Begin above the first application page. */
        fprintf(stderr,"@%04X %02X\n",id,arg);
        report(id,arg);
    }
    menu_query();
    program();
    menu_return();
    archive_roundtrips();
    tilem_calc_free(c);
}
