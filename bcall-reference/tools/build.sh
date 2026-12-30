#!/bin/sh
set -eu
cd .cache
echo '4e752f63477640d72fd8b48ca5acd7a7590f3b29005d603cd59a687a2fce8576  tilem.tar.bz2' | sha256sum -c -
tar xf tilem.tar.bz2
(
  cd tilem-2.0/emu
  cc -O2 -I. -DPACKAGE_VERSION='"2.0"' -c *.c x*/*.c
  ar rcs libtilemcore.a ./*.o
)
cc -O2 -Itilem-2.0/emu ../tools/trace.c tilem-2.0/emu/libtilemcore.a -lm -o trace
