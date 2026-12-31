// Start each example with the OS's own list variables and VAT.
static void editor(void){
    for(int i=0;i<7;i++){
        setup(0x51df,0);M(0x970f)=0;M(0x9710)=i;
        if(i==6)memcpy(&M(0x972f),"TESTX",5);
        if(i<6){
            reach(0x3cd6);assert(R(af)>>8==0x4c);
            tilem_z80_run(c,1,NULL);
            reach(0x3cd6);assert(R(af)>>8==129+i);
        }else{
            reach(0x3cf4);assert(!memcmp(&M(0x84c7),"TESTX",5));
        }
        reach(0x55ce);reach(0x9d8d);
    }
    for(int i=0;i<2;i++){
        setup(0x51e2,0);M(0x8a04)=i;memcpy(&M(0x84c7),"ABCXY",5);
        reach(0x3cb2);assert(getword(0x844b)==4*i);
        for(int j=0;j<3;j++){
            reach(0x5d4f);assert(R(bc)>>8==j);tilem_z80_run(c,1,NULL);
        }
        reach(0x9d8d);assert(!memcmp(&M(0x84c7),"ABCXY",5));
        setup(0x51e5,i*9);
        reach(0x3cb2);assert(M(0x8479)==0x5c && M(0x847a)==9*i);
        reach(0x9d8d);assert(M(0x844c)==1);
    }
    for(int i=0;i<3;i++){
        setup(0x51e8,0);putword(0x96fe,i);putword(0x9704,1);M(0x970b)=M(0x970a)=1;
        reach(i==0?0x5261:i==1?0x54fb:0x5494);assert(M(0x89f5)&8);
        setup(0x51eb,0);putword(0x858d,i==0?0x4149:i==1?0x4253:0);
        if(i==2){reach(0x42d7);assert(M(0x89f5)&8);}
        else{reach(0x9d8d);assert(!(M(0x89f5)&8));}
    }
    for(int i=0;i<3;i++){
        setup(0x5239,0);M(0x96fc)=1;putword(0x9704,0xaaaa);
        if(i==1)putword(0x9d95,12);
        if(i==2)memcpy(&M(0x9711),"XYZAB",5);
        reach(0x9d8d);assert(getword(0x9704)==(i==1?12:0));
        setup(0x5245,0);M(0x96fc)=1;
        if(i==1)M(0xfd2b)=7;
        if(i==2)memcpy(&M(0x9711),"XYZAB",5);
        reach(0x9d8d);assert(R(af)>>8==(i==1?7:0) && !!(R(af)&64)==(i!=1));
    }
}
