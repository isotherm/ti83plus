// Compare the public selector with an ordinary CALL using the mapped ROM entry.
// Save input/output and write sets separately from the legacy path fingerprints.
static void registers(void) {
    fprintf(logfile,"%04X %04X %04X %04X %04X %04X %04X %d",
        R(af),R(bc),R(de),R(hl),R(ix),R(iy),R(sp),calc->z80.r.iff1);
}

static void compare(unsigned id, unsigned seed, int direct, unsigned page, unsigned pc) {
    setup(id);
    R(hl)=0xa000; R(de)=0xa100; R(bc)=3; R(af)=seed?0x0141:0;
    R(ix)=0xa300;
    RAM(0xa000)=seed?0x41:0;
    RAM(0x8479)=RAM(0x8484)=0x80;
    RAM(0x847a)=0x20; RAM(0x8485)=0x30;
    RAM(0x9823)=0xa0; RAM(0x9825)=0xa2;
    RAM(0x9827)=RAM(0x9829)=0xb0;
    RAM(0x97a6)=8;
    if (direct) {
        if (page) calc->hw.z80_out(calc,6,page);
        RAM(0x9d95)=0xcd; RAM(0x9d96)=pc; RAM(0x9d97)=pc>>8;
    } else {
        reach(0x2b1c,160);
    }
    tilem_z80_run(calc,1,NULL);
    if (R(pc)!=pc || calc->mempagemap[pc>>14]!=page) exit(9);
    fprintf(logfile,"@%04X %u %d ",id,seed,direct);
    registers();
    fputc('\n',logfile);
    byte before[32768];
    memcpy(before,calc->ram,sizeof before);
    const char *tags[]={"R","W","I","O"};
    int types[]={TILEM_BREAK_MEM_READ,TILEM_BREAK_MEM_WRITE,
                 TILEM_BREAK_PORT_READ,TILEM_BREAK_PORT_WRITE}, bp[4];
    for (int i=0;i<4;i++)
        bp[i]=tilem_z80_add_breakpoint(calc,types[i],i<2?0x8000:0,
                                        0xffff,0xffff,observe,(void*)tags[i]);
    const char *end="limit";
    for (int i=0;i<2048;i++) {
        unsigned addr=R(pc);
        if(addr==0x9d98 && R(sp)==0xff00) {end="return";break;}
        if(addr>=0x8000 || addr==0) {end="transfer";break;}
        if(R(sp)<0xf000 || R(sp)>0xff00) {end="stack";break;}
        fprintf(logfile,"%02X:%04X",calc->mempagemap[addr>>14],addr);
        unsigned rc=tilem_z80_run(calc,1,NULL);
        fputc('\n',logfile);
        if (rc) {end="stop";break;}
    }
    for (int i=0;i<4;i++) tilem_z80_remove_breakpoint(calc,bp[i]);
    fprintf(logfile,"=%s %02X:%04X ",end,calc->mempagemap[R(pc)>>14],R(pc));
    registers();
    for(int a=0x8000;a<0xf000;a++) {
        byte v=before[(a-0x8000)^0x4000];
        if(RAM(a)!=v) fprintf(logfile," %04X:%02X>%02X",a,v,RAM(a));
    }
    fputc('\n',logfile);
}

static int compare_all(const char *path) {
    logfile=fopen(path,"w");
    if(!logfile) return 7;
    TilemCalc *base=calc;
    unsigned id,page,pc;
    while(scanf("%x %x:%x",&id,&page,&pc)==3) {
        for(int seed=0;seed<2;seed++) for(int direct=0;direct<2;direct++) {
            calc=tilem_calc_copy(base);
            if (!calc) return 10;
            compare(id,seed,direct,page,pc);
            tilem_calc_free(calc);
        }
    }
    fclose(logfile);
    tilem_calc_free(base);
    return 0;
}
