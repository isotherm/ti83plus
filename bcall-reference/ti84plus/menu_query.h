// Repeat the menu query with the same installed model image as the keypad runs.
// Test the ordinary menu decision only. The device has no installed applications.
static void menu_query(void){
    FILE *image=fopen(".cache/84/model4.bin","rb");
    assert(image && fread(rom,1,sizeof rom,image)==sizeof rom);fclose(image);
    for(int i=0;i<4;i++){
        setup(0x52fc,i);through(0x9d8d);
        assert(R(af)==0x44 && R(hl)==0xa000 && R(bc)==3);
    }
    for(int i=0;i<3;i++){
        setup(0x539b,0);through(0x7fc6);assert(c->mempagemap[1]==0x39);
        R(pc)=0x6374;M(0x8478)=((int[]){5,6,0x16})[i];
        through(0x6387);assert(R(af)>>8==2);
        through(0x638a);assert(R(af)&64);
        through(0x63a3);
    }
}
static void program(void){
    setup(0x4339,0);R(hl)=8;memcpy(&M(0x8478),"\5ABC\0\0\0\0\0\0\0",11);
    through(0x9d8d);
    unsigned data=R(de),vat=R(hl),fps=getword(0x9824);
    assert(getword(data)==8);
    memcpy(&M(data+2),"\xbb\x6d\x3e\x2a\x32\x72\x98\xc9",8);
    M(0x9872)=0;memcpy(&M(0x8478),"\5ABC\0\0\0\0\0\0\0",11);
    invoke(0x4e7c,0x5f);R(hl)=vat;R(de)=data;
    through(0x9d8d);
    assert(M(0x9872)==42 && getword(0x9824)==fps && !getword(0x89ec));
    assert(!memcmp(&M(data+2),"\xbb\x6d\x3e\x2a\x32\x72\x98\xc9",8));
}
static void menu_return(void){
    for(int i=1;i<=2;i++){
        setup(0x45df,i);R(bc)=0x102;M(0x85de)=i;M(0x859a)=0x50;M(0x97a6)=8;M(0x8a05)=2;
        through(0x9d8d);
        assert(getword(0x844b)==(i==1?0x0d01:0x0a01));
        assert(getword(0x85de)==(i==1?0x0101:0xff02) && !M(0x8a05));
    }
}
