# Reproduce the reference

[Reference](README.md) · [Worked analyses](analysis.md)

Run from the reference directory. The local `.cache` contains the extracted ROM, TilEm core, Ghidra project, per-selector assembly and logs. These machine-local files are ignored. Keep the TI image and tools with their licenses. No original installer is executed.

## Inputs

- The local TI-83 Plus Flash Debugger installer is identified by SHA-256 `1138e12a61af64491a33413cb094ed30b893d6b90707c882365fc77421b7817f`. [Extraction](tools/prepare.py) checks this build and all three assets. The first 524,288 bytes of TI83Plus.clc are the Flash image. Its SHA-256 is `9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123`. The separate OS update lacks the boot page and is not the test image.
- [TilEm 2.0 source](https://deb.debian.org/debian/pool/main/t/tilem/tilem_2.0.orig.tar.bz2) builds headlessly with a C compiler and ar. [Ghidra](https://github.com/NationalSecurityAgency/ghidra/tree/master/Ghidra/Processors/Z80) 10.0.3 with Java 17 supplies the Z80 processor. Set GHIDRA_HEADLESS for a different installation. Use Python 3.10+, Poppler pdftotext and z80dasm 1.1.6.
- The disc tests use 7-Zip (the `7z` command) and TI-83_TI-84Plus_Family_1.5.iso with SHA-256 `6f99f68c482642bd4153a4dec90866e17c5d7cc827cb021c98fab25738582ca9`. Each application gets a separate copy of the stock image. The community and disc tests run together. Full sends use a local simulated peer and retain only counts and hashes.
- The WikiTI name snapshot and article cross-references are pinned. Wilson’s ZIP has SHA-256 `1c680d09f88513adcd5029d5627c84c013fd7f7121a97ea4c2603f15721dcab3`. The [June 2002 TASM edition](https://www.ticalc.org/pub/83plus/asm/source/include/ti83plusinc.zip) is relevant only to the historical $43CF discrepancy.

## Rebuild

For a new cache, set TI_DEBUGGER to the installer path and run the following.

```sh
python3 tools/prepare.py "$TI_DEBUGGER"
curl -fsSL https://deb.debian.org/debian/pool/main/t/tilem/tilem_2.0.orig.tar.bz2 -o .cache/tilem.tar.bz2
curl -fsSL https://www.ticalc.org/pub/83plus/asm/source/include/ti83plus.zip -o .cache/ti83plus.zip
sh tools/build.sh
python3 tools/sources.py
python3 tools/session.py
python3 tools/parser_live.py
python3 tools/replay_parser.py
python3 tools/workflows.py
python3 tools/programs.py
python3 tools/continuations.py
python3 tools/indirect.py
python3 tools/verify.py
python3 tools/archive_calls.py
python3 tools/compare.py
.cache/trace .cache/ti83plus.rom --sample .cache/sample.log
python3 tools/ghidra.py
python3 tools/blocks.py
for name in cramers graph3 eea; do
    curl -fsS "https://www.ticalc.org/pub/83plus/flash/math/$name.zip" -o ".cache/$name.zip"
done
for name in symbolic omnicalc; do
    curl -fsS "https://www.ticalc.org/pub/83plus/flash/programs/$name.zip" -o ".cache/$name.zip"
done
python3 tools/tiapps.py ../../TI-83_TI-84Plus_Family_1.5.iso
python3 tools/transfers.py
python3 tools/relations.py
python3 tools/report.py
python3 tools/check.py
```

The session driver reads the checked-in physical targets in evidence.json. It builds both home.ram and closed.ram before the VAT suite runs. The verification step recomputes every target from scratch. With the existing cache, rerun verify, archive_calls, relations, report and check for a behavior test change. Rebuild the core after editing trace.c or its headers. Recreate Ghidra views after changing the flow analyzer. The importer creates a new numbered project if the old one exists. The generated Markdown comes from [report.py](tools/report.py), while analysis.md is maintained by hand.

## Investigate a call

1. Look up its selector, destination, source disagreements and SDK page. Inspect `.cache/flow/4012.asm` for an example. The files follow local control flow in traversal order. The Ghidra project under `.cache/projects` has a fixed view and a separate fixed-plus-switched view for each target bank. Use labels starting with `BC_4012_`. Ghidra’s default Z80 model cannot track TI paging automatically. The script treats inline BCALL/BJUMP operands as data during the walk.
2. Follow callees and tail transfers manually. Record the inputs, flags, memory layout, branches, error exits, banking, side effects and untested paths. Include counterexamples when a source disagrees. A mnemonic or one successful path is insufficient.
3. Add independent expected results in [probes.py](tools/probes.py). Use valid state, boundary cases and sentinels around modified buffers. Check that the handler or normal continuation, bank and stack agree. Use device-specific fixtures for peripherals and interrupts.
4. Inspect `.cache/execution.log`. Each @ line identifies a test. The following rows show bank:PC, AF, BC, DE, HL, IX, IY, SP before the step and the resulting memory and port events. The bounded samples in `.cache/sample.log` omit registers. The C harness uses RAM at $9D95, stack $FF00 and IY=$89F0. It resets the emulated calculator between cases. These are synthetic fixtures, not booted user sessions.
5. Run the checks and review changes to the generated pages. The [path baseline](paths.sha256) covers both seeds for every candidate code selector. Record a new baseline with `python3 tools/check.py --record` only after examining differences.


## Booted and paired traces

[Session driver](tools/session.py) checks eight expressions. See .cache/screens.txt for the text rows, .cache/session.log for physical visits, .cache/native.log for matched returns and .cache/home.ram for the native TilEm RAM snapshot. [Native frame capture](tools/native.h) records net changes without modifying the running machine. [Comparison driver](tools/compare.py) runs the two call mechanisms. [Relationship extraction](tools/relations.py) joins those logs with the per-bank Ghidra maps. See [methods](methods.md) for scope and interpretation.
