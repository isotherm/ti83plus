# Z80 arithmetic measurements

The comparison uses 3dc091f as the baseline, SDCC 4.2 with IY reserved,
Pasmo and TilEm 2.0. The two numeric paths keep their existing FPS
reservations. The signed app still occupies four Flash pages.

## Home evaluator clocks

Run `make test` in each checkout and compare the benchmark lines.
[The keypad test](../tests/stack_cases.py) enters each expression twice,
forcing the general parser on the second run. The runner measures from
evaluator entry through rounding and text preparation. TI parsing, VAT
operations, drawing and storing Ans are outside this interval. These
are emulator clocks, so actual key-to-answer speedups will differ.

| Input | Two literals before → after | General before → after |
|---|---:|---:|
| 2+3 | 25,628 → 17,348 | 28,296 → 23,514 |
| 1/3 | 36,813 → 22,273 | 226,137 → 84,995 |
| 100/15 | 231,913 → 95,844 | 428,418 → 160,624 |
| 28 nines + 1 | 84,990 → 70,056 | 170,268 → 88,808 |
| 10²⁸ as a literal − 1 | 93,605 → 71,165 | 170,083 → 95,766 |
| 123456789012345 × 98765432109876 | 602,516 → 238,688 | 546,698 → 166,010 |
| 100000000000000000001 / 100000000000001 | 2,346,358 → 813,766 | 4,380,896 → 433,470 |

The general evaluator wins on the last two inputs. The two-literal
path uses 189 FPS bytes for them, compared with 1,692 for the general
parser. Keeping both paths preserves behavior under memory pressure.

* [ES cells](../src/limbs.h) retain their two tag bytes and seven
  payload bytes. Read the operator through TI-OS once. Use RLD for
  decimal shifts, ADC/SBC with DAA for carries and borrows, and LDIR
  for chain copies. Compare from the most significant pair. Euclid
  rotates scratch pointers and handles equal-width operands with one
  quotient digit. Restore the low scratch area before writing text.
* [General arithmetic](../src/packed.h) stores pairs in the opposite
  order. Keep odd high nibbles zero so byte comparison and whole-pair
  subtraction work. Start division by copying the portion guaranteed
  smaller than the divisor. This avoids shifting in a long prefix
  repeatedly during GCD. Both multipliers use the shorter operand's
  digits to drive Horner steps. This eliminates the general Z80 loop's
  per-digit product and subsequent conversion back to decimal.
* Both paths still use up to nine additions or subtractions per digit.
  Multiples of 2, 4 and 8 would reduce the worst case, at the cost of
  preparing and storing more live magnitudes. A future experiment could
  benchmark a single cached 5× divisor on long repeating fractions.
  Include the cost of preparing it for each changing Euclidean divisor.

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
also replays all 3,031 numeric, 1,808 polynomial and 787 surd host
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
| Numeric core and journal | 13,538 | 13,359 | −179 |
| Desk | 15,762 | 15,762 | 0 |
| Polynomial | 12,002 | 12,027 | +25 |
| Surds | 9,886 | 9,840 | −46 |
| Total linked component bytes | 51,188 | 50,988 | −200 |
| Unsigned image including padding | 59,038 | 58,992 | −46 |

Only the last bank changes the padded file length. The first three
banks have fixed boundaries. These sizes exclude the signing wrapper.
