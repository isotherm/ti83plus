// Two nested handlers. Exercise normal removal and a real error unwind.
static int errorframes(int unwind){
    setup(0x44dd);
    R(pc)=0x9d95;
    memcpy(&RAM(0x9d95),"\xcd\x0c\x26\xcd\x0c\x26\xcd\x32\x26",9);
    memcpy(&RAM(0x9822),"\x00\xa0\x12\xa0\x00\xb0\x06\xb0",8);
    memcpy(&RAM(0x86de),"\x00\xfc",2);
    R(hl)=0xa234;
    reach(0x9d98,500);
    if(R(sp)!=0xfef6||word_at(0x86de)!=0xfef6)return 70;
    R(hl)=0xa345;
    RAM(0x9824)=0x1b;RAM(0x9828)=9;
    reach(0x9d9b,500);
    if(R(sp)!=0xfeec||word_at(0x86de)!=0xfeec||word_at(0xfef0)!=0xfef6)return 71;
    if(unwind){
        RAM(0x9824)=0x24;RAM(0x9828)=12;
        R(pc)=0x252b;
        reach(0xa345,50000);
        if(R(af)>>8!=0x82||RAM(0x86dd)!=0x82||word_at(0x9824)!=0xa01b||word_at(0x9828)!=0xb009)return 72;
    }else reach(0x9d9e,500);
    if(R(sp)!=0xfef6||word_at(0x86de)!=0xfef6)return 73;
    R(pc)=0x2527;
    reach(0xa234,50000);
    if(R(af)>>8!=0x81||RAM(0x86dd)!=0x81||word_at(0x9824)!=0xa012||word_at(0x9828)!=0xb006||
       R(sp)!=0xff00||word_at(0x86de)!=0xfc00)return 74;
    printf("%s %04X %04X %04X %04X\n",unwind?"caught":"removed",R(pc),R(sp),word_at(0x9824),word_at(0x9828));
    return 0;
}

// With no sender attached the link call reports an error and removes its frame.
static int link_error(void){
    setup(0x50cb);
    R(bc)=3;R(hl)=0xa000;R(de)=0xa100;R(af)=0x100;
    RAM(0x9823)=RAM(0x9825)=0xa0;RAM(0x9827)=RAM(0x9829)=0xb0;
    reach(0x76c6,200);
    if(calc->mempagemap[1]!=0x1d)return 78;
    for(unsigned i=0;i<3000000 && offset_of(R(pc))!=0x7775f;i++){
        unsigned off=offset_of(R(pc));
        if(off==0x77816||off==0x776e6||tilem_z80_run(calc,1,NULL))return 79;
    }
    if(offset_of(R(pc))!=0x7775f||RAM(0x86dd)!=0x9f||R(sp)!=0xfef0)return 80;
    reach(0x9d98,100);
    if(R(sp)!=0xff00||R(af)>>8!=0x23||RAM(0x86dd)!=0x23||word_at(0x86de)!=0||calc->mempagemap[1]!=1)return 81;
    printf("%02X %02X %04X\n",R(af)>>8,RAM(0x86dd),R(sp));
    return 0;
}
