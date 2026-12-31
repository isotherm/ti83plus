// Monochrome TI-84 Plus only. Run the ROM dispatcher before inspecting any target.
#include <stdio.h>
#include <tilem.h>
#include <assert.h>
#include <stdlib.h>
#include <string.h>

static TilemCalc *c;
#define R(x) c->z80.r.x.w.l
#define M(x) c->mem[c->hw.mem_ltop(c,(x)&65535)]
static unsigned step,prev,prevpage;
static unsigned shared[0x50ec][3];
static unsigned short targets[64][32768];

static int watch(TilemCalc *calc,dword addr,void *data) {
    unsigned pc=R(pc),page=c->hw.mem_ltop(c,pc)>>14;
    unsigned k=(page<64 && pc<32768)?targets[page][pc]:0;
    static unsigned endpc,endsp,active;
    if(getenv("TI84_UI")){
        if(active && pc==endpc && R(sp)==endsp){
            fprintf(stderr,"result %04X %04X %04X %04X %02X%02X ",active,R(ix),R(bc),R(hl),M(0x844b),M(0x844c));
            for(int i=0;i<32;i++)fprintf(stderr,"%02X",M(0x8508+i));
            fprintf(stderr," ");for(int i=0;i<10;i++)fprintf(stderr,"%02X",M(R(hl)+i));
            fputc('\n',stderr);
            active=0;
        }
        if(k==0x474a || k==0x49f9){
            active=k;endpc=M(R(sp))+256*M(R(sp)+1);endsp=R(sp)+2;
            fprintf(stderr,"start %04X %u %02X:%04X %04X %04X %04X\n",k,step,prevpage,prev,R(ix),R(bc),endpc);
        }
    }
    if(page==0x34 && pc==0x43ca) {
        assert(M(0x8dc2)==M(0x8529) && M(0x8dc3)==M(0x852a));
        fprintf(stderr,"field %u %02X %02X%02X\n",step,R(af)>>8,M(0x852a),M(0x8529));
    }
    if(k==0x53c8 || k==0x537d || k==0x543d || (page==0x37 && pc==0x7164)) {
        unsigned ptr=k==0x537d?M(0x847b)+256*M(0x847c):R(hl);
        fprintf(stderr,"@ %u %02X:%04X AF=%04X BC=%04X HL=%04X pen=%u,%u OP1=%02X%02X%02X%02X%02X src=%04X ",
                step,page,pc,R(af),R(bc),R(hl),M(0x86d7),M(0x86d8),M(0x8478),M(0x8479),M(0x847a),M(0x847b),M(0x847c),ptr);
        for(int i=0;i<12;i++) fprintf(stderr,"%02X",M(ptr+i));
        fputc('\n',stderr);
    }
    if(k && k<=0x50e9) {
        unsigned route=prevpage==0 && prev==0x2ab0?0:prevpage==0 && prev==0x2b59?1:2;
        shared[k][route]++;
    }
    if(k>0x50e9)
        printf("%04X %02X:%04X %02X:%04X %u %04X %04X %04X %04X %02X%02X %02X%02X %02X%02X%02X%02X\n",
               k,page,pc,prevpage,prev,step,R(af),R(bc),R(de),R(hl),M(0x8dc3),M(0x8dc2),M(0x852a),M(0x8529),
               M(0x8dfa),M(0x8dfb),M(0x8dfc),M(0x8dfd));
    prev=pc; prevpage=page;
    return 0;
}
static void run(unsigned us) { assert(!tilem_z80_run_time(c,us,NULL)); }
static void reach(unsigned pc) {
    int n=30000;
    while(R(pc)!=pc && --n) tilem_z80_run(c,1,NULL);
    if(!n) {fprintf(stderr,"wanted %04x stopped %04x\n",pc,R(pc));exit(3);}
}
static void dispatch(unsigned k) {
    tilem_calc_reset(c);
    c->hw.z80_out(c,4,6);
    c->hw.z80_out(c,6,1);
    c->hw.z80_out(c,7,0x81);
    memset(c->ram,0,c->hw.ramsize);
    R(pc)=0x9d95; R(sp)=0xff00; R(iy)=0x89f0;
    R(af)=0x42c4; R(bc)=0x1345; R(de)=0x6789; R(hl)=0xa000;
    M(0x9d95)=0xef; M(0x9d96)=k; M(0x9d97)=k>>8;
    reach(0x2ab0);
    tilem_z80_run(c,1,NULL);
    assert(R(af)==0x42c4 && R(hl)==0xa000);
}
#include "probes.h"
int main(int argc,char **argv) {
    c=tilem_calc_new('4');
    assert(c && fread(c->mem,1,c->hw.romsize,stdin)==c->hw.romsize);
    for(unsigned k=0x4000;k<=0x5449;k+=3) {
        byte *d=c->mem+58*16384+k;
        unsigned pc=d[0]+256*d[1], page=d[2]&63;
        assert(pc<32768 && ((pc>=16384)==(page!=0)));
        if(!targets[page][pc]) targets[page][pc]=k;
        if(argc>1) continue;
        dispatch(k);
        assert(R(pc)==pc && (c->hw.mem_ltop(c,R(pc))>>14)==page);
        printf("%04X %02X:%04X",k,page,pc);
        if(M(pc)==0xc9 || k>=0x5443) {
            reach(0x9d98);
            assert(R(sp)==0xff00 && c->mempagemap[1]==1);
            printf(" ret %04X",R(af));
        }
        puts("");
    }
    if(argc>1) {
        tilem_calc_reset(c);
        memset(c->ram,0,c->hw.ramsize);
        c->hw.stateloaded(c,0);
        run(1500000);
        tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,0,65535,~0u,watch,NULL);
        for(int i=1;i<argc;i++,step++){
            int key=strtol(argv[i],NULL,16);
            if(key) {
                tilem_keypad_press_key(c,key); run(80000);
                tilem_keypad_release_key(c,key);
            }
            run(key?340000:1500000);
        }
    }
    if(argc>1 && getenv("TI84_HOME")) {
        FILE *f=fopen(getenv("TI84_HOME"),"wb");
        assert(c->mempagemap[2]==0x41 && c->mempagemap[3]==0x40);
        assert(f && fwrite(c->ram,1,c->hw.ramsize,f)==c->hw.ramsize);
        fclose(f);
    }
    if(argc==1) probes();
    else for(unsigned k=0x4000;k<=0x50e9;k+=3)
        if(shared[k][0]+shared[k][1]+shared[k][2])
            fprintf(stderr,"hit %04X %u %u %u\n",k,shared[k][0],shared[k][1],shared[k][2]);
    tilem_calc_free(c);
}
// Host services normally supplied by the GTK front end.
void *tilem_malloc(size_t n) { return malloc(n); }
void *tilem_try_malloc(size_t n) { return malloc(n); }
void *tilem_try_malloc_atomic(size_t n) { return malloc(n); }
void *tilem_try_malloc0(size_t n) { return calloc(1, n); }
void *tilem_realloc(void *p, size_t n) { return realloc(p, n); }
void tilem_free(void *p) { free(p); }
void tilem_message(TilemCalc *c, const char *msg, ...) {}
void tilem_warning(TilemCalc *c, const char *msg, ...) {fprintf(stderr,"%s\n",msg);}
void tilem_internal(TilemCalc *c, const char *msg, ...) { fputs(msg, stderr); abort(); }
void *tilem_malloc_atomic(size_t n) { return malloc(n); }
