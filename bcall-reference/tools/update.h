// A virtual cable connected to an unmodified TI-OS receiver. The official
// transfer runs entirely in a fresh emulator process, with no ROM writeback.
static void update_test(int replay,int app){
    unsigned stride=app?154:282, blocks=app?128:898;
    unsigned length=stride*blocks+4, replies=blocks*12+4;
    static byte wire[898*282+4];
    FILE *file=fopen(app?".cache/area.wire":".cache/update.wire","rb");
    if(!file||fread(wire,1,length,file)!=length||fgetc(file)!=EOF)exit(91);
    fclose(file);
    int silent=live_mode==8||live_mode==9;
    if(silent){
        // PC83FDEV in TI's include. Only the device byte of each packet differs.
        for(unsigned i=0;i<blocks;i++)
            wire[i*stride]=wire[i*stride+16]=wire[i*stride+20]=0x23;
        wire[blocks*stride]=0x23;
    }
    unsigned delay=0;
    if(replay){
        file=fopen(".cache/update-delay","r");
        if(!file||fscanf(file,"%u",&delay)!=1||fclose(file))exit(93);
        file=fopen(".cache/update-8072.sav","rb");
        if(!file||tilem_calc_load_state(calc,NULL,file)||fclose(file)||offset_of(R(pc))!=0x7db48)exit(93);
        tilem_keypad_press_key(calc,TILEM_KEY_ENTER);
    }
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
    tilem_linkport_graylink_reset(calc);
    unsigned n=replay?16:0,rx=replay?4:0,last=replay?0x2b1c:0;
    TilemCalc *copy=NULL;
    unsigned caller=0,sp=0,entry=0,visits=0;
    for(unsigned i=0;i<1500000000;i++){
        unsigned here=offset_of(R(pc));
        if(copy){
            if(copy->z80.r.pc.w.l!=R(pc)||copy->z80.r.sp.w.l!=R(sp)||copy->mempagemap[R(pc)>>14]!=calc->mempagemap[R(pc)>>14])exit(94);
            if(R(pc)==caller && R(sp)==sp+2){
                if(memcmp(copy->mem,calc->mem,524288)||memcmp(copy->ram,calc->ram,32768)||copy->z80.r.af.w.l!=R(af))exit(95);
                fprintf(logfile,"return %05X %05X %04X %04X\n",entry,here,R(sp),R(af));
                tilem_calc_free(copy);copy=NULL;
            }
        }
        if(here==0x7d183||here==0x7d16b||here==0x7ea8f){
            if(copy)exit(96);
            caller=word_at(R(sp));sp=R(sp);entry=here;
            copy=tilem_calc_copy(calc);
        }
        if(here==0x7db48 && ++visits==1 && !replay && !silent){
            if(!tilem_linkport_graylink_ready(calc))exit(97);
            file=fopen(".cache/update-8072.sav","wb");
            if(!file||tilem_calc_save_state(calc,NULL,file)||fclose(file))exit(98);
            file=fopen(".cache/update-delay","w");
            if(!file||fprintf(file,"%u",delay)<0||fclose(file))exit(98);
            fprintf(logfile,"snapshot %u %04X %04X %04X %04X\n",delay,R(af),R(bc),R(de),R(hl));
        }
        if(here!=last)switch(here){
            case 0x726d6:case 0x776c6:case 0x7db48:case 0x7dd05:case 0x7ccde:
            case 0x7c86c:case 0x7d183:case 0x7d16b:case 0x7ea8f:case 0x7d31b:
                fprintf(logfile,"visit %05X %05X %04X %u %u\n",last,here,R(sp),n,rx);
                fflush(logfile);break;
        }
        last=here;
        int v=tilem_linkport_graylink_get_byte(calc);
        if(v>=0){
            fprintf(logfile,"rx %u %02X\n",n,v);rx++;delay=0;
        }
        unsigned k=n/stride, pos=n%stride;
        if(delay>=100 && n<length && rx>=k*12+(pos>=16?8:0) && tilem_linkport_graylink_ready(calc) &&
           !tilem_linkport_graylink_send_byte(calc,wire[n])){
            n++;delay=0;
        }
        if(!app && rx==4 && n==16 && delay==150000){tilem_keypad_press_key(calc,TILEM_KEY_ENTER);}
        if(!app && ((rx==5 && !delay) || delay==200000))tilem_keypad_release_key(calc,TILEM_KEY_ENTER);
        if(n==length && rx==replies && calc->z80.halted && delay>100000)break;
        if(copy && tilem_z80_run(copy,1,NULL))exit(99);
        if(++delay>(n==length?180000000:4500000))break;
        if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL) & ~(TILEM_STOP_LINK_READ_BYTE|TILEM_STOP_LINK_WRITE_BYTE))exit(92);
    }
    fprintf(logfile,"stop %05X %u %u %d\n",last,n,rx,calc->z80.halted);
    fflush(logfile);
    if(n!=length||rx!=replies||copy||!calc->z80.halted)exit(100);
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_NONE;
    if(app){
        file=fopen(".cache/ti-areaform.rom","rb");
        byte expected[16384];
        if(!file||fseek(file,0x54000,SEEK_SET)||fread(expected,1,16384,file)!=16384||fclose(file))exit(101);
        if(memcmp(expected,calc->mem+0x54000,16384))exit(102);
        fprintf(logfile,"installed AreaForm 16384\n");
        return;
    }
    keys("wake119","\x29");
    advance(14000000);
    keys("answer119","\x0f\x1a\x0a\x12\x09");
    R(pc)=0x9d8a;memcpy(&RAM(0x9d8a),"\xef\x6f\x4c",3);
    reach(0x9d8d,500);
    fprintf(logfile,"version %02X %02X\n",R(af)>>8,R(bc)>>8);
}

// Compare the official AreaForm header against the isolated $50CB entry.
// Stop after a single request. No app contents are offered on this path.
static void compare_header(void){
    byte header[16],response[7];
    FILE *file=fopen(".cache/area.wire","rb");
    if(!file||fread(header,1,16,file)!=16||fclose(file))exit(103);
    unsigned sp=R(sp),reads=0,writes=0,sent=0,delay=0;
    R(pc)=0x9d8a;memcpy(&RAM(0x9d8a),"\xef\xcb\x50",3);
    R(bc)=3;
    reach(0x76c6,500);
    if(offset_of(R(pc))!=0x776c6)exit(104);
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
    tilem_linkport_graylink_reset(calc);
    for(unsigned i=0;i<5000000 && R(pc)!=0x9d8d;i++){
        if(offset_of(R(pc))==0x7043a)reads++;
        int v=tilem_linkport_graylink_get_byte(calc);
        if(v>=0){
            if(writes>=sizeof response)exit(105);
            response[writes++]=v;
            delay=0;
        }
        if(delay>=100 && sent<16 && tilem_linkport_graylink_ready(calc) &&
           !tilem_linkport_graylink_send_byte(calc,header[sent])){
            sent++;delay=0;
        }
        delay++;
        if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL) & ~(TILEM_STOP_LINK_READ_BYTE|TILEM_STOP_LINK_WRITE_BYTE))exit(106);
    }
    if(R(pc)!=0x9d8d||R(sp)!=sp||R(af)>>8!=0x23||RAM(0x86dd)!=0x23||
       reads!=17||writes!=7||sent!=16||memcmp(response,"\x5b\x04\0\0\0\x71\xcd",7))exit(107);
    fprintf(logfile,"request %u reads %u reply %u status %02X sp %04X\n",sent,reads,writes,R(af)>>8,R(sp));
}
