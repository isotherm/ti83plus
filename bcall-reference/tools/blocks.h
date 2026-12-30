// Single steps for comparison with independently interpreted Ghidra text.
static int access_value(TilemCalc *c,dword addr,void *tag) {
    unsigned a=addr&65535;
    fprintf(logfile," %c%04X=%02X",*(char*)tag,a,c->mem[c->mempagemap[a>>14]*16384+(a&16383)]);
    return 0;
}

static void state_line(void) {
    fprintf(logfile,"%02X:%04X %04X %04X %04X %04X %04X %04X %04X %02X %d %d",
        calc->mempagemap[R(pc)>>14],R(pc),R(af),R(bc),R(de),R(hl),R(ix),R(iy),R(sp),
        R(ir)>>8,calc->z80.r.iff1,calc->z80.r.im);
}

static int entry_blocks(const char *path) {
    unsigned id,last;
    logfile=fopen(path,"w");
    if (!logfile) return 7;
    TilemCalc *original=calc;
    while (scanf("%x%x",&id,&last)==2) {
        for (int seed=0;seed<=1;seed++) {
            calc=tilem_calc_copy(original);
            setup(id);
            calc->hw.z80_out(calc,3,0);
            calc->z80.r.im=1;
            R(af)=seed?0x8141:0x1200; R(bc)=seed?0x0105:3;
            R(de)=0xa100; R(hl)=0xa000; R(ix)=0xa300;
            if (seed) {
                for(int a=0x89f0;a<0x8a30;a++) RAM(a)=255;
                RAM(0xa000)=3; RAM(0xa001)=0x42; RAM(0xa002)=0xd3;
                RAM(0xa100)=0x39; RAM(0x8478)=12; RAM(0x8479)=0x80;
                RAM(0x847a)=0x10; RAM(0x8291)=2;
            }
            reach(0x2b1c,160);
            tilem_z80_run(calc,1,NULL);
            int rd=tilem_z80_add_breakpoint(calc,TILEM_BREAK_MEM_READ,0,65535,65535,access_value,"R");
            int wr=tilem_z80_add_breakpoint(calc,TILEM_BREAK_MEM_WRITE,0x8000,65535,65535,access_value,"W");
            fprintf(logfile,"@%04X %d\n",id,seed);
            for(int n=0;n<1024;n++) {
                unsigned pc=R(pc);
                state_line();
                int stop=tilem_z80_run(calc,1,NULL);
                fputc('\n',logfile);
                if (stop || pc==last || R(pc)>=0x8000) break;
            }
            fputc('=',logfile); state_line(); fputc('\n',logfile);
            tilem_z80_remove_breakpoint(calc,rd); tilem_z80_remove_breakpoint(calc,wr);
            tilem_calc_free(calc);
        }
    }
    calc=original;
    fclose(logfile);
    tilem_calc_free(calc);
    return 0;
}
