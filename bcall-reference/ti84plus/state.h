// Exercise stateful services with the OS's home VAT and edit buffers in place.
static void states(void){
    for(int i=0;i<2;i++){
        setup(0x521b,i?0x32:0);M(0x89f7)&=~1;through(0x9d8d);
        assert(R(af)>>8==0x82 && R(af)&64 && R(hl)==0xa000 && R(bc)==3);
        setup(0x521b,0x32);M(0x89f7)|=1;through(0x723e);assert(R(de)==0x8280);
        setup(0x521e,0);M(0x89f7)&=~1;through(0x721c);assert(M(0x89f7)&1);
        setup(0x5215,0x85);M(0x9652)=5;M(0x89f7)=i;putword(0x9828,0xa100);M(0xa101)=0;
        through(i?0x2719:0x700d);if(!i)assert(R(bc)==0x8501);
        setup(0x5341,i);through(0x45cd);assert(getword(R(sp)+4)==getword(0x982a) && getword(R(sp)+2)>>8==i);
        setup(0x52fc,0);R(hl)=0xa234+i;R(bc)=0x3123+i;through(0x9d8d);
        assert(R(hl)==0xa234+i && R(bc)==0x3123+i && R(af)&64);
        setup(0x5374,i?3:4);M(0x8a1c)|=24;through(0x7935);
        assert(!(M(0x8a1c)&24) && R(af)>>8==(i?3:4));
        setup(0x5359,i);M(0x8a0e)&=127;through(0x5c52);assert(M(0x8a0e)&128);
        if(M(0x8a34)&32){through(0x5be2);assert(R(hl)==0x8508);}
        through(0x9d8d);
        setup(0x536b,0);M(0x8e29)=i;through(i?0x214f:0x9d8d);
        assert(getword(0x8478)==0x2305);
        setup(0x53a4,0);M(0x8a34)=32*i;M(0x8a39)&=~8;
        through(i?0x1f37:0x7990);
        setup(0x5395,0);M(0x8a10)|=2;M(0x8a1d)&=~5;through(0x507f);
        assert(!(M(0x8a10)&2) && (M(0x8a1d)&5)==5);
        setup(0x5398,0);M(0x859a)=0x49;M(0x8dfd)=7+i;through(i?0x47a1:0x6dff);
        setup(0x539b,0);R(hl)=0xa000;putword(0xa000,i);M(0xa002)=0x32;
        through(0x114a);assert(getword(0x9311)==0xa000);
        through(0x9d8d);assert(!(R(af)&1));
        setup(0x540a,0x42);M(0x8a1d)|=16;putword(0x8e1b,getword(0x8db7));putword(0x96f4,0xa000);
        putword(0x86e0,4);R(af)|=i;through(0x9d8d);assert(getword(0x86e0)==3+2*i && R(hl)==0xa000 && R(af)==0x4200+i);
    }
    setup(0x523c,0);M(0x970f)=0;M(0x96fc)=1;through(0x27f3);assert(R(hl)==0x766);through(0x5860);
    setup(0x524b,0);through(0x35e0);through(0x9d8d);assert(M(0x844b)==1);
    setup(0x524e,0);memcpy(&M(0x84c7),"ABC",4);through(0x5dc4);assert(R(de)==0x84c7);
    setup(0x52a5,0);through(0x27f3);assert(R(hl)==0x6f4c);through(0x45a9);assert(c->mempagemap[1]==4);
    setup(0x532f,0);through(0x4aa8);through(0x4364);through(0x9d8d);assert(M(0x89f1)&4);
    setup(0x534d,0);through(0x7aec);assert(getword(0x96f4)==getword(0x96f6));through(0x9d8d);
    setup(0x53aa,0);putword(0x8dbc,0xb000);putword(0x8dbe,0xa000);through(0x4152);assert(R(af)&1);
    setup(0x53bf,0);putword(0x84dd,0xa000);putword(0xa000,0x0203);through(0x113c);
    assert(R(hl)==5 && getword(0x8479)==0x2501);through(0x481e);assert(getword(0x981c)==getword(0x980a)+3 && !memcmp(&M(getword(0x980a)),"\0\0\0\7\7",5));
    setup(0x53e3,0);M(0x8a34)|=2;M(0x8a35)|=32;through(0x506f);assert(!(M(0x8a34)&2) && !(M(0x8a35)&32));
    for(int j=0;j<3;j++){
        setup(((int[]){0x537a,0x53e9,0x5395})[j],0);putword(0xa000,1);M(0xa002)=0x32;
        through(0x9d8d);assert(!(R(af)&1) && getword(0x8dab)==0xa002 && getword(0x8dad)==0xa003);
        if(j!=2)assert(getword(0x847b)==0xa000);
        if(!j)assert(M(0x8478)==3);
    }
    for(int i=0;i<2;i++){
        setup(0x542e,0);M(0x8e29)=1+i;M(0x8e2a)=i;
        byte *h=c->ram+3*16384+0x177e;
        memcpy(h,"\1\0""1\1\0""2",6);putword(0x8da7,0x5781+i*3);
        through(0x9d8d);assert(M(0x8e29)==i && getword(0x8da7)==0x577e + i*3);
        if(i)assert(!memcmp(h,"\1\0""1",3));else assert(R(af)&1);
    }
    for(int i=0;i<256;i++){
        setup(0x5218,i);M(0x89f7)&=~1;
        through(i==0xa2 || (i>=0x22 && i<=0x28)?0x7176:0x69c1);assert(R(af)>>8==i);
    }
}
