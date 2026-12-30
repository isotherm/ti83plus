// Run an actual tokenized program through ExecuteNewPrgm and the TI-OS monitor.
// Log dispatch, indirect transfer, and inherited continuations separately.
static void program_case(const char *name,const byte *tokens,unsigned length){
    TilemCalc *home=calc;
    calc=tilem_calc_copy(home);
    // A deleted local Q=7 record in otherwise empty user archive space.
    int gc=tokens[0]==0xbb && tokens[1]==0xce;
    int yes=!strcmp(name,"collect");
    const byte deleted[]={0xf0,0xf0,18,0,0,0,0,1,64,12,81,0,0,0,128,112,0,0,0,0,0,0};
    if(gc){
        for(unsigned j=0;j<sizeof deleted;j++)if(calc->mem[0x30000+j]!=255)exit(84);
        memcpy(calc->mem+0x30000,deleted,sizeof deleted);
    }
    unsigned erased=0;
    unsigned sp=R(sp);
    byte backup[3];memcpy(backup,&RAM(0x9d8a),3);
    R(pc)=0x9d8a;
    memcpy(&RAM(0x9d8a),"\xef\x6e\x47",3);
    reach(0x9d8d,150000);
    if(R(sp)!=sp)exit(60);
    memcpy(&RAM(0xa000),"ABC\0",4);
    RAM(0xa004)=length;RAM(0xa005)=0;
    memcpy(&RAM(0xa006),tokens,length);
    R(pc)=0x9d8a;R(hl)=0xa000;R(af)=0x600;
    memcpy(&RAM(0x9d8a),"\xef\x3c\x4c",3);
    reach(0x199c,500);
    memcpy(&RAM(0x9d8a),backup,3);
    fprintf(logfile,"%s source ",name);
    for(unsigned i=0;i<length;i++)fprintf(logfile,"%02X",tokens[i]);
    fputc('\n',logfile);
    unsigned begin=calc->z80.clock,prev=0,started=0;
    unsigned next=0;
    const unsigned keys[]={gc&&!yes?0x22:0x1a,0xa,0x12,9};
    int interactive=tokens[0]==0xdc||tokens[0]==0xdd;
    while((unsigned)(calc->z80.clock-begin)<(gc?65000000:25000000)){
        if((interactive||gc) && next<(gc?2:8) && calc->z80.clock-begin>3500000+next*600000){
            if(next%2)tilem_keypad_release_key(calc,keys[next/2]);
            else tilem_keypad_press_key(calc,keys[next/2]);
            next++;
        }
        unsigned off=offset_of(R(pc));
        if(gc && off==0x7cb6f && (R(af)>>8)==0x0c){
            if(erased||R(hl)!=0x4000||R(sp)!=0xffcd)exit(85);
            erased=1;
        }
        if(gc && erased==1 && prev==0x7cb7a){
            if(off!=0x2b9e||R(sp)!=0xffcf||R(af)!=0x0044)exit(86);
            for(unsigned j=0;j<sizeof deleted;j++)if(calc->mem[0x30000+j]!=255)exit(87);
            erased=2;
        }
        if(interactive && (off==0x63ef5||off==0x63efb||off==0x63eff||off==0x60476||off==0x604da))
            fprintf(logfile,"%s input %05X %05X %04X %04X %02X\n",name,prev,off,R(sp),word_at(R(sp)),RAM(0x89f9));
        if(off==0x69d01||off==0x69ee2||off==0x62e69||off==0x62fe2)started=1;
        if(started && (off==0x69d01||off==0x69ee2||off==0x62e69||off==0x62fe2||
           prev==0x62ffc||prev==0x69d28||prev==0x69eec||
           off==0x62e99||(off==0x62844&&prev==0x60ff3)||(off==0x2b9e&&(prev==0x2228||prev==0x695e3)&&R(sp)>=0xffd7)||off==0x546))
            fprintf(logfile,"%s step %05X %05X %04X %04X %04X %04X %04X %04X\n",
                    name,prev,off,R(sp),word_at(R(sp)),R(af),R(bc),R(de),R(hl));
        prev=off;
        if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL))exit(61);
    }
    if(!started||R(sp)!=sp||RAM(0x859a)!=0x40||RAM(0x86dd))exit(62);
    if(gc){
        if(erased!=(yes?2:0))exit(88);
        for(unsigned j=0;j<524288;j++){
            byte want=(!yes && j>=0x30000 && j<0x30000+sizeof deleted)?deleted[j-0x30000]:home->mem[j];
            if(calc->mem[j]!=want)exit(89);
        }
        fprintf(logfile,"%s archive %s\n",name,yes?"erased":"unchanged");
    }
    fprintf(logfile,"%s screen ",name);
    for(int j=0;j<128;j++)fprintf(logfile,"%02X",RAM(0x8508+j));
    fputc('\n',logfile);
    tilem_calc_free(calc);calc=home;
}
#define PROGRAM(name,bytes) program_case(name,(const byte *)(bytes),sizeof(bytes)-1)
static void programs(void){
    PROGRAM("collect","\xbb\xce");
    PROGRAM("cancel","\xbb\xce");
    PROGRAM("input","\xdc\x58\x3f\xde\x58");
    PROGRAM("prompt","\xdd\x58\x3f\xde\x58");
    PROGRAM("string","\xdc\xaa\x00\x3f\xde\xaa\x00");
    PROGRAM("display","\xde\x33\x70\x32");
    PROGRAM("normal","\xbb\x1b\x30\x11");
    PROGRAM("student","\xbb\x1c\x30\x2b\x31\x11");
    PROGRAM("zero","\xbb\x3b\x30\x2b\x31\x2b\x30\x2b\x31\x2b\x31\x2b\x30\x11");
    PROGRAM("one","\xbb\x3b\x30\x2b\x31\x2b\x31\x2b\x31\x2b\x31\x2b\x30\x11");
}
#undef PROGRAM
