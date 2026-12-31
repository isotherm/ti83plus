// A single synthetic, header-only RTS on the pinned SDK image. No data phase.
static void native_rts(void){
    static const byte request[]={8,0xc9,7,0,232,0,0,0,0x25,0,0,13,1};
    static const byte reply[]={0x73,0x56,0,0,0x73,9,7,0};
    static byte initial[524288];
    memcpy(initial,calc->mem,sizeof initial);
    unsigned sent=0,rx=0,delay=0,caller=0,steps=0,read_seen=0;
    TilemCalc *copy=NULL;
    // Monitor the stock OS. The harness never changes the Flash lock.
    unsigned initial_access=calc->flash.unlock, changes=0,access=initial_access;
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
    tilem_linkport_graylink_reset(calc);
    for(unsigned i=0;i<5000000;i++){
        unsigned here=offset_of(R(pc));
        if(!copy && calc->flash.unlock!=access){
            changes++;
            access=calc->flash.unlock;
        }
        if(here==0x7196d){
            if(caller || sent!=sizeof request || rx!=4 || RAM(0x8674)!=8 ||
               RAM(0x8675)!=0xc9 || RAM(0x8681)!=0x25)exit(114);
            caller=here;
        }
        if(here==0x7dd05){
            if(!caller || copy || !tilem_linkport_graylink_ready(calc))exit(115);
            fprintf(logfile,"access %u %u %u\n",initial_access,changes,access);
            const char *path=".cache/rts-8081.sav";
            FILE *state=fopen(path,"wb");
            if(!state || tilem_calc_save_state(calc,NULL,state) || fclose(state))exit(116);
            copy=tilem_calc_new(TILEM_CALC_TI83P);
            memcpy(copy->mem,initial,sizeof initial);
            state=fopen(path,"rb");
            if(!state || tilem_calc_load_state(copy,NULL,state) || fclose(state) ||
               memcmp(calc->ram,copy->ram,32768))exit(117);
            copy->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
            tilem_linkport_graylink_reset(copy);
            fprintf(logfile,"entry %05X %05X %04X %04X %04X %04X %04X %04X %04X %u\n",
                    caller,here,R(sp),R(af),R(bc),R(de),R(hl),R(ix),R(iy),calc->flash.unlock);
        }
        if(copy){
            if(copy->z80.r.pc.w.l!=R(pc) || copy->z80.r.sp.w.l!=R(sp) ||
               copy->z80.r.af.w.l!=R(af) || copy->flash.unlock!=calc->flash.unlock ||
               memcmp(copy->mempagemap,calc->mempagemap,4*sizeof(calc->mempagemap[0])))exit(118);
            if(here==0x7dd0d){
                read_seen++;
                fprintf(logfile,"read %05X %02X\n",here,R(af)>>8);
            }
        }
        int v=tilem_linkport_graylink_get_byte(calc);
        if(copy && tilem_linkport_graylink_get_byte(copy)!=v)exit(119);
        if(v>=0){
            if(v!=reply[rx++])exit(120);
            if(rx==sizeof reply){
                if(!copy || read_seen!=1 || memcmp(copy->ram,calc->ram,32768) ||
                   memcmp(initial,calc->mem,sizeof initial) || memcmp(initial,copy->mem,sizeof initial))exit(121);
                fprintf(logfile,"match %u %05X ",steps,here);
                for(unsigned j=0;j<rx;j++)fprintf(logfile,"%02X",reply[j]);
                fputc('\n',logfile);
                tilem_calc_free(copy);
                return;
            }
        }
        if(++delay>100 && sent<sizeof request && tilem_linkport_graylink_ready(calc) &&
           !tilem_linkport_graylink_send_byte(calc,request[sent])){sent++;delay=0;}
        unsigned clocks=calc->z80.halted?100:1;
        int stop=tilem_z80_run(calc,clocks,NULL);
        if(stop & ~(TILEM_STOP_LINK_READ_BYTE|TILEM_STOP_LINK_WRITE_BYTE))exit(122);
        if(copy){
            if(tilem_z80_run(copy,clocks,NULL)!=stop)exit(123);
            steps++;
        }
    }
    exit(124);
}

// Compare TiLP's 83+ GETCERT request up to the first VAR header only.
static void request_prefix(void){
    static const byte request[]={0x23,0xa2,11,0,0,0,0x27,0,0,0,0,0,0,0,0,0x27,0};
    static const byte response[]={0x73,0x56,0,0,0x73,6,0,0};
    unsigned sent=0,rx=0,delay=0;
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
    tilem_linkport_graylink_reset(calc);
    for(unsigned i=0;i<3000000;i++){
        if(offset_of(R(pc))==0x726d6)exit(125);
        int v=tilem_linkport_graylink_get_byte(calc);
        if(v>=0){
            if(v!=response[rx++])exit(126);
            if(rx==sizeof response){
                if(sent!=sizeof request)exit(127);
                fprintf(logfile,"request %u ACK VAR 0\n",sent);
                return;
            }
        }
        if(++delay>100 && sent<sizeof request && tilem_linkport_graylink_ready(calc) &&
           !tilem_linkport_graylink_send_byte(calc,request[sent])){sent++;delay=0;}
        if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL) &
           ~(TILEM_STOP_LINK_READ_BYTE|TILEM_STOP_LINK_WRITE_BYTE))exit(128);
    }
    exit(129);
}
