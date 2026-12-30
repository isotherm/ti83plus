// Start from a fresh copy of a booted home screen. Stop at the caller's
// sentinel for returning calls, or watch the next interaction for transfers.
static int workflow(unsigned selector,unsigned argument){
    TilemCalc *home=calc;
    calc=tilem_calc_copy(home);
    unsigned sp=R(sp),entry=0x6c000+selector-0x4000;
    unsigned pc=calc->mem[entry]+256*calc->mem[entry+1];
    unsigned bank=pc<0x4000?0:calc->mem[entry+2]&31;
    byte backup[3]; memcpy(backup,&RAM(0x9d8a),3);
    int dialog=selector==0x4c03 || selector==0x4c21 || selector==0x4d3e;
    if(dialog || selector==0x4ca8 || selector==0x50c5 || selector==0x4c3c || selector==0x4fc3 || selector==0x4e5e || selector==0x4e61){
        R(pc)=0x9d8a;RAM(0x9d8a)=0xef;RAM(0x9d8b)=0x6e;RAM(0x9d8c)=0x47;
        reach(0x9d8d,150000);
        if(R(sp)!=sp)exit(59);
    }
    if(dialog || selector==0x4ca8){
        unsigned init=dialog?0x4c06:0x4ca5;
        R(pc)=0x9d8a;RAM(0x9d8a)=0xef;RAM(0x9d8b)=init;RAM(0x9d8c)=init>>8;
        R(hl)=dialog?0xa010:0x203;R(de)=0x40a;R(ix)=0x97a5;R(bc)=0x103;R(af)=256;
        RAM(0xa010)=0xc9;
        if(dialog){
            const byte items[]={4,1,1,11,0,4,1,1,16,0,0,4,32,79,78,69,4,32,84,87,79};
            memcpy(&RAM(0x8100),items,sizeof items);
        }
        else memcpy(&RAM(0x8177),"\2\3Z0Z",5);
        reach(0x9d8d,150000);
        if(R(sp)!=sp)exit(59);
        R(hl)=0xa000;
        memcpy(&RAM(0xa000),"\x32\x00\xa1\xc9",4);
    }
    R(af)=argument<<8;R(pc)=0x9d8a;
    RAM(0x9d8a)=0xef;RAM(0x9d8b)=selector;RAM(0x9d8c)=selector>>8;
    if(selector==0x4c3c){
        memcpy(&RAM(0xa000),"ABC\0\3\0\x33\x70\x32",9);
        R(hl)=0xa000;R(af)=0x600;
    }
    if(selector==0x50c5)memcpy(&RAM(0x8478),"\x17" "ABC\0\0\0\0\0",9);
    if(selector==0x4e5e || selector==0x4e61){
        RAM(0x9653)=0x58;
    }
    int hit=0,returned=0;unsigned prev=0;
    printf("%04X/%02X %02X:%04X %04X",selector,R(af)>>8,bank,pc,sp);
    for(unsigned k=0;k<6;k++){
        int key=k==1?0xf:k==2?0x1a:k==3?0xa:k==4?0x12:k==5?9:0;
        if(dialog && k==1)key=9;
        if(k==1 && selector==0x5008)key=TILEM_KEY_ON;
        if(key)tilem_keypad_press_key(calc,key);
        unsigned begin=calc->z80.clock;
        int pressed=key;
        while ((unsigned)(calc->z80.clock-begin)<(key?1500000:selector==0x404e?10000000:5500000)) {
            if(pressed && (unsigned)(calc->z80.clock-begin)>480000){
                tilem_keypad_release_key(calc,key);pressed=0;
            }
            if(!hit && R(pc)==pc && calc->mempagemap[pc>>14]==bank){
                memcpy(&RAM(0x9d8a),backup,3);hit=1;
            }
            if(R(pc)==0x9d8d && R(sp)==sp){returned=1;break;}
            prev=R(pc);
            if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL))exit(58);
        }
        if(k==0 || k==5 || returned){
            printf(" %d:%02X:%04X:%04X:%02X:%02X:",returned,calc->mempagemap[R(pc)>>14],R(pc),R(sp),RAM(0x859a),R(af)>>8);
            for(int j=0;j<32;j++){byte b=RAM(0x8508+j);putchar(b>=32&&b<=126?b:'.');}
        }
        if(returned)break;
    }
    printf(" op=");
    for(int i=0;i<9;i++)printf("%02X",RAM(0x8478+i));
    printf(" saved=%02X err=%02X",RAM(0x9653),RAM(0x86dd));
    if(dialog)printf(" item=%02X override=%02X",RAM(0x8006),RAM(0xa100));
    printf(" prev=%04X fps=%04X hit=%d\n",prev,word_at(0x9824),hit);
    tilem_calc_free(calc);calc=home;
    return hit;
}
static void workflows(void){
    unsigned ids[]={0x401b,0x401e,0x4021,0x4024,0x4027,0x402a,0x402d,0x4048,0x4c8a,0x4c9f,0x4c90,0x4e5e,0x4e61,0x4fd5,0x5002,0x5005,0x4fc3,0x50c5,0x5008,0x4c3c,0x404e};
    workflow(0x4c03,0);workflow(0x4d3e,1);workflow(0x4c21,1);workflow(0x4ca8,0);
    for(unsigned i=0;i<sizeof(ids)/sizeof(*ids);i++)workflow(ids[i],0x28);
}
