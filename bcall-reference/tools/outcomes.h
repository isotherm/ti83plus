// Stock debugger image only. Count framing and checksums, never save payloads.
static int count_transfer(void){
    setup(0x4f2d);
    FILE *ram=fopen(".cache/closed.ram","rb");
    if(!ram||fread(calc->ram,1,32768,ram)!=32768||fclose(ram))return 2;
    R(pc)=0x9d8a;
    memcpy(&RAM(0x9d8a),"\xef\x2d\x4f",3);
    R(af)=256;R(bc)=3;R(de)=0xa100;R(hl)=0xa000;
    calc->z80.r.im=1;
    calc->hw.z80_out(calc,3,0x0b);
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
    tilem_linkport_graylink_reset(calc);
    unsigned n=0,sent=0;
    unsigned frame=0,expected=0,received=0,command=0,sum=0,length=0,checksum=0;
    unsigned pending=0,cts=0,blocks=0;
    for(unsigned i=0;i<80000000;i++){
        if(R(pc)==0x9d8d){
            if(R(sp)!=0xff00||pending||received||command!=0x92||frame!=569||calc->linkport.graylinkoutbits)return 37;
            printf("stop %04X sp=%04X n=%u sent=%u blocks=%u steps=%u\n",R(pc),R(sp),n,sent,blocks,i);return 0;
        }
        int v=tilem_linkport_graylink_get_byte(calc);
        if(v>=0){
            if(received==0){if(v!=0x73)return 31;length=sum=checksum=0;}
            if(received==1)command=v;
            if(!frame && received==6 && v!=0x25)return 34;
            if(received==2)length=v;
            if(received==3){length+=256*v;expected=length?length+6:4;}
            if(received>=4 && received<4+length)sum=(sum+v)&65535;
            if(received==length+4)checksum=v;
            if(received==length+5)checksum+=256*v;
            received++;n++;
            if(received==expected){
                if(sum!=checksum)return 32;
                if(frame==0){
                    if(command!=6||length!=10)return 34;
                }else if(frame%2){
                    if(command!=0x56||length)return 35;
                }else if(command!=0x15 && (command!=0x92||length))return 36;
                if(command==0x15){if(length!=232)return 33;blocks++;}
                if(command==0x06||command==0x15||command==0x92){pending=4;cts=0;}
                if(command!=0x15&&command!=0x56)printf("cmd=%02x length=%u blocks=%u\n",command,length,blocks);
                received=0;frame++;
            }
        }
        if(pending && (pending<4 || (cts||command==0x92 ? R(pc)==0x63b8 : R(pc)==0x4481 ||R(pc)==0x43b3)) && tilem_linkport_graylink_ready(calc)){
            byte b=pending==4?0x73:pending==3?(cts?9:0x56):0;
            if(!tilem_linkport_graylink_send_byte(calc,b)){
                sent++;pending--;
                if(!pending&&!cts&&command!=0x92){pending=4;cts=1;}
            }
        }
        tilem_z80_run(calc,1,NULL);
    }
    return 38;
}

static int stock_outcome(unsigned id,unsigned key){
    if(id!=0x804e&&id!=0x80ae&&id!=0x8081)return 2;
    setup(id);
    R(af)=0x100;R(bc)=3;R(de)=0xa100;R(hl)=0xa000;
    static byte initial[524288];
    memcpy(initial,calc->mem,sizeof initial);
    unsigned scans=0;
    for(unsigned i=0;i<65000000;i++){
        if(id==0x8081 && offset_of(R(pc))==0x7d561){
            if(!scans++ && key)tilem_keypad_press_key(calc,key);
        }
        if(id==0x8081 && offset_of(R(pc))==0x7d56b && key)tilem_keypad_release_key(calc,key);
        if(R(pc)==0x9d98||calc->z80.halted){
            if(memcmp(initial,calc->mem,sizeof initial))return 39;
            printf("%04X %02X:%04X %04X %04X %u %u %u\n",id,calc->mempagemap[R(pc)>>14],R(pc),R(sp),R(af),scans,i,
                   R(bc)==3&&R(de)==0xa100&&R(hl)==0xa000);
            return 0;
        }
        if(tilem_z80_run(calc,1,NULL))return 3;
    }
    return 40;
}

// Count warnings per instance without changing TilEm's memory model.
static TilemCalc *nested_copy;
static unsigned main_reads,copy_reads;
static int nested_boot(void){
    static byte image[524288];
    memcpy(image,calc->mem,sizeof image);
    setup(0x804e);
    R(af)=0x100;R(bc)=3;R(de)=0xa100;R(hl)=0xa000;
    reach(0x49be,5000);
    if(offset_of(R(pc))!=0x7c9be)return 130;
    unsigned sp=R(sp),before=main_reads;
    if(tilem_z80_run(calc,1,NULL) || offset_of(R(pc))!=0x7d31b ||
       R(sp)+2!=sp || word_at(R(sp))!=0x49c1)return 131;
    printf("entry %04X %04X %04X %04X %04X %04X %04X %u %u\n",
           R(sp),R(af),R(bc),R(de),R(hl),R(ix),R(iy),calc->flash.unlock,before);
    const char *path=".cache/nested-80ae.sav";
    FILE *file=fopen(path,"wb");
    if(!file||tilem_calc_save_state(calc,NULL,file)||fclose(file))return 132;
    nested_copy=tilem_calc_new(TILEM_CALC_TI83P);
    TilemCalc *other=nested_copy;
    memcpy(other->mem,image,sizeof image);
    file=fopen(path,"rb");
    if(!file||tilem_calc_load_state(other,NULL,file)||fclose(file)||
       memcmp(other->ram,calc->ram,32768))return 133;
    for(unsigned step=0;step<45000000;step++){
        if(other->z80.r.pc.w.l!=R(pc)||other->z80.r.sp.w.l!=R(sp)||
           other->z80.r.af.w.l!=R(af)||other->flash.unlock!=calc->flash.unlock||
           memcmp(other->mempagemap,calc->mempagemap,4*sizeof(calc->mempagemap[0])))return 134;
        if(offset_of(R(pc))==0x7c9c1 && R(sp)==sp){
            if(memcmp(other->ram,calc->ram,32768)||memcmp(other->mem,image,sizeof image)||
               memcmp(calc->mem,image,sizeof image)||main_reads-before!=copy_reads)return 135;
            printf("return %04X %04X %u %u %u\n",R(sp),R(af),step,main_reads-before,copy_reads);
            tilem_calc_free(other);
            nested_copy=NULL;
            reach(0x9d98,1000);
            printf("outer %04X %04X %u\n",R(sp),R(af),main_reads);
            tilem_calc_free(calc);
            return 0;
        }
        if(tilem_z80_run(calc,1,NULL)||tilem_z80_run(other,1,NULL))return 136;
    }
    return 137;
}
