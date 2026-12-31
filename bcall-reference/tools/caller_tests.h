static void install_areaform(void){
    keys("receive","\x36\x28\x03\x09");
    update_test(0,1);
    keys("wake-again","\x29");advance(14000000);
    keys("quit","\x36\x37\x0f\x1a\x0a\x12\x09\x0f");
}

// Send an app via LINK > SEND > Apps from one running TI-OS to another.
static void app_peers(int install){
    if(install)install_areaform();
    TilemCalc *src=calc;
    if(src->mem[0x54000]!=0x80)exit(138);
    keys("link","\x36\x28\x04\x04\x04\x04\x04\x04\x09\x09\x03");
    TilemCalc *dst=calc=tilem_calc_new(TILEM_CALC_TI83P);
    FILE *f=fopen(".cache/ti83plus.rom","rb");
    if(!f || fread(dst->mem,1,524288,f)!=524288 || fclose(f))exit(2);
    tilem_calc_reset(calc);
    memset(calc->ram,0,32768);
    advance(1200000);tilem_keypad_press_key(calc,TILEM_KEY_ON);
    advance(1200000);tilem_keypad_release_key(calc,TILEM_KEY_ON);
    advance(9600000);keys("wake","\x29");advance(6500000);keys("home","\x0f");
    keys("receive","\x36\x28\x03\x09");
    tilem_keypad_press_key(src,9);
    unsigned start=src->z80.clock,base=dst->z80.clock;
    // Observe the sender through its decision to send or skip the field sequence.
    unsigned stage=0;
    // Physical PCs, in order, on the SDK image. Check both header and certificate lookups.
    static const unsigned path[]={0x7ca8c,0x7ca98,0x7cab3,0x7cffc,0x7d004,0x7d012,
                                  0x7d016,0x7d033,0x7d03b,0x7d049,0x7d04d,0x7d0ab,0x7cab6};
    unsigned pos=0;
    int released=0;
    while(src->z80.clock-start<50000000){
        int side=(src->z80.clock-start>dst->z80.clock-base);
        calc=side?dst:src;
        if(!released && src->z80.clock-start>=480000){tilem_keypad_release_key(src,9);released=1;}
        unsigned here=offset_of(R(pc));
        if(here==0x726d6 || here==0x7c86c || here==0x7d31b)exit(139);
        if(!side && stage==2){
            if(here==0x7d01f || here==0x7d061 || here==0x7d08e)exit(146);
            if(pos<sizeof path/sizeof *path && here==path[pos]){
                pos++;
                int z=!!(R(af)&0x40);
                if(here==0x7ca98 && (!z || R(de)!=0x8010 || R(hl)!=0x4006))exit(147);
                if(here==0x7cab3 && (R(hl)!=0x838d || memcmp(&RAM(0x838d),src->mem+0x54006,4)))exit(148);
                if((here==0x7cffc || here==0x7d033) && R(de)!=0x0300)exit(149);
                if((here==0x7d004 && R(de)!=0x0700) || (here==0x7d012 && R(de)!=0x0710) ||
                   (here==0x7d03b && R(de)!=0x0800) || (here==0x7d049 && R(de)!=0x0810))exit(150);
                if((here==0x7d016 || here==0x7d04d || here==0x7cab6) && z)exit(151);
            }
        }
        if(!side){
            if(here==0x71eb6 && !stage && RAM(0x8674)==0x73)stage=1;
            if(here==0x71ecb && stage==1 && R(af)>>8==0x15 && calc->flash.unlock)stage=2;
            if(here==0x71ece && stage==2 && !(R(af)&0x40)){
                stage=3;
                printf("lookup %04X %04X %04X\n",R(af),R(hl),R(sp));
            }
            if(here==0x71f0d && stage==3)break;
        }
        if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL))exit(10);
        TilemCalc *peer=side?src:dst;
        if(peer->linkport.extlines!=calc->linkport.lines)tilem_linkport_blacklink_set_lines(peer,calc->linkport.lines);
    }
    if(pos!=sizeof path/sizeof *path || stage!=3 || calc!=src || offset_of(R(pc))!=0x71f0d)exit(140);
    puts("8096 field=4006 appID=match standard=NZ custom=NZ result=NZ");
    puts("peer 73 71ECB 71ECE 71F0D");
    tilem_calc_free(dst);
}

// TiLP's 83 Plus VAR announcement only. The virtual sender sends no data.
static void var_prefix(void){
    static const byte request[]={0x23,6,10,0,232,0,0x25,0,0,4,0,0x40,0,0,0x51,1};
    static const byte expected[]={0x73,0x56,0,0,0x73,9,10,0};
    unsigned sent=0,rx=0,delay=0,stage=0;
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
    tilem_linkport_graylink_reset(calc);
    for(unsigned i=0;i<5000000;i++){
        unsigned pc=offset_of(R(pc));
        if(pc==0x71887 || pc==0x7c86c || pc==0x7d31b || pc==0x726d6)exit(141);
        if(pc==0x71799 && R(af)>>8==0x25 && !stage)stage=1;
        if(pc==0x717ec && stage==1 && calc->flash.unlock)stage=2;
        if(pc==0x717ef && stage==2 && R(af)==0xff90)stage=3;
        if(pc==0x717f1 && stage==3)stage=4;
        int v=tilem_linkport_graylink_get_byte(calc);
        if(v>=0){
            if(v!=expected[rx++])exit(142);
            if(rx==sizeof expected){
                if(sent!=sizeof request || stage!=4)exit(143);
                puts("VAR 71799 717EC 717EF 717F1 ACK CTS");
                return;
            }
        }
        if(++delay>100 && sent<sizeof request && tilem_linkport_graylink_ready(calc) &&
           !tilem_linkport_graylink_send_byte(calc,request[sent])){sent++;delay=0;}
        if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL) &
           ~(TILEM_STOP_LINK_READ_BYTE|TILEM_STOP_LINK_WRITE_BYTE))exit(144);
    }
    exit(145);
}
