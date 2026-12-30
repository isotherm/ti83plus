// Reuse TilEm support and allocator shims from the reference recorder.
#define main reference_main
#include "../../bcall-reference/tools/apps.c"
#undef main
void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }

static unsigned word_at(unsigned addr) {
    return RAM(addr)+256*RAM(addr+1);
}
static byte saved_op1[11], saved_backup[768];
// VAT growth moves both FP pointers. Check the exact displacement
// against the AppVar length independently of the calculator code.
/* TI relocates variables above the open edit gap. Bytes inside it
 * may contain a stale header from before the editor reopened. */
static unsigned history_address(void) {
    for(unsigned i=0x9d95;i<0xfcf0;i++) {
        if((RAM(0x89f1)&4) && i>=word_at(0x96f6) && i<word_at(0x96f8)) continue;
        if(!memcmp(&RAM(i),"P6J",3) && (RAM(i+3)==2 || RAM(i+3)==3)) return i;
    }
    return 0;
}
static int history_size(void) {
    unsigned i=history_address();
    return i?word_at(i-2):0;
}
static int old_size;
static unsigned saved_fps, saved_base, saved_es, saved_ops, reserved;
static unsigned started_at, in_hook, active_math, adds, subs, shifts, reads;
static const char *fixture;
static unsigned peer, peer_calls, low_sp, hook_sp;
static unsigned target(unsigned call) {
    byte *entry=calc->mem+0x68000+call;
    return entry[0]+256*entry[1];
}
static void observe_math(unsigned pc) {
    if(pc==target(0x41fe)) ++adds;
    if(pc==target(0x4204)) ++subs;
    if(pc==target(0x41e9)) ++shifts;
    if(pc!=target(0x46b4))return;
    ++reads;
    unsigned es=word_at(0x9302), n=(reserved-27)/54;
    if(es!=saved_fps+reserved || es!=word_at(0x9824) || n<1 || n>10)exit(17);
    printf("cells %u ",n);
    for(unsigned j=es-9-18*n;j<es;++j)printf("%02x",RAM(j));
    puts("");
}
#ifdef GATE_LENGTH
#include "measure.h"
#endif
static void run(unsigned ticks) {
    unsigned begin=calc->z80.clock;
    while ((unsigned)(calc->z80.clock-begin)<ticks) {
        unsigned pc=R(pc);
        if(fixture && !strncmp(fixture,"tokens",6)) {
            if(pc==START && calc->mempagemap[1]==21) {
                // Run a throwaway Get_Tok_Strng caller in place of the
                // installer. Keep the installed package on disk intact.
                byte *bank=calc->mem+21*16384;
                byte code[]={0x21,0x00,0xa0,0xef,0x94,0x45,0x00,0x18,0xfa};
                memcpy(bank+START-0x4000,code,sizeof code);
                bank[0x3ff0]=0x83; bank[0x3ff1]=0xc9;
                RAM(0x9bc8)=0xf0; RAM(0x9bc9)=0x7f; RAM(0x9bca)=21;
                if(fixture[6]) {
                    RAM(0x9bc8)=0; RAM(0x9bc9)=0x76; RAM(0x9bca)=19;
                    RAM(0x859a)=0x40;
                    RAM(0x9b8f)=fixture[6]=='C'?0x40:0;
                }
                RAM(0x8a25)|=1;
                RAM(0xa000)=0xbb; RAM(0xa001)=0;
            }
            if(pc==0x7ff1 && calc->mempagemap[1]==21)
                printf("token %02x %04x %04x %04x\n",RAM(0xa001),R(bc),R(de),R(hl));
            if(pc==START+6 && calc->mempagemap[1]==21) {
                printf("string %02x %02x %02x\n",RAM(0xa001),RAM(0x848e),R(bc));
                printf("glyphs %02x ",RAM(0xa001));
                for(int i=0;i<R(bc);++i)printf("%02x",RAM(0x848e + i));
                puts("");
                if(++RAM(0xa001)==0) exit(0);
            }
        }
        if(peer && pc>=0x4000 && pc<0x8000 && calc->mempagemap[1]==21 &&
           (pc==0x4084 || pc==0x4088 || pc==0x408c || pc==0x47d1 || pc==0x5de7))
            ++peer_calls;
        if(active_math && R(sp)<low_sp)low_sp=R(sp);
        if(active_math && pc<0x4000)observe_math(pc);
        if (pc>=0x4000 && pc<0x8000 && !peer && calc->mempagemap[1]==21) {
#ifdef ENTRY_RETURN
            static unsigned key_start;
            if(pc==HOOK+1 && (R(af)>>8)==1) key_start=calc->z80.clock;
            if(pc==ENTRY_RETURN) printf("elapsed %u\n",calc->z80.clock-key_start);
#endif
            // Check the entire borrowed appBackUpScreen, including the
            // bank trampoline, on return from an editor or a submission.
            if(pc==HOOK+1 && ((R(af)>>8)==2 ||
                    ((R(af)>>8)==1 && ((R(bc)>>8)==3 || (R(bc)>>8)==0x40 ||
                        ((R(bc)>>8)>=0x9a && (R(bc)>>8)<=0xb4))))) {
                for(unsigned j=0;j<sizeof saved_backup;j++)
                    saved_backup[j]=RAM(0x9872+j);
            }
            if(pc==FINISH_ACTION) {
                for(unsigned j=0;j<sizeof saved_backup;j++)
                    if(saved_backup[j]!=RAM(0x9872+j))exit(22);
            }
            if(pc==HOOK+1 && fixture && !strncmp(fixture,"trace",5)) {
                printf("edit %02x %04x %04x %04x %04x %04x %04x %02x ",
                    R(af)>>8,R(bc),R(de),word_at(0x96f4),word_at(0x96f6),
                    word_at(0x96f8),word_at(0x96fa),RAM(0x89f1));
                for(int j=0;j<10;j++)printf("%02x",RAM(word_at(0x96f4)+j));
                puts("");
            }
            if(pc==HOOK+1 && (R(af)>>8)==1 && fixture && !strncmp(fixture,"trace",5) && (R(bc)>>8)==0x90){
                // Try event-1 return conventions in a disposable emulator.
                byte *stub=calc->mem+21*16384+HOOK-0x4000+1;
                if(fixture[5]) {
                    static byte orig[6];
                    memcpy(orig,stub,6);
                    byte code[]={6,0x92,0x3e,0x93,fixture[5]=='Z'?0xbf:0xb7,0xc9};
                    memcpy(stub,code,6);
                    for(int j=0;j<4;j++)tilem_z80_run(calc,1,NULL);
                    memcpy(stub,orig,6);
                    continue;
                }
            }
            // Foreign address in executable page padding. Pass scans through
            // and keep its private byte live through PlusSix uninstall.
            if(pc==START && fixture && !strcmp(fixture,"foreignKeys") &&
                    !(RAM(0x8a24)&16)) {
                static const byte handler[]={0x83,0xfe,0x1b,0xc0,0x78,0xfe,0xff,0xc9};
                memcpy(calc->mem+19*16384+0x3e80,handler,sizeof handler);
                RAM(0x9b88)=0x80; RAM(0x9b89)=0x7e;
                RAM(0x9b8a)=19; RAM(0x9b8b)=0x63;
                RAM(0x8a24)|=1;
            }
            // Synthetic contention fixtures stop at the status screen.
            if (pc==START && fixture && (*fixture=='a' || *fixture=='p')) {
                RAM(0x8a24)|=0x10;
                RAM(0x9b8c)=HOOK&255; RAM(0x9b8d)=HOOK>>8;
                RAM(0x9b8e)=20;
                if (*fixture=='a') { RAM(0x9b8c)^=1; RAM(0x9b8e)=21; }
            }
            if(pc==START && fixture && !strcmp(fixture,"Omnicalc") && !(RAM(0x8a24)&16)) {
                RAM(0x8a24)|=16;
                RAM(0x9b8c)=0xe6; RAM(0x9b8d)=0x5d; RAM(0x9b8e)=19;
            }
            if(pc==MEM_RESULT)printf("free %u\n",R(hl));
            // Compare both kernels on the same page by forcing the general
            // reservation in just the control run. No ROM bytes are patched.
            if(pc==SIZE_CHOSEN && fixture && *fixture=='g') R(de)=1692;
            // Inject boundary MemChk returns without damaging OS pointers.
            if(pc==MEM_RESULT && fixture && *fixture=='l') R(hl)=592;
            if(pc==MEM_RESULT && fixture && !strcmp(fixture,"threshold")) R(hl)=593;
            if(pc==MATH_ENTRY || pc==GENERAL) {
                in_hook=1;
                reserved=word_at(0x9824)-saved_fps;
                if (!PROBE_END && pc==GENERAL && reserved!=1692)exit(18);
                if (pc==MATH_ENTRY && reserved!=27+54*(1+RAM(saved_fps+1)/14))exit(19);
                started_at=calc->z80.clock;
                low_sp=hook_sp=R(sp);
                active_math=1;
                adds=subs=shifts=reads=0;
            }
            if(pc==EVALUATED) {
                printf("math %u %u %u %u %u %u %u ",reserved,calc->z80.clock-started_at,
                       adds,subs,shifts,reads,R(af)>>8);
                for(int j=0;j<10;j++)printf("%02x",RAM(R(ix)+4+j));
                printf(" %u\n",hook_sp-low_sp);
                active_math=0;
            }
            if (pc==HOOK+1 && (R(af)>>8)==0) {
                for(int j=0;j<11;j++)saved_op1[j]=RAM(0x8478+j);
                old_size=history_size();
                saved_fps=word_at(0x9824);
                saved_base=word_at(0x9822);
                if(fixture && *fixture=='n') {
                    RAM(0x9302)=0x34; RAM(0x9303)=0x92;
                }
                saved_es=word_at(0x9302);
                saved_ops=word_at(0x9828);
            }
            if (pc==DONE) {
                in_hook=0;
                for(int j=0;j<11;j++)if(saved_op1[j]!=RAM(0x8478+j))exit(14);
                int delta=history_size()-old_size;
                if (saved_es!=word_at(0x9302))exit(20);
                if (!PROBE_END && (saved_ops!=word_at(0x9828) || saved_fps+delta!=word_at(0x9824) ||
                                   saved_base+delta!=word_at(0x9822))) {
                    fprintf(stderr,"FP %04x -> %04x, base %04x -> %04x, expected delta %d\n",
                            saved_fps,word_at(0x9824),saved_base,word_at(0x9822),delta);
                    exit(15);
                }
            }
            if (!PROBE_END && pc==RENDER &&
                (word_at(0x9824)!=saved_fps+reserved || word_at(0x9822)!=saved_base))
                exit(16);
            if (pc==PROBE_END) {
                unsigned end=R(de);
                if(end<0x9802 || word_at(end-6146)!=6144) exit(12);
                for(unsigned j=end-6144;j<end;j++)if(RAM(j)!=0xa5)exit(13);
                printf("probe %04x %04x %04x %04x\n",end-6146,end,
                       word_at(0x9822),word_at(0x9824));
            }
            if (pc==HOOK+1 || pc==RENDER || pc==CHECK) {
                printf("event %04x %02x sp=%04x cur=%d,%d hl=%04x base=%04x fps=%04x entry=",pc,
                       R(af)>>8,R(sp),RAM(0x844b),RAM(0x844c),R(hl),word_at(0x9822),word_at(0x9824));
                for(int j=0;j<7;j++)printf("%02x",RAM(0x8da9+j));
                printf(" op1=");
                for(int j=0;j<9;j++)printf("%02x",RAM(0x8478+j));
                puts("");
            }
        }
#ifdef GATE_LENGTH
        unsigned t=calc->z80.clock,pg=calc->mempagemap[1],stack=R(sp),a=R(af)>>8;
        if(fixture && !strcmp(fixture,"scroll")) scroll_meter(pc,pg);
#endif
        if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL))exit(11);
#ifdef GATE_LENGTH
        observe(pc,pg,calc->z80.clock-t,stack,a);
#endif
    }
}
static void press(int k) {
    if(k) {
        tilem_keypad_press_key(calc,k);
        run(480000);
        tilem_keypad_release_key(calc,k);
    }
    run(1200000);
    for(int j=0;in_hook && j<240;j++)run(1200000);
    if(in_hook)exit(21);
    // Let Home reopen its editor after a long callback finishes.
    if(k==9 && !calc->z80.halted)run(800000);
    // A scan hook can be on the stack at the exact sampling tick.
    // Wait at most 20k clocks for HALT, never normalize the observed SP.
    for(int j=0;j<200 && !calc->z80.halted;j++)run(100);
    if(fixture && (!strcmp(fixture,"history") || !strcmp(fixture,"history-idle"))) {
        // An idle sample can land inside the OS interrupt handler (PC
        // 006e, return address still on stack). Observe the next HALT
        // before checking Home SP. Bound the wait to 30,000 clocks.
        if(!k && !strcmp(fixture,"history-idle")) {
            unsigned begin=calc->z80.clock;
            while(!calc->z80.halted && calc->z80.clock-begin<30000) run(1);
            if(!calc->z80.halted) exit(24);
        }
        unsigned i=history_address();
        if(i) {
            printf("history ");
            for(int j=0;j<word_at(i-2);j++)printf("%02x",RAM(i+j));
            puts("");
        }
    }
#ifdef ENTRY_RETURN
    printf("cursor %d %02x\n",RAM(0x8a24)>>7,RAM(0x859a));
#endif
    printf("screen %02x %04x %04x %02x %02x%02x%02x ",k,R(pc),R(sp),
           RAM(0x8a24),RAM(0x9b8e),RAM(0x9b8d),RAM(0x9b8c));
    printf("%u %04x %04x ",calc->lcd.active,word_at(0x9822),word_at(0x9824));
    for(int i=0;i<128;i++)printf("%02x",RAM(0x8508+i));
    byte lcd[768];
    tilem_lcd_t6a04_get_data(calc,lcd);
    putchar(' ');
    for(int i=0;i<768;i++)printf("%02x",lcd[i]);
    puts("");
    if(fixture && !strcmp(fixture,"foreignKeys") && RAM(0x9b89)==0x7e) {
        printf("owner %02x %04x %02x %02x\n",RAM(0x8a24),word_at(0x9b88),
               RAM(0x9b8a),RAM(0x9b8b));
    }
    if(fixture && !strcmp(fixture,"contexts")) {
        printf("context %02x %02x %02x %04x %02x", RAM(0x859a),RAM(0x9b8f),
               RAM(0x8a24),word_at(0x9b88),RAM(0x9b8a));
        const unsigned buffers[]={0x86ec,0x9340,0x9872};
        for(unsigned i=0;i<3;i++) {
            unsigned hash=0,diff=0;
            for(unsigned j=0;j<768;j++) {
                byte v=RAM(buffers[i]+j);
                hash=hash*33+v;
                diff+=v!=lcd[j];
            }
            printf(" %08x %u",hash,diff);
        }
        puts("");
    }
}
static void reset_image(void) {
    tilem_calc_reset(calc);
    if(getenv("STRICT_LCD"))
        calc->lcd.emuflags|=TILEM_LCD_REQUIRE_DELAY|TILEM_LCD_REQUIRE_LONG_DELAY;
    memset(calc->ram,0,32768);
    run(1200000);
    press(TILEM_KEY_ON);
    run(9600000);
    press(0x29);
    run(6500000);
    press(15);
}
int main(int argc,char **argv) {
    fixture=getenv("BUSY");
    calc=tilem_calc_new(TILEM_CALC_TI83P);
    if(fread(calc->mem,1,524288,stdin)!=524288)return 2;
    peer=fixture && !strcmp(fixture,"peer");
    reset_image();
    for(int i=1;i<argc;i++) {
        if(!strcmp(argv[i],"reset"))reset_image();
        else if(!strcmp(argv[i],"legacy")) {
            /* Simulate the v2 writer in the disposable calculator.
             * Move the first pair over the six new cursor bytes.
             * The spare capacity is legal v2 scratch. */
            unsigned a=history_address();
            if(!a || RAM(a+4)!=1 || word_at(a+21)!=38) return 37;
            memmove(&RAM(a+23),&RAM(a+29),9);
            RAM(a+3)=2;
            RAM(a+21)=32;
        }
        else press(strtol(argv[i],NULL,16));
#ifdef GATE_LENGTH
        if(fixture && !strcmp(fixture,"series") && !strcmp(argv[i],"9"))
            printf("sample %u %u %d\n",callbacks,vat_ops,history_size());
#endif
    }
#ifdef GATE_LENGTH
    printf("timing %u %u %u %u\n",callbacks,gate_calls,gate_clocks,vat_ops);
#endif
    if(peer)printf("peer %u %02x %02x %02x\n",peer_calls,RAM(0x8a24),RAM(0x8a25),RAM(0x8a26));
    if(getenv("PLUS_STATE")) {
        FILE *state=fopen(getenv("PLUS_STATE"),"wb");
        if(!state || !(RAM(0x8a24)&16) || tilem_calc_save_state(calc,NULL,state)
           || fclose(state))return 23;
    }
    tilem_calc_free(calc);
}
