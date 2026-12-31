// PlySmlt2 v2.00 only. TilEm invokes MEM_WRITE after the byte is stored.
// A DD/FD CB instruction can generate a second EXEC on its displacement.
static FILE *flaglog;
static unsigned previous, curr, oldflag, lastapp, oldapp, in_solver;
#ifdef SOLVER_CONTROL
static unsigned mode,duplicated;
#endif
static unsigned mapped_pc(unsigned page,unsigned pc){return (page<<16)|pc;}
static void flag_exec(TilemCalc*c,unsigned page,unsigned pc){
 previous=curr;
 curr=mapped_pc(page,pc);
 if(pc<0x4000 || pc>=0x8000 || page>top || page+np<=top)return;
 oldapp=lastapp;
 lastapp=curr;
 if(page==top){
  if(pc==0x6102 || pc==0x610b || pc==0x6105 || pc==0x610e || in_solver){
   fprintf(flaglog,"U %u %04X %02X %02X %02X %02X\n",step,pc,M(0x8a1e),M(0x9872),M(0x9873),M(0x8478));
  }
  in_solver=0;
 }else{
#ifdef SOLVER_CONTROL
  // Separate equality control. Make the two inputs to CSub identical once.
  if(pc==0x5bf5 && mode==25 && !duplicated){
   unsigned fps=M(0x9824)+256*M(0x9825);
   assert(fps>=0x8012);
   for(unsigned i=0;i<9;i++){
    M(0x8478+i)=M(fps-18+i);
    M(0x8483+i)=M(fps-9+i);
   }
   duplicated=1;
   fprintf(flaglog,"D %u %04X %04X\n",step,pc,fps);
  }
#endif
  if(!in_solver || pc==0x4159 || pc==0x4261 || pc==0x4265 || pc==0x49c5 ||
     pc==0x5037 || pc==0x511d || pc==0x4172 || pc==0x4754){
   fprintf(flaglog,"P %u %04X %02X %04X %04X %06X %04X\n",step,pc,M(0x8a1e),
     R(af),R(iy),oldapp,M(R(sp))+256*M(R(sp)+1));
  }
  in_solver=1;
 }
}
static int flag_write(TilemCalc*c,dword addr,void*unused){
 unsigned value=M(0x8a1e), writer=curr;
 if((curr&65535)>=2 && previous+2==curr && M(curr-2)==0xfd && M(curr-1)==0xcb)writer=previous;
 fprintf(flaglog,"W %u %06X %02X %02X %04X %04X %06X %04X\n",
   step,writer,oldflag,value,R(pc),R(iy),lastapp,M(R(sp))+256*M(R(sp)+1));
 oldflag=value;
 // Counterfactual trials use a separate executable. Do not patch ROM or PC.
#ifdef SOLVER_CONTROL
 if(writer==mapped_pc(top-1,0x4754) && (mode&8))oldflag|=8;
 if(writer==mapped_pc(top-1,0x4159) && (mode&1))oldflag&=~1;
 if(oldflag!=value){
  M(0x8a1e)=oldflag;
  fprintf(flaglog,"X %u %06X %02X %02X\n",step,writer,value,oldflag);
 }
#endif
 return 0;
}
static void start_flags(TilemCalc*c){
 flaglog=fopen(getenv("FLAGS_LOG"),"w");assert(flaglog);
 oldflag=M(0x8a1e);
#ifdef SOLVER_CONTROL
 mode=atoi(getenv("CONTROL"));
 assert(mode==1 || mode==8 || mode==9 || mode==25);
#endif
 tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_WRITE,0x8a1e,0x8a1e,~0u,flag_write,NULL);
}
