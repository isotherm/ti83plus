static void fields(void){
    dispatch(0x5101);digit(0x8478,5);M(0x8479)=127;
    putword(0x9824,0xa200);putword(0x9826,0xb000);putword(0x9828,0xb000);
    finish();assert(!memcmp(&M(0x8478),"\x00\x80\x31\x62\x27\x76",6));
    for(int i=-2;i<=2;i++){
        dispatch(0x5101);digit(0x8478,i<0?-i:i);M(0x8478)=i<0?128:0;
        putword(0x9824,0xa200);putword(0x9826,0xb000);putword(0x9828,0xb000);
        finish();assert(!M(0x8478) && M(0x8479)==128+i && !memcmp(&M(0x847a),"\x10\0\0\0\0\0\0",7));
    }
    for(int i=0;i<2;i++)for(int j=0;j<2;j++){
        dispatch(j?0x50f8:0x50f5);M(0x8a0b)=0xff;M(0x8a06)=1;
        M(0x8479)=i?0x5d:0x41;reach(0x4dd2);
        assert(c->mempagemap[1]==0x3c && M(0x8672)==0x15 && !(M(0x8a06)&1));
        assert(M(0x8a0b)==(j?0xe1:0xf9|(i?2:4)));
    }
    for(int i=0;i<4;i++){
        dispatch(0x50ef);R(af)=i<<8;R(de)=0x1234;
        memcpy(&M(0x8478),"\024NOAPP   ",9);
        finish();assert(R(af)==0x134 && R(de)==i*256);
    }
    for(int split=0;split<2;split++){
        dispatch(0x5365);M(0x8a04)=2*split;R(bc)=0x280;R(hl)=0xa000;
        memset(c->lcdmem,0,c->hw.lcdmemsize);
        for(int i=0;i<24;i++)M(0xa000+i)=i+1;
        finish();assert(R(hl)==0xa018);
        for(int i=0;i<24;i++){
            int want=split?(i%12<6?i+1:0):i+1;
            assert(c->lcdmem[(1+i/12)*c->lcd.rowstride+i%12]==want);
        }
    }
    for(int i=0;i<2;i++){
        dispatch(0x5140);R(af)=(0x21-i)<<8;M(0x89f3)=2*i;
        for(int j=0;j<7;j++)digit(0x9055+9*j,j+1);
        reach(i?0x76f0:0x7345);
        for(int j=0;j<7;j++){
            assert(!M(0x97b1+9*j) && M(0x9055+9*j)==64*i);
            assert(!memcmp(&M(0x97b2+9*j),&M(0x9056+9*j),8));
        }
    }
    dispatch(0x5134);M(0x9652)=0xff;
    reach(0x31d2);
    assert(!M(0x9652) && !memcmp(&M(0x848e),"GROUP",6));
    for(int i=1;i<=3;i++){
        dispatch(0x53cb);R(bc)=i<<8;memcpy(&M(0xa000),"_ABC",4);
        for(int j=1;j<=i;j++){
            reach(0x3cd6);
            assert(R(af)>>8==64+j && R(hl)==0xa000+j && M(0x9b72)==8);
            tilem_z80_run(c,1,NULL);
        }
        finish();assert(R(hl)==0xa000+i && !(M(0x8a22)&0xc4) && !(M(0x8a14)&0x12));
    }
    for(int i=0;i<=2;i++){
        dispatch(0x53ce);putword(0x844b,0x0201);
        putword(0xa000,i);memcpy(&M(0xa002),"12",2);
        if(i){
            reach(0x3d60);assert(getword(0x86d7)==0x0102);
            reach(0x3c0a);assert(M(0x865f)==1 && M(0x8660)==0x31);
        }
        finish();assert(getword(0x844b)==0x0201 && M(0x89fd)&4);
        assert(R(hl)==0xa000+(i?2+i:1));
    }
    for(int i=0;i<256;i++){
        dispatch(0x513d);R(af)=i<<8;
        if(i<32||i>44)reach(0x272a);
        else{
            unsigned target=getword(0x735b+2*(i-32));
            reach(target);assert(R(hl)==target && c->mempagemap[1]==0x39);
        }
    }
    for(int j=0;j<3;j++){
        unsigned k=(unsigned[]){0x5257,0x5260,0x5311}[j];
        dispatch(k);M(0x8a31)=8;
        putword(0x9c16,0x1234);putword(0x9c18,0x4567);putword(0x9c1a,0x89ab);
        M(0x9c13)=0x80;putword(0x9c14,0xb000);putword(0x9c1e,0xab00);
        finish();
        assert(R(bc)==0x1234 && R(hl)==0x4567 && R(de)==0x89ab && !(R(af)&0xff01));
        assert(M(0x9c13)==(j==1?0x80:0) && getword(0x9c14)==(j==1?0xb000:0));
        assert(getword(0x9c1e)==(j==1?0:0xab00));
    }
    for(int j=0;j<5;j++){
        dispatch(0x5308);M(0x9c26)=j?2:0;M(0x9c75)=j>1?8:0;
        M(0x82a9)=j==2?2:j==4?1:0;putword(0x82a7,j==4?0x82b2:0x82aa);
        memset(&M(0x82aa),0xcc,24);R(af)=0x4200;R(bc)=0x1200;
        if(j<3){
            finish();assert((R(af)&0xff01)==(j==0?0x101:j==1?0x201:0x501));
            assert(R(bc)==0x1200 && R(de)==0x6789 && R(hl)==0xa000 && M(0x82aa)==0xcc);
        }else{
            reach(0x5a84);
            assert(M(0x82a9)==j-2 && getword(0x82a7)==(j==4?0x82aa:0x82b2));
            assert(!memcmp(&M(j==4?0x82b2:0x82aa),"\x12\0\x42\0\0\0\0\0",8));
        }
    }
    for(int j=0;j<=20;j++){
        dispatch(0x51d3);M(0x96fc)=j;
        reach(0x5674);assert(R(bc)>>8==(j<10?6:128+j/10) && M(0x86d7)==87 && M(0x86d8)==0);
        tilem_z80_run(c,1,NULL);reach(0x5674);
        assert(R(bc)>>8==128+j%10 && M(0x86d7)==91 && M(0x86d8)==0);finish();
    }
    for(int j=0;j<3;j++){
        dispatch(0x522d);putword(0x96fe,j==0?0:j==1?24:1234);
        if(j){
            reach(0x3cd6);assert(R(af)>>8==40);
            reach(0x55de);
        }
        reach(0x3fdc);assert(R(af)>>8==61);finish();
    }
}
