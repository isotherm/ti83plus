static void scroll(void){
    for(int i=0;i<3;i++){
        setup((unsigned[]){0x5392,0x53e6,0x5404}[i],8);
        for(int y=0;y<64;y++)memset(c->lcdmem+y*c->lcd.rowstride,y+1,12);
        R(bc)=i==2?0x0d02:0x0302;
        M(0x9d14)=10;putword(0x9d15,12);memcpy(&M(0x8478),"TEST",4);
        through(0x9d8d);
        assert(R(bc)==(i==1?0x0302:2) && getword(0x9d15)==(i==2?10:12));
        for(int y=0;y<64;y++)for(int b=0;b<12;b++)
            assert(c->lcdmem[y*c->lcd.rowstride+b]==(i!=1&&y>=62?0:y>=8&&y<=10?y+3:y+1));
        assert(!memcmp(&M(0x8478),"TEST",4));
    }
    for(int j=0;j<3;j++){
        setup(0x53a1,0);putword(0x8daf,0xa000);putword(0xa007,j==2?88:24);putword(0xa009,1234);
        M(0x8da3)=64;M(0x8a34)=j?32:0;putword(0x9d10,0x1234);putword(0x9d12,0x1234);
        through(0x9d8d);
        assert(getword(0x9d10)==(j==0?0x1234:j==1?24:63) && getword(0x9d12)==(j?1234:0x1234));
    }
    for(int i=0;i<2;i++){
        setup(0x53f2,0);M(0x844b)=4;M(0x8a39)=16*i;M(0x8a1c)|=16;
        through(i?0x7506:0x7400);assert(R(af)>>8==4 && !(M(0x8a1c)&16));
        setup(0x5419,0);M(0x8a39)|=16;M(0x8a1c)|=16;M(0x8e29)=0;
        through(0x9d8d);assert(!(M(0x8a39)&16) && !(M(0x8a1c)&16));
        setup(0x5383,0);M(0x89fc)|=64;M(0x89f9)|=1;
        through(0x9d8d);assert(!(M(0x89fc)&64) && !(M(0x89f9)&1));
        setup(0x5431,0);M(0x859a)=0x49;
        through(0x116c);assert(getword(0x8478)==0x2105);
        through(0x9d8d);assert(M(0x859a)==0x40);
    }
}
