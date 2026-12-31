# cz80 for Linux

Run `make` here with a C++17 compiler on little-endian Linux. For example,
to assemble Graph3 from this directory, run

```sh
build/cz80 -s build/Graph3.sym tasm80.tab include ../graph3/src/graph3.asm build/Graph3.bin
```

The positional arguments are the instruction table, fallback include directory, source
file and raw output file. Source includes resolve from the top-level source
directory first. Use `make -C ../graph3 test` to assemble, sign and compare
the integrated application with the Graph3 2.0 release.

The optional `-s FILE` writes labels and equates in sorted, case-preserving
order, including expanded module-local names and RAM addresses. The original
Windows driver (`Source/cz80.cpp` and `Source/OnePassAsm.cpp` in the
[archive](IMPORT.md)) used `-s source.asm` for a symbols-only pass that
produced `source.inc`. The Linux driver uses the same `name = $1234` format
and writes both files after a successful assembly. Omit `-s FILE` for binary
output alone.

This port keeps the original preprocessor, two assembly passes, expression
evaluator and instruction encoder. The Linux driver and C++17 support code
replace the Windows command line and MFC services. Changes to the core
include integer widths, C++ scope rules and storage for expanded local labels.

The driver always emits raw bytes. Windows plugins and the original
hex-output switch are unsupported. Only Graph3 has
been tested. Use trusted input as the historical parser uses fixed buffers.

See [the import record](IMPORT.md) for provenance and [COPYING](COPYING)
for the license. The assembler core and Linux port use GPL-2.0-or-later.
