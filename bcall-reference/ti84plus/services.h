// Each entry is called through RST 28h unless explicitly identified as an internal continuation.
static void again(unsigned k) {
    assert(R(pc)==0x9d98 && R(sp)==0xff00);
    R(pc)=0x9d95;
    M(0x9d95)=0xef;putword(0x9d96,k);
    reach(0x2ab0);tilem_z80_run(c,1,NULL);
}
static void timer(unsigned k,int bc,int de,int status) {
    again(k);R(af)=bc&0xff00;R(bc)=bc&255;R(de)=de;finish();
    if ((R(af)>>8)!=status || (R(af)&1)!=!!status)fprintf(stderr,"timer %04x bc=%x de=%x af=%x status=%d\n",k,bc,de,R(af),status);
    assert((R(af)>>8)==status && (R(af)&1)==!!status);
}
static void tick(void) {
    // Use the timer descriptor at 00:3FBB in a one-call RAM veneer. No elapsed time is implied.
    assert(M(0x3fb8)==0xcd && getword(0x3fb9)==0x2b22 && getword(0x3fbb)==0x7f25);
    memcpy(&M(0xa020),&M(0x3fb8),6);M(0xa026)=0xc9;
    R(pc)=0x9d95; M(0x9d95)=0xcd;putword(0x9d96,0xa020);finish();
}
static void timers(void){
    dispatch(0x526c);c->z80.r.im=1;c->hw.z80_out(c,3,0);finish();
    assert(R(bc)>>8==0x70 && !(R(af)&0xff01) && M(0x9c0c)==1);
    timer(0x526c,0,0,1);
    for(int k=0x526f;k<=0x5281;k+=3)timer(k,0x7100,1,2);
    timer(0x5272,0x7000,0x103,0);
    assert(M(0x9c0c)==3 && getword(0x9c0f)==3 && !getword(0x9c11));
    timer(0x5272,0x7000,2,3);
    tick();assert(getword(0x9c0f)==0 && M(0x9c0c)==3);
    tick();assert(getword(0x9c11)==1 && M(0x9c0c)==5);
    timer(0x527e,0x7000,0,0);assert(R(hl)==1 && !(R(af)&64) && getword(0x9c11)==1);
    timer(0x5281,0x7000,0,0); assert(R(hl)==1 && M(0x9c0c)==1 && !getword(0x9c11));
    timer(0x527e,0x7000,0,0);assert(!R(hl) && R(af)&64);
    timer(0x5272,0x7000,10,0);
    timer(0x5275,0x7001,4,0);assert(getword(0x9c0d)==4 && M(0x9c0c)==11);
    tick();assert(M(0x9c0c)==15 && getword(0x9c11)==1);
    putword(0x9c11,0xffff);tick();assert(getword(0x9c11)==0xffff);
    timer(0x5278,0x7000,0,0);assert(M(0x9c0c)==13 && getword(0x9c11)==0xffff);
    timer(0x527b,0x7001,0,0);assert(M(0x9c0c)==5 && getword(0x9c11)==1);
    timer(0x526f,0x7000,0,0);
    for(int i=0;i<7;i++)assert(!M(0x9c0c+i));
    timer(0x5272,0x7000,1,2);
}
static void digit(unsigned a,int v){
    memset(&M(a),0,9);M(a+1)=0x80;M(a+2)=v<<4;
}
static void extra(void){
    byte *bank=c->ram+3*16384;
    for(int k=0x535f;k<=0x5362;k+=3){
        for(int split=0;split<2;split++){
            dispatch(k);M(0x8a04)=2*split;
            memset(c->lcdmem,0,c->hw.lcdmemsize);
            for(int j=0;j<96;j++){
                byte *pixel=&c->lcdmem[(56+j/12)*c->lcd.rowstride+j%12];
                if(k==0x535f)M(0xa000+j)=j+1;
                else *pixel=j+1;
            }
            M(0xa060)=0xac;R(hl)=0xa000;finish();
            assert(R(hl)==0xa060 && M(0xa060)==0xac);
            for(int j=0;j<96;j++){
                assert(c->lcdmem[(56+j/12)*c->lcd.rowstride+j%12]==j+1);
                assert(M(0xa000+j)==j+1);
            }
        }
    }
    for(int i=0;i<2;i++){
        dispatch(0x52c0);M(0x8a04)=2*i;
        M(0x8a0c)=2;M(0x859a)=0x4a;
        memset(bank+0x3d9,0x21,228);bank[0x4bd]=0x40;
        finish();
        assert(M(0x91da)==0x21*i && M(0x92ab)==0x21*i && M(0x92b3)==0x21*i && M(0x8a03)==0x40*i);
    }
    int keys[][2]={{0xfe,0x28},{0xfc,0x37},{0xfb,0xc1},{0x8a,0}};
    for(int j=0;j<4;j++){
        dispatch(0x5119);M(0x89f1)=4;M(0x8a34)=M(0x8a35)=32;
        putword(0x96f4,0xa000);putword(0x96f6,0xa000);putword(0x96f8,0xa100);putword(0x96fa,0xa100);
        R(af)=keys[j][0]<<8;M(0x8446)=keys[j][1];finish();
        assert(M(0xa000)==0x72 && getword(0x96f6)==0xa001 && R(af)>>8==keys[j][0]);
    }
    dispatch(0x5011);
    bank=c->ram+3*16384;
    memset(bank+7,0x55,36);finish();
    for(int i=8;i<=41;i++)assert(bank[i]==i);
    assert(bank[7]==0x55 && bank[42]==0x55 && R(de)==0x8007);
    for(int k=0x5197;k<=0x519a;k+=3)for(int i=1;i<=3;i++){
        dispatch(k);digit(0x8478,2);digit(0x8483,i);finish();
        assert(M(0x847a)==16*(k==0x5197?2>=i:2<=i));
    }
    for(int i=1;i<=5;i++){
        dispatch(0x5401);R(hl)=0xa000;
        digit(0xa000,i);digit(0x9176,2);digit(0x917f,4);
        if(i<2||i>4)reach(0x276a);
        else finish();
    }
    for(int i=0;i<4;i++){
        dispatch(0x5413);M(0x8a34)=32*(i&1);M(0x8a39)=2*(i&2);finish();
        assert(!!(R(af)&64)==(i!=3));
    }
    for(int i=0;i<2;i++){
        dispatch(0x52cc);M(0x8e63)=i;M(0x8a03)=0x59;
        memset(bank+0x3d9,0xcc,228);
        for(int j=0;j<240;j++)M(0x91da+j)=j;
        R(af)=0x1255;R(bc)=0x4567;finish();
        assert(!memcmp(bank+0x3eb+8*i,&M(0x91da+8*i),210-8*i));
        assert(!memcmp(bank+0x3d9,&M(0x92b3),18));
        assert(bank[0x4bd]==0x59 && R(af)==0x1255 && R(bc)==0x4567);
        if(i)for(int j=0;j<8;j++)assert(bank[0x3eb+j]==0xcc);
    }
    dispatch(0x53a7);M(0x89f1)=4;
    putword(0x96f4,0xa000);putword(0x96f6,0xa000);putword(0x96f8,0xa100);putword(0x96fa,0xa100);
    R(af)=0x1234;finish();
    assert(R(af)==0x1234 && M(0xa000)==0x72 && getword(0x96f6)==0xa001);
}
static void services(void){
    timers();
    extra();
    for(int plot=1;plot<=3;plot++){
        int p=0x92c9+(plot-1)*17;
        dispatch(0x52b7);M(0x8e63)=plot;M(p)=0xa0+plot;finish();
        assert(R(hl)==p+16 && R(af)>>8==plot);
        for(int j=0;j<3;j++){
            dispatch(0x5296);M(0x8e63)=plot;R(af)=j<<8;finish();
            assert(R(hl)==p+16 && R(de)==65536-15+5*j);
            dispatch(0x5230);M(0x8e63)=plot;R(af)=j<<8;
            M(0x847f)=0xff;memcpy(&M(p+1+5*j),"ABCDX",5);finish();
            assert(!memcmp(&M(0x8479),"]ABCDX",7));
        }
    }
    for(int a=0;a<256;a++) {
        dispatch(0x5437);R(af)=a<<8;finish();
        assert(R(hl)==(a==0x22?3:a==0x23||a==0x24||a==0x28?2:a==0x29?4:1));
    }
    for(int i=0;i<3;i++){
        dispatch(0x52f3);R(de)=0xa102;R(hl)=0xa002;R(bc)=0x300;
        memcpy(&M(0xa100),"ABC",3);memcpy(&M(0xa000),i==0?"abc":i==1?"abX":"aXc",3);
        finish();
        assert(R(de)==0xa0ff && R(hl)==0x9fff && (R(bc)==3)==(i==0));
    }
    dispatch(0x5368);putword(0x8da7,0x577e);
    putword(0x86ec,3);memcpy(&M(0x86ee),"abc",3);finish();
    byte *history=c->ram+3*16384+0x177e;
    assert(!memcmp(history,"\3\0abc",5) && M(0x8e29)==1 && getword(0x8da7)==0x5783);
    again(0x5368);putword(0x86ec,2);memcpy(&M(0x86ee),"XY",2);finish();
    assert(!memcmp(history,"\2\0XY\3\0abc",9) && M(0x8e29)==2 && getword(0x8da7)==0x5787);
    again(0x42a9);R(af)=0x200;finish();assert(R(hl)==0x5782);
    again(0x42a6);M(0x8e2a)=1;finish();
    assert(M(0x8e2a)==2 && !memcmp(&M(0x86ec),"\3\0abc",5) && R(hl)==0x86f5+0x6261);
}
