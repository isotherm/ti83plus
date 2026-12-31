# Milestone 5.8 · Home history and real-time playback

[Watch the 63-second TI-83 Plus session](images/home58.gif). Solve begins
around 29 seconds. At 34 seconds the user browses back to the factorization
and returns to the same Home screen.

## What changed

* The old solution path could print a reply without saving an expression.
  The next Home redraw had no pair to reconstruct. Both apps now save
  `solve(X²−9)` with `X=3,−3`. Equals, comma and unary minus are TI
  tokens. Bare Ans can show the report again. It cannot silently pick a
  root for arithmetic. The calculator's native numeric Ans stays intact.
* On the 83+, **↑ ENTER** recalls the input. **↑ TRACE ENTER** recalls
  the result for editing. Unsupported CAS calls such as `factor(X^7)`
  keep their input and a read-only Unevaluated line. Bare Ans skips
  notices. Indexed Ans counts the actual history positions and rejects
  a notice as a value.
* On English 2.53MP, TI still controls Classic and MathPrint entry,
  display, selection and scrolling. **2nd ENTER** retrieves the input.
  The writer translates the stored comma for TI's result format. Native
  notices remain in TI's display history without a second PlusSix record.
  The 83+ whole-line guarantee does not apply to TI's viewport.
* The 83+ used to shift pixels without checking where the top cut fell.
  Layout now measures the glyph cells, radical roofs, stems and bars used
  in painting, including denominators and later terms. The newest pair
  rests above the eight editor rows. Older entries fit by complete pairs,
  then by one complete older answer if it fits. Any leftover space stays
  blank. **+ / −** move by entry like **↑ / ↓**. **← / →** pan wide
  expressions. Horizontal overflow remains possible on a 96-pixel LCD.

## Memory

The v3 P6HIST format and 8,192-byte cap are unchanged. The 83+ still
borrows 672 bytes for the frame and 768 bytes for a browsing snapshot.
Six 10-byte measurements and four working bytes reuse the idle function
and answer buffers during display. No extra permanent RAM or bitmap per
entry is reserved. The raw scan callback's observed stack depth for
the sum and integral rose from 178 to 207 bytes. Solve and the notice
now go through that callback and reached 210 bytes. These measurements
cover repaint, not the deepest possible evaluation.

On both builds the saved solve pair costs 16 bytes more than discarding
it. Its three-byte header, seven-byte input and six-byte output are
`07 07 06 | BB 5E 58 0D 71 39 11 | 58 6A 33 2B B0 33`.
Starting with the 29-byte header, that is 45 logical bytes plus eight
bytes for the transient reply, reusable by the next submission. The
83+ unsupported example adds nine bytes, with no stored message string.
These are payload sizes before VAT overhead and ring growth slack.
In the 84+ solve run, callback stack depth stayed at 178 bytes in
Classic and 209 in MathPrint. Both used 1,134 bytes of FP stack at peak.

## Flash and elapsed time

Baseline is 1fc6b33. Counts below exclude runs of at least 16 erased
bytes within each 16 KiB bank in the unsigned binaries. They estimate
occupied space, including constants and headers. Installed allocation
remains six pages (96 KiB) and five pages (80 KiB).

| Build | Before | After | Change | Occupied bytes by bank after |
|---|---:|---:|---:|---|
| 83+ | 85,785 | 86,111 | +326 | 16,283 / 9,430 / 13,726 / 15,629 / 15,862 / 15,181 |
| 84+ | 75,619 | 75,698 | +79 | 16,117 / 12,810 / 15,629 / 15,961 / 15,181 |

Each cell shows milliseconds before → after, using a fresh TilEm reset
for each expression. The 83+ OS 1.16 meter starts at Home event 1
and ends at the following before-scan return, including repaint. The
84+ OS 2.53MP meter starts at event 2 and ends at the first post-return
HALT including native output. Both ran at 6 MHz. Compare within columns
because TI's two editors reach those events at different times.

| Expression | 83+ | 84+ Classic | 84+ MathPrint |
|---|---:|---:|---:|
| solve(X²−9) | 128.26 → 167.56 | 77.65 → 81.05 | 196.19 → 199.73 |
| 1/3 + 1/6 | 193.78 → 199.76 | 97.78 → 97.78 | 299.51 → 299.52 |
| ∫(X²,X,0,2) | 193.11 → 197.57 | 99.89 → 99.98 | 223.31 → 223.40 |
| factor(X^7) | 130.31 → 166.44 | 84.52 → 84.52 | 169.16 → 169.16 |

The largest 83+ increases buy a saved input and the previously missing
math repaint. The fourth consecutive 1/3 takes 140.84 ms, up from
131.55 ms. A first implementation missed keypresses during a long-input
stress run. Counting fixed-width digits directly restored the original
79 submissions at the existing test cadence.

## Reproduction

Run `make all mp build/mp-runner` and `python3 tests/home_cost.py`.
For a comparison, place the previous .bin, .sym and signed .8xk files
for both builds under build/pre58 and pass `pre58` to the script.

The keypad suites cover Home, context changes, command entry, algebra,
solution recall, raw record bytes, eviction and migration on 1.16 and
1.19. The LCD checks compare incremental moves with whole lines from
a cold render, a browse/cancel cycle and a return from MODE. They repeat
with strict LCD delays on 1.16. Compatibility checks include pressure,
TI-BASIC, archive/reset and independent peer hook fixtures. The native
84+ and 84+ Silver Edition suites cover Classic and MathPrint including
radical roots, Ans and unsupported input. The CALC graph regression
suite also passed on 1.16, 1.19 and the 84+ in both 2.53MP modes.
Hardware has not been tested.

`make realtime-demo` starts after app activation and drives one uninterrupted
session with 80 ms key holds. The recorder samples every 120,000 clock
cycles and compensates for instruction overshoot. It never waits for idle
between samples. The 3,152 LCD samples span 378,240,002 cycles. The GIF
combines identical frames into 500 frames retaining 63.04 seconds. Its
decoder checks all sampled LCD states and durations, including the brief
native busy mark during solve. Only the surrounding labels are added.
Viewer scheduling and physical LCD persistence can affect perception.
[The paced tutorial](images/home-1-4.gif) uses settled snapshots instead.
