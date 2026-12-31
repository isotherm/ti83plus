// TilEm model 4 has no peer for these USB registers. Supply just the status
// bits under test and inspect the OS writes. All other ports retain TilEm I/O.
static byte (*native_in)(TilemCalc*,dword);
static void (*native_out)(TilemCalc*,dword,byte);
static byte status_in[256],last_out[256],fifo[256];
static unsigned sent,fifo_port;
static int usb_port(unsigned a){
    return (a>=0x4a && a<=0x5b)||(a>=0x80 && a<=0xa2);
}
static byte usb_in(TilemCalc *t,dword p){
    return usb_port(p&255)?status_in[p&255]:native_in(t,p);
}
static void usb_out(TilemCalc *t,dword p,byte value){
    unsigned a=p&255;
    if(!usb_port(a)){native_out(t,p,value);return;}
    if(a==0xa1||a==0xa2){
        assert(sent<256);fifo_port=a;fifo[sent++]=value;
    }
    last_out[a]=value;
}
static void device(void){
    native_in=c->hw.z80_in;native_out=c->hw.z80_out;
    c->hw.z80_in=usb_in;c->hw.z80_out=usb_out;
    for(int i=0;i<2;i++){
        dispatch(0x530e);status_in[0x81]=i?0x40:0;
        finish();assert(R(af)>>8==0x42 && R(bc)==0x1345 && !!(R(af)&64)==!i);
        dispatch(0x5290);status_in[0x4c]=i?0x1a:0x5a;
        M(0x9c28)=0x77;finish();assert(R(af)&64 && M(0x9c28)==0x77);
        dispatch(0x5290);M(0x8a31)=8;finish();assert(R(af)&1);
        dispatch(0x5293);status_in[0x54]=0x10;status_in[0x8f]=4*i;status_in[0x81]=0x40;
        if(i)reach(0x4cb9);else finish();
        assert(M(0x9c28)==5 && last_out[0x54]==0x11 && last_out[0x81]==0x41+i);
        for(int j=0;j<5;j++){
            int n=(int[]){1,63,64,65,129}[j];
            dispatch(0x50f2);c->hw.z80_out(c,3,0);c->z80.r.im=1;
            status_in[0x82]=6;R(hl)=0x8100;R(de)=n;sent=0;
            for(int m=0;m<n;m++)c->ram[3*16384+0x100+m]=m+1;
            finish();
            assert(sent==n && fifo_port==0xa1+i);
            for(int m=0;m<n;m++)assert(fifo[m]==m+1);
        }
    }
    c->hw.z80_in=native_in;c->hw.z80_out=native_out;
    for(int j=0;j<3;j++){
        dispatch(j?0x5266:0x5263);R(bc)=(j==1?0x29:0x2a)<<8;
        reach(0x2d3a);assert(M(0x82a3)==(j==1?0x29:0x2a));
        finish();assert(R(af)>>8==1 && M(0x82a3)==7);
    }
    for(int j=0;j<4;j++){
        dispatch(0x5269);R(bc)=0x0103;R(hl)=0xa000;
        byte records[]={1,0x42,3,0,0x34,0x12,0x78,0x56};
        if(j==0)records[0]=0;
        memcpy(&M(0xa000),records,sizeof records);
        putword(0x9c16,j==1?0:0x1234);putword(0x9c18,j==2?0:0x5678);
        finish();assert(R(bc)==0x0103 && R(hl)==0xa000);
        assert(R(af)>>8==(j==0?0:j==3?0x42:1) && !!(R(af)&64)==(j==0||j==3));
    }
}
