static void integer(unsigned a,int v){
    char s[16];int n=snprintf(s,sizeof s,"%d",v);
    memset(&M(a),0,9);M(a+1)=127+n;
    for(int i=0;i<n;i++)M(a+2+i/2)|=(s[i]-'0')<<(i%2?0:4);
}
static void numeric(void){
    const byte logs[][9]={{0,0x80},{0,0x7f,0x30,0x10,0x29,0x99,0x56,0x63,0x98},
        {0,0x7f,0x47,0x71,0x21,0x25,0x47,0x19,0x66},{0,0x7f,0x60,0x20,0x59,0x99,0x13,0x27,0x96},{0,0x80,0x10}};
    for(int i=1;i<=5;i++){
        setup(0x50fe,0);integer(0x8478,i==5?10:i);
        unsigned limit=400000;
        while(--limit && R(pc)!=0x9d8d)tilem_z80_run(c,1,NULL);
        assert(limit && R(sp)==0xff00 && !memcmp(&M(0x8478),logs[i-1],9));
    }
    setup(0x50fe,0);integer(0x8478,0);reach(0x270d);
    for(int i=0;i<2;i++){
        setup(0x511c,0);putword(0x844b,1);M(0x89fe)=2;
        memcpy(&M(0x8518)," Xmin=123       ",16);M(0x851d)=i?'?':'=';
        reach(0x9d8d);
        assert(getword(0x844b)==0x0601 && M(0x97a7)==6 && !(M(0x89fe)&2) && getword(0x97a8)==0xfffa);
        setup(0x511f,0);R(hl)=0xa000;M(0x89fe)=2;putword(0x844b,0x201);
        memcpy(&M(0xa000),"ABC",4);memset(&M(0x8518),'X',16);
        putword(0x97ac,1);putword(0x97aa,0);M(0x97a6)=8;
        for(int j=0;j<3;j++){
            reach(0x5d18);assert(R(af)>>8==65+j);tilem_z80_run(c,1,NULL);
        }
        reach(0x61a2);reach(0x9d8d);
        assert(getword(0x844b)==0x0201 && !(M(0x89fe)&2));
    }
    // k, two stacked arguments, OP1, expected status (-1 domain, 0 list, 1..7 weekday).
    int examples[][5]={
        {0x5170,23,59,58,0},{0x5170,24,0,0,-1},{0x5170,23,60,1,-1},
        {0x5170,0,0,60,-1},{0x5170,0,0,0,0},
        {0x516a,2024,2,29,0},{0x516a,2023,2,29,-1},{0x516a,2024,2,30,-1},
        {0x516a,2024,13,1,-1},{0x516a,2024,1,1,0},
        {0x514c,2024,2,29,5},{0x514c,2024,3,3,1},{0x514c,2024,3,2,7},
        {0x514c,2023,2,29,-1}
    };
    for(unsigned i=0;i<sizeof examples/sizeof examples[0];i++){
        int *v=examples[i];setup(v[0],3);
        // Start at day 1 plus 42 seconds, with the emulated clock stopped.
        c->hw.z80_out(c,0x40,0);
        for(int j=0;j<4;j++)c->hw.z80_out(c,0x41+j,(86442u>>(8*j))&255);
        c->hw.z80_out(c,0x40,2);c->hw.z80_out(c,0x40,0);
        unsigned p=getword(0x9824);
        integer(p,v[1]);integer(p+9,v[2]);putword(0x9824,p+18);integer(0x8478,v[3]);
        unsigned n=3000000;
        while(--n && R(pc)!=0x9d8d && R(pc)!=0x27f2 && R(pc)!=0x270d)tilem_z80_run(c,1,NULL);
        if(R(pc)!=(v[4]<0?0x270d:0x9d8d))fprintf(stderr,"calendar %d pc %04x\n",i,R(pc));
        assert(n && R(pc)==(v[4]<0?0x270d:0x9d8d));
        if(v[4]<0)continue;
        assert(R(sp)==0xff00);
        if(v[4]){
            integer(0xb000,v[4]);
            assert(getword(0x9824)==p && !memcmp(&M(0x8478),&M(0xb000),9));
        }else{
            assert(getword(0x9824)==p+29 && getword(p)==3 && getword(0x8478)==0x2401);
            for(int j=0;j<3;j++){
                integer(0xb000,v[j+1]);
                assert(!memcmp(&M(p+2+9*j),&M(0xb000),9));
            }
            unsigned rtc=0;
            for(int j=0;j<4;j++)rtc|=(unsigned)c->hw.z80_in(c,0x45+j)<<(8*j);
            unsigned expected=v[0]==0x5170?86400+3600*v[1]+60*v[2]+v[3]:
                (v[2]==2?0x33162000:0x32c85780)+42;
            assert(rtc==expected);
        }
    }
    for(int i=0;i<9;i++){
        setup(0x53e0,0);int a=i<5?i*2+1:7;
        integer(0x8478,a);integer(0x8483,3);
        if(i>=5){M(0x8478)=i&1?128:0;M(0x8483)=i&2?128:0;}
        reach(0x9d8d);
        integer(0xb000,a/3);assert(!memcmp(&M(0x8478),&M(0xb000),9));
    }
    setup(0x53e0,0);integer(0x8478,1);integer(0x8483,0);reach(0x2705);
}
