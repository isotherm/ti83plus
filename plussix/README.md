# PlusSix · TI-83 Plus and monochrome TI-84 Plus

The seven-page TI-83 Plus Flash app accepts a flat expression
on native Home. Results use continuous fraction bars, superscripts and
radical roofs. Press **↑** to recall an input or result and **MATH** to
choose a command with the left and right arrows. See [Home controls and persistence](docs/home.md).

[Watch milestone 6 on a TI-83 Plus at 6 MHz](docs/images/advanced6.gif).
Try `inv([[1,2][3,4]])`, `quot(1+2i,3+4i)` or `solve(X^3-X,X)`.
The [advanced mathematics guide](docs/milestone-6.md) covers commands,
supported forms, graph modes, memory and timing on both builds.

[Watch the real-time TI-83 Plus demo](docs/images/home58.gif) for entry,
history recall, fractions, symbolic algebra and calculus at 6 MHz.
[Milestone 5.8](docs/milestone-5.8.md) covers solution recall, whole-line
scrolling and measured costs on both builds.

On **TI-84 Plus and Silver Edition with English 2.53MP**, use the
[six-page native build](docs/milestone-4.95.md). The same CAS runs under
TI's native Classic or MathPrint editor. Use **↑** then **ENTER** to
edit a result. Use **2nd ENTER** to retrieve the original input.

**In Y=**, enter X² in Y₁ and move down to Y₂. Use **MATH → CALC**
to insert `d(`, then **MATH → Y-VARS** to insert Y₁. Finish with
`,X)`. GRAPH plots both curves. Reopen Y= to edit `d(Y₁,X)` directly.

**From a completed function graph**, **2nd TRACE** opens CALC.
Keys **8**, **9** and **0** find exact zeros, extrema and intersections.
Use **→** for **EXACT** to see all ten operations. See the
[equation and CALC guide](docs/milestone-5.75.md) and
[side-by-side TilEm demo](docs/images/calc575.gif).

**On the graph**, press **TRACE** and use the arrows or type X and press
**ENTER**. Press **TRACE** again and choose **1** for a tangent or **2**
for the slope. See the [TRACE guide](docs/trace.md) and
[animated demo](docs/images/trace.gif).

**On both builds**, type directly into a native **Y=** row. Press **Y=**
again to use that row, or **GRAPH** again after plotting to start on Y₁.
Use **← / →** to switch equations. Choose a tool to differentiate,
find zeros, draw a tangent or calculate its slope. Adjust A changes a
native parameter across curves. See the [graph guide](docs/milestone-5.md)
and [side-by-side TilEm demo](docs/images/graph5-entry.gif).

**On the 83+**, press **MODE** again on the MODE screen to choose CAS
Home or Classic. In history,
use **TRACE** to switch lines, **← / →** to pan and **+ / −** to move
by entry. Live input scrolls horizontally in the bottom eight
pixels. The remaining 56 pixels hold variable-height input and answer pairs.
See [Home scrolling and measurements](docs/milestone-5.8.md).

![Fraction on the native LCD](docs/images/home49-bar.png)
![Series on the native LCD](docs/images/home49-series.png)

Choose a function **first**. **MATH → ALG 2** inserts `factor(`.
Type `X²−9)` and press ENTER. For an integral, press **MATH**, **Right**
twice, then **2**. Finish `∫(X²,X)` or `∫(X²,X,0,2)` and press ENTER.
The results are X³/3+C and 8/3. You can also enter `∫(X²,X,0,3)+5`.
See [calculus, BASIC and token limits](docs/milestone-4.md) and
[Milestone 4.75 layout, history and timings](docs/milestone-4.75.md).

Try `d(Xsin(X),X)` with **CALC 1**, or enter `real(61,"X²,X")`
in a TI-BASIC program. **CALC 2** accepts definite and indefinite
integrals. Explicitly close function arguments before pressing ENTER.

![Product rule](docs/images/home49-product.png)
![Integral with pi as upper bound](docs/images/home49-circle.png)

![Integral entry](docs/images/home49-call-entry.png)
![Evaluated integral](docs/images/home49-integral.png)

**MATH 9** still inserts the native numerical fnInt token.
Use the GRAPH tab for graph operations and ADV for advanced operations. Ordinary ENTER uses native X when assigned.
Use [the command guide](docs/desk.md) for syntax and limits.
See the [current compatibility and RAM measurements](docs/home.md#tilem-measurements).

See [Milestone 3](docs/milestone-3.md) for native stores, symbolic
substitution, user functions and the limits of exact radical algebra.

See the [device compatibility tests and results](docs/device-tests.md) for model and OS coverage.

## Try the latest build

Run `make run` for the 83+ or `make run-mp` for the 84+ in this directory with TilEm 2 installed and the local
test fixtures available. This builds the signed app, boots a disposable
calculator, enables PlusSix and opens the TilEm GUI on Home. Close the
window to discard that session. Your usual ROM and save file stay intact.

## Using the app

Use `build/PlusSix.8xk` for the 83+. The separate `make mp` target
produces `build/PlusSixMP.8xk` for 2.53MP emulator testing. Both
appear as **APPS → PlusSix**. Install only one. If upgrading,
disable the previous hook in the old application first. The first launch
enables Auto. On later launches the menu shows the current mode.
Choose a number, then press ENTER or CLEAR to return to Home.

| Key | Mode | Effect |
|---|---|---|
| 1 | Auto | Use exact arithmetic for supported integer and symbolic expressions. Decimal literals select TI-OS evaluation. |
| 2 | Exact | Also interpret decimal literals as fractions, so `.5+1/3` becomes 5/6. |
| 3 | Approx | Use TI-OS display for ordinary real answers. Explicit CAS commands remain available. |
| 4 | Disable | Release the PlusSix hooks. Do this before removal or replacement. |

**Home hook busy** means a different hook owns the slot. PlusSix will
leave it alone. Disable the competing hook before enabling PlusSix.
The app also uses Menu, Token, Parser, AppChange, GetCSC and, on the 83+, cxRedisp
hooks if their slots are available. A busy Menu slot leaves the stock
menu in place. A busy GetCSC slot disables the fixed editor, pixel history and
second pages. Linked curves use AppChange and a small **P6LINK** AppVar.
Keep it in RAM to preserve symbolic Y= expressions. Replace a call
with an ordinary formula to make that row independent. The P6HIST AppVar stores mode,
circular history, symbolic bindings and F(X). Launch with the previous
v2 AppVar unarchived for automatic migration to v3. Older P6HOME and PLUS6H files are left untouched.

### What works on Home

| Enter | Display |
|---|---|
| `(X+1)²` with unassigned X, then `Ans−1` | X²+2X+1, then X²+2X |
| `1/3`, then `2`, then `Ans(2)+1` | 4/3 |
| `√(8)` | 2√2 |
| `X²+1→A` with unassigned X, then `A+1` | X²+2 |
| `√(8)→A`, then `A²` | 8 |
| `1/(1+√(2))` | −1+√2 |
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

The [renderer](src/typeset.h) uses TI’s proportional font for both
inputs and answers, including numeric fractions. Exponents rise two
pixels and retain the full digit. A wide expression is clipped at the
edge. Press **↑**, choose the input or answer with **TRACE**, and pan
with **← / →**. The live editor uses the large TI font.

![Editing a long number](docs/images/home49-horizontal.png)
![Different heights on Home](docs/images/home49-mixed.png)

### What stays native

TI-OS evaluates ordinary numerical submissions first. Native parser
errors, overflow and domain checks still apply. Programs use TI-OS with the optional [two-argument real extension](docs/milestone-4.md#calling-calculus-from-a-program).
Lists, ordinary matrix expressions and split screens stay native.
Explicit ADV calls accept exact matrix and complex literals. Unassigned letters, symbolic Ans,
indexed Ans and explicit commands can take the formal path instead.
Unsupported formal operations may return Unevaluated.

For a supported rational expression, PlusSix calculates with integers
through the last operation, rounds once to a 14-digit TI real and calls
[StoAns](../bcall-reference/calls/4A.md#s4ABF). This corrects native
roundoff in examples such as the cancellation test above. A symbolic
result containing π or e keeps TI's numeric approximation in Ans.
Home resolves symbolic Ans from packed TI tokens before evaluation.
TI-BASIC uses native Ans, including native string results from the parser hook. Ans(1) refers to the
latest retained expression and Ans(99) to the oldest in a full
99-entry history. To multiply by a group, enter the multiplication
sign explicitly. The [guide](docs/home.md) covers editing, recall
limits and the difference between symbolic and native values.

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
and the hook's return flags. Host tests exercise the C parser and
reference arithmetic. TilEm tests run the linked Z80 kernels and the
signed application. See [arithmetic timings and tradeoffs](docs/arithmetic.md).
Neither build needs C startup, a heap or recursion. A versioned
P6HIST AppVar holds variable-length history, mode, symbolic bindings and F(X).
[The Home hook](src/home.h) temporarily borrows appBackUpScreen
and restores it on exit. The third bank holds symbolic commands and the shared polynomial parser. The fourth bank handles
sparse polynomials and exact radical arithmetic. The fifth prepares
submissions, evaluates nested calls and records their results. The sixth
holds the calculus kernel. The seventh provides rational matrix and
complex operations, ODEs, additional integration rules and native graph
slot selection. The 84+ omits the 83+ viewport bank.
See the [Cabamap and bit 5 research](docs/milestone-1.5.md). The compiler choice says nothing about TI's ROM source language.

1. Event 2 captures the input before TI replaces Ans. Explicit math
   commands consume that submission. For normal ENTER, TI evaluates
   first. At event 0, save OP1 and find the
   current OS temporary program `#` with ChkFindSym. ENTRY can still
   refer to the previous submission at this point. Check the length
   and reject archived or missing data.
2. Choose a frame size. A pair of signed integer literals joined by
   +, −, × or ÷ uses the [packed BCD prototype](src/limbs.h), with 81
   to 567 bytes including formatting. For other input the general
   parser reserves 1,692 bytes. Ask [MemChk](../bcall-reference/calls/42.md#s42E5) for free space.
   Require the chosen size plus a 512-byte margin. Reserve whole
   nine-byte entries with [AllocFPS1](../bcall-reference/calls/43.md#s43A8).
   In the first fraction test FPS moves from $9E11 to $9E62 and the
   FP base starts at $9E11. No address in the free area is hard-coded.
3. Read up to 128 native token bytes by pointer. The general
   operator stack has 32 slots and the value stack has ten. The C
   routine receives the workspace in HL and returns success in A.
   [pack.py](tools/pack.py) checks the linker map and packages ROM-only
   code at $4400. IY is reserved for TI-OS.
4. In the prototype path, set ES to FPS, encode two private chains of
   14-digit blocks and a full operator cell. Read the operator through
   TI-OS and process the payloads with Z80 DAA and RLD. Restore the
   caller's ES before returning to shared display code. The general
   path uses packed decimal arithmetic.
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
   results. TI owns ENTRY. Once the editor reopens, PlusSix draws the new
   pair above the input field.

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

The release image before signing is 94,225 bytes with this toolchain.
The tests need the [reference cache](../bcall-reference/reproduce.md)
through `tools/session.py`, specifically `ti83plus.rom`, `closed.ram`,
the TilEm 2.0 headers and `libtilemcore.a`. No other installed app is required.
Keep `build/Probe.8xk` in the emulator. It has the same internal name.

The host suites check 3,046 numeric, 1,808 polynomial and calculus,
and 787 sparse algebra cases. The default test target replays these
cases against the linked Z80 banks in TilEm. It checks 21,869 direct
multiplications, then exercises 90 OS calls on 1.16, the signed app
and the temporary-storage probe. [The emulator driver](tests/emu.py)
decodes and checks the signed package, loads pages in descending
order and boots TilEm. [The recorder](tests/runner.c) observes key
events, the LCD, text shadow, OP1, stack boundaries and clocks.

Additional targets use the local research assets.

| Target | Extra inputs and coverage |
|---|---|
| `make compatibility` | Graph3, Symbolic and Omnicalc ROM fixtures from the reference cache, TI-BASIC, real list pressure, RAM loss and archive round trips |
| `make test-119` | The above fixtures, 7-Zip, the local family CD ISO and OS116.8Xu. Repeats Home, commands, history and compatibility on OS 1.19. |
| `make benchmark` | Measure seven signed-app Home examples, compare LCD delays and time 120 submissions each of 1/3 and X². |
| `make cabamap` | Three independent comparisons using [the author's ZIP](docs/milestone-1.5.md#reproduction) |
| `make test-calc` | Exercise the native CALC tab, exact points and dependency updates on all eight configurations. |
| `make test-advanced` | Run the exact arithmetic and advanced keypad suites for both builds. |
| `make advanced-demo` | Capture the milestone 6 session and compare the final graph to TI-OS. |
| `make realtime-demo` | Record one continuous 6 MHz session and verify every 20 ms LCD sample. |
| `make home-demo` | Generate the paced tutorial from settled TI-83 Plus LCD snapshots. |
| `make calc-demo` | Replay CALC and generate the linked-curve animation. |
| `make test-trace` | Check cursor selection and typed points against native graphs. |
| `make trace-demo` | Repeat the TRACE tests and generate the side-by-side GIF. |
| `make test-graph` | Compare graph actions on both families and both Silver Editions with hand-entered plots. |
| `make graph-demo` | Repeat the graph suite and animate the captured LCDs with Pillow. |
| `make test-mp` | Test the signed shared-engine app on both 2.53MP models in Classic and MathPrint. |
| `make test-mathprint` | Optional P6MP prototype on TI-84 Plus 2.53MP. See the [separate fixtures](docs/home-platforms.md). |
| `make verify` | Release verification groups in sequence. Logs and PBMs in `build/` are reused between OS versions. |

Hardware and link installation remain unverified. Disable the old
hook before changing the package. This is an experimental build.
