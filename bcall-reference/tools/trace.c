// Step an actual RST 28h in TilEm. Sample and assertion runs use isolated emulator RAM.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <tilem.h>

static TilemCalc *calc;
#define R(name) calc->z80.r.name.w.l
#define RAM(addr) calc->ram[((addr) - 0x8000) ^ 0x4000]

static void setup(unsigned id) {
    tilem_calc_reset(calc);
    calc->hw.z80_out(calc, 4, 6);
    calc->hw.z80_out(calc, 6, 1);
    calc->hw.z80_out(calc, 7, 0x41);
    memset(calc->ram, 0, 32768);
    R(pc) = 0x9d95;
    R(sp) = 0xff00;
    R(iy) = 0x89f0;
    RAM(0x9d95) = 0xef;
    RAM(0x9d96) = id;
    RAM(0x9d97) = id >> 8;
}

static void reach(unsigned pc, unsigned limit) {
    while (R(pc) != pc && limit--) tilem_z80_run(calc, 1, NULL);
    if (R(pc) != pc) {
        fprintf(stderr, "Stopped at %04x before %04x\n", R(pc), pc);
        exit(1);
    }
}

// Passive watchpoints report data reads, writes, and I/O without halting.
static FILE *logfile;
static int observe(TilemCalc *c, dword address, void *tag) {
    fprintf(logfile, " %s%04X", (char*)tag, (unsigned)address);
    return 0;
}

static int expect_error;
static unsigned continuation, key, step_limit;
static unsigned watch_pc,watch_page,watch_sp;
static int arrived(unsigned stop) {
    return R(pc)==stop && (!watch_pc || calc->mempagemap[stop>>14]==watch_page);
}

#include "peer.h"

static unsigned entry_pc[65536], entry_page[65536];
static void exercise(unsigned id, unsigned native) {
    unsigned stop=watch_pc?watch_pc:expect_error?0x9d99:continuation;
    if (native) {
        if (!entry_pc[id] || scanf("%x",&native)!=1) exit(26);
        if (entry_page[id]) calc->hw.z80_out(calc,6,entry_page[id]);
        unsigned start=R(pc);
        RAM(start)=native?0xc3:0xcd;
        RAM(start+1)=entry_pc[id];
        RAM(start+2)=entry_pc[id]>>8;
        if(native) R(sp)=native;
    } else reach(0x2b1c, 160);
    tilem_z80_run(calc, 1, NULL);
    fprintf(logfile, "@%04X\n", id);
    const char *tags[] = {"R","W","I","O"};
    int types[] = {TILEM_BREAK_MEM_READ,TILEM_BREAK_MEM_WRITE,
                   TILEM_BREAK_PORT_READ,TILEM_BREAK_PORT_WRITE};
    int bp[4];
    for (int i=0; i<4; i++)
        bp[i]=tilem_z80_add_breakpoint(calc,types[i],i<2?0x8000:0,
                                        0xffff,0xffff,observe,(void*)tags[i]);
    int pressed=0;
    for (int i=0; !arrived(stop) && i<step_limit; i++) {
        if(key && !pressed && calc->z80.halted){
            tilem_keypad_press_key(calc,key);
            pressed=1;
        }
        if(peer.enabled)peer_step();
        fprintf(logfile,"%02X:%04X %04X %04X %04X %04X %04X %04X %04X",
                calc->mempagemap[R(pc)>>14],R(pc),R(af),R(bc),R(de),R(hl),R(ix),R(iy),R(sp));
        tilem_z80_run(calc,1,NULL);
        fputc('\n',logfile);
    }
    if(key && !pressed) exit(28);
    if(pressed) tilem_keypad_release_key(calc,key);
    for (int i=0; i<4; i++) tilem_z80_remove_breakpoint(calc,bp[i]);
    if (!arrived(stop)) {
        if(peer.enabled)peer_result();
        fprintf(stderr,"Selector %04X did not return, PC=%04X\n",id,R(pc));
        exit(5);
    }
}

// A short, deterministic path sample. This is not a functional oracle.
static void sample(unsigned id, unsigned seed) {
    setup(id);
    R(hl)=0xa000; R(de)=0xa100; R(bc)=3; R(af)=seed?0x0141:0;
    R(ix)=0xa300;
    RAM(0xa000)=seed?0x41:0;
    RAM(0x8479)=RAM(0x8484)=0x80;
    RAM(0x847a)=0x20; RAM(0x8485)=0x30;
    RAM(0x9823)=0xa0; RAM(0x9825)=0xa2;
    RAM(0x9827)=RAM(0x9829)=0xb0;
    RAM(0x97a6)=8;
    reach(0x2b1c,160);
    tilem_z80_run(calc,1,NULL);
    fprintf(logfile,"@%04X %u\n",id,seed);
    const char *tags[]={"R","W","I","O"};
    int types[]={TILEM_BREAK_MEM_READ,TILEM_BREAK_MEM_WRITE,
                 TILEM_BREAK_PORT_READ,TILEM_BREAK_PORT_WRITE}, bp[4];
    for (int i=0;i<4;i++)
        bp[i]=tilem_z80_add_breakpoint(calc,types[i],i<2?0x8000:0,
                                        0xffff,0xffff,observe,(void*)tags[i]);
    const char *stop="budget";
    for (int i=0;i<512;i++) {
        if (R(pc)==0x9d98 && R(sp)==0xff00 && calc->mempagemap[1]==1) {stop="returned";break;}
        if (R(pc)>=0x8000 || R(pc)==0) {stop="left ROM";break;}
        if (R(sp)<0xf000 || R(sp)>0xff00) {stop="stack changed";break;}
        fprintf(logfile,"%02X:%04X",calc->mempagemap[R(pc)>>14],R(pc));
        unsigned reason=tilem_z80_run(calc,1,NULL);
        fputc('\n',logfile);
        if (reason) {stop="emulator stop";break;}
    }
    fprintf(logfile,"=%s\n",stop);
    for (int i=0;i<4;i++) tilem_z80_remove_breakpoint(calc,bp[i]);
}

#include "compare.h"
#include "blocks.h"
#include "session.h"
#include "stream.h"

#include "battery.h"
#include "outcomes.h"
#include "errorframes.h"
int main(int argc, char **argv) {
    calc = tilem_calc_new(TILEM_CALC_TI83P);
    FILE *f = argc >= 2 ? fopen(argv[1], "rb") : NULL;
    if (!f || fread(calc->mem, 1, 524288, f) != 524288 || fgetc(f) != EOF) return 2;
    fclose(f);
    if (argc==3 && !strcmp(argv[2],"--nested-boot")) return nested_boot();
    if (argc==3 && !strcmp(argv[2],"--link-counter")) {
        for (unsigned c=0;c<256;c++) {
            setup(0x50cb);
            R(bc)=c;
            reach(0x7a91,10000);
            if (offset_of(R(pc))!=0x77a91 || RAM(0x8437)!=c ||
                R(ix)<0x800a || RAM(R(ix)-9)) return 113;
            printf("%u %u\n",c,RAM(R(ix)-10));
        }
        tilem_calc_free(calc);
        return 0;
    }
    if (argc==3 && !strcmp(argv[2],"--check-load")) {
        TilemCalc *loaded=tilem_calc_new(TILEM_CALC_TI83P);
        FILE *in=fopen(argv[1],"rb");
        if (!loaded || !in || tilem_calc_load_state(loaded,in,NULL) ||
            fclose(in) || memcmp(loaded->mem,calc->mem,524288)) return 110;
        tilem_calc_free(loaded);
        tilem_calc_free(calc);
        puts("identical");
        return 0;
    }
    if (argc==4 && !strcmp(argv[2],"--app-peers")) {live_mode=14;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--install-peers")) {live_mode=15;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--var-prefix")) {live_mode=16;return session(argv[3]);}
    if (argc==3 && !strcmp(argv[2],"--about-coverage")) {live_mode=19;return session(NULL);}
    if (argc==4 && !strcmp(argv[2],"--installed-about")) {live_mode=18;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--about")) {live_mode=17;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--native-rts")) {live_mode=12;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--request-prefix")) {live_mode=13;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--home-timeout")) {live_mode=11;return session(argv[3]);}
    if (argc==5 && !strcmp(argv[2],"--stream")) return stream(strtol(argv[3],NULL,16),strtol(argv[4],NULL,16));
    if (argc==4 && !strcmp(argv[2],"--blocks")) return entry_blocks(argv[3]);
    if (argc==4 && !strcmp(argv[2],"--indirect")) {
        unsigned id,a,page,dest;
        while(scanf("%x%x%x%x",&id,&a,&page,&dest)==4) {
            setup(id);
            R(af)=a<<8;
            RAM(0x9661)=0x5a;
            reach(0x2b1c,160);
            tilem_z80_run(calc,1,NULL);
            reach(id==0x4b9d?0x5eec:0x6ffc,64);
            if (R(hl)!=dest || calc->mempagemap[1]!=page || (id==0x50da && R(af)>>8!=0x5a)) return 17;
            tilem_z80_run(calc,1,NULL);
            if(R(pc)!=dest || calc->mempagemap[1]!=page) return 18;
            printf("%04X %02X %02X:%04X\n",id,a,page,dest);
        }
        tilem_calc_free(calc);
        return 0;
    }
    if (argc==4 && !strcmp(argv[2],"--workflows")) {live_mode=2;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--programs")) {live_mode=3;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--update-replay")) {live_mode=5;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--receive-area")) {live_mode=6;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--silent-os")) {live_mode=8;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--silent-area")) {live_mode=9;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--app-reset")) {live_mode=10;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--compare-header")) {live_mode=7;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--update")) {live_mode=4;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--battery")) return battery(strtoul(argv[3],NULL,16),0);
    if (argc==3 && !strcmp(argv[2],"--receive-error")) return battery(TILEM_KEY_ENTER,1);
    if (argc==3 && !strcmp(argv[2],"--count-transfer")) return count_transfer();
    if (argc==5 && !strcmp(argv[2],"--stock-check")) return stock_outcome(strtoul(argv[3],NULL,16),strtoul(argv[4],NULL,16));
    if (argc==3 && !strcmp(argv[2],"--link-error")) return link_error();
    if (argc==4 && !strcmp(argv[2],"--errorframes")) return errorframes(atoi(argv[3]));
    if (argc==4 && !strcmp(argv[2],"--frozen")) return frozen_parser(argv[3]);
    if (argc==4 && !strcmp(argv[2],"--live")) {live_mode=1;return session(argv[3]);}
    if (argc==4 && !strcmp(argv[2],"--session")) return session(argv[3]);
    if (argc==4 && !strcmp(argv[2],"--compare")) return compare_all(argv[3]);
    if (argc==4) {
        logfile=fopen(argv[3],"w");
        if (!logfile) return 7;
        unsigned char *original=malloc(524288);
        memcpy(original,calc->mem,524288);
        for (unsigned id=0x4000;id<=0x80d2;id+=3) {
            if (id==0x50ec) id=0x8018;
            if (id>=0x4243 && id<=0x424c) continue;
            for (int seed=0;seed<2;seed++) {
                memcpy(calc->mem,original,524288);
                sample(id,seed);
            }
        }
        fclose(logfile);
        free(original);
        tilem_calc_free(calc);
        return 0;
    }
    for (unsigned id = 0x4000; id <= 0x80d2; id += 3) {
        if (id == 0x50ec) id = 0x8018;
        setup(id);
        reach(0x2b1c, 160); // dispatcher RET
        tilem_z80_run(calc, 1, NULL);
        entry_pc[id]=R(pc);
        entry_page[id]=calc->mempagemap[R(pc)>>14];
        printf("%04X %02X:%04X\n", id, calc->mempagemap[R(pc) >> 14], R(pc));
    }
    logfile = argc==3 ? fopen(argv[2],"w") : NULL;
    if (argc==3 && !logfile) return 6;
    // Even the no-application and missing-variable paths must leave Flash intact.
    static byte baseline[524288];
    memcpy(baseline,calc->mem,sizeof baseline);
    // Only explicitly selected test cases enter a target. The host supplies
    // six register pairs, a RAM patch count, and address/byte pairs.
    unsigned id, af, bc, de, hl, ix, iy, n, addr, val;
    while (scanf("%x%x%x%x%x%x%x%x", &id,&af,&bc,&de,&hl,&ix,&iy,&n) == 8) {
        unsigned options=id>>16;
        id&=0xffff;
        expect_error=options&1;
        continuation=options&8 ? 0x9d8d : 0x9d98;
        setup(id);
        // Isolated archive of real Q=7. The ROM file is opened read-only.
        const byte q[]={0xf0,0xfc,18,0,0,0,0,1,64,12,81,0,0,0,128,112,0,0,0,0,0,0};
        const unsigned offset=0x30000;
        unsigned archive=options&24576;
        if (archive) {
            if (archive==24576 || !(id==0x4fd8 || id==0x50b9 ||
                  (archive==8192 ? id==0x4fdb : id==0x4fde))) return 30;
            for(unsigned i=0;i<sizeof q;i++) if(baseline[offset+i]!=255) return 31;
            if (archive==16384) memcpy(calc->mem+offset,q,sizeof q);
        }
        if (options&8) {
            FILE *home=fopen(options&16?".cache/closed.ram":".cache/home.ram","rb");
            if(!home || fread(calc->ram,1,32768,home)!=32768) return 16;
            fclose(home);
            R(pc)=0x9d8a; RAM(0x9d8a)=0xef; RAM(0x9d8b)=id; RAM(0x9d8c)=id>>8;
        }
        if (options&10) {
            calc->z80.r.im=1;
            calc->hw.z80_out(calc,3,0);
            memset(calc->lcdmem,options&4?255:0,calc->hw.lcdmemsize);
        }
        if (options&512) {
            for(int y=0;y<64;y++) for(int x=0;x<12;x++)
                calc->lcdmem[y*calc->lcd.rowstride+x]=y;
        }
        R(af)=af; R(bc)=bc; R(de)=de; R(hl)=hl; R(ix)=ix; R(iy)=iy;
        while (n--) {
            if (scanf("%x%x", &addr, &val)!=2 || addr<0x8000 || addr>0xffff) return 3;
            RAM(addr)=val;
        }
        peer_setup(options&(32|1024));
        watch_pc=0;
        if ((options&64) && scanf("%x%x%x",&watch_page,&watch_pc,&watch_sp)!=3) return 24;
        if (options&128) {
            calc->z80.r.im=1;
            calc->hw.z80_out(calc,3,0x0b);
        }
        key=0;
        step_limit=(options&4096)?3000000:300000;
        if ((options&2048) && (scanf("%x",&key)!=1 || !key || key>56)) return 27;
        int error=expect_error;
        if (logfile) exercise(id,options&256);
        else reach(expect_error?0x9d99:continuation, 50000);
        if (watch_pc) {
            if (watch_sp && R(sp)!=watch_sp) {
                fprintf(stderr,"%04X stack %04X expected %04X\n",id,R(sp),watch_sp);
                return 25;
            }
        } else if (R(sp)!=(error?0xfc0a:0xff00) || calc->mempagemap[1]!=((options&256) && entry_page[id]?entry_page[id]:1)) return 4;
        printf("%04X %04X %04X %04X %04X %04X %04X ", id,
               R(af),R(bc),R(de),R(hl),R(ix),R(iy));
        for (int a=0x8000; a<((options&8)?0x10000:0xc000); ++a) printf("%02x", RAM(a));
        if (options&2) {
            putchar(' ');
            for(int y=0;y<64;y++) for(int x=0;x<12;x++)
                printf("%02x",calc->lcdmem[y*calc->lcd.rowstride+x]);
        }
        if(archive) {
            byte expected[sizeof q];
            memcpy(expected,q,sizeof q);
            if(archive==16384) expected[1]=0xf0;
            if(memcmp(calc->mem+offset,expected,sizeof q)) return 32;
            memcpy(calc->mem+offset,baseline+offset,sizeof q);
        }
        if(memcmp(baseline,calc->mem,sizeof baseline)!=0) {
            fprintf(stderr,"Unexpected Flash modification in %04X\n",id);
            return 29;
        }
        if(peer.enabled)peer_result();
        puts("");
    }
    if (logfile) fclose(logfile);
    tilem_calc_free(calc);
}

// Host services normally supplied by the GTK front end.
void *tilem_malloc(size_t n) { return malloc(n); }
void *tilem_try_malloc(size_t n) { return malloc(n); }
void *tilem_try_malloc_atomic(size_t n) { return malloc(n); }
void *tilem_try_malloc0(size_t n) { return calloc(1, n); }
void *tilem_realloc(void *p, size_t n) { return realloc(p, n); }
void tilem_free(void *p) { free(p); }
void tilem_message(TilemCalc *c, const char *msg, ...) {}
void tilem_warning(TilemCalc *c, const char *msg, ...) {
    if(!strcmp(msg,"Reading from read-protected sector")){
        if(c==nested_copy)copy_reads++;
        else main_reads++;
    }
    fprintf(stderr,"%s\n",msg);
}
void tilem_internal(TilemCalc *c, const char *msg, ...) { fputs(msg, stderr); abort(); }
void *tilem_malloc_atomic(size_t n) { return malloc(n); }
