// Cold boot a disposable TI-83 Plus and record LCDs and executed app addresses.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <tilem.h>
#include <scancodes.h>
#include "../../plussix/tests/tilem_shims.h"
void *tilem_malloc_atomic(size_t n) { return tilem_malloc(n); }

static TilemCalc *calc;
static byte seen[16384];
#define RAM(a) calc->ram[((a) - 0x8000) ^ 0x4000]

static void run(unsigned ticks) {
    unsigned start = calc->z80.clock;
    while ((unsigned)(calc->z80.clock - start) < ticks) {
        unsigned pc = calc->z80.r.pc.w.l;
        if (pc >= 0x4000 && pc < 0x8000 && calc->mempagemap[1] == 21)
            seen[pc - 0x4000] = 1;
        if (tilem_z80_run(calc, calc->z80.halted ? 100 : 1, NULL)) exit(3);
    }
}

static void press(int key) {
    if (key) {
        tilem_keypad_press_key(calc, key);
        run(420000);
        tilem_keypad_release_key(calc, key);
    }
    run(key ? 1200000 : 6000000);
}

int main(int argc, char **argv) {
    calc = tilem_calc_new(TILEM_CALC_TI83P);
    if (fread(calc->mem, 1, 524288, stdin) != 524288) return 2;
    tilem_calc_reset(calc);
    memset(calc->ram, 0, 32768);
    run(1200000);
    press(TILEM_KEY_ON);
    run(9600000);
    press(0x29);
    run(6500000);
    press(0x0f);
    for (int i = 1; i < argc; ++i) {
        memset(seen, 0, sizeof seen);
        press(strtol(argv[i], NULL, 16));
        byte lcd[768];
        tilem_lcd_t6a04_get_data(calc, lcd);
        // The Python driver resolves OS and app addresses via Graph3.sym.
        for (int j = 0x8000; j < 0xa000; j++) putchar(RAM(j));
        fwrite(lcd, 1, sizeof lcd, stdout);
        for (int j = 0; j < 16384; j += 8) {
            unsigned mask = 0;
            for (int b = 0; b < 8; ++b) mask |= seen[j+b] << b;
            putchar(mask);
        }
    }
    tilem_calc_free(calc);
}
