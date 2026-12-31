static void plots(void){
    for(int i=0;i<4;i++){
        setup(0x52ba,0);R(hl)=0x92d9;
        M(0x92c9)=0;M(0x92d9)=1;M(0x92ca)=0;M(0x92cf)=1;
        putword(0x9d95,i?3:0);putword(0x9d97,i==1?2:3);
        if(i<2)through(i?0x272e:0x2732);
        else{
            through(0x9d8d);
            assert(getword(0x918e)==0x9d95 && getword(0x9192)==0x9d97);
        }
    }
    for(int mask=0;mask<8;mask++)for(int i=1;i<=3;i++){
        setup(0x523f,i);M(0x8d17)=0x51;
        for(int j=0;j<3;j++)M(0x92d9+17*j)=(mask>>j)&1;
        through(0x9d8d);int expected=i-1;
        while(expected && !(mask&(1<<(expected-1))))expected--;
        assert(R(af)>>8==expected && !!(R(af)&64)==!expected);
    }
    for(int j=1;j<=3;j++){
        setup(0x52c6,0);M(0x8e63)=j;M(0x92d9+17*(j-1))=0;
        M(0x8a03)|=8;R(hl)=0x92c9+(j-1)*17;
        through(0x0010);assert(M(0x8479)==0x26+j);through(0x9d8d);
        assert(!(M(0x8a03)&8));
    }
    for(int j=0;j<4;j++){
        setup(0x52a2,0);
        integer(0x8e6a,0);integer(0x8f6b,0);integer(0x9152,1);integer(0x915b,1);
        putword(0x8d18,0x0101);putword(0x8d1a,j==0?0x0103:j==1?0x0305:j==2?0x0301:0x0303);
        if(j==0){through(0x2742);continue;}
        through(0x9d8d);
        int slope=j==1?2:j==2?0:1;
        integer(0xb000,slope);assert(!memcmp(&M(0x8635),&M(0xb000),9));
        if(slope)M(0xb000)=128;
        assert(!memcmp(&M(0x863e),&M(0xb000),9));
    }
    for(int j=0;j<2;j++){
        setup(0x529f,0);integer(0x8635,2);integer(0x863e,3);if(j)M(0x863e)=128;
        through(0x9d8d);
        assert(!strcmp((char *)&M(0x860f),j?"Y=2X-3":"Y=2X+3"));
        setup(0x52a8,0);M(0x8634)=j;integer(0x8635,2);integer(0x863e,3);M(0x89fc)&=0xbf;
        if(j){through(0x2742);continue;}
        through(0x701a);unsigned eq=R(de);
        through(0x7021);assert(getword(eq-2)==4 && !memcmp(&M(eq),"2Xp3",4));
    }
    for(int j=0;j<2;j++){
        setup(0x52ab,0);M(0x85fd)=j?0x1e:0x1f;integer(0x8635,2);integer(0x863e,3);
        through(0x703a);assert(M(0x847a)==(j?0x20:0x30));
        through(0x9d8d);assert(M(getword(0x96f4))==(j?'2':'3') && getword(0x96f6)==getword(0x96f4));
    }
    for(int j=1;j<=3;j++)for(int arg=0;arg<3;arg++){
        setup(0x522a,arg);M(0x8e63)=j;int f=0x92ca+17*(j-1)+5*arg;
        M(f)=arg;putword(0x8d18,0x3412);through(0x6679);
        assert(getword(0x8479)==0x5d+arg*256);
        through(0x9d8d);assert(getword(0x8d18)==0x3412);
        setup(0x522a,arg);M(0x8e63)=j;M(f)=15;through(0x9d8d);
        assert(R(hl)==f && R(af)&64);
    }
    for(int i=0;i<4;i++){
        setup(0x52ae,0);M(0x8e63)=1;M(0x92c9)=(int[]){0,2,2,5}[i];
        M(0x92d4)=i==1?0x31:2;
        through(0x6668);assert(getword(0x86d7)==50);
        if(i==0||i==2){through(0x676c);assert(getword(0x86d7)==74);}
        through(0x9d8d);
    }
}
