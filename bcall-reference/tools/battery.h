// Observe the boot prompt through the normal key or timeout power-off path.
static int battery(unsigned key,int receive){
    setup(receive?0x8072:0x80d2);
    R(bc)=3;R(hl)=0xa000;R(de)=0xa100;R(af)=0x100;
    reach(receive?0x5b48:0x55ae,200);
    if(calc->mempagemap[1]!=31)return 63;
    if(receive){
        const unsigned labels[]={0x5eb3,0x5ec0,0x5ecb,0x8478,0x5ed4,0x5edb,0x5eec,0x5efb,0x5f0a};
        unsigned n=0;
        for(unsigned i=0;i<2000000 && R(pc)!=0x555f;i++){
            if(offset_of(R(pc))==0x7ec57){
                if(n>=sizeof(labels)/sizeof(*labels)||R(hl)!=labels[n++])return 75;
            }
            if(tilem_z80_run(calc,1,NULL))return 76;
        }
        if(n!=9||R(pc)!=0x555f)return 77;
    }else reach(0x555f,2000000);
    if(calc->mempagemap[1]!=31||calc->hw.lcdmemsize!=960)return 64;
    for(int i=0;i<960;i++)printf("%02X",calc->lcdmem[i]);
    putchar('\n');
    if(key)tilem_keypad_press_key(calc,key);
    unsigned scans=0,stage=0;
    for(unsigned i=0;i<45000000;i++){
        unsigned off=offset_of(R(pc));
        if(off==0x7d561)scans++;
        if(off==0x7d56b){
            if(stage || R(af)>>8!=key || scans!=(key?1:100))return 65;
            if(key)tilem_keypad_release_key(calc,key);
            stage=1;
        }
        if(off==0x7d571 && stage==1)stage=2;
        if(off==0x53 && stage==2)stage=3;
        if(calc->z80.halted){
            if(stage!=3||off!=0xaa8||R(sp)!=0xffc5)return 66;
            printf("%02X %u %04X %04X\n",key,scans,R(pc),R(sp));
            return 0;
        }
        if(tilem_z80_run(calc,1,NULL))return 67;
    }
    return 68;
}
