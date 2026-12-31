# Reproduce the reference

[Reference](README.md) · [Worked analyses](analysis.md)

Run from the reference directory. The local `.cache` contains the extracted ROM, TilEm core, Ghidra project, per-selector assembly and logs. These machine-local files are ignored. Keep the TI image and tools with their licenses. No original installer is executed.

## Editing the descriptions

Run `python3 tools/refresh_prose.py` from this directory to update the opening paragraphs and quick reference without rerunning the emulator. Run `python3 tools/check.py` to check the result against the saved evidence. The full report uses the same renderer.

[Named calls](tools/purpose.txt) and [repeated families](tools/purpose.py) supply the short purposes. [Research descriptions](tools/research-purpose.txt) summarize observations preserved in [findings.json](findings.json). Each [programming context](tools/context.txt) starts at the listed selector and applies up to the next listed selector. Stack copies derive the exact slot and byte offset from the operand name. Check both ends of a group when editing it.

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
python3 tools/disc_audit.py ../../TI-83_TI-84Plus_Family_1.5.iso
python3 tools/transfers.py
python3 tools/update.py
python3 tools/outcomes.py
python3 tools/callers.py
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

<a id="emulators"></a>
## Optional second emulator

Rebuild the TilEm harness as above and run `python3 tools/outcomes.py` first. This checks the raw image, normal TilEm loader, AreaForm fixture, all 256 counter inputs and the disconnected home-screen call. The main reference checks do not require MAME.

The [second emulator test](tools/compare_home.py) uses Debian 12 amd64 packages extracted locally. Run from the reference directory with the host’s MAME runtime dependencies available.

```sh
(
  set -eu
  mkdir -p .cache/mame-test
  cd .cache/mame-test
  pool=https://deb.debian.org/debian/pool/main
  curl -fsSL "$pool/m/mame/mame_0.251+dfsg.1-1_amd64.deb" -o mame.deb
  curl -fsSL "$pool/m/mame/mame-data_0.251+dfsg.1-1_all.deb" -o data.deb
  curl -fsSL "$pool/u/utf8proc/libutf8proc2_2.8.0-1_amd64.deb" -o utf.deb
  sha256sum -c <<'SUMS'
3f07f51c7285d207f2cde099c65dd635bbe8a4d3f40ce68b5813c7f6b1953ec7  mame.deb
32de0cfe427b0d183b689b16afed8aad0e7afaf49f3a818ca2c676ca0d92f811  data.deb
7664d8e2c4a7443d2d85e3ef84013d1689e7890acf57835a24d401b0d2d4badc  utf.deb
SUMS
  for file in mame.deb data.deb utf.deb; do dpkg-deb -x "$file" .; done
)
python3 tools/compare_home.py
```

Each run uses a fresh temporary ROM copy and NVRAM directory. The script checks the expected checksum warning for the SDK image, the calculator display, the link error and the saved Flash image. A MAME shutdown crash fails the test even when all CPU samples match. See the [results and limitations](live.md#emulators).

<a id="rts"></a>
## Capture and replay the $8081 link request

After preparing the SDK image, the transfer fixtures and the TilEm core above, rebuild the trace executable and run the following from the reference directory.

```sh
cc -O2 -I.cache/tilem-2.0/emu tools/trace.c .cache/tilem-2.0/emu/libtilemcore.a -lm -o .cache/trace
python3 tools/outcomes.py
python3 tools/check.py
```

The [request driver](tools/rts.h) saves the entry state in `.cache/rts-8081.sav` and immediately reloads it into a second emulator. The driver regenerates this file every run. The two short logs are `.cache/rts.log` and `.cache/getcert-prefix.log`. Only summary values go into [outcomes.json](outcomes.json). Both experiments use the pinned debugger ROM and stop at protocol headers. See the [comparison with isolated execution](live.md#rts).

<a id="callers"></a>
## Paired calculators and nested boot replay

After the application and OS transfer fixtures are ready, rebuild the trace driver as in the [request replay](reproduce.md#rts), then run `python3 tools/callers.py` and `python3 tools/check.py`. The runner uses the app list from [transfers.json](transfers.json) and the unmodified SDK image. It starts up to three independent pairs of calculators at a time. It also repeats the menu test after a live AreaForm installation, checks a VAR header without a payload and replays a nested call in a second emulator.

The [summary](callers.json) distinguishes a skipped call from an observed call with no warnings. The full TilEm state stays in `.cache/nested-80ae.sav` and is regenerated and replayed by the runner. See the [caller results](live.md#callers).

<a id="private-about"></a>
## About coverage on a local image

The [local checker](tools/about_coverage.py) accepts an intact, locally authorized TI-83 Plus ROM with the same code banks used by the SDK About path. After rebuilding the trace driver, use `python3 tools/about_coverage.py .cache/ti83plus.rom` for the control. It checks the code on pages $00, $01, $1D and $1F before using the recorded PC addresses. Other builds need their own address mapping.

The output records whether execution reached GetCalcSerial, the caller at 01:6543, the field lookup at 1D:5C28, the BCALL at 1D:5C2D and the $80AE target. It excludes boot coverage. The control reaches only GetCalcSerial. This mode does not save RAM, screenshots, register traces or Flash. Keep device images local. The [existing paired tests](tools/callers.py) separately check the SDK image after installing AreaForm.

## Flash app caller study

The published pages use [app-sites.json](app-sites.json). To repeat the static scan, TilEm runs and caller checks on both models, see the [corpus and replay instructions](ti84plus/README.md#appstudy) and the archive preparation immediately above them.

The [follow-up](app-routes.md) uses [app-routes.json](app-routes.json) for the additional caller evidence. The [route instructions](ti84plus/README.md#routes) cover both the complete keypad suite and individual replays.
