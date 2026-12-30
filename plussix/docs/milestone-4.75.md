# Milestone 4.75 · Compact Home and circular history

The input is still TI's flat edit line. Press ENTER for mathematical
layout. Use ↑ to select an older input, TRACE to switch to the answer,
and ENTER to recall it. Ans(1) through Ans(99) use the same records.

The captures and timings below describe the original 4.75 build.
[Current Home](home.md#superscripts-and-automatic-scrolling) restores
TI’s five-pixel superscripts and lowers their baseline.

## Why X² and +2XY were out of line

[The previous renderer](milestone-4.5.md) split the sum into terms
before choosing their baselines. Only the first term contained a
power, so only that X moved up two pixels. The new renderer picks a
baseline for the entire sum. Compare the left and right examples.

| 4.5 | 4.75 |
|---|---|
| ![Previous derivative](images/home475-before.png) | ![Aligned derivative](images/home475-partial.png) |

The images are TilEm scanouts enlarged 4× without smoothing. In the
new result both Xs occupy scanlines 24–28. The exponent occupies
19–22, leaving one clear line. The ten decimal superscript masks are
four pixels tall. Their tops are one pixel lower than in 4.5. TI's
proportional font still supplies the other glyphs.

The derivative takes 16 pixels instead of 24. The d uses scanlines
2–6, the bar is at 8, and dY uses 10–14. The fourth column (counting
from zero) is the center of all three. A simple symbolic fraction
needs two bands, with extra clearance for powers. The regular X³/3+C
answer takes 24 pixels instead of 32. A raised denominator gets space
below its bar, so its exponent cannot be mistaken for the numerator.

![Integral and constant](images/home475-integral.png)
![Power beneath a fraction](images/home475-quotient.png)

![Series](images/home475-series.png)
![Product rule](images/home475-product.png)

Positions inside the expression are pixels. Native Home still owns
line insertion and scrolling, which skip every eighth scanline.
Physical space on Home is therefore reserved in whole eight-pixel
bands. The panning view has independent pixel heights. Long or deeply
nested expressions can still use linear notation. Ordinary numeric
fractions keep TI's larger digits.

## Display memory and cost

The [renderer](../src/typeset.h) waits until it knows a formula fits.
It then checks for 899 free bytes and reserves 387 on TI's floating
point stack, leaving 512 bytes of headroom. This is 43 nine-byte
slots, enough for a 96 × 32 strip with three spare bytes. It reuses
the strip for input and output. Neither graph buffer is borrowed.

[The Z80 glyph routine](../src/viewport.h) splits a seven-row mask
across one or two bytes per line. It merges these bytes in RAM.
The transfer loop polls the LCD and streams only the affected rows,
twelve bytes per row. The whole width clears the original TI text
under the expression. Rows above and below that region stay untouched.
This is a band update, with no persistent copy or per-pixel comparison
against the previous frame.

Direct LCD drawing remains available under memory pressure, during
MODE repair and in the editor. History retains the existing optional
snapshot for cancellation and separate clipped viewport for panning.
The [benchmark observer](../tests/measure.h) compares both 768-byte
graph areas and the floating point stack pointer around the paint gate.

With the new layout held constant, buffering reduced d(X²,X) from
475,403 to 457,930 callback clocks and the substitution integral from
747,140 to 706,099 before the storage changes. The display bank grew
from 15,300 to 15,986 bytes in this step.

## P6HIST version 3

Back up the old AppVar before downgrading or experimenting with
different builds. Launch PlusSix with the unarchived v2 file to
upgrade it. The installer inserts six bytes after the old header.
Existing pairs, F(X), mode and pinned assignments retain their order.
The previous app cannot read v3. See [Home storage](home.md#ram-and-persistence)
for archive and reset behavior.

The [ring](../src/journal.h) retains at most 99 pairs within an
8,192-byte retained payload budget. A pair is still three header bytes,
the TI input tokens, the result tokens and an optional nine-byte
fingerprint. History keeps exact forms after native Ans changes.
Pinned symbolic bindings and the function definition sit outside
the eviction order.

* Three 16-bit offsets count back from the end of the retained area.
  They describe the newest record, the end of the oldest record and
  the jump to the older segment after wrapping. Records stay contiguous.
  No saved absolute pointers depend on the VAT or definition addresses.
* The first pair requests its actual length. Later growth normally
  adds at least 48 bytes at a time, with an exact-size retry under
  pressure. At the seam, a record too large for the available slot
  may need growth or additional eviction.
* At capacity the oldest record is discarded. The writer walks the
  variable-length records to locate that boundary. It avoids a
  per-record offset table and moving the retained pairs every time.
  Age lookup and eviction still take linear time.
* The reply between events 2 and 0 can reuse up to 16 spare bytes.
  The reply becomes inactive after display. Larger expansion scratch
  is released. Purely formal unassigned inputs can read TI's temporary
  program directly, skipping the 130-byte substitution buffer.

## Benchmarks

Run `make benchmark` and `PLUS_OS=119 make benchmark`. The reference
is the signed 96ca319 image with its matching symbols. The
[keypad benchmark](../tests/benchmark.py) boots a fresh calculator per
example. It totals Home event 2 and event 0 clocks, including calls
to TI inside those hooks. It excludes time outside the callbacks.
The two ROM versions agreed on the seven fresh examples. Positive
changes below mean more clocks.

| Expression | 4.5 | 4.75 | Change |
|---|---:|---:|---:|
| 1/3 | 153,290 | 160,337 | +4.6% |
| d(X²,X) | 481,333 | 436,322 | −9.4% |
| d(X²Y+XY²,Y) | 793,322 | 737,365 | −7.1% |
| ∫(2Xcos(X²),X) | 734,751 | 694,515 | −5.5% |
| taylor(X³,X,2,1) | 749,356 | 714,996 | −4.6% |
| factor(X²−9) | 757,056 | 712,841 | −5.8% |
| 10²⁰ | 368,865 | 381,196 | +3.3% |
| One of each | 4,037,973 | 3,837,572 | −5.0% |

The numerical examples pay the extra history bookkeeping without
benefiting from proportional typesetting. The [repeat test](../tests/history_bench.py)
presses ENTER 119 more times after each initial expression, including
native scrolling. These are OS 1.16 mean clocks per submission and
total direct InsertMem/DelMem calls over the indicated interval.

| Entries | Clocks before | Clocks after | Resizes before → after |
|---|---:|---:|---:|
| 1/3, 2–99 | 947,596 | 923,117 | 98 → 19 |
| 1/3, 100–120 | 1,107,954 | 1,023,855 | 42 → 0 |
| X², 2–99 | 1,020,732 | 803,705 | 392 → 17 |
| X², 100–120 | 1,232,658 | 913,687 | 84 → 0 |

OS 1.19 measured 923,091 clocks for 1/3 during filling and agreed
on the other new repeat results. After 120 entries the AppVar payload
for thirds grew from 914 to 950 bytes and for X² from 815 to 858.
These totals include the unused ring space and any short reply area.

## Code size

| Page | 4.5 bytes | 4.75 bytes | Free |
|---|---:|---:|---:|
| 0 · Hooks, menu and arithmetic | 14,216 | 14,216 | 2,168 |
| 1 · Home display and browsing | 15,317 | 15,986 | 398 |
| 2 · Algebra and contexts | 10,240 | 10,240 | 6,144 |
| 3 · Sparse algebra and radicals | 10,617 | 10,617 | 5,767 |
| 4 · Submission and history | 13,609 | 15,623 | 761 |
| 5 · Calculus | 12,305 | 12,305 | 4,079 |
| Total linked spans | 76,304 | 78,987 | 19,317 |

The increase of 2,683 bytes fits in existing padding. Both unsigned
images are 94,225 bytes and occupy six Flash pages. Page 2 includes
the fixed context image with its internal alignment. Its free space
is split around that image. The viewer now calls the history bank
through the RAM gate for lookup and validation.

## Verification and limits

The signed build passed `make verify` in TilEm with the 1.16 and
1.19 OS fixtures. Coverage includes arithmetic, algebra, calculus,
TI-BASIC, native variable stores, pressure, archive and reset recovery,
Y= and GRAPH transitions and the existing peer-hook probes. The
[history tests](../tests/history.py) inspect all retained ages after
each of 234 changing single-digit inputs. They also check mixed
widths across a seam, the byte cap before entry 99, indexed replay
and migration of a v2 fixture. The MODE test caught a stale version
check that otherwise allowed an old symbolic answer to supersede
a newer Classic real. The context hook now checks the v3 header.

The Home and context tests also ran with `STRICT_LCD=1` on both
ROM versions. Each fresh benchmark compares the regular LCD with
the long-delay LCD byte for byte. The timings are emulator clocks.
Physical calculators and interruption during a VAT move or an
archive write remain untested.
