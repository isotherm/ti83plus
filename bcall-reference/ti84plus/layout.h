// Run the OS call site as well as the standalone $5437 tests in services.h.
static void layout(void){
    for(unsigned code=0x1f;code<=0x2a;code++){
        setup(0x532f,0);through(0x4152);assert(c->mempagemap[1]==0x34);
        R(pc)=0x46b6;R(af)=code<<8;R(de)=0x1234;
        putword(0x8daf,0xa000);putword(0x8dbc,0xa080);putword(0xa000,0x1234);
        for(int i=0;i<4;i++)putword(0xa014+2*i,0x701+i);
        through(0x46c2);
        int slot=code==0x29?4:code==0x22?3:code==0x23||code==0x24||code==0x28?2:1;
        assert(R(de)==0x700+slot && R(hl)==0xa014+2*slot);
    }
    for(int i=0;i<12;i++){
        setup(0x53bf,0);putword(0x84dd,0x8850);putword(0x8850,0x0203);
        for(int j=0;j<6;j++)integer(0x8852+9*j,j==i%6?123:j+1);
        M(0x8a39)=(M(0x8a39)&~4)|(i>=6?4:0);M(0x8a34)|=32;
        through(0x9d8d);unsigned p=getword(0x980a);
        assert(R(ix)==0xa200 && R(bc)==R(hl) && R(hl)==(i<6?11:60));
        for(int j=0;j<3;j++)assert(M(p+j)==(j==i%3?3:1)*(i<6?1:6));
        assert(getword(0x981c)==p+3 && M(p+3)==7 && M(p+4)==7);
    }
}
static void matrix(void){
    for(int i=0;i<2;i++){
        setup(0x4321,0);R(hl)=i?0x0c01:0x0203;
        memset(&M(0x8478),0,11);M(0x8478)=2;M(0x8479)=0x5c;M(0x847a)=9*i;
        through(0x9d8d);assert(getword(R(de))==(i?0xc01:0x203));
        invoke(0x51e5,i*9);putword(0x844b,0);M(0x89fd)|=2;
        memset(&M(0x8508),0xff,16);through(0x9d8d);
        assert(M(0x844c)==9+i && M(0x8508)==32);
        assert(!memcmp(&M(0x850e),i?"12\t1":"2\t3",3+i));
        for(int j=9+i;j<16;j++)assert(M(0x8508+j)==32);
    }
}
