#!/bin/sh
set -eu
out=.cache/84
emu=.cache/tilem-2.0/emu
cc -O2 -I"$emu" ti84plus/trace.c "$emu/libtilemcore.a" -lm -o "$out/trace"
"$out/trace" <"$out/os.bin" >"$out/dispatch"
if [ "$#" -gt 0 ]; then
    for mode in mp classic; do
        extra=''
        if [ "$mode" = classic ]; then extra=3; fi
        TI84_HOME="$out/$mode.ram" "$out/trace" 29 0 29 f 37 4 4 4 4 4 4 $extra 9 1 36 37 f <"$out/model4.bin" >"$out/$mode.idle" 2>"$out/$mode.idle.detail"
        "$out/trace" 29 0 29 f 37 4 4 4 4 4 4 $extra 9 1 36 37 f 1a e 12 3 9 f 30 35 9 22 1a 12 1 23 9 f 30 35 9 1a e 12 3 1 36 2d 14 15 9 <"$out/model4.bin" >"$out/$mode" 2>"$out/$mode.detail"
    done
fi
if [ "$#" -gt 0 ]; then
    "$out/trace" 29 0 29 f 37 4 4 4 4 4 4 9 1 36 37 f 30 35 9 22 1a 12 1a 12 1a 12 1a 12 1a 12 1a 12 1a 12 1a 12 1a 12 1a 12 1a 12 1a 12 2 2 2 2 9 3 2 3 <"$out/model4.bin" >"$out/wide" 2>"$out/wide.detail"
fi
if [ "$#" -gt 0 ]; then
    TI84_UI=1 "$out/trace" 29 0 29 f 37 4 4 4 4 4 4 9 1 36 37 f 34 1 4 37 <"$out/model4.bin" >"$out/ui" 2>"$out/ui.detail"
fi
