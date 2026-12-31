// Exhaust the one-byte command spaces. No handler arguments are presumed here.
static void graph_commands(void){
    static const unsigned zoom[256]={
        [0]=0x66cd,[1]=0x5ec6,[0x65]=0x66d8,[0x86]=0x66d1,[0x87]=0x66e4,
        [0x8b]=0x66dc,[0x8c]=0x5f7d,[0x8d]=0x5ff6,[0x8e]=0x66e8,
        [0x90]=0x6015,[0x92]=0x66e0,[0x93]=0x477c};
    static const unsigned draw[256]={
        [0]=0x7961,[0x9c]=0x7973,[0x9d]=0x794c,[0x9e]=0x797f,[0xa1]=0x79e3,
        [0xa4]=0x7be0,[0xa6]=0x7935,[0xa7]=0x7a3a,[0xa8]=0x7d61,[0xa9]=0x7b82};
    static const unsigned graph[256]={
        [0]=0x6df8,[0x8f]=0x5e47,[0x9a]=0x6a17,[0x9b]=0x6b44,
        [0xa5]=0x6d39,[0x8a]=0x6f1a,[0x89]=0x6f19};
    for(int i=0;i<256;i++){
        for(int j=0;j<3;j++){
            dispatch((int[]){0x510d,0x518e,0x51a3}[j]);R(af)=i<<8;
            int address=(const unsigned *[]){zoom,draw,graph}[j][i];
            if(address){reach(address);assert(c->mempagemap[1]==(j==2?3:4));}
            else finish();
        }
    }
    for(int j=0;j<12;j++){
        dispatch(0x51f7);M(0x97a6)=8;R(de)=2*j;
        unsigned src=getword(0x63d2+2*j);
        byte label[18];memcpy(label,&M(src),18);
        finish();assert(!memcmp(label,&M(0x9d76),18));
        assert(memchr(label,0,18) && R(hl)==0x9d76+strlen((char *)label)+1 && M(0x844c)==strlen((char *)label));
    }
}
