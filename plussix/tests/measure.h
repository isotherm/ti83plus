/* Only Home submission and display, from entry to return. ROM calls
 * count in total. Do not count interrupt sleep between events. */
static unsigned callbacks,gate_clocks,gate_calls,active_sp,vat_ops;
static void observe(unsigned pc,unsigned page,unsigned elapsed,unsigned sp,unsigned a) {
    if(page==21 && pc==HOOK+1 && (a==2 || !a)) active_sp=sp;
    if(sp>active_sp) active_sp=0;
    if(!active_sp) return;
    /* A Home paint must return both graph buffers and the FP stack
     * untouched, including when the LCD enforces a long busy delay. */
    static unsigned paint_sp,paint_fps;
    static byte graph[768],save[768];
    if(pc==0x9872 && a==1 && RAM(0x989e)==6) {
        paint_sp=sp;
        paint_fps=word_at(0x9824);
        memcpy(graph,&RAM(0x9340),768);
        memcpy(save,&RAM(0x86ec),768);
    }
    if(pc==0x9872+GATE_LENGTH-1 && paint_sp==sp) {
        if(paint_fps!=word_at(0x9824) || memcmp(graph,&RAM(0x9340),768)
           || memcmp(save,&RAM(0x86ec),768)) exit(38);
        paint_sp=0;
    }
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
