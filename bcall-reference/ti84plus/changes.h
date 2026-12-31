// Model-specific assertions where the original examples used 1.16 offsets.
static void putword(unsigned a,unsigned v){M(a)=v;M(a+1)=v>>8;}
static unsigned getword(unsigned a){return M(a)+256*M(a+1);}
static void changes(void){
    for(int i=0;i<5;i++){
        int v=(int[]){7,8,12,15,16}[i];
        dispatch(0x4f72);putword(0x9bd4,0x5678);M(0x9bd6)=v;M(0x9bd7)=0x47;M(0x9bdb)=0x57;
        finish();assert(getword(0x9bd4)==0x5678 && M(0x9bd7)==v && M(0x9bdb)==0x57);
        dispatch(0x4f75);R(af)=0xf00;R(bc)=3;
        putword(0x9bd4,0x5678);M(0x9bd6)=M(0x9bd7)=v;M(0x9bdb)=0x57;
        finish();assert(getword(0x9bd4)==0x5678 && M(0x9bdb)==0x57);
        assert(M(0x9bd6)==(v<8||v>15?v:v<=12?v+3:255) && M(0x9bd7)==(v>12&&v<=15?255:v));
    }
    for(int i=0;i<2;i++){
        dispatch(0x49ea);M(0x89f9)=0;M(0x858a)=i;
        memset(c->lcdmem,0,c->hw.lcdmemsize);
        memset(c->ram+3*16384+0x1a7e,0x51,768);
        memset(c->ram+3*16384+0x1bfe,0x92,384);
        R(af)=0x42c5;putword(0x85e3,0x3412);finish();
        assert(R(af)==0x42c5 && getword(0x89fc)==0x1234);
        for(int y=0;y<64;y++)for(int j=0;j<12;j++)
            assert(c->lcdmem[y*c->lcd.rowstride+j]==(y<32?(i?0:0x51):0x92));
    }
    for(int i=0;i<3;i++) {
        dispatch(0x4a65);
        putword(0x858d,0x5b48+i); finish();
        assert(R(hl)==((i-1)&65535) && !!(R(af)&64)==(i==1));
        dispatch(0x42a9);
        byte *bank=c->ram+3*16384+0x177e;
        memcpy(bank,"\2\0xy\1\0z",7);
        R(af)=(i+1)<<8; finish();
        assert(R(hl)==0x577e + (i==0?0:i==1?4:7));
        dispatch(0x50bc);
        c->ram[3*16384+i]=0x51+i;
        M(0x8230+i)=0x44;
        R(af)=i<<8; finish();
        assert(R(hl)==0x8000+i && R(af)>>8==0x51+i);
    }
    unsigned ends[]={0x5ac1,0x5ab9,0x5a67,0x5a5f,0x5ac0,0};
    for(int i=0;i<6;i++){
        dispatch(0x4b3d); R(bc)=ends[i]; finish();
        assert(!!(R(af)&64)==(i<2));
    }
    for(int i=0;i<3;i++){
        dispatch(0x4aa7);
        putword(0x9824,0xa200); putword(0x9826,0xb000); putword(0x9828,0xb000);
        putword(0x965b,0xa000); putword(0x965d,0xa000+257*i);
        M(0x9ccd)=0xc0+i;
        memcpy(&M(0x9652),"ABCDEFGHI",9);
        finish();
        assert(getword(0x9824)==0xa209 && getword(0x9828)==0xaffd);
        assert(!memcmp(&M(0xa200),"ABCDEFGHI",9));
        assert(getword(0xaffe)==257*i && M(0xb000)==0xc0+i);
        dispatch(0x4aa4);
        putword(0x9824,0xa209); putword(0x9826,0xb000); putword(0x9828,0xaffd);
        putword(0xaffe,257*i); M(0xb000)=0xc0+i;
        reach(0x5ae3);
        assert(getword(0x9828)==0xb000 && M(0x9ccd)==0xc0+i && R(bc)==257*i);
    }
}
