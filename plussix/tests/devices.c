// Cold boot and sample native keypad sessions. Observe the Home callback
// before its first instruction, without changing any calculator state.
#define main reference_main
#include "../../bcall-reference/tools/apps.c"
#undef main
void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }

static int on_home(TilemCalc *c, dword addr, void *data) {
    printf("event %02x %d ", R(af)>>8, c->z80.clockspeed);
    for(int i=0;i<9;i++) printf("%02x",RAM(0x8478+i));
    puts("");
    return 0;
}
static void run(int us) {
    int rc=tilem_z80_run_time(calc,us,NULL);
    if(rc) {
        fprintf(stderr,"TilEm stop %d at %04x\n",rc,R(pc));
        exit(2);
    }
}
int main(int argc,char **argv) {
    if(argc<3) return 1;
    calc=tilem_calc_new(argv[1][0]);
    if(!calc || fread(calc->mem,1,calc->hw.romsize,stdin)!=calc->hw.romsize ||
       getchar()!=EOF) return 2;
    tilem_calc_reset(calc);
    memset(calc->ram,0,calc->hw.ramsize);
    calc->hw.stateloaded(calc,0);
    unsigned hook=strtoul(argv[2],NULL,16);
    if(hook) tilem_z80_add_breakpoint(calc,TILEM_BREAK_MEM_EXEC|TILEM_BREAK_PHYSICAL,
                                       hook,hook,~0u,on_home,NULL);
    run(1500000);
    for(int i=3;i<argc;i++) {
        int k=strtol(argv[i],NULL,16);
        if(k) {
            tilem_keypad_press_key(calc,k);
            run(80000);
            tilem_keypad_release_key(calc,k);
        }
        run(k?340000:1500000);
        for(int n=0; n<300 && !calc->z80.halted; n++) run(10000);
        byte lcd[768];
        tilem_lcd_t6a04_get_data(calc,lcd);
        printf("screen %02x %04x %04x %d %02x %02x%02x%02x ",k,R(pc),R(sp),
               calc->lcd.active,RAM(0x8a24),RAM(0x9b8e),RAM(0x9b8d),RAM(0x9b8c));
        for(int j=0;j<128;j++)printf("%02x",RAM(0x8508+j));
        putchar(' ');
        for(int j=0;j<768;j++)printf("%02x",lcd[j]);
        puts("");
    }
    tilem_calc_free(calc);
}
