# Milestone 5 · Native graph tools

The same graph workflow runs on TI-83 Plus and Silver Edition with
1.16/1.19, and monochrome TI-84 Plus and Silver Edition with English
2.53MP in MathPrint or Classic. These are TilEm results. Use the
six-page PlusSix build on the 83+ and five-page PlusSixMP on 2.53MP.

![TI-83 Plus and TI-84 Plus LCDs during graph analysis](images/graph5-entry.gif)

[First iteration](images/graph5-tools.gif) ·
[Second iteration including exact roots and Adjust A](images/graph5.gif)

For direct cursor selection and typed decimal points, see the
[TRACE update](trace.md). The menu measurements below predate that update.

## Try it

Type directly into TI’s Y= editor. The 83+ and Classic keep their compact
rows. MathPrint uses TI’s taller rows. Ordinary typing, moving between
rows and plotting require no PlusSix menu.

1. In full-screen **Func** mode, press **Y=** and put X² in Y₁.
   Press **GRAPH**. Wait for TI to finish plotting.
2. Press **GRAPH** again, choose **5**. Home opens
   `tangent(X²,`. Finish with `2)` and ENTER. If Y₂ is free, the
   confirmation reads **Y2=4X−4**. GRAPH now shows X² and 4X−4.
3. Press **GRAPH** again, choose **6**, then finish with
   `2)` and ENTER. The exact slope is 4.
4. To try live parameters, clear the example curves and put AX² in
   Y₁. Press **Y=** again, **7**, **1** to store 1 in A. Return to
   Y=, repeat **Y=**, choose **4**, and press GRAPH. The
   derivative A(2X) occupies the next empty slot. On the completed
   graph press **GRAPH**, **7**, **+** and then **GRAPH** again.
   Both curves update to 2X² and 4X. Repeat with **−** to undo the step.

The header shows the active Y= row, or Y₁ when opened from GRAPH.
Use **← / →** to change the source, wrapping between Y₀ and Y₁.
Press the action number or use Up/Down and ENTER. CLEAR cancels. A
second Y= operates on the equation TI closes as it leaves the editor.
Cancelling restores the draft. A missing or unsupported source leaves
the editor without a partial call.

| Choice | Result |
|---|---|
| 1 Copy to Home | Copy the Y formula to the Home editor |
| 2 Derivative | Evaluate the derivative using the shared CAS |
| 3 Zeros | Solve the expression equal to zero, including supported radical roots |
| 4 Plot deriv | Export the derivative to an empty Y slot |
| 5 Tangent at | Insert the formula and wait for the point |
| 6 Slope at | Insert the formula and wait for the point |
| 7 Adjust A | Set A with 0–9 or step by one with +/−. An absent A starts at zero. |

Adjust A submits an ordinary store and changes native Ans. It affects
**every** use of A. Other parameters and values can be set with the
usual STO key. Press GRAPH after the confirmation to run the native
plotter. WINDOW, ZOOM, TRACE, table generation and plot selection remain
under TI control.

## Expression support

The Home **MATH → GRAPH** tab still accepts `plot(P)`, `plotD(P)`,
`tangent(P,a)`, `shift(P,a)`, `slope(P,a)`, `solve(P,X)`, `mirror(P)`
and `even(P)`. The 83+ also offers Recall Y. Use Copy to Home on
either family. The following bounds matter.

* Ordinary integer polynomials use the checked degree-six engine.
  Tangent and slope accept integer points and now support [decimals](trace.md). Shift computes P(X+a).
  The existing solver handles linear and quadratic zeros, with the
  radical engine handling supported irrational roots.
* A leading letter other than X may scale a polynomial. For instance
  `plotD(B*(X²+3X))` produces B(2X+3). The scale remains a live
  native variable for derivative overlays, shifts and tangents.
  A term such as AX²+X cannot be treated as A(X²+X).
* For supported non-polynomial derivatives, plotD falls back to the
  calculus engine. The sine example writes cos(X). A native plot
  can also retain fractions, grouped expressions, letters, π and
  selected functions including square roots, sine, cosine and logs.
  The fallback checks token classes, nesting and operands before
  copying. TI remains responsible for domains and graph evaluation.
* Source transfer is bounded. The common insertion path accepts up to
  106 single-byte source tokens and checks for 1,024 free gap bytes.
  The 83+ original recall path accepts up to 128. Native formula
  export is limited to 105 bytes. Unsupported editor templates, Y
  references, programs and arbitrary multi-byte tokens cannot be
  copied through the graph shortcut. A new equation is a snapshot
  of the source formula. Replacing Y₁ later does not relink Y₂.

## Integration and failure handling

The [Graph3 hook trace](../../bcall-reference/applications.md) shows
Y=, WINDOW, GRAPH and application-change registrations. PlusSix leaves
those slots available in milestone 5. The [5.5 extension](milestone-5.5.md)
uses AppChange for optional linked equations. [Milestone 5.75](milestone-5.75.md)
makes those dependencies editable in Y=. The optional GetCSC hook recognizes a repeated
physical key in the matching context. The 84+ now installs this narrow
handler without enabling the 83+ prompt pin or viewport. If the hook
is occupied, the repeated-key tools are unavailable. Home commands
remain accessible when their own slots are free. This is not a claim
of simultaneous Graph3 operation.

The menu reads the active equation name from the VAT entry referenced
by editSym ($9706). It checks the Y prefix and suffix, falling back to
Y₁ if they are unrecognized. This works independently of row height.
The source stays on the CPU stack while the menu is open.

The existing fourth hook byte carries one selection through QUIT.
Home consumes it once, using the OS editor for insertion. On the
83+, a generated ENTER must arm the same display state as a physical
ENTER. Before that fix a solution could be present in the text shadow
with no visible LCD answer. Classic could reinterpret a two-byte
function suffix and X as another function, so the 84+ graph shortcut
uses spelled-out d( and solve(. The result writer converts real root
lists and radicals and uses uppercase status text to avoid TI command
tokens appearing in messages.

Exports finish the algebra work before resizing a Y record. The app
requires Function mode, checks for 650 bytes of headroom and scans Y₁
through Y₀ for an empty RAM equation. It inserts the tokens, selects
the slot and calls SetTblGraphDraw. A full set reports Y SLOTS FULL.
Short calculated exports display the destination and formula. The 84+
uses the saved tokens and the 83+ uses the computed expression text.
Longer results (over 13 tokens or characters respectively) and raw
83+ copies show SAVED followed by the slot. Confirmations leave Ans alone.
The tests compare an occupied ten-curve graph against a stock session
and check recovery after a refused export under list pressure.

## Memory and speed

Compared with the signed apps at `b811f76`. Counts exclude runs of at
least 16 FF padding bytes in each 16 KiB bank, as in 4.95.

| Bank function | 83+ before → after | 84+ before → after |
|---|---:|---:|
| Home and arithmetic | 14,937 → 15,329 | 14,653 → 15,149 |
| Viewport | 9,454 → 9,484 | absent |
| Contexts and polynomial algebra | 10,053 → 10,952 | 8,648 → 10,027 |
| Sparse algebra | 10,617 unchanged | 10,617 unchanged |
| Language and state | 15,329 → 15,472 | 15,749 → 15,886 |
| Calculus | 12,305 unchanged | 12,305 unchanged |
| **Total** | **72,695 → 74,159 (+1,464)** | **61,972 → 63,984 (+2,012)** |
| Installed Flash | 96 KiB unchanged | 80 KiB unchanged |

No new resident allocation or AppVar. The hook descriptor is OS RAM.
There is no private plot framebuffer. Y= cancellation borrows 768
bytes in the open editor gap. A generated equation consumes its own
token bytes in a pre-existing empty Y record, for example two bytes
for 2X and four for 4X−4. Existing variable and journal growth still
applies. Repeated changes to A reuse the equations.

The direct `plotD(X²)` benchmark peaked at **1,134 FPS bytes** before
and after on all eight configurations. This includes 774 bytes for
the screen backup and 360 for algebra. The tangent had the same peak.
Publishing a numeric slope reached 2,466 bytes, including the 1,692-byte
scalar calculation. CPU stack depth on direct export went from 174 to
178 bytes on the 83+, 174 to 176 in 84+ Classic and 188 to 192 in
MathPrint. These are samples during submission, excluding TI's later
graph work and variable allocation.

| Input to Home | 83+ 1.16 | 84+ Classic | 84+ MathPrint |
|---|---:|---:|---:|
| Direct plotD(X²), previous | 109.5 ms | 84.5 ms | 149.6 ms |
| Direct plotD(X²), current | 110.4 ms | 86.4 ms | 194.7 ms |
| Tangent at 2 from Y₁ | 116.6 ms | 97.1 ms | 225.1 ms |
| Slope at 2 after overlay | 135.0 ms | 79.7 ms | 155.3 ms |
| Increase A in the live demo | 133.9 ms | 92.5 ms | 517.0 ms |

Timing starts at Home event 2 and ends at the first HALT after event
0. It includes redrawing Home at 6 MHz and excludes menu navigation
and the subsequent GRAPH key. Showing the formula in place of Y2 OK adds 0.1, 0.4 and 43.6 ms
respectively to direct export compared with the first graph UI.
In that earlier run the direct-export GRAPH key
interval changed by under 0.04% on the three systems above. That
coarser sample includes key debounce and polling to idle. MathPrint
redrawing populated history remains expensive.

## Reproduction

Use the [device fixtures](device-tests.md). For the optional timing
control first preserve both 4.95 packages and matching .sym files in
build/base5. From the PlusSix directory run the following.

```sh
make all mp
make test-graph
make test-mp
make verify
make graph-demo
```

The graph suite ran 30 reset sessions per configuration including the
previous package and stock controls, **240 sessions** in total. It
compares all 768 LCD bytes for the tangent, negative tangent, derivative,
trigonometric overlay, parameter changes and the full-slot control.
It compares every input frame while editing X² in Y₁ and 3X in Y₂
against stock TI, then checks Y₂ selection, left/right wraparound and
switching from GRAPH. It also checks Y₀, empty slots, cancellation, exact zeros, failed
syntax, and native editor recovery after allocating 999, 999 and 557
list entries. Nine additional parameter and range cases run against
both host C and the linked Z80 polynomial bank.

Logs and raw LCD sequences are in build/graph. The GIF generator uses
Pillow and DejaVu Sans. Only the surrounding captions, palette and
timing are supplied by the generator. Both calculator screens come
from keypad runs. TilEm uses disposable ROM images with decoded signed
pages. Cable transfer, physical hardware, other OS versions and
non-English 84+ writer layouts remain unverified.
