// Independent integer oracle for every normalized OP1 / OP2 and return.
static unsigned long long op_integer(unsigned p) {
    unsigned long long v=0;
    int exp=RAM(p+1)-128;
    if(RAM(p)!=0 || exp<0 || exp>13 || RAM(p+2)<16) exit(11);
    for(int i=0;i<14;i++){
        int digit=(RAM(p+2+i/2)>>(i%2?0:4))&15;
        if(digit>9 || (i>exp && digit))exit(12);
        if(i<=exp)v=10*v+digit;
    }
    return v;
}
static unsigned long long want, fpclocks;
static unsigned entered, partials, resolutions, done, mult;
static void observe_fp(void) {
    if(R(pc)==mult) {
        unsigned long long a=op_integer(0x8478),b=op_integer(0x8483);
        if(want || a>=10000000 || b>=10000000)exit(13);
        want=a*b;
        entered=calc->z80.clock;
        ++partials;
    }
    if(done && R(pc)==done) {
        if(!want || op_integer(0x8478)!=want)exit(14);
        want=0;
        fpclocks+=calc->z80.clock-entered;
    }
    if(R(pc)==0x28 && RAM(R(sp)) + 256*RAM(R(sp)+1)>=0x4400) {
        unsigned p=RAM(R(sp))+256*RAM(R(sp)+1);
        if(p<0x8000 && calc->mem[20*16384+p-0x4000]==0x17 &&
           calc->mem[20*16384+p-0x4000+1]==0x50) ++resolutions;
    }
}
