// Follow long rendering paths with the actual home-screen VAT and context callbacks.
static void through(unsigned pc){
    unsigned n=600000;
    while(--n && R(pc)!=pc && R(pc)!=0x27f2)tilem_z80_run(c,1,NULL);
    if(R(pc)!=pc)fprintf(stderr,"display %04X missed %04X at %04X AF %04X\n",getword(0x9d8b),pc,R(pc),R(af));
    assert(R(pc)==pc);
    if(pc==0x9d8d)assert(R(sp)==0xff00);
}
static void display(void){
    for(int j=0;j<2;j++){
        setup(0x52d8,0);M(0x89f3)=(M(0x89f3)&0xbf)|(j?64:0);
        through(0x7664);assert(R(af)>>8=='X');tilem_z80_run(c,1,NULL);
        through(0x7669);assert(R(af)>>8=='=');
        if(!j)through(0x7838);
        through(0x9d8d);
        setup(0x513a,'Q');R(hl)=0xa000;integer(0xa000,7);integer(0x8b5a,2);
        M(0x8a04)=j?2:0;
        through(0x3cd6);assert(R(af)>>8=='Q');
        through(0x4141);through(0x3cd6);assert(R(af)>>8=='p');
        through(0x9d8d);
    }
    setup(0x5107,0);
    unsigned fps=getword(0x9824);
    for(int j=0;j<3;j++)integer(fps+j*9,j+1);
    putword(0x9824,fps+27);
    through(0x64f2);assert(M(0x847a)==0x20);
    through(0x61d2);assert(!memcmp(&M(R(hl)),"max",4));
    through(0x6503);assert(R(af)>>8=='<');
    through(0x6521);through(0x652c);assert(M(0x847a)==0x10);
    through(0x61d2);assert(!memcmp(&M(R(hl)),"min",4));through(0x9d8d);
    for(int i=2;i<=4;i++){
        setup(0x430f,0);memcpy(&M(0x8478),"\0X\0",3);through(0x9d8d);integer(R(de),i);
        R(pc)=0x9d8a;putword(0x9d8b,0x5104);putword(0x8e65,i);
        integer(getword(0x9824),i);putword(0x9824,getword(0x9824)+9);
        through(0x6495);assert(getword(0x8e65)==i);
        through(0x64c3);
        const char *labels[]={"Q1","Med","Q3"};assert(!strcmp((char *)&M(R(hl)),labels[i-2]));
        through(0x9d8d);
    }
    setup(0x5113,0);through(0x9d8d);
    assert(getword(0x8478)==0x2d03 && M(0x847a)==0 && R(af)&1);
    setup(0x4330,0);R(hl)=3;memcpy(&M(0x8478),"\3-\0",3);through(0x9d8d);
    R(pc)=0x9d8a;putword(0x9d8b,0x5113);through(0x1321);through(0x9d8d);
    R(pc)=0x9d8a;through(0x9d8d);assert(R(af)&1);
    setup(0x5125,0);
    through(0x116c);assert(R(hl)==0 && getword(0x8478)==0x2305);
    tilem_z80_run(c,1,NULL);through(0x116c);assert(getword(0x8478)==0x2105);
    through(0x9d8d);assert(M(0x859a)==0x40);
    setup(0x5305,0);M(0x85fd)=0x45;
    through(0x9d8d);assert(!M(0x85fd) && !(M(0x89f1)&16) && !(M(0x8a04)&16) && !(M(0x8a07)&4) && M(0x8a0d)&128);
    for(int j=0;j<3;j++){
        setup(0x51f4,0);R(de)=j<<8;M(0x92fc)=2;M(0x97a6)=8;
        through(0x60df);assert(R(ix)==0x92c9+17*j && M(0x92fc)==j);
        through(0x6101);assert(M(0x97a6)==7);through(0x9d8d);
        assert(M(0x92fc)==2 && M(0x97a6)==8);
    }
    for(int j=0;j<4;j++){
        setup(0x5323,0);R(bc)=j*256;M(0x8a0a)&=254;M(0x89f0)&=251;
        memset(&M(0xffed),0xaa,10);
        through(0x9d8d);
        assert(getword(0x85bc)==0xffed && getword(0xfff5)==0x90c);
        assert(!memcmp(&M(0xffed),"\0\0\0\0\0\0\0\0",8));
        assert((M(0x8a0a)&1)==j/2 && (M(0x89f0)&4)==4*(j%2));
    }
    setup(0x52db,0);M(0x8a04)|=3;M(0x8a14)|=0xe0;M(0x9c87)=41;
    through(0x9d8d);assert(!(M(0x8a04)&3) && !(M(0x8a14)&0xe0) && !M(0x9c87));
    setup(0x5335,0);integer(0x8f50,2);integer(0x8f59,3);
    through(0x9d8d);
    assert(!memcmp(&M(0x8f50),"\x80\x81\x10",3) && !memcmp(&M(0x8f59),"\0\x81\x10",3));
    setup(0x51d0,0);putword(0x844b,0x0201);M(0x97a7)=3;
    unsigned context=getword(0x979f),window=getword(0x8d0b);
    through(0x4136);through(0x9d8d);
    assert(getword(0x844b)==0x0201 && M(0x97a7)==3 && getword(0x979f)==context && getword(0x8d0b)==window && M(0x97a6)==8);
    for(int i=0;i<2;i++){
        setup(i?0x5188:0x536e,0);integer(0x8478,7);
        through(0x4e01);assert(!M(0x82b0) && !M(0x97a7));
        through(0x4e11);through(0x4e14);assert(M(0x848e)=='7');
        if(i)through(0x5eb0);
        through(0x9d8d);
        if(i)assert(!(M(0x89f9)&128) && !(M(0x89f1)&8));
    }
    for(int j=0;j<4;j++){
        setup(0x5194,j==0?0:j==1?9:1);
        R(bc)=(j==2?17:3)<<8;
        if(j==3){through(0x4b0d);assert(getword(0x844b)==0x0200);}
        else through(0x270d);
    }
}
