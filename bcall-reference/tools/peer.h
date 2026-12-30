// Isolated virtual GrayLink peer. Feed a byte stream only after an optional
// outgoing prefix and optional receiving PC. Do not patch OS port routines.
static struct {
    unsigned enabled,wait,pc,n,used,count,staged,final_pc,repeat;
    byte in[1024],out[1024];
} peer;
static void peer_setup(int enabled) {
    memset(&peer,0,sizeof peer);
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_NONE;
    if(!enabled) return;
    peer.enabled=1;
    if ((enabled&1024) && scanf("%x%x",&peer.staged,&peer.final_pc)!=2) exit(27);
    calc->z80.r.im=1;
    if(scanf("%x%x%x",&peer.wait,&peer.pc,&peer.n)!=3 || peer.n>sizeof peer.in) exit(21);
    if(peer.wait==0xffff){peer.repeat=peer.pc;peer.wait=0;}
    for(unsigned i=0;i<peer.n;i++) {
        unsigned v;
        if(scanf("%x",&v)!=1 || v>255) exit(22);
        peer.in[i]=v;
    }
    if(peer.pc==0x43b3)calc->hw.z80_out(calc,3,0x0b);
    calc->linkport.linkemu=TILEM_LINK_EMULATOR_GRAY;
    tilem_linkport_graylink_reset(calc);
}
static void peer_step(void) {
    // Upper word = received prefix length (default ACK + CTS). Lower = outgoing threshold.
    if(peer.staged && peer.used==(peer.staged>>16 ? peer.staged>>16 : 8)) {
        peer.wait=peer.staged&65535; peer.pc=peer.final_pc; peer.staged=0;
    }
    if(peer.count>=peer.wait && peer.pc==R(pc)) peer.pc=0;
    if(peer.repeat && peer.used && peer.used%4==0 && !peer.pc && R(pc)!=peer.repeat)peer.pc=peer.repeat;
    int value=tilem_linkport_graylink_get_byte(calc);
    if(value>=0) {
        if(peer.count==sizeof peer.out) exit(23);
        peer.out[peer.count++]=value;
    }
    if(!peer.pc && peer.count>=peer.wait && peer.used<peer.n && tilem_linkport_graylink_ready(calc))
        if(!tilem_linkport_graylink_send_byte(calc,peer.in[peer.used]))peer.used++;
}
static void peer_result(void) {
    fprintf(stdout," %u/%u/",peer.used,calc->linkport.graylinkoutbits);
    for(unsigned i=0;i<peer.count;i++) printf("%02x",peer.out[i]);
}
