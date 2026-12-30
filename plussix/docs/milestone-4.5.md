# Milestone 4.5 · Mathematical Home and Flash layout

For the newer layout and history format, see [Milestone 4.75](milestone-4.75.md).

Type into the TI editor as usual. Press **ENTER** to see the typeset
expression on the left and its answer on the right. **↑** selects the
last input. **TRACE** selects its result. **CLEAR** returns to editing.

![Derivative with respect to Y](images/home45-partial.png)
![Integral of X squared](images/home45-integral.png)

![Integral with substitution](images/home45-substitution.png)
![Exponential derivative](images/home45-exponential.png)

![Taylor polynomial about 1](images/home45-taylor.png)
![Fifth order sine series](images/home45-series.png)

These are 4× nearest-neighbor TilEm LCD captures. The visual reference
was the [TI-89 Titanium guide's Home examples](https://education.ti.com/en/-/media/Files/Download%20Center/Guidebooks/graphing/89ti/TI-89_Guidebook_EN.pdf#page=79).
The 83 Plus has 96 × 64 pixels. Keeping its editor, scroll behavior and
font imposes a few constraints on how closely the two can match.

* Both d and dY center on column four of the nine-pixel derivative bar.
  The last column of the font advance is whitespace. Counting it as
  ink was part of the original misalignment.
* A literal power now rises six pixels instead of eight on ordinary
  lines. The base moves up two pixels. TI scrolls only seven scanlines
  of each eight, so lowering the top digit would lose its bottom row.
  Radical roofs retain the extra clearance. Simple exponents on e also
  rise. Nested arguments can retain the explicit e^(…) form.
* The five-pixel-wide integral has a one-pixel stem. Its seven rows
  travel together during native scrolling. Bounds sit beside the hooks.
  The differential shares the integrand's baseline.
* A wrapped call of 17–30 display cells can reuse its two TI rows
  if the proportional version fits. Longer expressions, uncertain
  wrap boundaries and layouts wider than the LCD can stay in TI text.
  Horizontal panning still uses the general expression renderer, so a
  command can appear in functional notation there. Restoring from
  MODE requires a matching text shadow. It can fall back to TI text.

## What lives in RAM

Ordinary Home output needs **no full-screen framebuffer**. The
[clear loop](../src/typeset.h) streams twelve zero bytes per scanline
to the LCD. The [glyph loop](../src/viewport.h) asks TI's
[Load_SFont](../../bcall-reference/calls/47.md#s4783) for seven
font rows. It splits these into a 14-byte stack mask, reads the
affected one or two LCD columns with a dummy read, merges the ink
and writes them back. The mask size excludes registers and call frames.
Both paths poll port $10, transfer pixels on $11, preserve the
increment direction and restore interrupt state. They assume TI's
eight-bit LCD mode. Rules and some labels still use OS calls.

The [history browser](../src/home.h) has different needs. At 1,792
free gap bytes it borrows 768 bytes so cancellation restores exactly
what was visible. At 2,560 it can borrow another 768 for clipped
panning and pixel scrolling. These are transient working copies.
There is no bitmap per entry, and the graph buffers stay available.
The existing 774-byte FPS reservation during formal evaluation protects
appBackUpScreen and associated state. Direct LCD drawing does not make
that save unnecessary.

**P6HIST** holds the missing information when TI replaces its temporary
program `#` and numerical Ans. TI ENTRY can recall an input, but it
cannot recover an exact output after assignments change. A record keeps
both token streams and their lengths. The same AppVar holds settings,
the native Ans fingerprint, pinned symbolic assignments and F(X).
See the [storage ledger](home.md#ram-and-persistence). Empty cost is
38 bytes including VAT overhead. Each ordinary 1/3 adds nine bytes.
The 99-entry and 8,192-byte limits are caps on retained records and
payload. Neither amount is preallocated.

Unchanged calls read `#` directly. Substitutions can still need a
130-byte temporary expansion. A formal answer reserves its short
display reply alongside the new record, moves older records past the
new pair with LDIR and releases the reply after event 0. This reduced
direct InsertMem/DelMem calls from five to two on the five symbolic
benchmarks. The retained format and size are unchanged. The extra copy
cost grows with retained history, so the fresh-calculator measurements
below should not be extrapolated to a full AppVar.

## Measured cost

Run `make benchmark` and `PLUS_OS=119 make benchmark`. The
[keypad harness](../tests/benchmark.py) installs the signed app on
a fresh TilEm calculator for each example. It compares the final
LCD with a second run using TilEm's long LCD delay. Set
`STRICT_LCD=1` to report just the slow-controller timings.

The [counter](../tests/measure.h) sums Home events 2 and 0, including
ROM routines called inside them, VAT moves, bank dispatch and drawing.
This excludes key scanning, native evaluation outside the hooks and
time waiting between callbacks. The same harness with the signed
687a161 image and its matching symbols supplied the baseline. OS 1.16
and 1.19 gave identical standard-delay counts for each build.

| Keyed expression | Before, clocks | After, clocks | Reduction |
|---|---:|---:|---:|
| 1/3 | 160,119 | 153,290 | 4.3% |
| d(X²,X) | 819,819 | 481,333 | 41.3% |
| d(X²Y+XY²,Y) | 1,310,126 | 793,322 | 39.4% |
| ∫(2Xcos(X²),X) | 1,229,376 | 734,751 | 40.2% |
| taylor(X³,X,2,1) | 852,896 | 749,356 | 12.1% |
| factor(X²−9) | 1,242,632 | 757,056 | 39.1% |
| 10²⁰ | 773,465 | 368,865 | 52.3% |
| One of each | 6,388,433 | 4,037,973 | 36.8% |

Taylor now also draws the input that previously wrapped in large text.
The native numeric fraction keeps its large digits. For d(X²,X), the
arithmetic merge alone reached 794,839 clocks. Shared parsing and
workspace changes brought that to 649,213. Direct line clears reached
495,915 and direct glyphs 471,809 before the final layout refinements.

## Which page should move?

Keep the menu beside the key hooks. Move history **mutation** to page
4 with preparation and evaluation. That code already needs the VAT
helpers, so it can share those routines. Page 1 only reads history.
Page 5 calls page 2 for polynomial parsing and multiplication using
the idle operator stack for arguments. The RAM gate costs 141 clocks
per call. These examples made four to ten calls, or 564–1,410 clocks
in total, under 0.4% in each case. Duplicating the parser to avoid a
call would recover very little time. These counts cover the PlusSix
gate, excluding TI's internal banking and caller-side setup.

| App page | Contents | Before | After | Unused after |
|---|---|---:|---:|---:|
| 0 | Hooks, menus, packed arithmetic | 16,378 | 14,216 | 2,168 |
| 1 | Home, glyphs, history viewer | 15,778 | 15,317 | 1,067 |
| 2 | Algebra and fixed context image | 10,147 | 10,240 | 6,144 |
| 3 | Sparse algebra and radicals | 10,664 | 10,617 | 5,767 |
| 4 | Submission, calls, history writes | 11,877 | 13,609 | 2,775 |
| 5 | Calculus | 14,248 | 12,305 | 4,079 |
| Total | Linked spans | 79,092 | 76,304 | 22,000 |

Page 2 counts the 8,222-byte algebra bank and 2,018-byte context
image including internal alignment. Its free space is split into
4,322 bytes before the fixed $7100 entry and 1,822 after the image.
The table excludes inter-bank padding and the signature. The unsigned
file shrank from 96,168 to 94,225 bytes. The calculator still allocates
six 16 KiB pages. Five pages have enough aggregate space but would
require splitting additional banks and relocating fixed entry points.

The merged arithmetic work uses aligned quarter squares for packed
products, unrolled seven-byte BCD operations and checked assembly
coefficient routines. See the [kernel experiments](arithmetic.md) for
the alternatives. Further speed work should measure long-history
movement and expression layout before duplicating bank code.

## Verification

`make verify` passed with the final signed build on both ROM fixtures.
The linked tests covered 3,046 arithmetic, 905 algebra, 903 calculus
and 795 sparse/radical cases. The full-app runs included 142 signed
expression-stack arithmetic examples per ROM, native Ans and stores,
TI-BASIC, pressure and archive tests, interrupted sessions, 99-entry
eviction, graph transitions and hook coexistence probes for Graph3,
Symbolic and Omnicalc. The probes exercise specific hook arrangements.
They cannot certify every combination of installed apps.

The [Home tests](../tests/home.py) check the actual scanlines for dY,
the integral, e raised to X, wrapping and repeated scrolling. The
[context tests](../tests/contexts.py) compare LCD bytes across MODE,
including a wrapped Taylor command. Both ROMs also passed
`STRICT_LCD=1 python3 tests/home.py`. Physical calculator timing and
the behavior of different LCD controller revisions remain unverified.
