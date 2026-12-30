#!/bin/sh
# Standalone evaluator tests have no OS at $0038. Enable IFF but mask
# timer sources as in runner.c. irq.py tests delivery with a real OS.
set -eu
emu=../bcall-reference/.cache/tilem-2.0/emu
sed '/tilem_calc_reset(calc);/a\    calc->hw.z80_out(calc,3,0); calc->z80.r.iff1=calc->z80.r.iff2=1;' tests/kernels.c |
    cc -x c -O2 -Itests -I"$emu" - -x none "$emu/libtilemcore.a" -lm -o build/bcd/kernels
for v in "$@"; do
    echo "$v"
    cp build/bcd/kernels "build/bcd/$v/build/"
    (cd "build/bcd/$v" && python3 -B ../../../tests/check_math.py --linked)
done
