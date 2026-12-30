# PlusSix · TI-83 Plus

PlusSix is a two-page TI-83 Plus Flash application. On **Home**,
enter ordinary infix arithmetic to get formatted fractions and long
integer results. TI-OS still owns the input line, variables and Ans.
Open **APPS → PlusSix → 5** for the [Math desk](docs/desk.md).
It adds editable history, symbolic X, polynomial and calculus commands,
graph export, small matrices and complex arithmetic.

![TilEm LCD showing 2/3 + 1/7 as 17 over 21](docs/images/sum.png)

![Small-font editor in TilEm](docs/images/desk.png)

In the desk, enter `X²−9` and press MATH then 2 to factor it. Press
MATH then 3 to solve it. VARS opens calculus, Y= opens graph operations
and ZOOM opens advanced operations. Up recalls an entry. CLEAR twice
from a populated line saves the book and returns to the app menu.
Use [the command guide](docs/desk.md) for syntax and limits.
See the [compatibility report](docs/stabilization.md) before installing.

## Using the app

Transfer `build/PlusSix.8xk` and open **APPS → PlusSix**. If upgrading,
disable the previous hook in the old application first. The first launch
enables Auto. On later launches the menu shows the current mode.
Choose a number, then press ENTER or CLEAR to return to Home.

| Key | Mode | Effect |
|---|---|---|
| 1 | Auto | Use exact arithmetic for supported integer and symbolic expressions. Decimal literals select TI-OS evaluation. |
| 2 | Exact | Also interpret decimal literals as fractions, so `.5+1/3` becomes 5/6. |
| 3 | Approx | Leave evaluation and display to TI-OS. |
| 4 | Disable | Release the Home hook. Do this before removal or replacement. |
| 5 | [Math desk](docs/desk.md) | Open the proportional editor and recall previous entries. |

**Home hook busy** means a different hook owns the slot. PlusSix will
leave it alone. Press 5 to use the desk independently. The Home mode lives in the fourth byte of the active hook
slot. It is not a persistent setting across a RAM reset.

### What works on Home

| Enter | Display |
|---|---|
| `2/3+1/7` | 17/21 |
| `1/3-1/2` | −1/6 |
| `(2/3)²` | 4/9 |
| `2^(−3)` | 1/8 |
| `2^64` | 18446744073709551616 |
| `10^15+1−10^15` | 1, followed by 2 for native `Ans+1` |
| `π/2` | π/2 |
| `e+e` | 2e |

The evaluator handles signs, parentheses, implied products, the four
arithmetic operations, integer powers from −99 to 99, square, cube and
reciprocal. Use the calculator's negation key for a negative operand.
Like terms involving π and Euler's e combine. The native e token and
`e^(1)` are accepted. A sum such as π+1 needs a more general symbolic
representation and currently uses the native decimal result.

The renderer uses Home's large-font cells. Fractions with sides up to
15 characters use three rows. Longer results wrap at 15 characters and
use a slash for division. Read continued rows consecutively. At 100
digits the result fills seven rows and the input scrolls out of view.

### What stays native

TI-OS evaluates first. Only a successful real result on full-screen
Home reaches the arithmetic engine. Native parser errors, overflow
and domain checks therefore still apply. Programs, assignments, lists,
matrices, variable references, Ans inputs, unsupported functions,
split screens and over-budget calculations keep native behavior.
**Even in Exact mode an unsupported expression falls back to TI-OS.**
A decimal result in this mode is not a guarantee of exactness.

For a supported rational expression, PlusSix calculates with integers
through the last operation, rounds once to a 14-digit TI real and calls
[StoAns](../bcall-reference/calls/4A.md#s4ABF). This corrects native
roundoff in examples such as the cancellation test above. A symbolic
result containing π or e keeps TI's numeric approximation in Ans.
There is no second Ans or separate variable namespace. Storing Ans to
X and using X in programs works as usual. Precision beyond 14 digits,
fraction structure and symbolic constants **do not survive in a native
real**. Use ENTRY to edit or reuse the original expression for exact
work. An expression ending in a store arrow uses TI-OS throughout.

## Project layout

| Directory | Contents |
|---|---|
| [src](src/) | Flash application, arithmetic and Z80 interfaces |
| [tests](tests/) | Host checks, TilEm runner, keypad tests and probe |
| [research](research/) | Reproducible Cabamap and TI-OS bit 5 experiments |
| [docs](docs/) | Milestone reports and LCD captures |
| [tools](tools/) | SDCC to Pasmo packaging |
| `build/` | Local tools, generated binaries and logs, ignored by Git |

## Implementation and memory

[plussix.asm](src/plussix.asm) owns the header, menu, hooks, memory and
display. [arithmetic.c](src/arithmetic.c) is compiled to Z80 with SDCC.
The assembly layer controls fixed addresses, register preservation
and the hook's return flags. C lets the host tests run the same general
parser and arithmetic as the calculator. The packed path calls the OS
through inline assembly and is tested in TilEm. See the [packed evaluator measurements](docs/packed.md).
Neither page needs C startup, a heap or recursion. The desk uses
appBackUpScreen only while active. It persists its own mode, six inputs
and F(X) in the PLUS6H AppVar. Home remains independent of that book.
See the [Cabamap and bit 5 research](docs/milestone-1.5.md). The compiler choice says nothing about TI's ROM source language.

1. Home event 2 always proceeds. At event 0, save OP1 and find the
   current OS temporary program `#` with ChkFindSym. ENTRY can still
   refer to the previous submission at this point. Check the length
   and reject archived or missing data.
2. Choose a frame size. A pair of signed integer literals joined by
   +, −, × or ÷ uses the [packed BCD prototype](src/limbs.h), with 81
   to 567 bytes including formatting. For other input the general
   parser reserves 1,692 bytes. Ask [MemChk](../bcall-reference/calls/42.md#s42E5) for free space.
   Require the chosen size plus a 512-byte margin. Reserve whole
   nine-byte entries with [AllocFPS1](../bcall-reference/calls/43.md#s43A8).
   In the first fraction test FPS moves from $9DF8 to $9E49 and the
   FP base stays at $9DF8. No address in the free area is hard-coded.
3. Read up to 128 native tokens by pointer. The general
   operator stack has 32 slots and the value stack has ten. The C
   routine receives the workspace in HL and returns success in A.
   [pack.py](tools/pack.py) checks the linker map and packages ROM-only
   code at $4400. IY is reserved for TI-OS.
4. In the prototype path, set ES to FPS, encode two private chains of
   14-digit blocks and a full operator cell, then run native packed
   BCD routines. Restore the caller's ES before returning to shared
   display code. The general path uses packed decimal arithmetic.
   Numerators and denominators have variable active lengths up to 100
   decimal digits **including intermediate products**. Long division
   and Euclid reduce fractions. Powers use repeated squaring. A budget
   of 255 GCD division steps covers the whole input. The output limit
   is 105 characters. Any capacity failure declines the replacement
   before drawing. This is bounded multiprecision arithmetic.
5. On success, draw through PutC and NewLine, copy any rounded real
   to OP1 and release the reservation with
   [DeallocFPS1](../bcall-reference/calls/43.md#s43A2). On fallback
   release the same reservation. Store numeric Ans after release,
   restore all 11 original OP1 bytes, and return NZ only for handled
   results. The OS owns history and scrolling.

The [milestone 0 notes](docs/milestone-0.md) record the original display
probe. A temporary string also worked, but its allocation persisted
into the next editor session. The release now pairs stack reservation
and release within one callback. The separate Probe build still checks
the full 6 KiB temporary string on a clean emulator image.

## Build and verify

Use Make, Pasmo 0.5.3, SDCC 4.2 with Z80 libraries, RabbitSign 2.1,
Python 3 and a host C compiler. Debian omits standard 0104 shareware
support from RabbitSign. Where necessary pass `KEY=/path/to/0104.key`
to Make using the publicly distributed shareware file from
[upstream RabbitSign](https://www.ticalc.org/archives/files/fileinfo/383/38392.html).
The local tools in `build/usr/bin` and extracted package under
`build/rabbitsign-2.1` are recognized. No signing material is tracked.

Run from this directory.

```sh
make
make -B test
```

The release image before signing is 32,257 bytes with this toolchain.
The tests need the [reference cache](../bcall-reference/reproduce.md)
through `tools/session.py`, specifically `ti83plus.rom`, `closed.ram`,
the TilEm 2.0 headers and `libtilemcore.a`. No other installed app is required.
Keep `build/Probe.8xk` in the emulator. It has the same internal name.

The host suites check 3,031 numeric and 1,808 symbolic cases. The
default target also exercises 90 OS calls on 1.16, the signed app
and the temporary-storage probe. [The emulator driver](tests/emu.py)
decodes and checks the signed package, loads pages in descending
order and boots TilEm. [The recorder](tests/runner.c) observes key
events, the LCD, text shadow, OP1, stack boundaries and clocks.

Additional targets use the local research assets.

| Target | Extra inputs and coverage |
|---|---|
| `make compatibility` | Graph3, Symbolic and Omnicalc ROM fixtures from the reference cache, TI-BASIC, real list pressure, RAM loss and archive round trips |
| `make test-119` | The above fixtures, 7-Zip, the local family CD ISO and OS116.8Xu. Repeats Home, desk and compatibility on OS 1.19. |
| `make cabamap` | Three independent comparisons using [the author's ZIP](docs/milestone-1.5.md#reproduction) |
| `make verify` | All groups in sequence. Logs and PBMs in `build/` are reused between OS versions. |

Hardware and link installation remain unverified. Disable the old
hook before changing the package. This is an experimental build.
