#!/bin/sh
set -eu
d=.cache/84
emu=.cache/tilem-2.0/emu
cc -O2 -I"$emu" ti84plus/walk.c "$emu/libtilemcore.a" -lm -o "$d/walk"
for mode in mp classic; do
    awk '{for(i=0;i<4;i++)print $1,i}' ti84plus/partial.txt | "$d/walk" "$d/$mode.ram" "$d/$mode.closed" >"$d/$mode.walk" 2>"$d/$mode.errors"
done
