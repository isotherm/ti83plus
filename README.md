# TI-83 Plus and monochrome TI-84 Plus

Explore symbolic math and 3D graphing on a calculator, or look up the TI-OS routines behind them. You can browse the reference and watch the calculator demos without installing anything.

## Explore the apps

**[PlusSix](plussix/README.md)** adds exact arithmetic, symbolic algebra and calculus to the Home screen. Try `solve(X^3-X,X)` or use the graph tools to find a tangent. [Watch the TI-83 Plus demo](plussix/docs/images/advanced6.gif) or [learn the controls](plussix/docs/home.md).

**[Graph3](graph3/README.md)** plots 3D surfaces and differential equations on the TI-83 Plus. The [original manual](graph3/doc/content.html) explains how to enter equations, rotate a surface and explore slope fields.

## Look up a TI-OS routine

A BCALL lets a calculator program call a routine in TI-OS. Pick the reference for your calculator, then search by name or hexadecimal address.

| Calculator | Start here |
| --- | --- |
| TI-83 Plus, OS 1.16 | [Quick reference for 1,507 slots](bcall-reference/quick-reference.md) · [Full reference](bcall-reference/README.md) |
| Monochrome TI-84 Plus, OS 2.53MP | [288 additional entries](bcall-reference/ti84plus/quick.md) · [Shared routines side by side](bcall-reference/ti84plus/shared.md) |

For a worked example, compare [Intgr](bcall-reference/calls/40.md#s405D) and [Trunc](bcall-reference/calls/40.md#s4060) on negative fractions. The [app caller study](bcall-reference/app-callers.md) shows which routines calculator apps actually used in emulator tests.

## Build from source

Run the command for the project you want from the repository root. Check its build guide first for the toolchain and signing requirements.

| Project | Command | Output |
| --- | --- | --- |
| [PlusSix for TI-83 Plus](plussix/README.md#build-and-verify) | `make -C plussix` | `plussix/build/PlusSix.8xk` |
| [PlusSix for TI-84 Plus](plussix/README.md#using-the-app) | `make -C plussix mp` | `plussix/build/PlusSixMP.8xk` |
| [Graph3](graph3/README.md) | `make -C graph3` | `graph3/build/Graph3.8xk` |
| [cz80 assembler for Linux](cz80/README.md) | `make -C cz80` | `cz80/build/cz80` |

Graph3 builds cz80 automatically. To try PlusSix in TilEm, follow the [emulator instructions](plussix/README.md#try-the-latest-build). The [reference setup guide](bcall-reference/reproduce.md) explains the local test files. Calculator ROMs are not included.

## License

Alpaxo Software’s original work is available under the [MIT License](LICENSE). Third-party code and materials retain their own terms. Graph3 carries [Detached Solutions’ MIT notice](graph3/doc/content.html). The cz80 assembler is distributed under the [GNU GPL](cz80/COPYING). See its [import notes](cz80/IMPORT.md) for the bundled headers and instruction table.
