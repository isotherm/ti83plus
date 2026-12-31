// Run a single package in an isolated copy of one model. Record real app PCs,
// not occurrences in data, and match execution to the mapped OS destination.
#include <stdio.h>
#include <tilem.h>
#include <assert.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
time_t __wrap_time(time_t *p){if(p)*p=1700000000;return 1700000000;}
#define R(x) c->z80.r.x.w.l
#define M(x) c->mem[c->hw.mem_ltop(c,(x)&65535)]
static unsigned top,np,model,step,launch,bank,site,key,age,sp,ep,ea,jump,seq;
static unsigned char visited[10][16384];
static FILE *coverage;
static unsigned char seen[10][16384];
static struct {unsigned page,pc,sp,id,k;} ret[128];
static int depth;
static void state(TilemCalc*c,unsigned k){
 if(k==0x4573 && model==4){
  unsigned diff=0;
  for(int i=0;i<768;i++)diff+=c->ram[3*16384+0x1a7e + i]!=c->lcdmem[i/12*c->lcd.rowstride+i%12];
  if(model==4)fprintf(stderr,"backup %02X %u %04X\n",M(0x8a34),diff,R(pc));
 }
 printf(" %04X %04X %04X %04X %04X %04X %04X ",R(af),R(bc),R(de),R(hl),R(ix),R(iy),R(sp));
 for(int i=0;i<11;i++)printf("%02X",M(0x8478+i));
 for(int i=0;i<2;i++)printf(" %02X%02X",M(0x844c+i*2),M(0x844b+i*2));
 printf(" %02X%02X %02X%02X %02X%02X %02X%02X %02X %02X %02X%02X ",
 M(0x86d8),M(0x86d7),M(0x96f7),M(0x96f6),M(0x9c1f),M(0x9c1e),M(0x9c23),M(0x9c22),M(0x9c75),M(0x8a2a),M(0x8453),M(0x8452));
 for(int i=0;i<8;i++)printf("%02X",M(R(hl)+i));
 putchar(' ');
 for(int i=0;i<8;i++)printf("%02X",M(R(de)+i));
 // Small, named windows for checking effects. No RAM dumps are published.
 putchar(' ');
 static const unsigned fields[]={0x97a5,0x8443,0x8445,0x843f,0x8447,0x8a05,0x859a,0x89fd,0x81a0,0x81a8,0x8446,0x89f8,0x8a24};
 for(unsigned i=0;i<sizeof fields/sizeof fields[0];i++)printf("%02X",M(fields[i]));
 putchar(' ');for(int i=0;i<8;i++)printf("%02X",M(0x96f4+i));
 putchar(' ');for(int i=0;i<3;i++)printf("%02X",M(0x8003+i));
 putchar(' ');for(int i=0;i<15;i++)printf("%02X",M(0x848e + i));
 printf(" %04X%02X %04X%02X%02X ",M(0x965d)+256*M(0x965e),M(R(bc)),M(0x85da)+256*M(0x85db),M(M(0x85da)+256*M(0x85db)),M(M(0x85da)+256*M(0x85db)+1));
 // Compare the LCD and shadow against their respective OS backups.
 unsigned lcd=0,shadow=0,blank=0;
 for(int y=0;y<64;y++)for(int x=0;x<12;x++)lcd+=c->lcdmem[y*c->lcd.rowstride+x]!=M(0x86ec+12*y+x);
 for(int i=0;i<128;i++){shadow+=M(0x8508+i)!=M(0x966e + i);blank+=M(0x8508+i)!=32;}
 printf("%03X%03X%03X",lcd,shadow,blank);
 if(k>=0x4f60){
  putchar(' ');for(int i=0;i<12;i++)printf("%02X",M(0x8a21+i));
  putchar(' ');for(int i=0;i<100;i++)printf("%02X",M(0x9b78+i));
 }
 if(coverage){
  if(k>=0x4e07 && k<=0x4e34)
    printf(" %02X%02X%02X%02X%02X",M(0x8162),M(0x816c),M(0x8170),M(0x8444),M(0x812b));
  unsigned est=M(0x9302)+256*M(0x9303);
  printf(" %04X",est);
  // Save the tested ES slot and OP2 alongside OP1, before and after dispatch.
  #ifdef APP_SOLVER
  if(k>=0x472c && k<=0x473b){
   unsigned depth=(k-0x472c)/3+8;
   for(int i=0;i<9;i++)printf("%02X",M(est-9*(depth+1)+i));
   for(int i=0;i<9;i++)printf("%02X",M(0x8483+i));
  }
  if(k==0x4399 || k==0x4405){
   unsigned fps=M(0x9824)+256*M(0x9825);
   printf("%04X",fps);
   for(int i=0;i<18;i++)printf("%02X",M(fps-36+i));
   for(int i=0;i<9;i++)printf("%02X",M(0x8483+i));
  }
  if(k==0x463f){
   unsigned ptr=M(0x84d5)+256*M(0x84d6);
   printf("%04X",ptr);
   for(int i=0;i<38;i++)printf("%02X",M(ptr+i));
  }
#endif
  if(k>=0x4681 && k<=0x4717){
   static const unsigned char slots[]={1,1,1,1,2,2,2,3,3,4,3,4,4,5,5,0,0,0,
    6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13,14,16,17,18,15,15,0,1,1,3,2,2,3,4,5,6,7};
   unsigned depth=slots[(k-0x4681)/3];
   for(int i=0;i<9;i++)printf("%02X",M(est-9*(depth+1)+i));
   for(int i=0;i<9;i++)printf("%02X",M(0x8483+i));
  }
  printf(" %02X%02X%02X%02X%02X%02X%02X %02X%02X%02X",
    M(0x8195),M(0x8196),M(0x8197),M(0x9870),M(0x9871),M(0x843e),M(0x8a1a),
    M(0x92c5),M(0x92c6),M(0x92c9));
 }
 putchar('\n');
}
#ifdef APP_BRANCHES
#include "branch.h"
#endif
#ifdef APP_SOLVER
#include "solver.h"
#endif
static void run(TilemCalc*c,int us);
#ifdef APP_REMOTE
#include "remote.h"
#endif
static int record(TilemCalc*c,dword addr,void*unused){
 unsigned pc=R(pc),page=c->mempagemap[pc>>14];
#ifdef APP_BRANCHES
 sample_edge(c,page,pc);
#endif
#ifdef APP_SOLVER
 flag_exec(c,page,pc);
#endif
#ifdef APP_REMOTE
 if(geo)geo_peer(c,page,pc);
 if((page==0x3c && pc==0x510d) || (page==0x1c && (pc==0x51ca || pc==0x51a3)) ||
    (page==top && (pc==0x4e42 || pc==0x4e45 || pc==0x4e53 || pc==0x5217)))
  printf("T %02X%04X %04X %02X %02X %02X\n",page,pc,R(af),M(0x8a0f),M(0x8444),M(0x8446));
#endif
 if(key){
  if(pc==ea && page==ep){
   printf("E %u %04X %02X%04X %02X%04X %u %u",++seq,key,bank,site,page,pc,step,jump);
   state(c,key);
   if(!jump && depth<128){
    ret[depth++]=(typeof(*ret)){bank,site+3,sp,seq,key};
   }
   seen[top-bank][site&16383]++;
   key=0;
  }else if(++age>512 || (age==1 && pc!=(jump?0x50:0x28)))key=0;
 }
 if(pc<0x4000 || pc>=0x8000 || page>top || page+np<=top)return 0;
 visited[top-page][pc&16383]=1;
 if(!launch++){printf("L %02X%04X %u\n",page,pc,step);}
 for(int i=depth-1;i>=0;i--){
  if(ret[i].pc==pc && ret[i].page==page && ret[i].sp==R(sp)){
   printf("R %u",ret[i].id);state(c,ret[i].k);depth=i;break;
  }
 }
 byte *p=c->mem+page*16384+(pc&16383);
 if((*p!=0xef && *p!=0xcd)||seen[top-page][pc&16383]>=2)return 0;
 jump=*p==0xcd;
 if(pc>(jump?0x7ffb:0x7ffd) || (jump && (p[1]!=0x50 || p[2])))return 0;
 unsigned k=p[1+2*jump]+256*p[2+2*jump];
 int boot=model==3;
#ifdef APP_BRANCHES
 if(model==4 && getenv("FIXTURE_BOOT") && (k==0x805a || k==0x80ab))boot=1;
#endif
 if(!((k>=0x4000 && k<=(model==3?0x50e9:0x5449) && (k-0x4000)%3==0) ||
      (boot && k>=0x8018 && k<=0x80d2 && (k-0x8018)%3==0)))return 0;
 byte *v=c->mem+16384*(k>=0x8000?(model==3?31:63):model==3?27:59)+(k&16383);
 ea=v[0]+256*v[1];ep=ea<0x4000?0:v[2]&(model==3?31:63);
 sp=R(sp);bank=page;site=pc;key=k;age=0;
 printf("S %04X %02X%04X %u",k,page,pc,step);state(c,k);
 return 0;
}
static void run(TilemCalc*c,int us){tilem_z80_run_time(c,us,NULL);}
static void press(TilemCalc*c,int k){
 step++;
#ifdef APP_BRANCHES
 int chord=k&256;
 k&=255;
#endif
 if(k){tilem_keypad_press_key(c,k);
#ifdef APP_BRANCHES
 if(chord){run(c,1000);tilem_keypad_press_key(c,0x29);}
#endif
 run(c,80000);tilem_keypad_release_key(c,k);}
#ifdef APP_BRANCHES
 if(chord)tilem_keypad_release_key(c,0x29);
#endif
 run(c,k?360000:1500000);
 if(coverage && launch){
  for(int y=0;y<64;y++)fwrite(c->lcdmem+y*c->lcd.rowstride,1,12,coverage);
 }
}
int main(int argc,char**argv){
 if(getenv("APP_MAP")){coverage=fopen(getenv("APP_MAP"),"wb");assert(coverage);}
#ifdef APP_REMOTE
 if(getenv("GEO_PEER"))geo=atoi(getenv("GEO_PEER"));
#endif
 model=atoi(argv[1]);np=atoi(argv[2]);top=model==3?21:41;
 assert(np>0 && np<=10);
#ifdef APP_BRANCHES
 start_watch();
#endif
 TilemCalc*c=tilem_calc_new(model==3?TILEM_CALC_TI83P:'4');assert(c);
 assert(fread(c->mem,1,c->hw.romsize,stdin)==c->hw.romsize);
 tilem_calc_reset(c);memset(c->ram,0,c->hw.ramsize);
 if(model==4)c->hw.stateloaded(c,0);
 run(c,model==4?1500000:200000);
 if(model==3){
  tilem_keypad_press_key(c,0x29);run(c,200000);tilem_keypad_release_key(c,0x29);run(c,1600000);
  press(c,0x29);run(c,1083333);press(c,15);
 }else{press(c,0x29);press(c,0);press(c,0x29);press(c,15);}
 if(getenv("APP_CLASSIC")){
  assert(model==4);
  int mode[]={0x37,4,4,4,4,4,4,3,9,1,0x36,0x37,15};
  for(unsigned i=0;i<sizeof mode/sizeof mode[0];i++)press(c,mode[i]);
  assert(!(M(0x8a34)&32));
 }
#ifdef APP_SOLVER
 start_flags(c);
#endif
 tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,0,65535,~0u,record,NULL);
#ifdef APP_BRANCHES
 if(getenv("MAKE_PROGRAM")){
  int programs=getenv("BM_PREFIX")?atoi(getenv("BM_PREFIX")):1;
  for(int n=0;n<programs;n++){
  int keys[]={0x1f,3,3,9,n?0x27:0x2f,9};
  for(unsigned i=0;i<sizeof keys/sizeof keys[0];i++)press(c,keys[i]);
  if(getenv("BM_PREFIX")){
   press(c,0x30);press(c,0x27);press(c,0x30);press(c,0x0d);
  }else press(c,0x22);
  press(c,9);press(c,0x36);press(c,0x37);press(c,15);
  }
 }
#endif
 press(c,0x27);press(c,1);
#ifdef APP_BRANCHES
 if(getenv("SECOND_APP"))press(c,1);
#endif
 press(c,9);press(c,0);
 if(!launch)press(c,0);
 if(!launch && model==3)run(c,12000000);
 if(launch)for(int i=3;i<argc;i++){
  unsigned input=strtol(argv[i],NULL,16);
#ifdef APP_REMOTE
  if(input>65535){remote_key(c,input>>16,input&65535);continue;}
#endif
  press(c,input);
 }
#ifdef APP_SOLVER
 int mode_limit=getenv("LONG_SOLVE")?150:30;
 for(int i=0;i<mode_limit && in_solver;i++)run(c,1000000);
 fclose(flaglog);
#endif
 if(coverage){fwrite(visited,16384,np,coverage);fclose(coverage);}
 tilem_calc_free(c);
}
void *tilem_try_malloc_atomic(size_t n){return malloc(n);}
void *tilem_try_malloc0(size_t n){return calloc(1,n);}
void *tilem_realloc(void*p,size_t n){return realloc(p,n);}
void tilem_free(void*p){free(p);}
void tilem_message(TilemCalc*c,const char*msg,...){}
void tilem_warning(TilemCalc*c,const char*msg,...){}
void tilem_internal(TilemCalc*c,const char*msg,...){abort();}
void *tilem_malloc(size_t n){return malloc(n);}
void *tilem_try_malloc(size_t n){return malloc(n);}
