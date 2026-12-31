// Independent entry probes, distinct from uninterrupted keyboard traces.
// For the first three families start in the real caller block, supplying its
// local preconditions. For the last two use a direct RST $28.
static void contexts(void){
    for(int trial=1;trial<=12;trial++){
        tilem_calc_reset(c);c->hw.z80_out(c,4,6);c->hw.z80_out(c,7,0x81);
        FILE *f=fopen(trial==7?".cache/84/classic.closed":".cache/84/mp.closed","rb");
        assert(f && fread(c->ram,1,c->hw.ramsize,f)==c->hw.ramsize);fclose(f);
        c->z80.r.im=1;c->hw.z80_out(c,3,0);R(iy)=0x89f0;R(sp)=0xff00;R(af)=0;R(bc)=3;
        memset(frames,0,sizeof frames);step=trial;last=site=0;
        unsigned page=1,stop=0x9d8d;
        if(trial<=3){
            page=0x38;R(pc)=0x4b78;M(0x8a07)|=4;M(0x89f9)&=~16;
            R(af)=(int[]){0,1,4,0x0c}[trial]<<8;stop=0x4b68;
        }else if(trial==4){
            c->hw.z80_out(c,6,1);instruction(0x432a);R(hl)=1;memset(&M(0x8478),0,11);M(0x8478)=3;M(0x8479)=0x40;reach(0x9d8d);M(R(de)+2)=0x32;
            page=6;M(0x859a)=0x49;R(pc)=0x6ecf;stop=0x6ed5;
        }else if(trial<=6){
            page=0x39;M(0x8a34)&=~32;M(0x8a39)=8+(trial==6?16:0);
            static const byte entry[]={17,0,8,0,7,0,6,0,0,1,0,0x34,7,0,0x12,0,0,0,0};
            memcpy(c->ram+3*16384+0x177e,entry,sizeof entry);M(0x8e29)=1;M(0x8e2a)=0;putword(0x8da7,0x5791);
            R(pc)=0x558c;M(0x844b)=4;stop=0x559e;
        }else if(trial<=9){
            M(0x859a)=trial==9?0x49:0x40;
            M(0x858a)=0;memset(&M(0x9872),0x55,768);memset(c->ram+3*16384+0x1a7e,0xaa,768);
            memset(c->lcdmem,0,c->hw.lcdmemsize);instruction(0x53f8);
        }else{
            M(0x859a)=trial==10?0x40:0x44;R(af)=trial==12?0xfe00:0x8f00;M(0x8446)=0xbd;
            instruction(0x53fe);
        }
        c->hw.z80_out(c,6,page);
        unsigned n=1000000;
        while(--n && R(pc)!=stop && R(pc)!=0x27f2 && !c->z80.halted)tilem_z80_run(c,1,NULL);
        record(c,R(pc),NULL);
        assert(n && R(pc)==stop && R(sp)==0xff00);
        if(trial<=3)assert(c->mempagemap[1]==0x38 && R(bc)==0x6f49);
        if(trial==4)assert(!(R(af)&1) && getword(0x96f6)<getword(0x96f8));
        if(trial==5 || trial==6)assert(M(0x844c)==(trial==5?0:16));
        if(trial==7)assert(M(0x844b)==0 && M(0x844c)==0);
        if(trial==8 || trial==9){
            for(int y=0;y<64;y++)for(int x=0;x<12;x++)
                assert(c->lcdmem[y*c->lcd.rowstride+x]==(trial==8?0xaa:0x55));
        }
        if(trial>=10)assert(getword(0x844b)==(trial==10?0x2400:1));
        fprintf(stderr,"ctx %u %04X %04X %04X %04X %04X %02X %02X %02X %02X %02X %02X\n",trial,R(pc),R(sp),R(af),getword(0x96f6),getword(0x96f8),M(0x844b),M(0x844c),M(0x89f1),M(0x89f5),c->lcdmem[0],c->lcdmem[48*c->lcd.rowstride]);
        while(num)tilem_calc_free(frames[active[--num]].copy);
    }
    tilem_calc_free(c);
}
