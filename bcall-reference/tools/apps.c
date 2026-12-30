#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <tilem.h>
#include <scancodes.h>
static TilemCalc *calc;
#define R(name) calc->z80.r.name.w.l
#define RAM(addr) calc->ram[((addr) - 0x8000) ^ 0x4000]
static int step;
static unsigned ret_word,ret_sp,first_pc,first_op,first_af,first_sp,pending;
static unsigned char recorded[65536];
static int visited[32], started;
static unsigned last_pc, last_bank, first_page, selector, source, bank, age;
static void advance(unsigned clocks){
 unsigned begin=calc->z80.clock;
 while ((unsigned)(calc->z80.clock-begin)<clocks) {
  unsigned pc=R(pc),page=calc->mempagemap[pc>>14];
  if(selector) {
   unsigned offset=(selector>=0x8000?0x7c000:0x6c000)+(selector&16383);
   byte *v=calc->mem+offset;
   if(pc==v[0]+256*v[1] && page==(pc<0x4000?0:(v[2]&31))) {
    printf("dispatch %02X:%04X %04X %02X:%04X\n",bank,source,selector,page,pc);
    selector=0;
   } else if((!age && pc!=0x28) || (page==bank && pc==source+3) || ++age>512) selector=0;
  }
  if(pending) {
   printf("step %04X return=%04X sp=%04X first=%04X op=%02X af=%04X sp=%04X next=%02X:%04X af=%04X sp=%04X\n",
          pending,ret_word,ret_sp,first_pc,first_op,first_af,first_sp,page,pc,R(af),R(sp));
   pending=0;
  }
  if(page==0 && pc==0x2b9d && R(sp)>=0x8000 && R(sp)<0xffff) {
   ret_sp=R(sp);
   ret_word=RAM(ret_sp)+256*RAM(ret_sp+1);
  }
  if(started && page==27 && (pc==0x769e || pc==0x769f || pc==0x76a5))
   printf("prepare %04X HL=%04X B=%02X A=%02X vector=%02X%02X\n",pc,R(hl),R(bc)>>8,R(af)>>8,RAM(0x9b76),RAM(0x9b75));
  if(page==27 && pc==0x763c) {
   printf("execute %02X:%04X -> 1B:763C name ",last_bank,last_pc);
   for (int i=1;i<=8;i++)printf("%02X",RAM(0x8478+i));
   puts("");
   started=1;
  }
  if(started && page>=8 && page<=21 && !visited[page]++) {
   printf("launch %02X:%04X -> %02X:%04X vector %02X:%02X%02X flags %02X\n",
          last_bank,last_pc,page,pc,RAM(0x843e),RAM(0x843d),RAM(0x843c),RAM(0x8a18));
  }
  if (started && page==21 && last_bank!=page) {
   for(int h=0x9b78;h<=0x9bd0;h+=4) {
    unsigned dest=RAM(h)+256*RAM(h+1);
    if(RAM(h+2)==page && (pc==dest || pc==dest+1)) {
     if(!recorded[h]) {
      recorded[h]=1;
      pending=h;
      first_pc=pc; first_op=calc->mem[page*16384+(pc&16383)];
      first_af=R(af); first_sp=R(sp);
     }
     printf("callback %d %04X %02X:%04X -> %02X:%04X A=%02X\n",step,h,last_bank,last_pc,page,pc,R(af)>>8);
    }
   }
  }
  if (started && page>=first_page && page<=21 && calc->mem[page*16384+(pc&16383)]==0xef && pc<0x7ffe) {
   unsigned a=page*16384+(pc&16383);
   unsigned k=calc->mem[a+1]+256*calc->mem[a+2];
   if((k>=0x4000 && k<=0x50e9 && (k-0x4000)%3==0) ||
      (k>=0x8018 && k<=0x80d2 && (k-0x8018)%3==0)) {
    selector=k; source=pc; bank=page; age=0;
   }
   if (page==21 && k>=0x4f50 && k<=0x50e9) printf("bcall %d %04X %04X A=%02X HL=%04X\n",step,pc,k,R(af)>>8,R(hl));
  }
  last_pc=pc; last_bank=page;
  if(tilem_z80_run(calc,calc->z80.halted?100:1,NULL))exit(11);
 }
}
static void key(int k){
 step++;
 if(k){tilem_keypad_press_key(calc,k);advance(480000);tilem_keypad_release_key(calc,k);}
 advance(2400000);
 printf("key %02x pc %04x ",k,R(pc));
 for(int i=0;i<128;i++){byte b=RAM(0x8508+i);putchar(b>=32&&b<=126?b:'.');}
 puts("");
 printf("state %d %02X%02X%02X%02X",step,RAM(0x8a23),RAM(0x8a24),RAM(0x8a25),RAM(0x8a26));
 for(int h=0x9b78;h<=0x9bd0;h+=4)if(RAM(h+2)==21)
  printf(" %04X=%02X%02X",h,RAM(h+1),RAM(h));
 puts("");
}
int main(int argc,char **argv){
 if(argc<3 || atoi(argv[2])<1 || atoi(argv[2])>10)return 2;
 first_page=22-atoi(argv[2]);
 calc=tilem_calc_new(TILEM_CALC_TI83P);
 FILE *f=fopen(argv[1],"rb"); if(!f||fread(calc->mem,1,524288,f)!=524288)return 2;
 fclose(f);tilem_calc_reset(calc);memset(calc->ram,0,32768);
 advance(1200000);tilem_keypad_press_key(calc,TILEM_KEY_ON);advance(1200000);tilem_keypad_release_key(calc,TILEM_KEY_ON);advance(9600000);
 key(0x29);advance(6500000);key(15);
 key(0x27); key(1); key(9);
 for(int i=0;i<35 && !visited[21];i++)advance(2400000);
 if (!visited[21])return 3;
 key(0);
 for(int i=3;i<argc;i++)key(strtol(argv[i],NULL,16));
 tilem_calc_free(calc);
}
void *tilem_try_malloc_atomic(size_t n) { return malloc(n); }
void *tilem_try_malloc0(size_t n) { return calloc(1, n); }
void *tilem_realloc(void *p, size_t n) { return realloc(p, n); }
void tilem_free(void *p) { free(p); }
void tilem_message(TilemCalc *c, const char *msg, ...) {}
void tilem_warning(TilemCalc *c, const char *msg, ...) { fprintf(stderr, "%s\n", msg); }
void tilem_internal(TilemCalc *c, const char *msg, ...) { fputs(msg, stderr); abort(); }
void *tilem_malloc(size_t n) { return malloc(n); }
void *tilem_try_malloc(size_t n) { return malloc(n); }
