/* ROM followed by one physical key state per 20 ms. No hook probes,
 * waits for HALT or changes to calculator memory during recording. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <tilem.h>
#include <scancodes.h>

void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }

static void run(TilemCalc *c, unsigned ticks) {
    if(tilem_z80_run(c,ticks,NULL)) exit(3);
}

static void press(TilemCalc *c, int key) {
    tilem_keypad_press_key(c,key);
    run(c,480000);
    tilem_keypad_release_key(c,key);
    run(c,1200000);
}

int main(void) {
    TilemCalc *c=tilem_calc_new(TILEM_CALC_TI83P);
    unsigned char lcd[768];
    int key,prev=0;
    if(fread(c->mem,1,524288,stdin)!=524288) return 2;
    tilem_calc_reset(c);
    memset(c->ram,0,32768);
    run(c,1200000);
    press(c,TILEM_KEY_ON);
    run(c,9600000);
    press(c,0x29);
    run(c,6500000);
    press(c,15);
    press(c,0x27);
    press(c,1);
    press(c,9);
    press(c,9);
    run(c,6000000);
    unsigned start=c->z80.clock,target=0;
    while((key=getchar())!=EOF) {
        if(key!=prev) {
            if(prev) tilem_keypad_release_key(c,prev);
            if(key) tilem_keypad_press_key(c,key);
            prev=key;
        }
        target+=120000;
        unsigned elapsed=c->z80.clock-start;
        if(c->z80.clockspeed!=6000 || elapsed>=target) return 4;
        run(c,target-elapsed);
        if((unsigned)(c->z80.clock-start-target)>100) return 5;
        tilem_lcd_t6a04_get_data(c,lcd);
        fwrite(lcd,1,sizeof lcd,stdout);
        fwrite(c->mem+c->hw.mem_ltop(c,0x8508),1,128,stdout);
    }
    fprintf(stderr,"%u cycles at 6 MHz\n",c->z80.clock-start);
    tilem_calc_free(c);
    return ferror(stdout);
}
#include "tilem_shims.h"
