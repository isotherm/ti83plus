// Replay the existing BCALL fixtures in isolated TilEm instances on both models.
#define main original_main
#include "trace.c"
#undef main
#define calc c
#include "../tools/peer.h"
#undef calc
static byte image[1048576],closed[131072];
static unsigned rx_pc(unsigned pc) {
    switch(pc) {
        case 0x43b3: return 0x6bf4;
        case 0x4481: case 0x43c7: return 0x6c03;
        default: return pc;
    }
}
static FILE *history;
static void input(void) {
    unsigned k,af,bc,de,hl,ix,iy,n;
    int plus84=c->hw.romsize==sizeof image;
    while(scanf("%x%x%x%x%x%x%x%x",&k,&af,&bc,&de,&hl,&ix,&iy,&n)==8) {
        unsigned opt=k>>16; k&=65535;
        fprintf(stderr,"@%04X\n",k);
        memcpy(c->mem,image,c->hw.romsize);
        tilem_calc_reset(c);
        c->hw.z80_out(c,4,6); c->hw.z80_out(c,6,1); c->hw.z80_out(c,7,plus84?0x81:0x41);
        memset(c->ram,0,c->hw.ramsize);
        if(opt&8) memcpy(c->ram,closed,c->hw.ramsize);
        if(opt&10){c->z80.r.im=1; c->hw.z80_out(c,3,0);}
        memset(c->lcdmem,opt&4?255:0,c->hw.lcdmemsize);
        if(opt&512)for(int y=0;y<64;y++)memset(c->lcdmem+y*c->lcd.rowstride,y,12);
        unsigned start=opt&8?0x9d8a:0x9d95,stop=opt&1?0x9d99:start+3;
        R(pc)=start; R(sp)=0xff00; R(iy)=iy; R(af)=af; R(bc)=bc; R(de)=de; R(hl)=hl; R(ix)=ix;
        M(start)=0xef; M(start+1)=k; M(start+2)=k>>8;
        while(n--){unsigned a,v;assert(scanf("%x%x",&a,&v)==2 && a>=32768 && a<65536);M(a)=v;}
        peer_setup(opt&(32|1024));
        if(plus84 && peer.enabled) {
            peer.pc=rx_pc(peer.pc); peer.final_pc=rx_pc(peer.final_pc); peer.repeat=rx_pc(peer.repeat);
            if(k==0x4f00) c->hw.z80_out(c,8,0);
        }
        unsigned page=0,sp=0,key=0;
        if(opt&64)assert(scanf("%x%x%x",&page,&stop,&sp)==3);
        if(opt&128){c->z80.r.im=1;c->hw.z80_out(c,3,11);}
        if(opt&2048)assert(scanf("%x",&key)==1);
        if(opt&256){
            unsigned jump; assert(scanf("%x",&jump)==1);
            byte *d=image+(plus84?58:26)*16384+k;
            if(d[2]) c->hw.z80_out(c,6,d[2]&(plus84?63:31));
            M(start)=jump?0xc3:0xcd; M(start+1)=d[0]; M(start+2)=d[1];
            if(jump)R(sp)=jump;
        }
        unsigned left=(opt&4096)?3000000:300000,pressed=0;
        if(plus84 && (k==0x48c4 || k==0x4bfa) && (opt&4096))left=15000000;
        unsigned trace[256][5],cursor=0;
        while(left && !(R(pc)==stop && (!(opt&64) || c->mempagemap[stop>>14]==page))) {
            if(key && !pressed && c->z80.halted){tilem_keypad_press_key(c,key);pressed=1;}
            // Wait for the complete free-memory packet, each list header and EOT.
            if(plus84 && k==0x4f21 && peer.repeat && peer.used<32){
                unsigned packet=peer.used/4;
                peer.wait=packet==7?126:8+19*packet;
            }
            if(peer.enabled)peer_step();
            if(history){
                unsigned *t=trace[cursor++%256];
                t[0]=c->mempagemap[R(pc)>>14]*65536+R(pc);t[1]=R(af);t[2]=R(bc);t[3]=R(de);t[4]=R(hl);
            }
            tilem_z80_run(c,1,NULL);
            left--;
        }
        if(history){
            fprintf(history,"@%04X %04X\n",k,R(af));
            for(unsigned j=cursor>256?cursor-256:0;j<cursor;j++){
                unsigned *t=trace[j%256];
                fprintf(history,"%06X %04X %04X %04X %04X\n",t[0],t[1],t[2],t[3],t[4]);
            }
        }
        if(pressed)tilem_keypad_release_key(c,key);
        assert(!memcmp(image,c->mem,c->hw.romsize));
        printf("%04X %u %02X:%04X %04X %04X %04X %04X %04X %04X %04X",k,
            !!left && (!key||pressed) && (opt&64?(!sp || R(sp)==sp):R(sp)==(opt&1?0xfc0a:0xff00)),
            c->mempagemap[R(pc)>>14],R(pc),R(sp),R(af),R(bc),R(de),R(hl),R(ix),R(iy));
        if(peer.enabled)peer_result();
        puts("");
        fwrite(c->ram+16384,1,16384,stdout);fwrite(c->ram,1,16384,stdout);
        for(int y=0;y<64;y++)fwrite(c->lcdmem+y*c->lcd.rowstride,1,12,stdout);
        fflush(stdout);
    }
}
int main(int argc,char **argv){
    assert(argc==4);
    if(getenv("TI_FLAG_HISTORY")){history=fopen(getenv("TI_FLAG_HISTORY"),"w");assert(history);}
    c=tilem_calc_new(argv[1][0]=='4'?'4':TILEM_CALC_TI83P);
    FILE *f=fopen(argv[2],"rb");assert(f && fread(image,1,c->hw.romsize,f)==c->hw.romsize);fclose(f);
    f=fopen(argv[3],"rb");assert(f && fread(closed,1,sizeof closed,f)>=32768);fclose(f);
    input();
    tilem_calc_free(c);
}
