// Optional pre-instruction sampler for app-relative paths. No emulated writes.
static unsigned char watch[10][16384];
static unsigned shift;
static unsigned last[5],next_pending;
static FILE *branch_log;
static void start_watch(void){
 unsigned p,i;
 shift=getenv("APP_SHIFT")!=NULL;
 FILE *f=fopen(getenv("BRANCH_INPUT"),"r");assert(f);
 while(fscanf(f,"%x:%x",&p,&i)==2){
  assert(p<np && i>=16384 && i<32768);watch[p][i-16384]=1;
 }
 fclose(f);
 branch_log=fopen(getenv("BRANCH_LOG"),"w");assert(branch_log);
}
static void sample_edge(TilemCalc*c,unsigned page,unsigned pc){
 unsigned addr=page*65536+pc;
 if(next_pending){fprintf(branch_log," %06X\n",addr);next_pending=0;}
 if(pc<32768 && pc>=16384 && page<=top && top-page>=shift && top-page<np){
  unsigned p=top-page-shift,i=pc-16384;
  static unsigned counts[10][16384];
  if(watch[p][i] && counts[p][i]++<256){
   fprintf(branch_log,"%X:%04X %u %04X %04X %04X %04X %04X %04X %04X %02X %02X %02X %02X %02X %02X %02X %02X %02X",
       p,pc,step,R(af),R(bc),R(de),R(hl),R(ix),R(iy),R(sp),M(0x8a1e),M(0x86d8),M(0x8444),M(0x859a),M(0x8a99),M(R(hl)),M(R(de)),M(0x985f),M(0x85da));
   static const unsigned fields[]={0x85de,0x85df,0x85e2,0x8a11,0x8a13,0x8a25,0x8a26,0x8483,0x9703,0x988c,0x8b03,0x8a1f};
   for(unsigned j=0;j<sizeof fields/sizeof *fields;j++)fprintf(branch_log," %02X",M(fields[j]));
   for(int j=0;j<5;j++)fprintf(branch_log," %06X",last[j]);
   next_pending=1;
  }
  memmove(last,last+1,4*sizeof(unsigned));last[4]=addr;
 }
}
