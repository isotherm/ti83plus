# Milestone 5.5 · CALC and linked curves

The [5.75 update](milestone-5.75.md) replaces the link menu below with
direct symbolic Y= entry and an EXACT column in CALC.

![Native CALC and linked curves on both calculators](images/calc55.gif)

## Try a live derivative

1. In full-screen **Func** mode enter X² in Y₁. Leave Y₂ and Y₃ empty.
   Press **GRAPH** and wait for the plot.
2. Press **2nd TRACE** to open TI’s CALC menu. Press **→** for **CAS**.
   Choose **5 Link deriv.** The selector previews Y₁. Press **ENTER**.
3. The confirmation reads `Y2=d(Y1,X)`. Press **ENTER** to return
   to the graph. TI draws X² and 2X together.
4. Open **2nd TRACE → CAS** again. Choose **6 Link integral**, then
   **2** to select Y₂. This gives Y₃ = X², coincident with Y₁.
5. Press **Y=**, change only Y₁ to 3X² and press **GRAPH**. Reopen
   **Y=** to see Y₂ = 6X and Y₃ = 3X².

The link notation appears in the confirmation. The native editor,
plotter and table receive ordinary numeric formulas. Enter the original
function on its Y= row and create links from the menu. Typing a literal
`d(Y1,X)` into TI’s equation editor is unsupported.

## Controls

The left CALC column retains TI’s seven numerical commands. The CAS
column appears when opened from a completed function graph. The
**MATH → CALC** tab on Home still inserts calculus functions. The
[TRACE shortcut](trace.md) still selects slopes and tangents.

Choose a curve with **← / →** and **ENTER**, or press its number
directly. **0** selects Y₀. A long preview shows its initial characters.
**CLEAR** cancels a selection. Results stay on screen until the next
keypress. Long replies continue on another screen. Analysis reads
the saved functions, including deselected rows, independently of the
visible window. It leaves Ans alone. Use TI’s numerical tools for an
interval search or an unsupported symbolic problem.

| CAS item | Operation and example |
|---|---|
| 1 Exact zero | Real roots of X²−2 give X = √2, −√2. |
| 2 Intersect | Pick two curves. X² and X+2 meet at (2,4) and (−1,1). |
| 3 Extrema | Local minima and maxima with exact coordinates. X²−X gives min (1/2,−1/4). |
| 4 Inflection | X³−3X changes concavity at (0,0). |
| 5 Link deriv. | Differentiate with respect to X into the first empty Y slot. |
| 6 Link integral | Use a primitive with the integration constant set to zero. |
| 7 Unlink | Select a generated row to keep its current formula as an independent equation. |
| 8 Distance | Straight-line distance between two points on one curve. On X², endpoints 0 and 2 give 2√5. |
| 9 Arc length | Exact length along a line or supported quadratic. On X², 0 to 1 gives (2√5 + asinh(2))/4. |

For 8 and 9, enter each X endpoint with **ENTER**. The prompts accept
signed integers from −99 through 99. Either order works. **asinh**
denotes inverse hyperbolic sine. For a quadratic with derivative
u = mx+b, the calculation takes the difference of
u√(1+u²)+asinh(u) at the ordered slope endpoints and divides by 2|m|.

## Link behavior and limits

* Links follow the source when TI closes the Y= editor. The other rows
  in the editor can still show their previous values until you leave it.
  Changes made outside the editor, including programmatic changes, may
  require entering and leaving Y= to refresh. Existing **Plot deriv.**
  and Home plot commands continue to make independent snapshots.
* Generated formulas can themselves be sources. Creation always uses
  the first empty slot, so a new dependency follows its parents.
  The app compares the complete previous token sequence before each
  update. A different hand-edited destination detaches and stays as
  entered. Unlink preserves the formula. Clearing a source or replacing
  it with an unsupported expression clears its still-owned generated
  rows and removes those links. Unlink first to keep the last results.
* The shared sparse engine handles polynomials in X with rational
  coefficients and symbolic parameters, with other letters held
  constant. AX² gives 2AX, so changing A still works natively.
  Results must fit the existing nine-term, degree-six and checked
  30,000 arithmetic bounds. Linked polynomial outputs with residual
  radical coefficients are unsupported. The calculus bank also
  handles selected sine, cosine and log forms. Use radians for the
  trigonometric calculus identities.
* Exact point analysis uses univariate polynomials. The equation
  actually solved must reduce to degree at most two. This covers
  higher-degree source curves when terms cancel, cubic extrema and
  quartic inflections. Repeated derivative roots without a sign
  change are excluded. Bounds, unsupported forms and unavailable
  storage can return **Unavailable**. Arc length for quadratics
  requires an integer-coefficient derivative within arithmetic bounds.
  No numerical estimate is substituted for an exact result.
* PlusSix needs its Menu and GetCSC hooks for the added tab. The
  automatic links require AppChange as well. It leaves an occupied
  hook alone. A busy AppChange slot shows **Hook busy** for link
  operations. The TI-83 Plus needs CAS Home. PlusSixMP supports
  both Classic and MathPrint on English 2.53MP.

## Implementation

The monitor requests menu $11. The app supplies a two-column table
and delegates navigation and the original column to TI. After TI
closes the menu, the key hook draws the selector and uses the OS token
formatter for each preview. On a successful link it sends GRAPH back
to TI to regenerate the plot. Exact results use the calculator’s normal
text cells, including radical glyphs and explicit parentheses.

[Graph3’s editor exit handler](../../graph3/src/diffequ/diffeq.asm)
checks the old context in B. PlusSix uses the same AppChange event
after the edit buffer closes. It checks for a link file before reserving
a frame. The OS still owns Y=, WINDOW and GRAPH. The shared sparse
bank handles algebra and dispatches elementary cases to the calculus
bank through the existing RAM page gate. No evaluator runs per pixel.

**P6LINK** is a RAM AppVar created on the first successful link. Its
payload is four header bytes plus four bytes per link and the exact
generated tokens. The Y₂ = 2X example uses 10 payload bytes, plus
the OS length word, VAT entry and the two tokens in Y₂ itself. The
AppVar retains its four-byte header after unlinking the last row.
Keep it in RAM. Archiving or deleting it prevents automatic updates.
Disabling PlusSix leaves the native Y equations usable. Low memory
can skip a refresh. Free RAM and leave Y= again before relying on a
previously generated curve.

The graph service checks for 5,050 free bytes before a full operation,
allowing room for variable movement and link growth. It temporarily
borrows 2,466 floating-point stack bytes, including a 774-byte screen
backup allocation and the 1,692-byte algebra workspace. No new resident
workspace or Flash page is allocated. The marker and address of each
hook stay in TI’s hook table.

## Measurements and reproduction

The baseline is the TRACE build at b10da22. Code counts exclude
runs of at least 16 FF padding bytes per 16 KiB bank.

| Bank | TI-83+ before → after | TI-84+ before → after |
|---|---:|---:|
| Home and menu | 15,540 → 15,838 | 15,360 → 15,658 |
| Viewport | 9,484 unchanged | absent |
| Polynomial and context hooks | 12,626 → 13,658 | 11,701 → 12,732 |
| Sparse algebra and links | 10,617 → 15,211 | 10,617 → 15,211 |
| Language | 15,482 unchanged | 15,896 unchanged |
| Calculus | 12,305 → 12,894 | 12,305 → 12,894 |
| **Total** | **76,054 → 82,567 (+6,513)** | **65,879 → 72,391 (+6,512)** |
| Installed Flash | 96 KiB | 80 KiB |

In the opening example, the start of TI’s floating-point stack moved
by 14 bytes for the first derivative and another 10 bytes for the
integral. Editing X² to 3X² moved it another three bytes including
the source edit. These measurements include native equation and
AppVar data. VAT space is separate. The largest observed CPU stack
depth in the timed chain was 218 bytes on 1.16 and Classic, and
232 bytes in MathPrint.

| Service at 6 MHz | 83+ 1.16 | 84+ Classic | 84+ MathPrint |
|---|---:|---:|---:|
| Exit Y= without a link file | 0.8 ms | 0.9 ms | 0.9 ms |
| Zeros of X²−2 | 38.7 ms | 41.3 ms | 42.6 ms |
| Intersect X² and X+2 | 63.2 ms | 64.9 ms | 69.2 ms |
| Create first derivative link | 75.5 ms | 79.9 ms | 81.0 ms |
| Link the integral of 2X | 59.6 ms | 63.3 ms | 63.3 ms |
| Refresh both links on edit | 71.7 ms | 74.8 ms | 68.9 ms |

These are individual TilEm observations between graphService and
graphRestore. They include drawing the answer or refreshing the
equations and releasing the FPS reservation. They exclude menu
selection, user wait, final register restoration and TI’s graph draw.
The older TRACE timings measure Home submission, a different interval.

Use the existing [device fixtures](device-tests.md) and run these
targets in the PlusSix directory.

```sh
make all mp
make test-calc
make test-graph
make test-trace
make calc-demo
```

The CALC suite checks native value entry, the added tab, exact answers,
independent stock plots, chained changes, growth and shrinkage,
parameter retention, trig functions, empty and occupied slots,
cancellation, manual overrides, unlinking, clearing and low-memory
recovery. The runner uses the assembled symbol addresses to sample
replies, clocks and stack use without changing the package. An optional
`PLUS_REPLAY=1` skips instruction-by-instruction timing for functional
checks. `PLUS_GRAPH_DIR` separates a replay’s logs and LCD captures.

The matrix covers TI-83 Plus and Silver Edition on 1.16 and 1.19,
and TI-84 Plus and Silver Edition on English 2.53MP in both Classic
and MathPrint. MathPrint needs **→** to exit an exponent or radical
template before entering the next term. The other editors use the
ordinary linear expression keys. The calculator displays in the GIF
come from TilEm keypad sessions with decoded signed Flash pages.
Hardware, cable transfer, simultaneous Graph3 operation and other
OS releases remain unverified.

All 672 TilEm sessions passed across the eight configurations. These
included 296 CALC sessions, 240 general graph sessions and 136 TRACE
sessions, counting stock comparisons. RabbitSign verified both signed
Flash packages.
