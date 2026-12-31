// Real reset, keypad inputs and physical PC transitions in the stock TilEm model.
#include <scancodes.h>
static unsigned char watched[524288];
static unsigned char executed[524288];
static unsigned previous;
static unsigned previous_sp;
static const char *phase;
static unsigned offset_of(unsigned pc) {
    return calc->mempagemap[pc>>14]*16384u+(pc&16383);
}

#include "native.h"
#include "live.h"
#include "workflows.h"
#include "programs.h"
static int live_mode;
static void advance(unsigned clocks) {
    unsigned begin=calc->z80.clock;
    while ((unsigned)(calc->z80.clock-begin)<clocks) {
        unsigned here=offset_of(R(pc));
        if(live_mode==1)live_step(here);else if(!live_mode)native_step(here);
        previous_pc=R(pc);
        if (here<sizeof watched) {
            executed[here]=1;
            if (watched[here] && previous!=here && previous<sizeof watched) {
                fprintf(logfile,"%s %05X %05X %04X %04X %04X %04X %04X %04X %04X\n",
                        phase,previous,here,previous_sp,R(sp),R(af),R(bc),R(de),R(hl),R(iy));
            }
        }
        previous=here;
        previous_sp=R(sp);
        if (tilem_z80_run(calc,calc->z80.halted?100:1,NULL)) {
            fprintf(stderr,"Unexpected stop at %04x\n",R(pc));
            exit(11);
        }
    }
}
static void keys(const char *label, const char *seq) {
    phase=label;
    while(*seq) {
        unsigned key=(unsigned char)*seq++;
        tilem_keypad_press_key(calc,key);
        advance(480000);
        tilem_keypad_release_key(calc,key);
        advance(540000);
    }
    advance(1200000);
    if(live_mode==19)return; // No display text in the private About check.
    printf("%s ",label);
    for (int i=0;i<128;i++) {
        byte b=RAM(0x8508+i);
        putchar(b>=32 && b<=126?b:'.');
    }
    puts("");
}
#include "update.h"
#include "rts.h"
#include "caller_tests.h"
static int session(const char *path) {
    unsigned offset,id;
    while(live_mode!=19 && scanf("%x%x",&offset,&id)==2 && offset<sizeof watched) {
        watched[offset]=1;
        selector_at[offset]=id;
    }
    replay_log=live_mode?tmpfile():fopen(".cache/replay.log","w");
    if(!replay_log) return 7;
    logfile=live_mode==19?tmpfile():fopen(path,"w");
    native_log=live_mode?tmpfile():fopen(".cache/native.log","w");
    if (!native_log) return 7;
    if(!logfile)return 7;
    if(live_mode==5){update_test(1,0);goto finish;}
    previous=0xffffffff;
    phase="reset";
    tilem_calc_reset(calc);
    memset(calc->ram,0,32768);
    advance(1200000);
    tilem_keypad_press_key(calc,TILEM_KEY_ON);
    advance(1200000);
    tilem_keypad_release_key(calc,TILEM_KEY_ON);
    advance(9600000);
    keys("wake","\x29");
    advance(6500000);
    keys("home","\x0f");
    if (R(iy)!=0x89f0 || calc->mempagemap[2]!=0x21 || calc->mempagemap[3]!=0x20) return 13;
    if(live_mode==19){
        // Discard boot coverage and observe only the stock About workflow.
        memset(executed,0,sizeof executed);
        keys("about","\x36\x0a\x22");
        advance(30000000);
        if(!executed[0x6512] || !executed[0x7c35b] || !executed[0x6515])return 152;
        printf("About GetCalcSerial=1 gate=%u field_check=%u call_site=%u target=%u\n",
               executed[0x6543],executed[0x75c28],executed[0x75c2d],executed[0x7d31b]);
        goto finish;
    }
    FILE *ram=live_mode?tmpfile():fopen(".cache/home.ram","wb");
    if(!ram)return 7;
    fwrite(calc->ram,1,32768,ram);
    fclose(ram);
    if(live_mode==2){workflows();goto finish;}
    if(live_mode==3){programs();goto finish;}
    if(live_mode==8||live_mode==9){update_test(0,live_mode==9);goto finish;}
    if(live_mode==10){
        // MEM > Reset > ARCHIVE > Apps > Reset, on an isolated app image.
        if(calc->mem[0x54000]==255)return 108;
        keys("archive-reset","\x36\x0a\x24\x03\x1a\x1a");
        advance(30000000);
        for(unsigned i=0x54000;i<0x58000;i++)if(calc->mem[i]!=255)return 109;
        keys("after-reset","\x0f\x1a\x0a\x12\x09");
        goto finish;
    }
    if(live_mode==14||live_mode==15){app_peers(live_mode==15);goto finish;}
    if(live_mode==16){var_prefix();goto finish;}
    if(live_mode==18)install_areaform();
    if(live_mode==17 || live_mode==18){keys("about","\x36\x0a\x22");advance(30000000);goto finish;}
    if(live_mode==12){native_rts();goto finish;}
    if(live_mode==13){request_prefix();goto finish;}
    if(live_mode==11){
        keys("answer","\x1a\x0a\x12\x09");
        keys("ready","\x0f");
        unsigned sp=R(sp), entered=0, saw_error=0;
        static byte flash[524288];
        memcpy(flash,calc->mem,sizeof flash);
        // BCALL followed by JR to itself, as in mame-home.lua.
        memcpy(&RAM(0x9d8a),"\xef\xcb\x50\x18\xfe",5);
        R(bc)=3;
        calc->z80.halted=0;
        R(pc)=0x9d8a;
        for(unsigned i=0;i<6000000 && R(pc)!=0x9d8d;i++){
            entered |= offset_of(R(pc))==0x776c6;
            saw_error |= entered && RAM(0x86dd)==0x9f;
            if(tilem_z80_run(calc,1,NULL))return 111;
        }
        printf("home PC=%04X SP=%04X->%04X AF=%04X err=%02X entry=%u interim=%u\n",
               R(pc),sp,R(sp),R(af),RAM(0x86dd),entered,saw_error);
        if(!saw_error || R(pc)!=0x9d8d || R(sp)!=sp || R(af)>>8!=0x23 ||
           RAM(0x86dd)!=0x23 || memcmp(flash,calc->mem,sizeof flash))return 112;
        goto finish;
    }
    if(live_mode==7){compare_header();goto finish;}
    if(live_mode==4||live_mode==6){keys("receive","\x36\x28\x03\x09");update_test(0,live_mode==6);goto finish;}
    keys("sum","\x1a\x0a\x12\x09");
    keys("product","\x0f\x13\x0c\x24\x09");
    keys("fraction","\x0f\x22\x0d\x1a\x09");
    keys("trig","\x0f\x26\x21\x15\x09");
    keys("power","\x0f\x1a\x0e\x12\x09");
    keys("edit","\x0f\x22\x1a\x12\x02\x38\x09");
    keys("store","\x0f\x23\x2a\x28\x09");
    keys("recall","\x0f\x28\x2d\x09");
    if(live_mode){
        keys("twice","\x0f\x28\x0a\x28\x09");
        keys("nested","\x0f\x1d\x28\x0a\x22\x15\x0c\x1a\x09");
        keys("answer","\x0f\x36\x11\x0a\x22\x09");
        keys("assignA","\x0f\x24\x2a\x30\x2f\x09");
        keys("mixed","\x0f\x30\x2f\x0b\x28\x09");
        keys("setlist","\x0f\x36\x1d\x22\x25\x1a\x36\x15\x2a\x36\x22\x09");
        keys("list","\x0f\x36\x22\x1d\x1a\x15\x09");
        keys("new","\x0f\x1f\x03\x03\x09\x2f\x27\x1f\x09");
        keys("body","\x12\x0a\x1a\x09\x36\x37");
        keys("run","\x0f\x1f\x09\x09");
        goto finish;
    }
    keys("domain","\x0f\x22\x0d\x21\x09");
    keys("quit","\x09\x0f");
    keys("menus","\x2f\x01\x03\x0f\x20\x03\x0f\x1f\x0f\x17\x0f");
    keys("mode","\x37\x01\x02\x36\x37");
    keys("equation","\x35\x0f\x28\x2d");
    keys("window","\x34");
    keys("graph","\x31");
    advance(9000000);
    keys("trace","\x32\x03\x02");
    keys("zoom","\x33\x13");
    advance(7000000);
    keys("table","\x36\x31\x01\x03\x36\x37");
    keys("matrix","\x36\x2e\x0f");
    keys("lists","\x20\x09\x01\x03\x36\x37");
    for (unsigned a=0;a<sizeof executed;a++) if (executed[a]) fprintf(logfile,"#%05X\n",a);
finish:
    fclose(logfile);
    fclose(native_log);
    fclose(replay_log);
    clear_frames();
    tilem_calc_free(calc);
    return 0;
}
