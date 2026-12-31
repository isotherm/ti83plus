// Run the actual linked register-ABI routines without UI or OS overhead.
#define main reference_main
#include "../../bcall-reference/tools/apps.c"
#undef main
void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }

static unsigned clocks[3], count, entry[3];
static unsigned invoke(unsigned pc,unsigned hl,unsigned de) {
    R(hl)=hl; R(de)=de; R(pc)=pc; R(sp)=0xff00;
    R(ix)=0xaaaa; R(iy)=0x89f0;
    RAM(0xff00)=RAM(0xff01)=0;
    unsigned start=calc->z80.clock;
    while(R(pc))
        if(tilem_z80_run(calc,1,NULL) || calc->z80.clock-start>50000000) exit(2);
    if(R(ix)!=0xaaaa || R(iy)!=0x89f0 || R(sp)!=0xff02) exit(3);
    return calc->z80.clock-start;
}
static void check(int x,int y) {
    int a=abs(x),b=abs(y);
    while(b) { int r=a%b; a=b; b=r; }
    int want[]={x*y,x+y,a};
    for(int i=0;i<3;i++) {
        int error=i!=2 && abs(want[i])>30000;
        RAM(0x98a0+392)=0;
        clocks[i]+=invoke(entry[i],x,y);
        if((short)R(de)!=(error?0:want[i]) || RAM(0x98a0+392)!=error) {
            fprintf(stderr,"entry %04x (%d,%d) got %d status %d expected %d status %d\n",
                entry[i],x,y,(short)R(de),RAM(0x98a0+392),want[i],error);
            exit(1);
        }
    }
    count++;
}
// Read length-prefixed token strings. Poison stale workspace between calls.
static byte gate[46];
static int calculus;
static void expressions(unsigned pc) {
    int n;
    byte book[130]={0};
    while((n=getchar())!=EOF) {
        int mode=getchar(), core=pc!=0x4000;
        memset(calc->ram,0xa5,32768);
        if(calculus) {
            memcpy(&RAM(0x9872),gate,sizeof gate);
            RAM(0x989f)=25;
        }
        byte *work=&RAM(0xa000), *desk=&RAM(0x98a0);
        if(core) {
            work[0]=mode; work[1]=n; work[2]=0; work[3]=0x90;
        } else {
            memset(desk,0,720);
            memcpy(desk,book,sizeof book);
            desk[130]=n; desk[391]=mode;
        }
        if(fread(core?&RAM(0x9000):desk+131,1,n,stdin)!=(size_t)n) exit(4);
        unsigned cycles=invoke(pc,0xa000,0);
        if(!core) memcpy(book,desk,sizeof book);
        printf("%u ",cycles);
        if(R(af)>>8) {
            if(core) for(int i=4;i<14;i++) printf("%02x",work[i]);
            int len=core?work[14]:desk[261];
            for(int i=0;i<len;i++)printf("%02x",core?work[16+i]:desk[263+i]);
        }
        puts("");
    }
}
int main(int argc,char **argv) {
    if(argc!=4 && argc!=3)return 1;
    calc=tilem_calc_new(TILEM_CALC_TI83P);
    tilem_calc_reset(calc);
    calc->hw.z80_out(calc,4,0); calc->hw.z80_out(calc,6,20); calc->hw.z80_out(calc,7,0x41);
    calc->mempagemap[1]=20; calc->mempagemap[2]=33; calc->mempagemap[3]=32;
    if(argc==3) {
        FILE *bank=fopen(argv[1],"rb");
        unsigned pc=atoi(argv[2]),offset=pc==0x4000?0:0x400;
        if(!bank || !fread(calc->mem+20*16384+offset,1,16384-offset,bank))return 1;
        fclose(bank);
        if(strstr(argv[1],"/calculus.bin") || strstr(argv[1],"/advanced.bin")) {
            /* Page 20 holds the selected caller in this fixture. The real
             * trampoline must page in the algebra bank at 20+5-2. */
            calculus=1;
            FILE *f=fopen("build/PlusSix.sym","r");
            char line[128]; unsigned address=0;
            if(!f) return 1;
            while(fgets(line,sizeof line,f))
                if(sscanf(line,"gate EQU %x",&address)==1) break;
            fclose(f);
            f=fopen("build/PlusSix.bin","rb");
            if(!address || !f || fseek(f,address-0x4000,SEEK_SET) ||
               fread(gate,1,sizeof gate,f)!=sizeof gate) return 1;
            fclose(f);
            f=fopen("build/poly.bin","rb");
            if(!f || !fread(calc->mem+23*16384,1,16384,f)) return 1;
            fclose(f);
        }
        expressions(pc);
        tilem_calc_free(calc);
        return 0;
    }
    for(int i=0;i<3;i++)entry[i]=0x4003+strtol(argv[i+1],NULL,16);
    if(!fread(calc->mem+20*16384,1,16384,stdin))return 1;
    int edge[]={0,1,2,3,5,10,15,127,128,173,174,255,256,257,15000,16384,29999,30000};
    for(unsigned i=0;i<sizeof edge/sizeof *edge;i++)
        for(unsigned j=0;j<sizeof edge/sizeof *edge;j++)
            for(int sign=0;sign<4;sign++)
                check(sign&1?-edge[i]:edge[i],sign&2?-edge[j]:edge[j]);
    for(int i=0;i<12000;i++) {
        int x=rand()%60001-30000,y=rand()%60001-30000;
        check(i%3?x:x%128,i%3==1?y:y%256);
    }
    printf("%u pairs, mean clocks for times, plus, gcd: %u %u %u\n",
           count,clocks[0]/count,clocks[1]/count,clocks[2]/count);
    tilem_calc_free(calc);
}
