# Stabilization baseline before Home integration

These measurements describe the two-page build at `738386f`.
For the three-page release see [Home integration](home.md).

The signed build occupies **two Flash pages**. The first contains the
Home hook and both numeric evaluators. The second combines the active
desk and its symbolic commands. This saves one entire Flash page over
the three-page advanced prototype a2c5bfa. The unsigned file shrank
from 44,369 to 32,257 bytes, including first-page padding. The desk
page uses 15,873 bytes. The remaining 511 bytes on that page include
space needed for signing. The Home page ends at $6C02 before padding.

## Measurements

Run `make verify` from plussix. The benchmark types the same expressions
on the signed page twice. An injected frame choice forces the second
run through the general evaluator. Both results must agree with each
other and the separate rational test corpus. Compare the first two
timing columns with [the initial packed change](packed.md).

| Expression | 1.5 clocks | Final clocks | General control | Final FPS bytes |
|---|---:|---:|---:|---:|
| 2+3 | 41,369 | 30,357 | 33,024 | 81 |
| 1/3 | 215,406 | 32,080 | 221,403 | 81 |
| 100/15 | 518,461 | 236,639 | 433,143 | 81 |
| 28 nines + 1 | 101,145 | 84,990 | 174,998 | 189 |
| 10²⁸ as a literal, minus 1 | 110,915 | 88,859 | 170,084 | 189 |
| 123456789012345 × 98765432109876 | 650,942 | 606,285 | 550,468 | 189 |
| 100000000000000000001 / 100000000000001 | 3,827,026 | 2,349,166 | 4,383,704 | 189 |

The times matched across the two OS images. They cover arithmetic,
rounding and text preparation, excluding entry, prior TI evaluation,
frame planning, LCD output and StoAns. At 6 MHz the measured 1/3
kernel takes about 5.35 ms. Its private expression is 27 bytes, its
whole FPS reservation is 81, and the CPU stack descended another 53
bytes from evaluator entry. The largest measured evaluator stack
descent in the seven packed samples was 119 bytes. These samples do
not establish a bound for all callbacks or interrupts.

The fast path remains worthwhile even when the general control wins
on a large product. It needs 189 bytes for that case versus 1,692.
Long division now restricts each shift and subtraction to the divisor
width plus a guard digit and writes quotient nibbles at their final
positions. This removes the earlier large division slowdown. A small
100/15 calculation costs about 8,000 more clocks than in bcc43fa.
The general path now forms packed Ans bytes directly during long
division. Both numeric paths keep multiprecision magnitudes in BCD.

The desk uses 270 FPS bytes for symbolic work, 1,692 for the general
numeric evaluator, and a 512-byte free-space margin in either case.
Its 563-byte active state and 29-byte page switch routine fit in the
OS application backup area. This memory is used only inside the app.
The symbolic engine uses checked 16-bit integer coefficients. It does
not inherit the numeric evaluator's 100-digit capacity.

## Low memory

[The compatibility tests](../tests/compat.py) use the keys to dimension
L1 and L2 to 999 elements each and L3 to the size below. The free counts
are actual MemChk returns for the two different submissions. No pointers
or return values are patched in this experiment.

| L3 length | Free at 2/3+1/7 | Display | Free at 1/3 | Display |
|---:|---:|---|---:|---|
| 425 | 2,503 | 17/21 | 2,507 | 1/3 |
| 560 | 1,288 | decimal | 1,292 | 1/3 |
| 635 | 613 | decimal | 617 | 1/3 |
| 640 | 568 | decimal | 572 | decimal |
| 660 | 388 | decimal | 392 | decimal |

The test also covers 600, 625, 630 and 650. Separate synthetic tests
inject exactly 592 and 593 bytes for the 81-byte path. The first
declines and the second succeeds. General evaluation requires 2,204
free bytes. Native errors before the callback remain TI-OS errors.

## Verification and recovery

The final run passed 3,031 numeric and 1,808 symbolic host checks,
90 focused OS 1.16 calls and three Cabamap comparisons. On **each**
of TI-83 Plus OS 1.16 and 1.19, 141 TilEm sessions recorded 7,000
snapshots, including controls and independent peer sessions. LCD
checks cover stacked answers, graphs, recall and recovery. The
[desk tests](../tests/desk.py) also read the app's output directly,
so clipping cannot turn a wrong internal answer into a pass. The
suite does not compare every screenshot to a reference image.

The 1.16 test boots the reference debugger image. For 1.19,
[os_image.py](../tests/os_image.py) reads the local TI family disc
update and builds a transient installed-image fixture using the
debugger's boot page and device metadata. The same mapping must
reproduce the 1.16 debugger image byte for byte from OS116.8Xu.
No TI image or app from another author is distributed here. Both
versions use the same emulated hardware and boot code.

* **TI-BASIC.** Create prgmA in the OS program editor, execute it and
  compare the complete text shadow and FP boundaries with stock.
  Tested a division, a store and subsequent multiplication, a power,
  a rational sum and a list. Each run then checked another Home fraction.
* **Persistence.** Save PLUS6H, archive through Memory Management,
  reset the emulator with RAM cleared, confirm the archive marker,
  unarchive and recall 1/3. The LCD matched the saved calculation.
  A second test reset the calculator during an unsaved calculation.
  The previous archived entry survived and the volatile hook cleared.
  This does not test power loss during a Flash write or garbage collection.
* **Other applications.** In independent sessions Graph3 received 45
  observed Y=, window and graph callbacks, Symbolic received four parser
  callbacks and Omnicalc received 17 Home callbacks in the test sequences.
  Only Omnicalc owned the Home slot. A separate synthetic replay of
  that descriptor on another page verified the busy warning, desk
  access and preservation of the foreign pointer. The address-only
  and page-only conflict tests also passed.
* **Coexistence limit.** Mapping two apps into the debugger image
  directly led to defragmentation and only one discoverable app.
  Adding pages after boot also failed to model installed applications.
  These fixtures do not establish simultaneous live compatibility.
  Avoid enabling two Home owners. Graph3 and Symbolic use different
  hooks, which alone cannot guarantee safe coexistence.

## Remaining scope

The desk provides a usable subset of milestones 2–6. The editor
supports native tokens with raised powers, a radical glyph, stacked
short results and recall. General nested two-dimensional editing,
a browsable result history and automatic symbolic Home interception
remain open. Algebra is bounded to one polynomial variable, one saved
polynomial function and selected separable partials. The calculus
rules, systems, ODE and graph transformations are enumerated in the
[command guide](desk.md). They do not constitute general-purpose
integration, multivariate solving, arbitrary matrix algebra or a new
graph mode. Long operations have no cancellation facility.

No physical calculator or link interface was available. A real
transfer, cold boot, native archive garbage collection and paired
application installations still need hardware checks. Keep an
external backup and disable the old hook before replacing the app.
