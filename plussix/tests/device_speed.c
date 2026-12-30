// Execute only the TI-83 Plus OS 1.16 SetExSpeed implementation against
// several TilEm port models. No OS boot, app launch or 84 OS claim here.
#include <stdio.h>
#include <stdlib.h>
#include <tilem.h>
#define main reference_main
#include "../../bcall-reference/tools/apps.c"
#undef main

static void (*hardware_out)(TilemCalc *, dword, byte);
static unsigned writes;
static void observe(TilemCalc *c, dword port, byte value) {
    if ((port & 255) != 0x20) abort();
    writes++;
    hardware_out(c, port, value);
}

static int check(int model, const byte *page) {
    TilemCalc *c = tilem_calc_new(model);
    tilem_calc_reset(c);
    for (unsigned i=0; i<16384; i++) c->mem[i]=page[i];
    c->mempagemap[0]=0;
    c->mempagemap[3]=c->hw.romsize/16384;
    hardware_out=c->hw.z80_out;
    c->hw.z80_out=observe;
    int fast=(c->hw.z80_in(c,2) & 0x80)!=0;
    if (fast != (model!=TILEM_CALC_TI83P)) return 1;
    printf("%c RAM=%u KiB",model,(unsigned)c->hw.ramsize/1024);
    for (int initial=0; initial<=fast; initial++) {
        if (fast) hardware_out(c,0x20,initial);
        int saved=fast ? c->hw.z80_in(c,0x20) : 0;
        if (saved!=initial) return 2;
        int requests[]={1,0,1,saved};
        for (unsigned i=0; i<4; i++) {
            writes=0;
            c->z80.r.af.w.l=requests[i]<<8;
            c->z80.r.pc.w.l=0x0ba9;
            c->z80.r.sp.w.l=0xff00;
            c->hw.z80_wrmem(c,0xff00,0x34);
            c->hw.z80_wrmem(c,0xff01,0x12);
            for (int n=0; c->z80.r.pc.w.l!=0x1234; n++)
                if (n>=64 || tilem_z80_run(c,1,NULL)) return 3;
            printf(" %d",c->z80.clockspeed/1000);
            if (writes!=(unsigned)fast || c->z80.clockspeed!=(fast && requests[i]?15000:6000))
                return 4;
        }
    }
    puts(" MHz");
    tilem_calc_free(c);
    return 0;
}

void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }
int main(void) {
    byte page[16384];
    if (fread(page,1,sizeof page,stdin)!=sizeof page) return 5;
    int models[]={TILEM_CALC_TI83P,TILEM_CALC_TI83P_SE,TILEM_CALC_TI84P,TILEM_CALC_TI84P_SE};
    for (unsigned i=0; i<sizeof models/sizeof *models; i++) {
        int rc=check(models[i],page);
        if (rc) return rc;
    }
    return 0;
}
