// Capture the live calculator just before a target instruction. Replay on a
// private TilEm copy while the original continues with its own OS call stack.
#define main stock_main
#include "trace.c"
#undef main
static const int wanted[]={
0x510d,0x5134,0x513d,0x5140,0x518e,0x51a3,0x51b5,0x51bb,0x5206,0x520c,
0x5215,0x5218,0x521b,0x521e,0x523c,0x524e,0x52a5,0x52c3,0x532f,0x5341,
0x534a,0x534d,0x536b,0x5374,0x5398,0x539b,0x53a4,0x53aa,0x53e3,0x53f2,
0x53f8,0x53fe,0x5410,0x5419,0x541f,0x5425,
0x4366,0x485b,0x49b7,0x49de,0x4a17,0x4b3d,0x4b49,0x4b4f,0x4bc7,0x4ee2,0x4ef1,0x50bf};
typedef struct {TilemCalc *copy; unsigned caller,sp,pc,key,af,bc,de,hl,ix,count,origin,event;} Frame;
static Frame frames[0x5500];
static unsigned active[64],num,last,site,sk;
static int replaying,graph_input,interactive,manual,catalog;
static int skew,diverged;
static unsigned replay_steps,matched,trace_count,trace_index;
static Frame *goal;
typedef struct {unsigned clock,site,sp,af;} Point;
static Point *points;
static const unsigned maxpoints=6000000;
// Keep TilEm's port $45-$48 RTC independent of the host's current second.
#include <time.h>
time_t __wrap_time(time_t *out){
    time_t t=1700000000+(skew && replaying==0x5215);
    if(out)*out=t;
    return t;
}
static unsigned saved[0x5500];
static void save_fixture(unsigned k,TilemCalc *entry){
    const char *base=getenv("TI_CAPTURE");
    if(!base || saved[k])return;
    char path[512];
    int n=snprintf(path,sizeof path,"%s-%04X.sav",base,k);
    assert(n>0 && n<sizeof path);
    FILE *f=fopen(path,"wb");assert(f && !tilem_calc_save_state(entry,NULL,f));
    assert(!fclose(f));saved[k]=1;
}
static struct {dword clock;int key;unsigned us;} events[512];
static unsigned nevents;
static void keychange(int key,unsigned us){
    assert(nevents<512);
    events[nevents].clock=c->z80.clock;events[nevents].us=us;events[nevents++].key=key;
    if(key>0)tilem_keypad_press_key(c,key);
    if(key<0)tilem_keypad_release_key(c,-key);
}
static unsigned wordat(unsigned a){return M(a)+256*M(a+1);}
static int record(TilemCalc *calc,dword addr,void *data){

    unsigned pc=R(pc),page=c->mempagemap[pc>>14];
    if(interactive && frames[0x5215].copy && (!replaying || replaying==0x5215)){
        Point v={c->z80.clock,page<<16|pc,R(sp),R(af)};
        if(replaying){
            if(!diverged){
                assert(trace_index<trace_count);
                Point u=points[trace_index++];
                if(memcmp(&u,&v,sizeof v)){
                    fprintf(stderr,"diverged %u %06X %u %06X %u\n",trace_index,u.site,u.clock,v.site,v.clock);
                    assert(skew && v.site==0x0649b5 && u.site==v.site && u.clock==v.clock);
                    assert(u.af==0x805c && v.af==0x815c);
                    diverged=1;
                }
            }
        }else{
            assert(trace_count<maxpoints);
            points[trace_count++]=v;
        }
    }
    if(replaying){
        replay_steps++;
        if(pc==goal->pc && R(sp)==goal->sp){
            matched=1;
            tilem_z80_stop(c,TILEM_STOP_BREAKPOINT);
        }
        return 0;
    }
    if(manual && page==4 && (pc==0x4ecf || pc==0x4ed3 || pc==0x66a4 || pc==0x66a8))
        fprintf(stderr,"smart %u %04X %02X %02X\n",step,pc,M(0x8a07),M(0x8d17));
    if(catalog && page==41 && pc==0x5bf8){
        assert(R(hl)==0x835d && wordat(R(hl))==1 && M(0x835f)==0xb2);
        fprintf(stderr,"abs token before $5395\n");
    }
    if(catalog && frames[0x53fe].copy && (pc==0x2cec || pc==0x310c))
        fprintf(stderr,"display %02X %04X %04X\n",M(0x859a),pc,R(af));
    // Graphical Input in prgmA. Compare the natural branch with the
    // same live caller after changing just smartFlags bit 2 once.
    if((manual || graph_input) && page==0x38 && pc==0x4b7d){
        fprintf(stderr,"Graph input %u %04X %04X %02X\n",step,R(af),R(sp),M(0x8a07));
        if(graph_input==2 && step==35)M(0x8a07)|=4;
    }
    for(int j=num-1;j>=0;j--){
        unsigned k=active[j];Frame *s=&frames[k];
        if(R(sp)!=s->sp || pc!=s->pc)continue;
        TilemCalc *live=c;c=s->copy;replaying=k;goal=s;matched=replay_steps=0;
        unsigned changed=0;
        for(unsigned i=0;i<c->hw.ramsize;i++)changed+=c->ram[i]!=live->ram[i];
        unsigned n=0,e=s->event;
        if(interactive){
            // The entry copy already has the live run_time timeout. Resume
            // until that timeout, then reproduce every subsequent slice.
            tilem_z80_run(c,100000000,NULL);
            while(!matched && e<nevents){
                assert(diverged || c->z80.clock==events[e].clock);
                int key=events[e].key;
                if(key>0)tilem_keypad_press_key(c,key);
                if(key<0)tilem_keypad_release_key(c,-key);
                tilem_z80_run_time(c,events[e++].us,NULL);
            }
            assert(matched && (diverged || c->z80.clock==live->z80.clock));
            n=replay_steps;
            if(k==0x5215){
                if(skew)assert(diverged);
                else assert(trace_index==trace_count);
                fprintf(stderr,"%s %u %u\n",skew?"control":"exact",trace_count,c->z80.clock);
                trace_index=trace_count=0;
            }
        }else{
            while(n<2000000 && (R(sp)!=s->sp || R(pc)!=pc)){
                tilem_z80_run(c,1,NULL);n++;
            }
        }
        unsigned delta=0,first=0;
        for(unsigned i=0;i<c->hw.ramsize;i++)if(c->ram[i]!=live->ram[i]){if(!delta)first=i;delta++;}
        int ok=n>0 && !delta && !memcmp(c->lcdmem,live->lcdmem,c->hw.lcdmemsize)
            && !memcmp(&c->z80.r,&live->z80.r,sizeof c->z80.r)
            && !memcmp(c->mempagemap,live->mempagemap,sizeof c->mempagemap);
        if(skew && k==0x5215){
            fprintf(stderr,"skew effect %u %04X %02X %02X\n",delta,first,live->ram[0x4a2f],c->ram[0x4a2f]);
            assert(!ok && delta==1 && first==0x4a2f && (live->ram[first]^c->ram[first])==0x20);
            diverged=0;
        }
        tilem_calc_free(c);c=live;replaying=0;
        fprintf(stderr,"effect %04X %u %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X\n",
                k,s->key,wordat(0x844b),wordat(0x8e29),wordat(0x8da7),wordat(0x96f4),wordat(0x96f6),wordat(0x96f8),
                wordat(0x8dc2),wordat(0x8db7),wordat(0x9d10),wordat(0x9d12),wordat(0x9311),wordat(0x847b),wordat(0x970a),wordat(0x96fe),wordat(0x84c7));
        printf("%s %04X %u %06X %06X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %04X %u %u %X %02X\n",
            ok?"ok":"diff",k,s->key,s->caller,s->origin,s->af,s->bc,s->de,s->hl,s->ix,s->pc,R(af),R(bc),R(de),R(hl),R(ix),n,changed,first,M(pc));
        s->copy=NULL;active[j]=active[--num];
    }
    unsigned k=pc<32768 && page<64?targets[page][pc]:0;
    if(k && !frames[k].copy && frames[k].count<6){
        Frame *s=&frames[k];s->copy=tilem_calc_copy(c);assert(s->copy && num<64);
        save_fixture(k,s->copy);
        s->pc=wordat(R(sp));s->sp=(R(sp)+2)&65535;s->key=step;
        if(k==0x52a5){s->pc=0x4b68;s->sp=R(sp);}
        if(s->pc==0 && (k==0x5215 || k==0x5218 || k==0x521e)){s->pc=0x9d8d;s->sp=0xff00;}
        s->af=R(af);s->bc=R(bc);s->de=R(de);s->hl=R(hl);s->ix=R(ix);
        s->origin=last;s->caller=(last==0x2ab0 || last==0x2b59 || last==0x2af2)?site:last;
        s->event=nevents;s->count++;active[num++]=k;
        fprintf(stderr,"visit %04X %u %06X %06X %04X %04X %04X\n",k,step,s->caller,last,s->pc,s->sp,R(af));
    }
    if((M(pc)==0xef || (M(pc)==0xcd && (wordat(pc+1)==0x2b22 || wordat(pc+1)==0x50))))site=page<<16|pc;
    last=page<<16|pc;
    return 0;
}
#include "parse_run.h"
#include "contexts.h"
int main(int argc,char **argv){
    c=tilem_calc_new('4');assert(c && c->hw.ramsize==131072 && fread(c->mem,1,c->hw.romsize,stdin)==c->hw.romsize);
    if(getenv("TI_GRAPH_INPUT"))graph_input=atoi(getenv("TI_GRAPH_INPUT"));
    for(int i=0;i<sizeof wanted/sizeof *wanted;i++){
        unsigned k=wanted[i];
        if(graph_input && k!=0x52a5)continue;
        byte *d=c->mem+58*16384+k;targets[d[2]&63][d[0]+d[1]*256]=k;
    }
    if(argc>1 && !strcmp(argv[1],"programs")){programs(argc,argv);return 0;}
    tilem_calc_reset(c);memset(c->ram,0,c->hw.ramsize);c->hw.stateloaded(c,0);
    tilem_z80_add_breakpoint(c,TILEM_BREAK_MEM_EXEC,0,65535,~0u,record,NULL);
    if(argc>1 && !strcmp(argv[1],"contexts")){contexts();return 0;}
    interactive=1;skew=getenv("TI_SKEW")!=NULL;
    points=calloc(maxpoints,sizeof *points);assert(points);
    manual=getenv("TI_MANUAL")!=NULL;catalog=getenv("TI_CATALOG")!=NULL;
    run(1500000);
    for(int i=1;i<argc;i++){
        step=i;sk=strtol(argv[i],NULL,16);
        if(sk){keychange(sk,80000);run(80000);}
        keychange(-(int)sk,sk?340000:1500000);
        run(sk?340000:1500000);
        if(catalog && i==43){
            fprintf(stderr,"Y1 ");
            for(int y=8;y<16;y++)for(int x=2;x<5;x++)fprintf(stderr,"%02X",c->lcdmem[y*c->lcd.rowstride+x]);
            fputc(10,stderr);
        }
        if(catalog && i==39){
            // Rightmost digit in the home result, away from the cursor.
            fprintf(stderr,"result ");
            for(int y=0;y<64;y++)fprintf(stderr,"%02X",c->lcdmem[y*c->lcd.rowstride+11]);
            fputc(10,stderr);
        }
        if(manual && i==31){
            fprintf(stderr,"slope ");
            for(int y=0;y<7;y++)for(int x=0;x<5;x++)fprintf(stderr,"%02X",c->lcdmem[y*c->lcd.rowstride+x]);
            fputc(10,stderr);
        }
        if(getenv("TI_TIP") && (i==20 || i==23))
            assert(M(0x8a35)&16);
        fprintf(stderr,"key %d %02X %02X ",i,sk,M(0x859a));
        for(int j=0;j<128;j++){byte x=M(0x8508+j);fputc(x>=32 && x<127?x:'.',stderr);}fputc(10,stderr);
    }
    if(getenv("TI_LISTS")){
        for(int i=0;i<80;i++)fprintf(stderr,"%02x",M(0x9d95+i));
        fputc(10,stderr);
    }
    while(num)tilem_calc_free(frames[active[--num]].copy);
    free(points);tilem_calc_free(c);
}
