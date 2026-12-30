# Milestone 4.9 · One-line entry and variable-height Home

| Editing a 30-digit number | A derivative followed by a fraction |
|---|---|
| ![Mid-line edit](images/home49-horizontal.png) | ![Mixed history](images/home49-mixed.png) |

These are complete 96 × 64 TilEm captures enlarged four times. The
top of the right screen contains the last pixels of an older answer.
Nothing moves above the field as the cursor crosses the 16th column.

## What stays native

TI-OS owns the Home context, token buffer, blinking cursor, key
translation, ENTRY list and submission. PlusSix supplies the horizontal
window and handles edits that would otherwise wrap. There is no second
working copy of the expression. Native Ans and variables follow the
[existing integration rules](home.md).

TI's single-line display experiment kept 20 digits on one row, but
misprinted the two-byte derivative token. The [field](../src/field.inc)
now uses [Get_Tok_Strng](../../bcall-reference/calls/45.md#s4594)
to expand tokens on both sides of TI’s gap. A digit appended at the
right edge slides the text shadow one cell without walking the input.
A cursor move or mid-line edit can require a fresh walk. Dots indicate
hidden text on either side. A cursor at the end leaves 15 visible cells.

The [key hook](../src/entry.inc) uses TI's buffer insertion, replacement,
deletion and rightward movement. Moving left needs special care.
In TilEm, moving back over X in `factor(X)` left the gap inside
`BB 5D`. The suffix now began with `5D 58`, a list token. We walk
forward by [token prefixes](../../bcall-reference/calls/42.md#s42A3)
to locate the last whole token and move just its one or two bytes.
The regression edits `factor(X²−9)` across that boundary and checks
the resulting factors.

## Who scrolls

The bottom eight pixels belong to the editor. On ENTER, the Home hook
prepares the TI character shadow so the OS can close the editor without
scrolling the display. When the editor reopens, the [scan hook](../src/contexts.asm)
checks for a recorded result. The [renderer](../src/scroll.h) measures
the new pair, reads the surviving scanlines from the LCD, paints the
new input and answer into the vacant area and writes the 56 rows back.
This saves typesetting older entries. It still transfers the full upper
area on each append. Empty ENTER repeats the pair. Browsing and recall
can rebuild the view from stored tokens without reevaluating the math.

| Expression | Input and result together |
|---|---:|
| 1 | 14 px |
| X² | 18 px |
| d(X²,X) | 22 px |
| ∫(X²,X) | 27 px |
| 1/3 | 30 px |

![Derivative axis and full-height exponents](images/home49-partial.png)

The derivative bar runs through the center of the base X at scanline
39. The exponent extends above that base. An input and its answer
each get their own vertical extent. A fraction entered literally is
stacked twice, once on each side. Press ↑ and TRACE to select a wide
answer and then use the arrows to pan it. Live history clips wide
lines. No entry stores a bitmap.

## Timings

The [TilEm meter](../tests/measure.h) times the last key from the
translated Home hook through return from the next before-scan callback.
This includes TI work and the delayed repaint. Measuring only the answer
callback would miss much of 4.9. The same signed builds gave identical
counts on TI-83 Plus OS 1.16 and 1.19 at 6 MHz.

| Last key | 4.8 clocks | 4.9 clocks | Milliseconds, 4.8 → 4.9 |
|---|---:|---:|---:|
| Sixth X² ENTER | 745,198 | 749,687 | 124.2 → 124.9 |
| Third 1/3 ENTER | 991,279 | 916,973 | 165.2 → 152.8 |
| Fourth ∫(X²,X) ENTER | 1,176,695 | 927,378 | 196.1 → 154.6 |
| Digit 16 after four integers | 373,132 | 98,790 | 62.2 → 16.5 |
| Digit 30 in that field | 34,317 | 98,790 | 5.7 → 16.5 |

4.8 performed one ROM SCREENUP on digit 16. In 4.9 all five keys made
zero such calls. The old digit 30 landed in a free cell on a second
line. The new field has to slide on every subsequent digit, so the
speedup at a wrap comes with a cost between wraps. These digit timings
do not predict the cost of walking through a long expression.

## RAM and Flash

No additional persistent RAM, AppVar, per-record metadata or graph
buffer is required. The existing scan state byte distinguishes pending
submission, full refresh, recalled field and incremental append. The
old optional 387-byte float-stack painting strip and 12-byte LCD row
buffer are gone. Arithmetic still has its own temporary reservations.

* **Normal redraw** uses the native edit gap. Bytes 32–703 hold the
  672-byte frame and 704–1471 hold a temporary copy of appBackUpScreen.
  ENTER checks for 1,600 bytes before arming and the reopened editor
  rechecks for 1,472. These checks occur at different times.
* **History selection** needs a 2,560-byte gap. It adds a 768-byte
  cancellation snapshot and space for recall. The old 1,792-byte
  snapshot-only path is gone. With too little space, browsing is
  unavailable and a redraw can be skipped. Numeric evaluation and
  display have separate memory thresholds.
* **CPU stack** peaked at 181, 178 and 183 bytes below scan-hook entry
  for the power, fraction and integral workloads. The 4.8 measurement
  of 28 bytes covered its narrower move/repair routine. The scopes
  differ, so subtracting them would overstate the change attributable
  to scrolling alone. Neither figure measures whole-program peak.

| Bank | 4.8 | 4.9 | Difference |
|---|---:|---:|---:|
| 0 · Home and arithmetic | 14,558 | 14,937 | +379 |
| 1 · Typesetting and history | 16,092 | 9,454 | −6,638 |
| 2 · Contexts and algebra | 9,961 | 10,053 | +92 |
| 3 · Sparse algebra | 10,617 | 10,617 | 0 |
| 4 · Language | 15,623 | 15,329 | −294 |
| 5 · Calculus | 12,305 | 12,305 | 0 |
| **Total** | **79,156** | **72,695** | **−6,461** |

Counts exclude runs of 16 or more FF padding bytes per 16 KiB bank,
as in [4.8](milestone-4.8.md). Sharing one layout and removing the
old row renderer freed most space in bank 1. The field code is present
in both the Home and scan banks. The unsigned image remains 94,225
bytes and installation still takes six Flash pages.

## Reproduction and limits

Preserve the 4.8 build from `1a5a4ec` as `build/base49/PlusSix.8xk`
and `build/base49/PlusSix.sym` before comparing. Run these serially
with the [local fixtures](../../bcall-reference/reproduce.md).

```sh
make verify
for os in 116 119; do
    PLUS_OS=$os STRICT_LCD=1 python3 tests/scroll.py
    PLUS_OS=$os python3 tests/scroll_bench.py base49/PlusSix
done
make test-devices
```

The [scroll suite](../tests/scroll.py) compares every history pixel
after successive shifts, including partially clipped top entries.
It checks deletion, insertion, overwrite, cursor motion, two-byte
tokens, MATH, cancellation, repeated ENTER and both recall paths.
The meter verifies the graph buffers, FPS and restored backup during
painting. Strict LCD runs require the long controller delay.

The [device matrix](device-tests.md) checks 83 Plus and SE on 1.16
and 1.19. The 84 Plus and SE on 2.53MP still leave stale text in some
cases, including Done in Classic. The matrix recognizes those failures.
TI-OS fallback output without a history record cannot be reconstructed
by a full refresh. Classic, split screens and a foreign GetCSC owner
do not get the fixed CAS field. Physical hardware, transfer and LCD
timing remain unverified.

The signed build at `db0c752` passed `make verify`, both strict scroll
runs and RabbitSign verification. This includes native ENTRY, algebra,
calculus, graph transitions, TI-BASIC, low memory, archive/reset and
the existing peer-hook probes. All seven display benchmarks matched
their strict-delay LCD captures. Repeating each of 1/3 and X² 120
times left the history payload at 950 and 858 bytes respectively.
Neither case resized the AppVar during submissions 100–120.
