// Invoke the two actual SDCC entry points with register and stack arguments.
#define main reference_main
#include "../../../bcall-reference/tools/apps.c"
#undef main
void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }

#ifdef FP7
#include "fp7_probe.h"
#endif

enum { OUT=0xa200, SP=0xff00 };
static void putword(unsigned p,unsigned x) {
    RAM(p)=x; RAM(p+1)=x>>8;
}
static void load(unsigned p,const byte *x,int len,int n) {
    if(!n) {
        RAM(p)=len;
        memcpy(&RAM(p+1),x,(len+1)/2);
        return;
    }
    for(int i=0;i<n;i++,p+=9) {
        RAM(p)=i+1<n?32:0;
        RAM(p+1)=i;
        for(int j=0;j<7;j++) RAM(p+8-j)=x[7*i+j];
    }
}
int main(int argc,char **argv) {
#ifdef FP7
    if(argc!=7)return 1;
    done=atoi(argv[6]);
#else
    if(argc!=4)return 1;
#endif
    calc=tilem_calc_new(TILEM_CALC_TI83P);
    tilem_calc_reset(calc);
    calc->hw.z80_out(calc,3,0); // No OS vector. Mask timer sources for direct timing.
    calc->mempagemap[1]=20; calc->mempagemap[2]=33; calc->mempagemap[3]=32;
#ifdef FP7
    byte initial[32768];
    FILE *rom=fopen(argv[4],"rb"),*ram=fopen(argv[5],"rb");
    if(!rom || !ram || fread(calc->mem,1,524288,rom)!=524288 ||
       fread(initial,1,sizeof initial,ram)!=sizeof initial)return 10;
    fclose(rom); fclose(ram);
    calc->hw.z80_out(calc,4,6);
    calc->hw.z80_out(calc,6,20);
    calc->hw.z80_out(calc,7,0x41);
    mult=calc->mem[0x6c084]+256*calc->mem[0x6c085];
    if(calc->mem[0x6c086] || mult>=0x4000)return 10;
#endif
    FILE *fp=fopen(argv[1],"rb");
    if(!fp || !fread(calc->mem+20*16384+1024,1,15360,fp))return 2;
    fclose(fp);
    int n;
    while((n=getchar())!=EOF) {
        int m=getchar(),k=getchar();
        byte x[70]={0},y[70]={0};
        if(n>10 || m<0 || k<0 || m>128 || k>128)return 3;
        int u=(m+1)/2,v=(k+1)/2;
        if(fread(x,1,u,stdin)!=u || fread(y,1,v,stdin)!=v)return 4;
#ifdef FP7
        unsigned previous=partials;
        unsigned long long before=fpclocks;
        memcpy(calc->ram,initial,sizeof initial);
        memset(&RAM(OUT-300),0xa5,600);
#else
        memset(calc->ram,0xa5,32768);
#endif
        int stride=n?n*9:51, a=OUT+stride,b=a+stride;
        load(a,x,m,n); load(b,y,k,n);
        byte original[180];
        memcpy(original,&RAM(a),2*stride);
        R(sp)=SP; R(hl)=OUT; R(de)=a; R(ix)=0xaaaa; R(iy)=0x89f0;
        putword(SP,0); putword(SP+2,b); RAM(SP+4)=n;
        R(pc)=atoi(argv[n?3:2]);
        calc->z80.r.iff1=calc->z80.r.iff2=1;
        unsigned start=calc->z80.clock,low=SP;
        while(R(pc)) {
#ifdef FP7
            observe_fp();
#endif
            if(tilem_z80_run(calc,1,NULL) || calc->z80.clock-start>20000000)return 5;
            if(R(sp)<low)low=R(sp);
        }
        int changed=memcmp(original,&RAM(a),2*stride);
        int guard=RAM(OUT-(n?3*stride:0)-1);
        if(R(sp)!=SP+4+!!n || R(ix)!=0xaaaa || R(iy)!=0x89f0 ||
           changed || guard!=0xa5 || (R(af)>>8)>1) {
            fprintf(stderr,"cells=%d digits=%d,%d sp=%x ix=%x iy=%x diff=%d guard=%x\n",
                    n,m,k,R(sp),R(ix),R(iy),changed,guard);
            return 6;
        }
        printf("%u %u ",calc->z80.clock-start,SP-low);
        if(!(R(af)>>8)) printf("overflow");
        else if(n) {
            for(int i=n-1;i>=0;i--) {
                int p=OUT+9*i;
                if(RAM(p)!=(i+1<n?32:0) || RAM(p+1)!=i)return 7;
                for(int j=2;j<9;j++) printf("%02x",RAM(p+j));
            }
        } else {
            int len=RAM(OUT);
            if(len>100)return 8;
            printf("%d:",len);
            for(int i=(len+1)/2;i;i--)printf("%02x",RAM(OUT+i));
        }
#ifdef FP7
        if(want)return 15;
        printf(" %u %llu",partials-previous,fpclocks-before);
#endif
        puts("");
    }
#ifdef FP7
    if(want)return 15;
    fprintf(stderr,"%u partials, %u resolutions, %llu clocks from ROM entry to return\n",
            partials,resolutions,fpclocks);
#endif
    tilem_calc_free(calc);
}
