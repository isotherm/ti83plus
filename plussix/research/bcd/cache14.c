// Run the linked ES evaluator with real OS pages and timer sources masked.
#define main reference_main
#include "../../../bcall-reference/tools/apps.c"
#undef main
void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }

static unsigned readword(unsigned p) { return RAM(p)+256*RAM(p+1); }
static void store(unsigned p,unsigned x) { RAM(p)=x; RAM(p+1)=x>>8; }
enum { WORK=0xa000, INPUT=0xa400, SP=0xff00 };
int main(int argc,char **argv) {
    if(argc!=10)return 1;
    calc=tilem_calc_new(TILEM_CALC_TI83P);
    tilem_calc_reset(calc);
    calc->hw.z80_out(calc,3,0);
    calc->hw.z80_out(calc,4,6);
    calc->hw.z80_out(calc,6,20);
    calc->hw.z80_out(calc,7,0x41);
    byte initial[32768];
    FILE *rom=fopen(argv[1],"rb"),*ram=fopen(argv[2],"rb"),*bank=fopen(argv[3],"rb");
    if(!rom||!ram||!bank||fread(calc->mem,1,524288,rom)!=524288 ||
       fread(initial,1,sizeof initial,ram)!=sizeof initial ||
       !fread(calc->mem+20*16384+1024,1,15360,bank))return 2;
    fclose(rom);fclose(ram);fclose(bank);
    unsigned entry=atoi(argv[4]),begin=atoi(argv[5]),end=atoi(argv[6]);
    unsigned divmod=atoi(argv[7]),combine=atoi(argv[8]),body=atoi(argv[9]);
    int n;
    while((n=getchar())!=EOF){
        memcpy(calc->ram,initial,sizeof initial);
        byte *w=&RAM(WORK);
        memset(w,0xa5,600);
        w[0]=0; w[1]=n; store(WORK+2,INPUT);
        store(0x9302,WORK+27+54*(n/14+1));
        if(n>128||fread(&RAM(INPUT),1,n,stdin)!=(size_t)n)return 3;
        R(sp)=SP; store(SP,0); R(pc)=entry; R(hl)=WORK;
        R(ix)=0xaaaa; R(iy)=0x89f0;
        calc->z80.r.iff1=calc->z80.r.iff2=1;
        unsigned start=calc->z80.clock,low=SP,setup=0,gcd=0,gs=0,inside=0;
        unsigned arith=0,garith=0,calls=0,reads=0,gcalls=0,ds=0,ret=0,div=0,adds=0;
        while(R(pc)){
            unsigned pc=R(pc),now=calc->z80.clock-start;
            if(pc==body)setup=now;
            if(pc==begin){ gs=now;inside=1; }
            if(pc==end){ gcd=now-gs;inside=0; }
            // Time quotient-producing divmod calls separately from Euclid.
            if(pc==divmod && !inside){ ds=now;ret=readword(R(sp)); }
            if(pc==combine && !inside && !gcd){ ds=now;ret=readword(R(sp)); }
            if(pc==ret){ if(gcd)div+=now-ds;else adds+=now-ds;ret=0; }
            if(pc==0x28 && R(hl)==0x41e9 && R(bc)==30 && R(af)>>8==0x1b)++reads;
            if(pc==0x9872 || pc==0x9875 || pc==0x9878) {
                ++calls; gcalls+=inside;
                if(pc!=0x9872){ ++arith; garith+=inside; }
                if(RAM(pc)!=0xc3 || readword(pc+1)>=0x4000)return 4;
            }
            if(tilem_z80_run(calc,1,NULL)||now>50000000)return 5;
            if(R(sp)<low)low=R(sp);
        }
        if(R(sp)!=SP+2 || R(ix)!=0xaaaa || R(iy)!=0x89f0 || (R(af)>>8)!=1 ||
           memcmp(&RAM(0x9872),initial+((0x9872-0x8000)^0x4000),10))return 6;
        printf("%u %u %u %u %u %u %u %u %u %u %u %.*s\n",calc->z80.clock-start,setup,
               gcd,div,adds,calls,gcalls,reads,SP-low,arith,garith,w[14],w+16);
    }
    tilem_calc_free(calc);
}
