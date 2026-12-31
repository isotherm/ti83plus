static void focused(void){
    for(int i=0;i<3;i++){
        setup(0x51bb,i+4);through(i?0x4a27:0x4c06);assert(R(af)>>8==i+4);
        setup(0x53f8,0);M(0x8a34)=i?32:0;M(0x859a)=i==2?0x49:0x40;
        through((int[]){0x3d1e,0x3b92,0x5b9c}[i]);if(i==2)assert(R(hl)==0x9872);
        setup(0x541f,i?0xfe:0);M(0x8446)=i==2?0xbd:0;
        through(i==2?0x3112:0x31ae);assert(R(af)>>8==(i?0xfe:0));
        setup(0x5410,0);M(0x8a24)=i==1;M(0x8a35)=i==2?16:0;
        M(0x89f2)=0;M(0x89fc)=4;through(i?0x9d8d:0x346c);
        assert(!!(M(0x89f2)&2)==!i && !!(M(0x89fc)&4)==!!i);
        setup(0x52c3,0);M(0x96fc)=1;
        if(i==1)M(0xfd2b)=7;
        if(i==2)memcpy(&M(0x9711),"XYZAB",5);
        through(i==1?0x3256:0x9d8d);if(i!=1)assert(R(af)&64);
    }
    for(int i=0;i<2;i++){
        setup(0x53fe,0);M(0x859a)=i?0x40:0x44;
        if(M(0x8a34)&32)through(i?0x2cec:0x310c);
        setup(0x5425,0);M(0x8a35)&=~32;M(0x89f2)=4*i;
        through(i?0x9d8d:0x1f37);
        setup(0x51b5,0x4a);through(0x9d8d);assert(R(af)&64);
        setup(0x51b5,i);through(0x79cd);assert(R(af)>>8==i);
        setup(i?0x51ee:0x52b4,0);through(0x75c0);assert(M(0x89f5)&8);
        through(0x9d8d);assert(R(bc)==3 && R(hl)==0xa000);
        setup(0x520c,i?4:8);through(i?0x21cd:0x6ef8);
        setup(0x5206,0);M(0x89f1)&=~4;through(0x27f3);assert(R(hl)==0x49db);
        setup(0x5209,0);M(0x89fe)|=1;through(0x9d8d);assert(!(M(0x89fe)&1));
    }
    setup(0x5212,0);through(0x1155);assert(R(hl)==20);through(0x361c);
    assert(getword(0x9706)==R(hl) && M(0x89f5)&64);through(0x9d8d);assert(M(0x89f1)&4);
    setup(0x51d9,0);through(0x2202);assert(R(hl)==0x2883);through(0x9d8d);
    setup(0x51c1,0);through(0x9d8d);assert(M(0x844b)==7);
    setup(0x51d6,0);through(0x9d8d);assert(!memcmp(&M(0x9d65),"SET CLOCK",9));
    for(int i=0;i<=4;i++){
        setup(0x51c4,i);through(0x9d8d);
        int field=((int[]){2,3,2,0,4})[i];
        assert(M(0x97a2)==field && getword(0x97a3)==0x656a+15*field);
    }
    for(int i=0;i<=8;i++){
        setup(0x534a,0xce + i);through(i?0x7d3c:0x7bdc);
        if(i)assert((R(af)>>8)==((int[]){0,2,3,4,5,8,10,1,0})[i]);
    }
    for(int n=1;n<=5;n++){
        setup(0x5347,n);through(0x9d8d);
        for(int a=0x9152;a<=0x915b;a+=9)assert(getword(a+1)==((int[]){0,0x1080,0x507f,0x337f,0x257f,0x207f})[n]);
        if(n==2){
            assert(getword(0x8f52)==0x5023 && getword(0x8f5b)==0x5023 && getword(0x8f6d)==0x5015 && getword(0x8f76)==0x5015);
            assert(M(0x8f50)==0x98 && M(0x8f59)==0x18 && M(0x8f6b)==0x98 && M(0x8f74)==0x18);
        }
    }
    setup(0x5347,0);through(0x27f2);assert(R(af)>>8==0x82);
}
