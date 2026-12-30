# Milestone 4.8 · Eight-scanline Home scrolling

PlusSix keeps the TI editor. Horizontal panning belongs to history.
In live entry the six-pixel font fills the 96-pixel screen in 16 cells.
At the bottom, typing digit 16 already scrolls to make room for the
cursor. Digit 17 appears on the next line. A single function key can
cross that boundary because its printed name occupies several cells.

| Fourth integral | Fourth derivative |
|---|---|
| ![Scrolled integrals](images/scroll-integral.png) | ![Scrolled derivatives](images/scroll-derivative.png) |

These are complete TilEm LCD captures enlarged 4×. The partial answer
at the top is intentional. The preceding input has scrolled offscreen.
The derivative bar now occupies scanline 7 relative to its input, with
one clear line on either side. The lower hook of the integral also
uses line 7. TI’s seven-line copy would leave those pixels behind. A square still rises
two pixels and retains all five rows of its TI glyph.

## Who moves the pixels

* **Enter and output.** On a nonempty bottom line, the [Home key
  hook](../src/plussix.asm) makes space before TI closes the editor.
  It moves the cursor up with the input and lets TI finish submission.
  For output the [Z80 routine](../src/scroll.asm) advances normally
  above the bottom. At the bottom it moves 112 shadow characters,
  clears the last 16, copies LCD lines 8–63 to 0–55 and clears 56–63.
  It waits for the controller and restores its increment mode and the
  caller's interrupt state. No expression is reevaluated. Mixed TI and
  CAS results survive even when only part of a pair is visible.
* **Empty Enter.** TI repeats the last answer without printing its input.
  The [typesetter](../src/typeset.h) verifies the preceding shadow text
  before replacing an input. This prevents a repeated integral from
  erasing the denominator of the previous answer.
* **Editing and fallback.** TI's [SCREENUP](../../bcall-reference/calls/4A.md#s4A5F)
  moves seven of eight scanlines. The [scan hook](../src/contexts.asm)
  checks textScrolled (bit 2 at IY+5) before waiting for another key.
  It copies the missing lines 15, 23, …, 63 to 7, 15, …, 55 and clears
  63. The submission hook also checks the flag for an edit that finishes
  on a lower line than the cursor. The flag is consumed once.
* **Recall.** One flag cannot count two wraps. On 2nd ENTER, the
  [prompt calculation](../src/prompt.inc) subtracts whole rows of printed
  token widths left of the cursor from the cursor row before and after
  recall. The difference counts the rows lost above the screen. For
  PlusSix [history recall](../src/home.h), the OS advances one token at
  a time and each scroll is completed before the next token.

Home still reserves multiples of eight pixels so TI can address the
cursor and character shadow. The independent panning view retains its
pixel spacing. Classic continues to use stock scrolling. Normal editing
assumes the PlusSix scan hook is available. A foreign hook occupying
that slot prevents the before-scan repair. The scroll flag alone cannot
count arbitrary multirow output from another application. Returning
from another screen still uses the existing limited shadow repair.

## TilEm measurements

The baseline is the signed build from `1148b57`, after the full-height
digit change. Both TI-83 Plus OS 1.16 and 1.19 gave these clock counts.
[The meter](../tests/measure.h) starts at the translated Home key and
stops on return from the next before-scan callback. This includes
native work outside the answer callback, excluding idle key wait.

| Last physical key in sequence | Previous clocks | 4.8 clocks | At 6 MHz, before → after |
|---|---:|---:|---:|
| Sixth X² Enter, two rows moved | 954,210 | 745,198 | 159.0 → 124.2 ms |
| Third 1/3 Enter, four rows | 1,420,837 | 991,279 | 236.8 → 165.2 ms |
| Fourth ∫(X²,X) Enter, three rows | 1,488,098 | 1,176,695 | 248.0 → 196.1 ms |
| Digit 16 at bottom, one wrap | 353,387 | 373,132 | 58.9 → 62.2 ms |

The first three keys made zero ROM SCREENUP calls in 4.8. The last
made one, followed by one repair. On an empty screen the separate
[submission and display benchmark](../tests/benchmark.py) measured
160,337 → 160,437 clocks for 1/3 and 712,412 → 725,036 for the partial
derivative. Checking the shadow adds work even without scrolling.

## Memory and Flash

The transfer uses a 12-byte stack buffer for one scanline. Peak stack
depth within the measured full and repair paths was 28 bytes including
saved registers and nested calls. This measures the routine itself,
not a 28-byte increase in whole-program peak. There is no new permanent
RAM, AppVar, FPS allocation or graph buffer. 2nd ENTER temporarily uses
values `$50`–`$57` in the existing scan hook state byte. The optional 387-byte
paint strip and history snapshots are unchanged.

| Bank | Before | 4.8 | Change |
|---|---:|---:|---:|
| 0 · Home and arithmetic | 14,216 | 14,558 | +342 |
| 1 · Typesetting and history | 15,964 | 16,092 | +128 |
| 2 · Contexts and algebra | 9,621 | 9,961 | +340 |
| 3–5 combined | 38,545 | 38,545 | 0 |
| Total | 78,346 | 79,156 | +810 |

Counts exclude runs of at least 16 padding bytes (`$FF`), including
internal alignment holes in bank 2. The 213-byte routine sits at
`$7F00` in each of the first three banks. This costs 639 bytes and
avoids paging while the LCD is active. Bank 1 has 249 bytes before
the routine and 43 after it. The unsigned image remains 94,225 bytes
in six Flash pages.

## Verification

The full suite passed on both OS versions in TilEm, including Classic,
menu and graph transitions, low RAM, TI-BASIC, archive and reset,
and the Graph3, Symbolic and Omnicalc compatibility probes. Both
strict-delay runs passed. RabbitSign verified the signed app. The
99-entry test now accepts either blink phase of the TI cursor while
checking the same answer. The faster scroll changed which phase the
last idle sample captured.

## Reproduction

Run `make verify` from the project directory. [Scroll tests](../tests/scroll.py)
compare every byte of complete bands through repeated calculations,
partial pairs, clear, mid-line submission, automatic wraps, menu tokens,
native answers, storage and both kinds of recall. A 34-cell recall
crosses two boundaries in one key. The function-name case uses 36
display cells with fewer tokens. For enforced LCD delays run

```sh
STRICT_LCD=1 python3 tests/scroll.py
PLUS_OS=119 STRICT_LCD=1 python3 tests/scroll.py
```

Run `python3 tests/scroll_bench.py` for the current build. To compare,
save the old PlusSix.8xk and PlusSix.sym under build/base48 and pass
`base48/PlusSix` to the script. Repeat with `PLUS_OS=119`. Hardware
controller timing and input responsiveness still need a physical unit.
