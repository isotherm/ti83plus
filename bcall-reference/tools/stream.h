// An isolated GrayLink sink for successive Flash transfer blocks.
// Only emit the wire stream to the parent test process for comparison.
static int stream(unsigned id, unsigned page) {
    if(id!=0x4f30 && id!=0x4f36 && id!=0x4f39)return 2;
    byte original[524288];
    memcpy(original,calc->mem,sizeof original);
    setup(id);
    R(af)=page<<8;
    R(bc)=0; R(de)=3; R(hl)=0xa000;
    calc->z80.r.im=1;
    calc->hw.z80_out(calc,3,0x0b);
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
    tilem_linkport_graylink_reset(calc);
    static const byte reply[]={0x73,0x56,0,0,0x73,9,0,0,0x73,0x56,0,0};
    unsigned sent=0,n=0,blocks=0,delay=0;
    for(unsigned i=0;i<250000000 && R(pc)!=0x9d98;i++) {
        int v=tilem_linkport_graylink_get_byte(calc);
        if(v>=0){ putchar(v); n++; delay=0; }
        unsigned size=id==0x4f30?128:256;
        if(id==0x4f39 && n==4 && !sent && (R(pc)==0x4481 || R(pc)==0x43b3))sent=8;
        if((sent==0 && n==16 && R(pc)==0x4481) ||
           (sent==8 && (n==26+size || n==4) && (R(pc)==0x4481 || R(pc)==0x43b3)) ||
           (sent>0 && sent!=8)) {
            if(tilem_linkport_graylink_ready(calc) &&
               !tilem_linkport_graylink_send_byte(calc,reply[sent]) && ++sent==12) {
                sent=n=0; blocks++;
            }
        }
        if(++delay>500000)break;
        tilem_z80_run(calc,1,NULL);
    }
    fprintf(stderr,"%04X blocks=%u pc=%04X sp=%04X sent=%u n=%u AF=%04X\n",
            id,blocks,R(pc),R(sp),sent,n,R(af));
    return (R(pc)!=0x9d98 || R(sp)!=0xff00 || calc->mempagemap[1]!=1 ||
            n || sent || calc->linkport.graylinkoutbits ||
            memcmp(original,calc->mem,sizeof original))?5:0;
}
