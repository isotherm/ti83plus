// Create a RAM program with TI-OS, then let ParseInp interpret its tokens.
// Start each program on a fresh copy of the OS's closed edit buffer.
static void instruction(unsigned k){
    R(pc)=0x9d8a;M(0x9d8a)=0xef;M(0x9d8b)=k;M(0x9d8c)=k>>8;
}
static void programs(int argc,char **argv){
    tilem_calc_reset(c);
    c->hw.z80_out(c,4,6);c->hw.z80_out(c,6,1);c->hw.z80_out(c,7,0x81);
    FILE *f=fopen(".cache/84/mp.closed","rb");
    assert(f && fread(c->ram,1,c->hw.ramsize,f)==c->hw.ramsize);fclose(f);
    c->z80.r.im=1;c->hw.z80_out(c,3,0);R(iy)=0x89f0;R(sp)=0xff00;
    tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,0,65535,~0u,record,NULL);
    TilemCalc *start=c;
    for(int i=2;i<argc;i++){
        c=tilem_calc_copy(start);assert(c);
        memset(frames,0,sizeof frames);step=i-1;last=site=0;
        int n=strlen(argv[i])/2;assert(n && 2*n==strlen(argv[i]) && n<256);
        static const byte name[11]={5,'T','E','S','T'};
        instruction(0x4339);R(hl)=n;memcpy(&M(0x8478),name,11);
        reach(0x9d8d);unsigned data=R(de);
        assert(wordat(data)==n);
        for(int j=0;j<n;j++){unsigned x;assert(sscanf(argv[i]+2*j,"%2x",&x)==1);M(data+2+j)=x;}
        memcpy(&M(0x8478),name,11);R(af)=0x100;R(bc)=0x100;
        M(0x89f8)|=2; // Allow program statements ($38:6F21).
        instruction(0x4a9b);
        unsigned left=4000000;
        while(--left && R(pc)!=0x9d8d && R(pc)!=0x27f2 && !c->z80.halted)tilem_z80_run(c,1,NULL);
        if(R(pc)==0x9d8d && R(sp)==0xff00)record(c,R(pc),NULL);
        if(R(pc)==0x9d8d){
            assert(R(sp)==0xff00);
            fprintf(stderr,"graph %d ",i-1);
            for(int j=0;j<4;j++){unsigned a=((int[]){0x8f50,0x8f59,0x8f6b,0x8f74})[j];for(int m=0;m<5;m++)fprintf(stderr,"%02X",M(a+m));}
            fprintf(stderr," %02X %02X\n",M(0x9340+22*12+7),M(0x9340+22*12+8));
        }
        fprintf(stderr,"program %d %s %04X %04X %04X ",i-1,argv[i],R(pc),R(af),R(sp));
        for(int j=0;j<9;j++)fprintf(stderr,"%02X",M(0x8478+j));
        fputc(10,stderr);
        while(num)tilem_calc_free(frames[active[--num]].copy);
        tilem_calc_free(c);
    }
    tilem_calc_free(start);
}
