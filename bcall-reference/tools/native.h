// Capture real CALL frames in the unmodified keypad session. Match only
// contiguous ROM CALLs and RETs in the normal two-page RAM mapping.
typedef struct {
    unsigned sp,site,entry,continuation,regs[6];
    byte ram[32768];
    const char *phase;
    TilemCalc *snapshot;
} Frame;
static Frame frames[96];
static unsigned depth, saved[524288], previous_pc;
static FILE *native_log,*replay_log;
static unsigned selector_at[524288];

static void replay(Frame *f) {
    // Start with the exact machine at native entry. Restore pre-CALL SP,
    // then let the public dispatcher build its own return frame.
    TilemCalc *original=calc;
    calc=f->snapshot;
    unsigned id=selector_at[f->entry];
    R(sp)=f->sp+2;
    R(pc)=0x9d95;
    RAM(0x9d95)=0xef; RAM(0x9d96)=id; RAM(0x9d97)=id>>8;
    int hit=0,done=0;
    for (int i=0;i<100000;i++) {
        if (!hit && offset_of(R(pc))==f->entry) {
            hit=1;
            for(int a=0x9d95;a<=0x9d97;a++) RAM(a)=f->ram[(a-0x8000)^0x4000];
        }
        if (R(pc)==0x9d98 && R(sp)==f->sp+2) {done=1;break;}
        if (tilem_z80_run(calc,1,NULL)) break;
    }
    fprintf(replay_log,"%04X %05X %05X %d %d",id,f->site,f->entry,hit,done);
    if (done) {
#define COMPARE_REG(name) if(R(name)!=original->z80.r.name.w.l) fprintf(replay_log," " #name "=%04X/%04X",original->z80.r.name.w.l,R(name))
        COMPARE_REG(af); COMPARE_REG(bc); COMPARE_REG(de);
        COMPARE_REG(hl); COMPARE_REG(ix); COMPARE_REG(iy);
#undef COMPARE_REG
        if (calc->mempagemap[1]!=original->mempagemap[1]) fprintf(replay_log," bank");
        if (calc->z80.r.iff1!=original->z80.r.iff1) fprintf(replay_log," iff1");
        int count=0;
        for(int a=0x8000;a<0xf000;a++) {
            byte b=original->ram[(a-0x8000)^0x4000];
            if (RAM(a)!=b && ++count<=8) fprintf(replay_log," %04X=%02X/%02X",a,b,RAM(a));
        }
        if (count>8) fprintf(replay_log," total=%d",count);
    }
    fputc('\n',replay_log);
    calc=original;
}
static void clear_frames(void) {
    while (depth) tilem_calc_free(frames[--depth].snapshot);
}

static void native_step(unsigned here) {
    unsigned sp=R(sp);
    if (calc->mempagemap[2]!=0x21 || calc->mempagemap[3]!=0x20) {
        clear_frames();
        return;
    }
    unsigned op=previous<524288 ? calc->mem[previous] : 0;
    while (depth && frames[depth-1].sp<sp) {
        Frame *f=&frames[--depth];
        if (sp!=f->sp+2 || here!=f->continuation || previous_sp!=f->sp ||
            (op!=0xc9 && (op&0xc7)!=0xc0) || saved[f->entry]>=3) {
            tilem_calc_free(f->snapshot);
            continue;
        }
        if (!saved[f->entry]) {
            char path[64];
            snprintf(path,sizeof path,".cache/entry-%04X.ram",selector_at[f->entry]);
            FILE *file=fopen(path,"wb");
            if (!file || fwrite(f->ram,1,32768,file)!=32768 || fclose(file)) exit(28);
        }
        replay(f);
        tilem_calc_free(f->snapshot);
        saved[f->entry]++;
        fprintf(native_log,"%s %05X %05X %05X %05X %04X",f->phase,f->site,f->entry,previous,here,sp);
        for (int i=0;i<6;i++) fprintf(native_log," %04X",f->regs[i]);
        fprintf(native_log," %04X %04X %04X %04X %04X %04X",R(af),R(bc),R(de),R(hl),R(ix),R(iy));
        for (int a=0x8000;a<0xf000;a++) {
            byte b=f->ram[(a-0x8000)^0x4000];
            if (RAM(a)!=b) fprintf(native_log," %04X:%02X>%02X",a,b,RAM(a));
        }
        fputc('\n',native_log);
    }
    if (here>=524288 || !watched[here] || saved[here]>=3 || depth>=96 ||
        sp<0x8000 || sp>0xfffd || previous_sp!=sp+2 ||
        (op!=0xcd && (op&0xc7)!=0xc4) || previous_pc>=0x7ffd ||
        RAM(sp)+256*RAM(sp+1)!=previous_pc+3 ||
        calc->mem[offset_of(previous_pc+1)]+256*calc->mem[offset_of(previous_pc+2)]!=R(pc)) return;
    Frame *f=&frames[depth++];
    f->snapshot=tilem_calc_copy(calc);
    if (!f->snapshot) exit(15);
    f->sp=sp; f->site=previous; f->entry=here;
    f->continuation=offset_of(previous_pc+3);
    f->phase=phase;
    unsigned regs[]={R(af),R(bc),R(de),R(hl),R(ix),R(iy)};
    memcpy(f->regs,regs,sizeof regs);
    memcpy(f->ram,calc->ram,sizeof f->ram);
}
