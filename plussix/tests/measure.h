/* Only Home submission and display, from entry to return. ROM calls
 * count in total. Do not count interrupt sleep between events. */
static unsigned callbacks,gate_clocks,gate_calls,active_sp,vat_ops;
static void observe(unsigned pc,unsigned page,unsigned elapsed,unsigned sp,unsigned a) {
    if(page==21 && pc==HOOK+1 && (a==2 || !a)) active_sp=sp;
    if(sp>active_sp) active_sp=0;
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
    if(!active_sp) return;
    callbacks+=elapsed;
    if(pc>=0x9872 && pc<0x9872+GATE_LENGTH) {
        gate_clocks+=elapsed;
        gate_calls+=pc==0x9872;
    }
    if(page>=15 && page<=21 && pc>=0x4000 && pc<0x7ffe) {
        byte *p=calc->mem+page*16384+pc-0x4000;
        if(*p==0xef && ((p[1]==0xf7 && p[2]==0x42)||(p[1]==0x57 && p[2]==0x43))) ++vat_ops;
    }
}

/* Unlike the arithmetic meter, include editor work and native scrolling.
 * Stop at the end of the next before-scan callback, before waiting for input. */
static void scroll_meter(unsigned pc,unsigned page) {
    static unsigned start,key,os,full,extra,low,entry,scan;
    if(page==21 && pc==HOOK+1 && R(af)>>8==1) {
        start=calc->z80.clock;
        key=R(bc)>>8;
        os=full=extra=scan=0;
    }
    if(!start)return;
    if(page==7 && pc==target(0x4a5f)) ++os;
    int advance=pc==0x7f00 && RAM(0x844b)==7;
    int repair=pc==0x7f30 && (RAM(0x89f5)&4);
    if(page>=19 && page<=21 && (advance || repair)) {
        if(advance) ++full;
        else ++extra;
        low=entry=R(sp);
    }
    /* In 4.9 the repaint runs inside the raw scan hook. Include its
     * entire stack, including nested BCALLs, and check its RAM loan. */
    static byte backup[768];
    static int loan;
    if(page==19 && pc==0x7101 && R(af)>>8==0x1a &&
       RAM(0x9b8b)>=0x61 && RAM(0x9b8b)<=0x63) {
        low=entry=R(sp);
        memcpy(backup,&RAM(0x9872),768);
        loan=1;
    }
    if(entry) {
        if(R(sp)<low) low=R(sp);
        if(R(sp)>entry) {
            printf("depth %u\n",entry-low);
            if(loan && memcmp(backup,&RAM(0x9872),768)) exit(39);
            loan=0;
            entry=0;
        }
    }
    if(page==19 && pc==0x7101 && R(af)>>8==0x1a) scan=R(sp);
    if(scan && R(sp)>scan) {
        printf("scroll %02x %u %u %u %u\n",key,calc->z80.clock-start,os,full,extra);
        start=0;
    }
}
