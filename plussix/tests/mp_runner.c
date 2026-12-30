#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <tilem.h>
void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }
#define R(name) c->z80.r.name.w.l
static unsigned step, hook, leave;
static unsigned bank, service, reply, restore, begin, base_sp, sp_peak, fps_peak, action;
static byte peek(TilemCalc *c, unsigned addr) {
    dword p=c->hw.mem_ltop(c,addr & 65535);
    return p<c->hw.romsize+c->hw.ramsize ? c->mem[p] : 0xff;
}
static void dump(TilemCalc *c,unsigned a,int n) {
    while(n--) printf("%02x",peek(c,a++));
}
static unsigned waiting, top, start, phase, stack, deep, peak, speed;

static unsigned word_at(TilemCalc *c,unsigned a) {
    return peek(c,a)+256*peek(c,a+1);
}

/* Physical pages move by 64 on the SE. Observe the unmodified package
 * between the closed submission and the return from Home event zero. */
static int observe(TilemCalc *c,dword addr,void *data) {
    unsigned pc=R(pc), page=c->hw.mem_ltop(c,pc)>>14, a=R(af)>>8;
    if(service && page==bank) {
        if(pc==service) {
            action=R(bc)&255;
            begin=c->z80.clock;
            base_sp=R(sp);
            sp_peak=fps_peak=0;
        }
        if(pc==reply) {
            printf("analysis %u %u ",step,action);
            dump(c,0x99a7,peek(c,0x99a5)); puts("");
        }
        if(pc==restore && base_sp) {
            printf("service %u %u %u %u %u %u\n",step,action,c->z80.clock-begin,
                   c->z80.clockspeed,sp_peak,fps_peak);
            base_sp=0;
        }
    }
    if(base_sp) {
        unsigned used=(word_at(c,0x9824)-word_at(c,0x9822))&65535;
        if(used>fps_peak) fps_peak=used;
        if(R(sp)<base_sp && base_sp-R(sp)>sp_peak) sp_peak=base_sp-R(sp);
    }
    if(page==top && pc==hook) {
        printf("event %u %02x ",step,a);
        dump(c,0x8478,9);
        printf(" %04x %02x",R(bc),peek(c,0x9b8b));
        puts("");
        if(a==2) {
            start=c->z80.clock;
            speed=c->z80.clockspeed;
            stack=R(sp);
            phase=1;
            deep=peak=0;
        }
        if(!a && phase) {
            phase=2;
            leave=R(sp);
        }
    }
    if(waiting && peek(c,pc)==0x76) {
        printf("idle %u %u\n",step,c->z80.clock-start);
        waiting=0;
    }
    if(phase) {
        unsigned used=(word_at(c,0x9824)-word_at(c,0x9822))&65535;
        if(page<=top && page+6>top && used>peak) peak=used;
        if(R(sp)<stack && stack-R(sp)>deep) deep=stack-R(sp);
        if(phase==2 && R(sp)>leave) {
            printf("cost %u %u %u %u %u\n",step,c->z80.clock-start,speed,deep,peak);
            phase=0;
            waiting=1;
        }
    }
    if(page==top+14 && pc==0x6f36) {
        unsigned ptr=a==4?0x82b5:a==2?0x9891:0x848e;
        printf("write %u %02x ",step,a);
        if(R(bc)>0 && R(bc)<=225 && a) dump(c,ptr,R(bc));
        else for(unsigned i=0;i<30 && peek(c,ptr+i);i++) dump(c,ptr+i,1);
        puts("");
    }
    return 0;
}

static void run(TilemCalc *c,int us) {
    if(tilem_z80_run_time(c,us,NULL)) exit(3);
}
int main(int argc,char **argv) {
    if(argc<4) return 2;
    TilemCalc *c=tilem_calc_new(argv[1][0]);
    if(!c || fread(c->mem,1,c->hw.romsize,stdin)!=c->hw.romsize || getchar()!=EOF) return 2;
    top=argv[1][0]=='p'?21:c->hw.romsize/16384-23;
    bank=top-((argv[1][0]=='p'||argv[1][0]=='s')?2:1);
    const char *marks=getenv("PLUS_GRAPH_MARKS");
    if(marks && sscanf(marks,"%x,%x,%x",&service,&reply,&restore)!=3) return 2;
    tilem_calc_reset(c);
    memset(c->ram,0,c->hw.ramsize);
    c->hw.stateloaded(c,0);
    hook=strtoul(argv[2],NULL,16);
    run(c,1500000);
    /* Functional replays can skip per-instruction cost sampling.
     * Still observe every reply at the real banked writer/return. */
    if(getenv("PLUS_REPLAY")) {
        tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,0x6f36,0x6f36,~0u,observe,NULL);
        if(reply) tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,reply,reply,~0u,observe,NULL);
    } else tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,0,65535,~0u,observe,NULL);
    for(int i=3;i<argc;i++) {
        int k=strtol(argv[i],NULL,16);
        if(k) {
            tilem_keypad_press_key(c,k);
            run(c,80000);
            tilem_keypad_release_key(c,k);
        }
        run(c,k?340000:1500000);
        for(int n=0;n<500 && !c->z80.halted;n++) run(c,10000);
        byte lcd[768];
        tilem_lcd_t6a04_get_data(c,lcd);
        printf("context %u %02x %02x %04x %u ",step,peek(c,0x859a),peek(c,0x9b8b),word_at(c,0x844b),c->z80.clock);
        dump(c,0x8508,128); puts("");
        printf("state %u %u %u %u\n",step,!!(peek(c,0x8a24)&16),
               word_at(c,0x9822),word_at(c,0x9824));
        printf("%02d %02x ",step++,k);
        dump(c,0x96f2,12);
        putchar(' ');
        unsigned a=peek(c,0x96f4)+256*peek(c,0x96f5);
        unsigned b=peek(c,0x96f6)+256*peek(c,0x96f7);
        unsigned d=peek(c,0x96f8)+256*peek(c,0x96f9);
        unsigned e=peek(c,0x96fa)+256*peek(c,0x96fb);
        dump(c,a-48,48); putchar(124);
        if(b>=a && b-a<128) dump(c,a,b-a);
        putchar(124);
        if(e>=d && e-d<128) dump(c,d,e-d);
        putchar(' ');
        dump(c,0x89f0,128);
        putchar(' ');
        for(int j=0;j<768;j++)printf("%02x",lcd[j]);
        puts("");
    }
    if(getenv("PLUS_STATE")) {
        FILE *f=fopen(getenv("PLUS_STATE"),"wb");
        if(!f || !(peek(c,0x8a24)&16) || tilem_calc_save_state(c,NULL,f) || fclose(f))
            return 4;
    }
    tilem_calc_free(c);
}
void *tilem_try_malloc_atomic(size_t n) { return malloc(n); }
void *tilem_try_malloc0(size_t n) { return calloc(1, n); }
void *tilem_realloc(void *p, size_t n) { return realloc(p, n); }
void tilem_free(void *p) { free(p); }
void tilem_message(TilemCalc *c, const char *msg, ...) {}
void tilem_warning(TilemCalc *c, const char *msg, ...) { fprintf(stderr, "%s\n", msg); }
void tilem_internal(TilemCalc *c, const char *msg, ...) { fputs(msg, stderr); abort(); }
void *tilem_malloc(size_t n) { return malloc(n); }
void *tilem_try_malloc(size_t n) { return malloc(n); }
