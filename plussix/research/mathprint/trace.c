#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <tilem.h>
void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }
#define R(name) c->z80.r.name.w.l
static unsigned step, hook, leave;
static FILE *trace;
static byte peek(TilemCalc *c, unsigned addr) {
    dword p=c->hw.mem_ltop(c,addr & 65535);
    return p<c->hw.romsize+c->hw.ramsize ? c->mem[p] : 0xff;
}
static void dump(TilemCalc *c,unsigned a,int n) {
    while(n--) printf("%02x",peek(c,a++));
}
static int execute(TilemCalc *c,dword addr,void *data) {
    unsigned pc=R(pc), page=c->hw.mem_ltop(c,pc)>>14;
    if(hook && page==40 && pc==0x4000) {
        printf("algebra %d %04x ",step,R(hl));
        dump(c,peek(c,0x9898)+256*peek(c,0x9899),36); putchar(32);
        dump(c,peek(c,0x989a)+256*peek(c,0x989b),64);
        printf(" %02x\n",peek(c,0x989c));
    }
    if(leave && page==41 && pc==leave && R(af)>>8==1) {
        unsigned hash=0;
        for(int i=0;i<768;i++) hash=hash*33+peek(c,0x9872+i);
        printf("released %d %08x ",step,hash);
        dump(c,0x9824,2); puts("");
    }
    if(page==41 && pc==hook) {
        if (leave && R(af)>>8!=1)
            printf("home %d %02x %s %d\n",step,R(af)>>8,
                   peek(c,R(iy)+0x44)&32?"mp":"classic",!!(peek(c,R(iy))&32));
        if((R(af)>>8)==2 || !(R(af)>>8)) {
            unsigned hash=0;
            for(int i=0;i<768;i++) hash=hash*33+peek(c,0x9872+i);
            printf("frame %d %02x %04x %08x ",step,R(af)>>8,R(sp),hash);
            dump(c,0x9824,2); puts("");
        }
        printf("event %d %02x %04x ",step,R(af)>>8,R(bc));
        dump(c,0x8478,9); putchar(' ');
        dump(c,0x96f4,8); putchar(' ');
        dump(c,peek(c,0x96f4)+256*peek(c,0x96f5),16); puts("");
    }
    if(page==0x37 && (pc==0x6f36 || pc==0x7016 || pc==0x7164 || pc==0x7137)) {
        printf("result %d %04x %04x %04x %04x %04x ",step,pc,R(af),R(bc),R(hl),R(sp));
        if (pc==0x6f36 && R(hl)==0x9891) dump(c,0x9891,128);
        else dump(c,0x848e,30);
        putchar(' ');
        dump(c,0x86f0,136); puts("");
    }
    if(trace && page==0x34 && pc==0x61c4) {
        unsigned a=peek(c,0x8df2)+256*peek(c,0x8df3);
        printf("object %d %04x ",step,a);
        dump(c,a,20); puts("");
    }
    if(trace && page==0x34 && pc==0x795a) {
        unsigned a=peek(c,0x8df4)+256*peek(c,0x8df5);
        printf("node %d %04x ",step,a);
        dump(c,0x8dc0,4); putchar(' ');
        dump(c,a,19); putchar(' ');
        dump(c,a+19,9); puts("");
    }
    // Token dispatch on the two hash-checked model 4 fixtures.
    unsigned scan = !memcmp(c->mem+0x64,"2.43 ",5) ? 0x5a87 : 0x59cb;
    if(trace && page==0x38 && pc==scan && R(hl)==R(bc)) {
        printf("parser %d %04x %02x ",step,R(hl),R(af)>>8);
        dump(c,R(hl),24); puts("");
    }
    if(trace && !c->z80.halted) {
        unsigned short row[]={page,pc,R(af),R(bc),R(de),R(hl),R(ix),R(sp)};
        fwrite(row,sizeof row,1,trace);
    }
    return 0;
}
static void run(TilemCalc *c,int us) {
    if(tilem_z80_run_time(c,us,NULL)) exit(3);
}
int main(int argc,char **argv) {
    TilemCalc *c=tilem_calc_new('4');
    if(argc<3 || !c || fread(c->mem,1,c->hw.romsize,stdin)!=c->hw.romsize || getchar()!=EOF) return 2;
    tilem_calc_reset(c);
    memset(c->ram,0,c->hw.ramsize);
    c->hw.stateloaded(c,0);
    char *end;
    hook=strtoul(argv[1],&end,16);
    if(*end==',') leave=strtoul(end+1,NULL,16);
    run(c,1500000);
    tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,0,65535,~0u,execute,NULL);
    for(int i=2;i<argc;i++) {
        int k=strtol(argv[i],NULL,16);
        if(k<0) {
            k=-k;
            char name[64];
            snprintf(name,sizeof name,"%02d.bin",step);
            trace=fopen(name,"wb");
            if(!trace) return 4;
        }
        if(k) {
            tilem_keypad_press_key(c,k);
            run(c,80000);
            tilem_keypad_release_key(c,k);
        }
        run(c,k?340000:1500000);
        if(trace) { if(fclose(trace)) return 5; trace=NULL; }
        byte lcd[768];
        tilem_lcd_t6a04_get_data(c,lcd);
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
