static void list_name(unsigned a,int i){
    memset(&M(a),0,9);M(a)=1;M(a+1)=0x5d;M(a+2)=i;
}
static void invoke(unsigned k,unsigned a){
    R(pc)=0x9d8a;M(0x9d8a)=0xef;putword(0x9d8b,k);R(af)=a<<8;
}
static void lists(void){
    for(int i=0;i<5;i++){
        setup(0x42f7,0);R(hl)=27;R(de)=0x9d99;through(0x9d8d);
        invoke(0x42f7,0);R(hl)=27;R(de)=0x9d97;through(0x9d8d);
        unsigned p=getword(0x9824);
        for(int j=0;j<2;j++){
            list_name(0x8478,j);invoke(0x42f4,0);through(0x9d8d);
            unsigned ptr=R(de);assert(ptr==0x9d95+j*29);
            putword(ptr,3);
            for(int n=0;n<3;n++)integer(ptr+2+9*n,3*j+(n+2-j)%3+1);
        }
        list_name(p,0);putword(0x9824,p+9);list_name(0x8478,i==2?0:1);
        if(i<3)invoke(i==1?0x51b2:0x51af,2);
        else{
            list_name(p+9,1);putword(0x9824,p+18);memcpy(&M(0x8478),"\002\\\0\0",4);
            invoke(0x518b,3);
            if(i==4)putword(0x9db2,2);
        }
        unsigned n=400000;
        while(--n && R(pc)!=0x9d8d && R(pc)!=0x27f2)tilem_z80_run(c,1,NULL);
        assert(n);
        if(i==2){assert(R(pc)==0x27f2 && R(af)>>8==0x88);continue;}
        assert(R(pc)==0x9d8d && R(sp)==0xff00);
        if(i<2){
            int sorted[][6]={{1,2,3,6,4,5},{3,2,1,5,4,6}};
            for(int j=0;j<6;j++){
                integer(0xb000,sorted[i][j]);
                assert(!memcmp(&M(0x9d97+(j/3)*29+j%3*9),&M(0xb000),9));
            }
            assert(getword(0x9824)==p);
        }else{
            unsigned m=getword(0x84d7);assert(getword(m)==0x0302);
            int result[]={3,5,1,6,2,i==3?4:0};
            for(int j=0;j<6;j++){
                integer(0xb000,result[j]);assert(!memcmp(&M(m+2+j*9),&M(0xb000),9));
            }
        }
    }
    setup(0x51ac,0);memset(&M(0x970e),0xaa,34);through(0x9d8d);
    assert(M(0x970e)==7 && !getword(0x970f) && M(0x972f)==0x71);
    for(int i=0;i<6;i++)assert(M(0x9711+5*i)==i);
}
