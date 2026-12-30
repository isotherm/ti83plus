// Reuse TilEm support and allocator shims from the reference recorder.
#define main reference_main
#include "../bcall-reference/tools/apps.c"
#undef main

static unsigned word_at(unsigned addr) {
    return RAM(addr)+256*RAM(addr+1);
}
static byte saved_op1[11];
static unsigned saved_fps, saved_base;
static void run(unsigned ticks) {
    unsigned begin=calc->z80.clock;
    while ((unsigned)(calc->z80.clock-begin)<ticks) {
        unsigned pc=R(pc);
        if (pc>=0x4000 && pc<0x8000 && calc->mempagemap[1]==21) {
            // Synthetic contention fixtures stop at the status screen.
            if (pc==START && getenv("BUSY") && *getenv("BUSY")!='l') {
                RAM(0x8a24)|=0x10;
                RAM(0x9b8c)=HOOK&255; RAM(0x9b8d)=HOOK>>8;
                RAM(0x9b8e)=20;
                if (*getenv("BUSY")=='a') { RAM(0x9b8c)^=1; RAM(0x9b8e)=21; }
            }
            // Inject an insufficient MemChk return without damaging OS pointers.
            if (pc==MEM_RESULT && getenv("BUSY") && *getenv("BUSY")=='l')
                R(hl)=4615;
            if (pc==HOOK+1 && (R(af)>>8)==0) {
                for(int j=0;j<11;j++)saved_op1[j]=RAM(0x8478+j);
                saved_fps=word_at(0x9824);
                saved_base=word_at(0x9822);
            }
            if (pc==DONE) {
                for(int j=0;j<11;j++)if(saved_op1[j]!=RAM(0x8478+j))exit(14);
                if (!PROBE_END && (saved_fps!=word_at(0x9824) ||
                                   saved_base!=word_at(0x9822)))exit(15);
            }
            if (!PROBE_END && pc==RENDER &&
                (word_at(0x9824)!=saved_fps+4104 || word_at(0x9822)!=saved_base))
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
        if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL))exit(11);
    }
}
static void press(int k) {
    if(k) {
        tilem_keypad_press_key(calc,k);
        run(480000);
        tilem_keypad_release_key(calc,k);
    }
    run(1200000);
    printf("screen %02x %04x %04x %02x %02x%02x%02x ",k,R(pc),R(sp),
           RAM(0x8a24),RAM(0x9b8e),RAM(0x9b8d),RAM(0x9b8c));
    printf("%u %04x %04x ",calc->lcd.active,word_at(0x9822),word_at(0x9824));
    for(int i=0;i<128;i++)printf("%02x",RAM(0x8508+i));
    byte lcd[768];
    tilem_lcd_t6a04_get_data(calc,lcd);
    putchar(' ');
    for(int i=0;i<768;i++)printf("%02x",lcd[i]);
    puts("");
}
int main(int argc,char **argv) {
    calc=tilem_calc_new(TILEM_CALC_TI83P);
    if(fread(calc->mem,1,524288,stdin)!=524288)return 2;
    tilem_calc_reset(calc);
    memset(calc->ram,0,32768);
    run(1200000);
    press(TILEM_KEY_ON);
    run(9600000);
    press(0x29);
    run(6500000);
    press(15);
    for(int i=1;i<argc;i++)press(strtol(argv[i],NULL,16));
    tilem_calc_free(calc);
}
