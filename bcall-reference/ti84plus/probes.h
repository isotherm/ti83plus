// Small, isolated contracts. Never enter extrapolated code beyond the table.
static void finish(void) {
    reach(0x9d98);
    assert(R(sp)==0xff00 && c->mempagemap[1]==1);
}
#include "changes.h"
#include "services.h"
#include "fields.h"
#include "graph.h"
#include "device.h"
static void probes(void) {
    changes();
    services();
    fields();
    graph_commands();
    device();
    dispatch(0x5380);
    for(int i=0;i<25;i++) M(0x8dc4+i)=i+1;
    M(0x8a1d)=0x55; finish();
    for(int i=0;i<4;i++) assert(M(0x965d+i)==i+1);
    for(int i=0;i<21;i++) assert(M(0x8daf+i)==i+5);
    assert(M(0x8a1d)==0x54);
    dispatch(0x543d);
    R(af)=0x0800; M(0x8a22)=0x80; M(0x9b72)=7;
    for(int i=0;i<8;i++) M(0xa000+i)=i+1;
    M(0x8667)=0x55; finish();
    for(int i=0;i<8;i++) assert(M(0x865f+i)==i+1);
    assert(M(0x8667)==0x55 && !(M(0x8a22)&128) && !(M(0x89ef)&1));
    dispatch(0x531a); R(af)=0x0200; finish(); assert(M(0x847a)==0x23);
    dispatch(0x5200); M(0x858d)=0x99; M(0x858e)=0x5f; finish(); assert(!R(hl) && (R(af)&64));
    dispatch(0x5203); M(0x858d)=0x53; M(0x858e)=0x5d; finish(); assert(!R(hl) && (R(af)&64));
    dispatch(0x520f); M(0x89fe)=0xff; finish(); assert(M(0x89fe)==0xfd);
    dispatch(0x5371);
    M(0x96f5)=0xa1; M(0x96f9)=0xa2; R(bc)=3;
    memcpy(&M(0xa200),"1234",4); finish();
    assert(!memcmp(&M(0xa100),"123",3) && M(0x96f6)==3 && M(0x96f7)==0xa1 &&
           M(0x96f8)==3 && M(0x96f9)==0xa2);
    dispatch(0x538f); M(0x9d15)=8; M(0x8e04)=42; finish();
    assert(M(0x8dfa)==0 && M(0x8dfb)==8 && M(0x8dfc)==95 && M(0x8dfd)==54 && !M(0x8e04));
    dispatch(0x5434); M(0x8dbf)=0xa2; M(0x8db2)=0xa5; finish();
    assert(M(0x96f5)==0xa2 && M(0x96f7)==0xa2 && M(0x96f9)==0xa5 && M(0x96fb)==0xa5);
    dispatch(0x541c); M(0x89fe)=0xff; finish(); assert(M(0x89fe)==0xc0);
    dispatch(0x45d3); finish(); assert(M(0x85de)==0x46);
    dispatch(0x49e4); finish(); assert(M(0x8595)==0xf2 && M(0x8596)==0x27);
    dispatch(0x4c6f); finish(); assert(R(af)>>8==2 && R(bc)>>8==0x35);
    dispatch(0x50e0); finish(); assert((R(af)&0xff40)==0x4240);
    for(int i=0;i<2;i++) {
        for(int k=0x4f2a;k<=0x50e6;k+=0x50e6-0x4f2a) {
            dispatch(k);
            unsigned af=R(af)=i?0xff01:0x1240;
            finish();
            assert(R(af)==af && R(bc)==0x1345 && R(de)==0x6789 && R(hl)==0xa000);
        }
        dispatch(0x530b); R(af)=i<<8; M(0x9c75)=0xf7; finish(); assert(M(0x9c75)==0xf7+i*8);
        dispatch(0x53ef); M(0x8a10)=i*4; finish(); assert(M(0x8a34)==i*2);
        dispatch(0x5317); R(af)=(1+i)<<8; finish();
        assert(M(0x8478)==3 && M(0x8479)==0x5e && M(0x847a)==0x20+2*i && !M(0x847b));
        dispatch(0x5314); R(af)=(1+i)<<8; finish();
        assert(M(0x8478)==3 && M(0x8479)==0x5e && M(0x847a)==0x40+i);
        dispatch(0x5122); M(0x89f5)=i?0xff:0; finish();
        assert(M(0x89f5)==(i?0xef:0x10));
        for(int k=0x5146;k<=0x5149;k+=3) {
            dispatch(k); M(0x8a2f)=i?0xff:0; finish();
            assert(M(0x8a2f)==((i?0xbf:0)|(k==0x5149?64:0)));
        }
        dispatch(0x51f1); R(af)=i*0x900; finish();
        assert(M(0x8479)==0x5c && M(0x847a)==9*i && !M(0x847b));
        dispatch(0x51a6); M(0x8660)=42; finish();
        assert(M(0x865f)=='?' && !M(0x8660));
        dispatch(0x5242); R(af)=i*0xff00; finish(); assert(R(af)>>8==6);
        dispatch(0x528a); R(af)=0x0700; R(hl)=0x4567; M(0x8a2a)=i*0x80; finish();
        assert(M(0x9bd4)==0x67 && M(0x9bd5)==0x45 && M(0x9bd6)==7 && M(0x8a2a)==i*0x80+1);
        dispatch(0x528d); M(0x8a2a)=i*0x80+1; M(0x9bd6)=7; finish();
        assert(M(0x8a2a)==i*0x80 && M(0x9bd6)==7);
        dispatch(0x52e1); M(0x9c75)=i*16; finish(); assert(!!(R(af)&64)==!i);
        dispatch(0x5329); memset(&M(0x9775),0x55,27); finish();
        for(int j=-1;j<=25;j++) assert(M(0x9776+j)==(j<0||j==25?0x55:j<22?0:6));
        dispatch(0x53fb); finish(); assert(R(af)>>8==0x46);
        dispatch(0x5350); R(af)=i?0xc600:0x8a00; M(0x8db5)=0x10;
        M(0x8dc2)=0x34; M(0x8dc3)=0x12; finish();
        assert(M(0x8529)==0x34 && M(0x852a)==0x12 && !(R(af)>>8));
        dispatch(0x5161); M(0x8a2f)=i*4; finish();
        assert(M(0x8478)==0 && M(0x8479)==0x81 && M(0x847a)==(i?0x24:0x12));
    }
    for(int i=0;i<4;i++) {
        dispatch(0x5155); M(0x8a2f)=i; finish();
        assert(M(0x8479)==0x80 && M(0x847a)==((i&1)?(i==3?0x30:0x20):0x10));
    }
}
