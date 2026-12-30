// Capture the actual token dispatcher reached by a conditional JP. The
// inherited return address belongs to the context, not the jumping site.
static unsigned word_at(unsigned a){return RAM(a)+256u*RAM(a+1);}
typedef struct {
    TilemCalc *result,*native;
    unsigned low,program;
    unsigned count;
    char path[96];
} ParserFixture;
static ParserFixture pending_parser[16];
static unsigned pending_count, parser_count;
static void run_saved_bcall(ParserFixture *f) {
    unsigned sp=R(sp);
    byte backup[3];memcpy(backup,&RAM(0x9d8a),3);
    // Substitute a caller for the return word, then restore bpSave as
    // soon as the dispatcher has consumed the three-byte instruction.
    R(pc)=0x9d8a; R(sp)=sp+2;
    RAM(0x9d8a)=0xef;RAM(0x9d8b)=0xfe;RAM(0x9d8c)=0x4a;
    reach(0x5e22,160);
    if(offset_of(R(pc))!=0x61e22 || R(sp)!=sp-4)exit(45);
    memcpy(&RAM(0x9d8a),backup,3);
    f->count=0;
    for(;f->count<100000;f->count++){
        if(R(pc)==0x9d8d && R(sp)==sp+2)break;
        if(R(sp)<f->low)f->low=R(sp);
        if(offset_of(R(pc))==0x61def){
            if(memcmp(&RAM(0x8478),"\5ABC\0",5))exit(46);
            f->program++;
        }
        if(tilem_z80_run(calc,1,NULL))exit(47);
    }
    if(f->count==100000)exit(48);
}
// Replay one frozen entry without regenerating it or booting the keypad script.
static int frozen_parser(const char *path){
    FILE *state=fopen(path,"rb");
    if(!state||tilem_calc_load_state(calc,NULL,state)||fclose(state))return 82;
    if(offset_of(R(pc))!=0x61e22||R(sp)!=0xffe9||word_at(R(sp))!=0x546)return 83;
    tilem_keypad_press_key(calc,TILEM_KEY_ENTER);
    ParserFixture f={.low=R(sp)};
    run_saved_bcall(&f);
    printf("%04X %04X %04X %04X %04X %04X %04X %u %04X %u ",
           R(af),R(bc),R(de),R(hl),R(ix),R(iy),R(sp),f.count,f.low,f.program);
    for(unsigned i=0;i<16;i++)printf("%02X",RAM(0x8518+i));
    putchar('\n');
    tilem_calc_free(calc);
    return 0;
}
static void replay_parser(ParserFixture *f) {
    TilemCalc *original=calc;
    FILE *state=fopen(f->path,"wb");
    if(!state || tilem_calc_save_state(calc,NULL,state) || fclose(state))exit(41);
    state=fopen(f->path,"rb");
    calc=tilem_calc_new(TILEM_CALC_TI83P);
    memcpy(calc->mem,original->mem,524288);
    if(!state || tilem_calc_load_state(calc,NULL,state) || fclose(state))exit(42);
    tilem_keypad_press_key(calc,TILEM_KEY_ENTER);
    if(memcmp(calc->keypad.keysdown,original->keypad.keysdown,8))exit(52);
    f->native=tilem_calc_copy(original);
    f->low=R(sp);
    f->program=0;
    if(offset_of(R(pc))!=0x61e22 || memcmp(calc->ram,original->ram,32768))exit(43);
    unsigned sp=R(sp), start=word_at(0x965b),cur=word_at(0x965d),end=word_at(0x965f);
    if(start<0x8000 || start>cur || cur>end || end-start>40 || RAM(cur)!=(R(af)>>8))exit(44);
    fprintf(logfile,"in %u %s %05X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X ",
            parser_count,phase,previous,sp,R(af),R(bc),R(de),R(hl),R(ix),R(iy),start,cur,end,word_at(0x9824),word_at(0x9828));
    for(unsigned i=start;i<=end;i++)fprintf(logfile,"%02X",RAM(i));
    fputc('\n',logfile);
    run_saved_bcall(f);
    f->result=calc;
    calc=original;
}
static void live_step(unsigned here) {
    if(here==0x61e22){
        if((previous!=0x619de && previous!=0x619e3)||previous_sp!=R(sp)||
           R(sp)!=0xffe9 || word_at(R(sp))!=0x546 || pending_count>=16)exit(49);
        ParserFixture *f=&pending_parser[pending_count++];
        snprintf(f->path,sizeof f->path,".cache/parser-%02u.sav",++parser_count);
        replay_parser(f);
    }
    // The independent native replay advances in lockstep with the original.
    for(unsigned i=0;i<pending_count;i++){
        TilemCalc *c=pending_parser[i].native;
        if(c->z80.r.pc.w.l!=R(pc) || c->z80.r.sp.w.l!=R(sp) ||
           c->mempagemap[R(pc)>>14]!=calc->mempagemap[R(pc)>>14])exit(53);
        if(here==0x546){
            if(memcmp(c->ram,calc->ram,32768))exit(54);
            tilem_calc_free(c);
        }else if(tilem_z80_run(c,c->z80.halted?100:1,NULL))exit(55);
    }
    if(here!=0x546 || !pending_count)return;
    if(previous!=0x7a8 || R(sp)!=0xffeb)exit(50);
    for(unsigned i=0;i<pending_count;i++){
        ParserFixture *f=&pending_parser[i];
        TilemCalc *other=f->result;
#define SAME(name) (R(name)==other->z80.r.name.w.l)
        if(!SAME(af)||!SAME(bc)||!SAME(de)||!SAME(hl)||!SAME(ix)||!SAME(iy)||!SAME(sp)||
           calc->z80.r.iff1!=other->z80.r.iff1||memcmp(calc->mempagemap,other->mempagemap,4))exit(51);
#undef SAME
        unsigned diff=0;
        for(unsigned a=0x8000;a<=0xffff;a++){
            if(RAM(a)==other->ram[(a-0x8000)^0x4000])continue;
            if(a<f->low || a>=R(sp))exit(56);
            diff++;
        }
        if(memcmp(calc->mem,other->mem,524288) || memcmp(calc->lcdmem,other->lcdmem,calc->hw.lcdmemsize))exit(57);
        fprintf(logfile,"out %u %u %04X %04X %04X %04X %04X %04X %04X %u %04X %u ",
            parser_count-pending_count+i+1,f->count,R(sp),R(af),R(bc),R(de),R(hl),R(ix),R(iy),diff,f->low,f->program);
        for(int j=0;j<32;j++)fprintf(logfile,"%02X",RAM(0x8508+j));
        fputc('\n',logfile);
        tilem_calc_free(other);
    }
    pending_count=0;
}
