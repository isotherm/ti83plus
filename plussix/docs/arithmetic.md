# Z80 arithmetic measurements

This report records the arithmetic branch experiments against 3dc091f
with SDCC 4.2, IY reserved, Pasmo and TilEm 2.0. That branch used
four Flash pages. See [Milestone 4.5](milestone-4.5.md) for the
integrated six-page application, current timings and bank layout.

## Home evaluator clocks

Run `make test` in each checkout and compare the benchmark lines.
[The keypad test](../tests/stack_cases.py) enters each expression twice,
forcing the general parser on the second run. The runner measures from
evaluator entry through rounding and text preparation. TI parsing, VAT
operations, drawing and storing Ans are outside this interval. These
are emulator clocks, so actual key-to-answer speedups will differ.

| Input | Two literals before → after | General before → after |
|---|---:|---:|
| 2+3 | 25,628 → 17,234 | 28,296 → 23,717 |
| 1/3 | 36,813 → 22,273 | 226,137 → 82,317 |
| 100/15 | 231,913 → 93,318 | 428,418 → 155,450 |
| 28 nines + 1 | 84,990 → 69,714 | 170,268 → 89,044 |
| 10²⁸ as a literal − 1 | 93,605 → 70,823 | 170,083 → 96,002 |
| 123456789012345 × 98765432109876 | 602,516 → 96,022 | 546,698 → 109,019 |
| 100000000000000000001 / 100000000000001 | 2,346,358 → 751,122 | 4,380,896 → 432,816 |

The general evaluator wins on the last division. The two-literal
path uses 189 FPS bytes for that input, compared with 1,692 for the general
parser. Keeping both paths preserves behavior under memory pressure.

* [ES cells](../src/limbs.h) retain their two tag bytes and seven
  payload bytes. Read the operator through TI-OS once. Use RLD for
  decimal shifts, ADC/SBC with DAA for carries and borrows, and LDIR
  for chain copies. The assembler expands each seven-byte add, subtract
  and shift, leaving BC available for the outer loop. Compare from the most significant pair. Euclid
  rotates scratch pointers and handles equal-width operands with one
  quotient digit. Restore the low scratch area before writing text.
* [General arithmetic](../src/packed.h) stores pairs in the opposite
  order. Keep odd high nibbles zero so byte comparison and whole-pair
  subtraction work. Start division by copying the portion guaranteed
  smaller than the divisor. This avoids shifting in a long prefix
  repeatedly during GCD. For dividends no wider than the divisor,
  the quotient fits in one digit. Euclid subtracts directly in place
  and skips quotient construction in this case.
* [Both multipliers](../src/multiply.asm) convert packed digit pairs to
  indices 0–99 once. The sum and absolute difference index two aligned
  planes of packed quarter squares at $4400 and $4500. The shorter
  operand drives the outer loop, which skips zero rows. No interrupt
  masking or alternate registers are needed. The general path uses
  51 scratch bytes for the product, while ES reuses three dead chains.
  Both use 65 stack bytes for converted indices. Direct tests observed
  maximum stack descent of 165 and 114 bytes respectively.
* Powers start at the leading set bit. Squaring and multiplying powers
  of the same reduced fraction preserves coprimality, so only ordinary
  products and divisions need reduction. This leaves more of the
  255-step Euclid budget for subsequent operations. Some expressions
  formerly rejected for exhausting that budget may now succeed.

## TI-OS arithmetic versus local loops

[The comparison](../research/bcd/os_cells.py) runs signed apps on
TI-83 Plus OS 1.16 and 1.19 in TilEm. With the test cache available,
run `make all`, `python3 tests/check_kernels.py`, then
`python3 -B research/bcd/os_cells.py` and repeat the last command
with `PLUS_OS=119`. The comparison uses commit `cb28655` for the
Horner driver. Only the seven-byte operations change in the first four
columns. The final column used the compact app before local unrolling (64f4ad3). Each sample checks
the rounded native answer and observes the ROM entry counts. These
are whole ES evaluator clocks, including interrupts.

| Input | Local loop | BCALL | Direct ROM | Local unrolled | Compact app |
|---|---:|---:|---:|---:|---:|
| 9+8 | 18,949 | 19,770 | 18,883 | 18,856 | 18,949 |
| 7 × 8 | 32,118 | 39,507 | 31,524 | 31,281 | 24,479 |
| 1234 × 5678 | 59,353 | 88,713 | 57,373 | 56,563 | 39,681 |
| 15 × 14 digits | 242,501 | 465,531 | 224,879 | 216,735 | 96,022 |
| 50 digits × 9 | 132,504 | 166,279 | 129,864 | 128,784 | 127,227 |
| 50 × 50 digits | 1,331,013 | 3,191,599 | 1,182,930 | 1,122,569 | 350,753 |
| 100/15 | 95,844 | 120,278 | 94,260 | 93,612 | 95,844 |
| 832040/514229 | 247,736 | 287,240 | 244,634 | 243,365 | 251,549 |
| Core bytes | 13,359 | 13,343 | 13,343 | 13,439 | 14,621 |

TI's [ADD14D](../../bcall-reference/calls/41.md#s41FE),
[SUB14D](../../bcall-reference/calls/42.md#s4204) and
[SHL14](../../bcall-reference/calls/41.md#s41E9) chain exactly across
cells by passing carry, borrow or a displaced digit. They unroll all
seven bytes. The single-cell addition costs 887 more clocks through
BCALL than through CALL. Direct targets differ between the two ROMs
($142D/$14A2/$1374 versus $13C1/$1436/$1308), so the benchmark resolves
them from each image before assembly. Never install a direct-call
benchmark on an unmatched ROM. Unrolling locally also removes CALL/RET.

The long product makes 1,800 additions and 400 shifts across cells.
Compact multiplication performs 625 pair products. Its speed advantage
comes mainly from reducing the work. Adding BCALLs to the existing
Horner implementation saves only 16 bytes. Most of the size difference
to the integrated app comes from changing the algorithm and including
the three general arithmetic shortcuts. The ES division kernel is
unchanged. Interrupt timing can move individual totals by a few thousand
clocks between layouts.

### Combined general evaluator changes

The same script runs [linked evaluator comparisons](../research/bcd/evaluator.py)
when build/kernels is available. Results include parsing, evaluation,
formatting and rounding. All returned bytes must match the control.

| Expression | cb28655 | Integrated |
|---|---:|---:|
| 355/113 | 121,136 | 109,758 |
| 832040/514229 | 319,439 | 177,031 |
| 2^99 | 258,440 | 158,772 |
| (2/3)^10 | 360,693 | 157,968 |
| (17/23)^12 | 1,244,668 | 225,618 |

## Symbolic banks

[The direct runner](../tests/kernels.c) places each linked bank in
TilEm, starts at the function entry and stops at return. It checks the
result, overflow status, IX, IY and stack balance. Means cover 13,296
pairs per bank, mixing boundaries, small factors and full-range inputs,
including overflow. The polynomial rows include parsing and printing.

| Operation | Before | After | Speedup |
|---|---:|---:|---:|
| Checked signed multiply | 1,558 | 468 | 3.33× |
| Checked signed add | 465 | 101 | 4.60× |
| GCD | 6,233 | 1,496 | 4.17× |
| Expand (X+1)⁶ | 293,588 | 100,816 | 2.91× |
| Expand (3X−7)(5X+2) | 120,423 | 68,727 | 1.75× |
| Divide X⁶−1 by X−1 | 184,555 | 92,176 | 2.00× |
| Divide 6X²−9X by 3X | 134,572 | 76,890 | 1.75× |

Run `python3 tests/check_kernels.py` after building. To reproduce the
coefficient and polynomial comparison, copy the old poly.bin and
poly.lst to build/baseline and pass `build/baseline/poly build/poly
build/surds` to that script. The numeric checks always run on the
current core. The default test target
also replays all 3,046 numeric, 1,808 polynomial and 787 surd host
cases through the linked banks, comparing their replies byte for byte.

[Coefficient kernels](../src/coeff.h) use the ±30,000 bound. If both
magnitudes exceed 255 the product cannot fit. Otherwise shift the
smaller factor down in one register and reject carries or a final
magnitude above 30,000. Binary GCD removes the software modulus loop.
Decimal printing subtracts powers of ten. Radical extraction visits
2 and odd candidates, updating squares by addition. It consumes both
outputs of SDCC's unsigned divide. Polynomial division also takes
quotient and remainder from one SDCC call, bypassing division by +1.
Recheck the DE quotient and HL remainder convention when upgrading SDCC.

[Polynomial convolution](../src/poly.c) stops at the actual degrees.
Powers start with the base for positive exponents. This saves one
convolution and preserves the subsequent checked accumulation order.
Exact division clears the canceled leading term directly.

## Graph3 and table multiplication

For multiprecision decimal products, see the separate
[Cabamap and BCD quarter-square benchmarks](../research/bcd/README.md).
The Graph3 experiment below measures binary polynomial coefficients.

The local Graph3 application on page $15 has two aligned byte tables
at $7C00 and $7D00. Combining their high and low bytes gives
floor(t²/2) for every signed byte t. The code near $6343 looks up
the sum and difference. For indices in range their squares have equal
parity, so the floors cancel and the difference is exactly 2ab.
The usual quarter-square version uses floor(t²/4) and returns ab.

Wrapping the indices changes the result. For example, 100 × 100 fits
PlusSix, but its sum of 200 wraps to −56. A full unsigned byte
quarter-square implementation needs indices through 510, or a folded
table and correction arithmetic. A direct 511-word table takes 1,022
bytes per independently mapped bank, plus fallback for larger operands.
The checked shift loop also handles 1 × 30,000 and requires no table.

A [temporary build](../research/quarter_squares.py) uses a smaller
256-word table for |a| + |b| ≤ 255 and falls back to the shift loop.
This sum guarantees a product magnitude at most 16,256. Run
`python3 research/quarter_squares.py` after building the app to repeat
the experiment. Both variants passed the same coefficient and
polynomial checks.

| Measurement | Shift loop | Quarter squares with fallback |
|---|---:|---:|
| Polynomial bank bytes | 12,027 | 12,580 |
| Mean checked multiply clocks | 468 | 416 |
| Expand (X+1)⁶ | 100,816 | 101,616 |
| Expand (3X−7)(5X+2) | 68,727 | 68,510 |
| Divide X⁶−1 by X−1 | 92,176 | 92,385 |

The 553 extra bytes bought an 11% improvement on the mixed multiplier
corpus. Small factors such as 1 already finish in a single shift step,
and the measured polynomial operations changed by less than 1% each.
The release keeps the shift loop. For packed decimal a binary product
table would still need decimal carry handling and conversion.

## Space

| Linked component | Before | After | Change |
|---|---:|---:|---:|
| Numeric core and journal | 13,538 | 14,699 | +1,161 |
| Desk | 15,762 | 15,762 | 0 |
| Polynomial | 12,002 | 12,027 | +25 |
| Surds | 9,886 | 9,840 | −46 |
| Total linked component bytes | 51,188 | 52,328 | +1,140 |
| Unsigned image including padding | 59,038 | 58,992 | −46 |

Only the last bank changes the padded file length. The first three
banks have fixed boundaries. These sizes exclude the signing wrapper.

## Caching three 14-digit routines with one Flash read

The [shared-cache experiment](../research/bcd/cache14.py) starts with
the current linked ES evaluator. The unrolled rebuild must match the
release core byte for byte. Neither general Big arithmetic (which has a
different byte order) nor the compact multiplier changes.

On the TI-83 Plus ROMs tested, one [_FlashToRam](../../bcall-reference/calls/50.md#s5017)
call copies 30 bytes from page $1B, $41E9 through $4206 inclusive.
The [wrapper](../research/bcd/cache14.asm) reads the following offsets
from that temporary stack buffer.

| Routine | Selector | Offset | OS 1.16 target | OS 1.19 target |
|---|---:|---:|---:|---:|
| SHL14 | $41E9 | 0 | $1374 | $1308 |
| ADD14D | $41FE | 21 | $142D | $13C1 |
| SUB14D | $4204 | 27 | $14A2 | $1436 |

The wrapper verifies page zero and addresses below $4000. It saves ten
bytes of appBackUpScreen, installs three JP instructions there and
restores the original bytes on exit. CALL to a JP preserves A, carry
and both pointers. The cache lasts one expression and assumes the
descriptor layout of the tested ROMs. It declines evaluation if the
targets are banked. No absolute ROM routine address is built in.

The [direct runner](../research/bcd/cache14.c) masks timer sources,
checks exact integer or reduced-fraction output and measures from ES
entry to return. Both ROMs produced the same numbers. Setup takes 4,882
T-states and cleanup another 303. Each cached block saves 56 relative
to the original counted loop. With k block operations the net saving is
56k − 5,185. Break-even is 93 calls. For comparison, repeating the
seven byte operations inline saves 93 per block without setup. The
release also removes the now redundant PUSH BC and POP BC around each
addition and subtraction. That saves a further 21 clocks for those
operations, bringing their total saving to 114 clocks per cell.
The script checks the cycle equations for each of 157 inputs per build,
including the GCD loop separately. Core sizes are 14,621 bytes for
the counted loop, 14,742 cached and 14,699 locally unrolled.

Mean whole-expression T-states for 12 seeded operand pairs per width,
including all setup, reduction, native conversion and output preparation

| Both operands | Counted | Cached | Release |
|---|---:|---:|---:|
| 40-digit addition | 94,168 | 99,016 | 93,484 |
| 40-digit subtraction | 95,438 | 100,286 | 94,754 |
| 6-digit division | 201,168 | 202,377 | 193,545 |
| 14-digit division | 746,398 | 731,548 | 708,195 |
| 28-digit division | 1,921,015 | 1,858,953 | 1,798,454 |
| 40-digit division | 3,152,794 | 3,018,194 | 2,906,061 |

Isolated timings with setup already paid. GCD covers the Euclid loop
through its exit. Quotient division sums calls to divmodCells outside
Euclid, including any used for native conversion. A reduction by unity
can skip both exact divisions.

| Timed region | Counted | Cached | Release |
|---|---:|---:|---:|
| Combine, 40-digit addition | 3,124 | 2,788 | 2,440 |
| Combine, 40-digit subtraction | 3,082 | 2,746 | 2,398 |
| GCD, 832040 and 514229 | 205,611 | 202,979 | 200,673 |
| GCD, 40-digit pair mean | 2,691,570 | 2,568,953 | 2,478,604 |
| Quotient division, 40-digit pair mean | 151,590 | 147,637 | 143,823 |

For 832040/514229 the 47 cached calls save 2,632 clocks in Euclid,
less than the cost of filling the cache. Longer fractions reuse the
addresses enough to win. Unrolling uses 43 fewer bytes than this cache
and wins even if the cache is already populated.

Run sequentially after `make all` with the normal reference assets.
The signed runs boot from reset with interrupts enabled, verify native
answers for 13 expressions per build, and compare the observed ROM
entry counts with the direct runner's cached calls.

```sh
python3 -B research/bcd/cache14.py --home
PLUS_OS=119 python3 -B research/bcd/cache14.py --home
```
