# Milestone 5.75 · Editable Y= expressions and exact CALC

![Editing and analysing curves in TilEm on both models](images/calc575.gif)

## Try a dependency

Use full-screen Func mode. On the TI-83 Plus enable CAS Home. On the
TI-84 Plus use either Classic or MathPrint with English OS 2.53MP.

1. Press **Y=**. Enter X² in Y₁ and press **↓**.
2. Press **MATH → 1** for `d(`. Press **MATH → → 1** for Y₁, or use
   TI's **VARS → 1 1**. Type `,X)`. The row reads `Y₂=d(Y₁,X)`.
3. Move down. Use **MATH → 2** for the integral and **MATH → → 2**
   for Y₂. Finish with `,X)`. The row reads `Y₃=∫(Y₂,X)`.
4. Press **GRAPH**. The derivative is 2X. The primitive of 2X is X²,
   so Y₃ lies on Y₁. Press **Y=**, change only Y₁ to 3X² and graph
   again. The line changes to 6X and both parabolas to 3X².
5. Reopen **Y=**. Edit a call to change the dependency or enter a
   plain formula to remove it. No target-slot picker is involved.

Use the menu functions and actual Y tokens. Typing letters and digits
separately gives different tokens. X is the default variable. Examples
include `d(Y₁,X)+3`, `d(Y₁+X,X)`, `d(Y₁,X,2)`, `d(d(Y₁,X),X)` and
`d(X²,X)`. Integration sets the constant to zero. Native references
in rows without symbolic calls remain TI's responsibility.

## CALC

Press **2nd TRACE** on a completed function graph. TI's original
commands 1–7 still use its cursor, bounds and numerical results.
Use **8** for exact zeros, **9** for all extrema or **0** for exact
intersections. Scroll below item 7 to see the shortcuts. Press **→**
for **EXACT**. Its first seven numbers match the familiar CALC order.

| Key | EXACT operation | Example |
|---|---|---|
| 1 | Value | X²/3 at −2 gives 4/3 |
| 2 | Zeros | X²−2 gives ±√2 |
| 3 | Minimum | X²−X gives (1/2,−1/4) |
| 4 | Maximum | X³−3X gives (−1,2) |
| 5 | Intersect | X² and X+2 give (2,4) and (−1,1) |
| 6 | dy/dx | X²/3 at 2 gives 4/3 |
| 7 | Definite integral | X² from 0 to 2 gives 8/3 |
| 8 | Inflection | X³−3X gives (0,0) |
| 9 | Distance | Chord on X² from 0 to 2 has length 2√5 |
| 0 | Arc length | X² from 0 to 1 gives (2√5 + asinh(2))/4 |

Confirm the preview with **ENTER**, use **← / →** to change curves,
or press the row number directly. **CLEAR** cancels. Point and bound
prompts take signed integers from −99 to 99. Reversing bounds negates
a definite integral. Exact searches inspect the saved equation across
the real line, including points outside the window. The selector can
also read deselected rows. Results leave Ans alone. Use the stock
column for numerical interval searches. Exact answers appear on a
separate result screen and are not appended to TI's cursor readout.

## Evaluation and storage

The Menu hook extends TI's tables. The GetCSC hook waits until TI
has put the equation screen back before inserting the selected token
into the native gap. Inserting earlier left invisible text in Classic.
Classic moves the inserted token back across the gap and lets TI
redisplay it. MathPrint calls its template refresh. The Token hook
supplies the spellings in Home and Y=. The graph editor needs Menu,
GetCSC, Token and AppChange available. PlusSix leaves busy slots alone.

Both builds also install a [Parser hook](../src/basic.inc) when free.
It accepts [six TI-BASIC operations](milestone-4.md#calling-calculus-from-a-program).
For example, `real(61,"X²,X")` returns a native string containing 2X.
The string protects the formal variable from TI's argument evaluation.
The editor spelling `d(` has no general BASIC parser definition.
The graph path needs the source expression before X and Y₁ acquire
point values. It compiles once on leaving the editor, so TI can
evaluate ordinary formulas for GRAPH, TRACE, TABLE and programs.

[AppChange](../src/graph_ui.inc) sees the destination on entry and
the previous context in B on exit. The [compiler](../src/compile.h)
uses the existing expression buffers, expands Y references with
grouping and reduces inner calls first. [Dependency passes](../src/links.h)
compile ready rows even if a higher-numbered row must go first.
A pass without progress stops. Unresolved calls stay in the equation
for correction. Plotting a selected circular or unsupported row can
produce TI's **ERR:INVALID**. Quit, reopen Y= and fix the source or
deselect the row. A stale derivative would be misleading.

P6LINK is a RAM AppVar. While outside Y= its v2 payload has a four-byte
header and three bytes per row, followed by the source and compiled
tokens. On entry a byte comparison protects external edits to the
destination. Matching rows regain their source. The file then shrinks
to its header. Keep P6LINK in RAM. Deleting or archiving it can leave
only the compiled formulas visible. Changes to a source made by BASIC
need a trip through Y= to recompile its dependents. Changes to numeric
parameters such as A in AX² remain live in the generated 2AX.

To upgrade, disable the old app before installing the new package.
Leave P6LINK in RAM. On first opening Y=, intact 5.5 links become
editable calls. A TilEm upgrade experiment created a derivative with
the signed 5.5 build, disabled it, swapped the installed app pages
while retaining RAM, enabled 5.75 and checked the restored seven
tokens and the plot against a hand-entered 2X on 1.16 and both
2.53MP display modes. This simulates the app update, excluding cable
transfer and Flash management.

## Limits and measurements

A symbolic row and its expanded intermediate forms must fit 105 token
bytes. The compiler allows 32 passes per row, including the final
copy. Direct Y references stand for expressions in X. Function
composition such as Y₁(X+1) inside a derivative is unsupported.
The shared arithmetic bounds are nine terms, degree six and checked
integers through 30,000. Linked outputs require rational coefficients
or a supported elementary form. Use radians for trigonometry. Exact
point analysis uses univariate polynomials. The equation solved for
roots must reduce to degree two or less. Arc length covers lines and
quadratics with supported integer-coefficient derivatives. Unsupported
analysis returns **Unavailable**.

The 5,050-byte free-memory check and 2,466-byte temporary FPS
reservation are unchanged. Low RAM can skip restoration or compilation.
Free RAM and re-enter Y= before relying on a dependent plot. There is
no new permanent work buffer. Peak CPU stack depth measured from the
service entry was 257 bytes on 1.16 and Classic and 271 in MathPrint.
The two-link example uses 29 P6LINK payload bytes, two length bytes
and five generated equation bytes outside Y=. That totals 36 bytes
beyond Y₁, up from 24 in 5.5, excluding VAT entries. Both builds
still occupy the same number of Flash pages.

| Code excluding FF runs of 16 bytes or longer | TI-83+ | TI-84+ |
|---|---:|---:|
| Home and menus | 16,283 | 16,103 |
| Viewport | 9,484 | — |
| Polynomial and context hooks | 13,726 | 12,810 |
| Sparse algebra and equation compiler | 15,629 | 15,629 |
| Language | 15,482 | 15,896 |
| Calculus and link storage | 15,181 | 15,181 |
| Total vs 5.5 | 85,785 (+3,218) | 75,619 (+3,228) |
| Installed | 96 KiB | 80 KiB |

| TilEm service time at 6 MHz | 83+ 1.16 | 84+ Classic | 84+ MathPrint |
|---|---:|---:|---:|
| Exit Y= with X²−2, no links | 18.0 ms | 18.9 ms | 17.1 ms |
| Compile the two calls initially | 129.0 ms | 133.4 ms | 126.9 ms |
| Restore both on opening Y= | 61.3 ms | 62.8 ms | 62.8 ms |
| Recompile after changing Y₁ to 3X² | 120.5 ms | 125.2 ms | 118.6 ms |
| Same source edit in 5.5 | 71.7 ms | 74.8 ms | 68.9 ms |
| Exact zeros of X²−2 | 38.7 ms | 41.4 ms | 42.6 ms |
| Intersect X² with X+2 | 63.3 ms | 65.0 ms | 69.3 ms |

The old exit path could skip work without a link file. The new one
checks all ten rows for new calls. Restoring and recompiling also
moves tokens in TI's variable area. Timings are individual observations
from graphService to graphRestore, excluding the user's selections
and TI's subsequent plot. See the [5.5 baseline](milestone-5.5.md).

## Reproduction

With the [TilEm fixtures](device-tests.md) installed, run

```sh
make all mp
PLUS_REPLAY=1 make test-calc test-graph test-trace
python3 tests/graph_demo.py --calc
```

Omit PLUS_REPLAY for per-instruction timing. The [CALC test](../tests/calc.py)
starts a fresh calculator for each case. It checks actual OS gap bytes
after repeated graphing, compares plots and tables to stock controls,
and inspects the answer buffer and stack balance. The GIF uses only
captured frames from the signed builds. The side-by-side examples show
1.16 and 2.53MP MathPrint. TI's own MathPrint box grows when the row
is selected. Use **→** to exit exponent templates before continuing.

All 816 matrix sessions passed, including the independent stock
controls. Each configuration ran 55 CALC and editor cases, 30 graph
cases and 17 TRACE cases. The matrix covers both TI-83 Plus models
on 1.16 and 1.19 and both monochrome TI-84 Plus models in Classic
and MathPrint on English 2.53MP. The first parallel batch stopped
before the last two TRACE suites completed. Both passed on full reruns.
RabbitSign validated both apps. Separate checks covered the BASIC
derivative string, TI-BASIC regression programs, memory pressure,
archive recovery, 795 linked sparse evaluations and 345 calculus cases.
Hardware, other OS releases and simultaneous ownership of the same
hook by another app remain unverified.
