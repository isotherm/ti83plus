# cz80 for Linux

Run `make` here with a C++17 compiler on little-endian Linux. For example,
to assemble Graph3 from this directory, run

```sh
build/cz80 tasm80.tab include ../graph3/src/graph3.asm build/Graph3.bin
```

The arguments are the instruction table, fallback include directory, source
file and raw output file. Source includes resolve from the top-level source
directory first. Use `make -C ../graph3 test` to assemble, sign and compare
the integrated application with the Graph3 2.0 release.

This port keeps the original preprocessor, two assembly passes, expression
evaluator and instruction encoder. The Linux driver and C++17 support code
replace the Windows command line and MFC services. Changes to the core
include integer widths, C++ scope rules and storage for expanded local labels.

The driver always emits raw bytes. It does not load Windows output plugins,
export symbols or support the old command-line switches. Only Graph3 has
been tested. Use trusted input as the historical parser uses fixed buffers.

See [the import record](IMPORT.md) for provenance and [COPYING](COPYING)
for the license. The assembler core and Linux port use GPL-2.0-or-later.
