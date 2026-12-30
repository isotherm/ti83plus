/* Only Home submission and display, from entry to return. ROM calls
 * count in total. Do not count interrupt sleep between events. */
static unsigned callbacks,gate_clocks,gate_calls,active_sp,vat_ops;
static void observe(unsigned pc,unsigned page,unsigned elapsed,unsigned sp,unsigned a) {
    if(page==21 && pc==HOOK+1 && (a==2 || !a)) active_sp=sp;
    if(sp>active_sp) active_sp=0;
    if(!active_sp) return;
    callbacks+=elapsed;
    if(pc>=0x9872 && pc<0x9872+GATE_LENGTH) {
        gate_clocks+=elapsed;
        gate_calls+=pc==0x9872;
    }
    if(page>=16 && page<=21 && pc>=0x4000 && pc<0x7ffe) {
        byte *p=calc->mem+page*16384+pc-0x4000;
        if(*p==0xef && ((p[1]==0xf7 && p[2]==0x42)||(p[1]==0x57 && p[2]==0x43))) ++vat_ops;
    }
}
