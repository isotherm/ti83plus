// Supplemental app snippets. Boot the app to its first USB status check.
// App code, dispatcher and OS are unchanged. The status ports have no peer.
#define main corpus_main
#include "apptrace.c"
#undef main
static int starting=1;
static unsigned flags[256],packet[8],writes,ticks,stop;
static byte (*real_in)(TilemCalc*,dword);
static void (*real_out)(TilemCalc*,dword,byte);
static int usb(unsigned a){return (a>=0x4a && a<=0x5b)||(a>=0x80 && a<=0xa2);}
static byte in(TilemCalc*c,dword port){return usb(port&255)?flags[port&255]:real_in(c,port);}
static void out(TilemCalc*c,dword port,byte v){
 unsigned a=port&255;
 if(!usb(a))real_out(c,port,v);
 else if(a==0xa0){assert(writes<8);packet[writes++]=v;}
 else flags[a]=v;
}
static int monitor(TilemCalc*c,dword addr,void*unused){
 if(starting){
  if(R(pc)==(step==1?0x408f:0x676f) && c->mempagemap[1]==(step==1?41:40)){
   starting=0;tilem_z80_stop(c,TILEM_STOP_BREAKPOINT);
  }
  return 0;
 }
 if(R(pc)==0x7f25 && c->mempagemap[1]==3)ticks++;
 if(R(pc)==stop && c->mempagemap[1]==41){
  tilem_z80_stop(c,TILEM_STOP_BREAKPOINT);
 }
 return record(c,addr,unused);
}
static void setword(TilemCalc*c,unsigned addr,unsigned v){M(addr)=v;M(addr+1)=v>>8;}
int main(int argc,char**argv){
 TilemCalc*c=tilem_calc_new('4');assert(c);
 assert(fread(c->mem,1,c->hw.romsize,stdin)==c->hw.romsize);
 model=4;top=41;np=4;
 tilem_calc_reset(c);memset(c->ram,0,c->hw.ramsize);c->hw.stateloaded(c,0);
 run(c,1500000);press(c,0x29);press(c,0);press(c,0x29);press(c,15);
 press(c,0x27);press(c,1);step=atoi(argv[1]);
 tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,0,65535,~0u,monitor,NULL);
 tilem_keypad_press_key(c,9);run(c,80000);tilem_keypad_release_key(c,9);
 if(starting)run(c,1800000);
 assert(!starting);
 R(sp)=0xff00;
 real_in=c->hw.z80_in;real_out=c->hw.z80_out;if(step!=1){c->hw.z80_in=in;c->hw.z80_out=out;}
 if(step==1){
  R(pc)=0x446d;stop=0x448b;M(0x9c0c)=0;
  c->hw.z80_out(c,3,0x0b);c->z80.r.iff1=c->z80.r.iff2=1;
  record(c,R(pc),NULL);tilem_z80_run_time(c,2500000,NULL);
  fprintf(stderr,"timer PC=%04X SP=%04X ticks=%u status=%02X\n",R(pc),R(sp),ticks,M(0x9c0c));
  assert(R(pc)==stop && R(sp)==0xff00 && ticks==1 && !M(0x9c0c));
 }else{
  c->hw.z80_out(c,3,0);flags[0x4c]=8;flags[0x8f]=5;flags[0x4d]=0x10;
  unsigned start[]={0,0,0x676a,0x67bc,0x6bff,0x67dd,0x67d2,0x67bc,0x6bff};
  unsigned end[]={0,0,0x6772,0x67c8,0x6c05,0x67e4,0x67dc,0x67c2,0x6c05};
  if(step>=7)flags[0x4c]=0;
  R(pc)=start[step];setword(c,0x80cc,0xa100);setword(c,0x80c6,0xa200);
  setword(c,0x9c1e,0xabcd);setword(c,0x9c14,0xa001);M(0x9c13)=40;M(0x8a31)|=8;
  setword(c,0x9c16,0x08f7);setword(c,0x9c18,3);setword(c,0x9c1a,0x1234);
  record(c,R(pc),NULL);unsigned left=500000;
  while(--left && !(R(pc)==end[step] && c->mempagemap[1]==40))tilem_z80_run(c,1,NULL);
  fprintf(stderr,"trial %u PC=%04X page=%02X AF=%04X HL=%04X status=%02X writes=%u\n",step,R(pc),c->mempagemap[1],R(af),R(hl),M(0x80ce),writes);
  assert(left && R(sp)==0xff00);
  if(step==2)assert(R(af)>>8==0xfe && R(af)&1 && R(bc)==0x08f7 && R(hl)==3 && R(de)==0x1234);
  else if(step>=7)assert(R(af)>>8==0xff && R(af)&1);
  else{
   assert((R(af)&0xff01)==(step==3?0x100:0));
   if(step==3)assert(M(0x9c1e)==0xc6 && M(0x9c1f)==0x80 && M(0x80c8)==1 && M(0x80d2)==1 && flags[0x94]==32);
   if(step==4){
    assert(writes==8 && M(0x80ce)==1 && M(0x9c1c)==0xcc && M(0x9c1d)==0x80);
    const unsigned setup[]={0x21,9,0,2,0,0,8,0};assert(!memcmp(packet,setup,sizeof setup));
    for(int i=0;i<8;i++){fprintf(stderr,"%02X",packet[i]);assert(packet[i]==M(0x9c29+i));}
    fputc(10,stderr);
   }
   if(step==5)assert(!M(0x9c1e) && !M(0x9c1f) && M(0x9c13)==40);
   if(step==6)assert(!M(0x9c13) && !M(0x9c14) && !M(0x9c15));
  }
 }
 tilem_calc_free(c);
}
