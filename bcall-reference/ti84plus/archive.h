// Each pair gets a fresh installed image. Never write the modified Flash back.
static void archive_roundtrips(void){
    static const int pairs[][2]={{0x4fd8,0x4fd8},{0x50b9,0x50b9},{0x4fdb,0x4fde}};
    static const byte name[11]={0,'Q'},seven[9]={0,0x80,0x70};
    for(int i=0;i<3;i++){
        setup(0x430f,0);R(hl)=9;memcpy(&M(0x8478),name,sizeof name);
        through(0x9d8d);
        unsigned data=R(de),vat=R(hl),fps=getword(0x9824);
        memcpy(&M(data),seven,sizeof seven);
        for(int j=0;j<2;j++){
            int page=M(vat-5);
            invoke(pairs[i][j],j?page:1);
            R(hl)=vat;R(de)=j?0x4001:data;R(bc)=(page<<8)+3;M(0x8a14)=0;
            memcpy(&M(0x8478),name,sizeof name);
            through(0x9d8d);
            byte prefix[22]={0xf0,j?0xf0:0xfc,18,0,0,0,0,1,0x40,8,'Q',0,0,0,0x80,0x70};
            assert(!memcmp(c->mem+8*16384,prefix,sizeof prefix));
            assert(getword(0x9824)==(j?fps:fps-9) && M(0x8a14)==((j?0:64)|(i==0)));
            assert(M(vat-6)=='Q' && M(vat-5)==(j?0:8));
            assert(256*M(vat-4)+M(vat-3)==(j?data:0x4001));
            if(j)assert(!memcmp(&M(data),seven,sizeof seven));
        }
    }
}
