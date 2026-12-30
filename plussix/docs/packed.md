# Packed evaluator measurements

Compare commit 788412e with the packed build bcc43fa on the same TI-83 Plus
OS 1.16 TilEm image. Run `make test` from the project root in each
checkout. Read the benchmark rows and `build/bench-es.log`. Times are
emulated Z80 clocks between evaluator entry and the hook's evaluated
label. They exclude OS evaluation, lookup, reservation, LCD drawing and
StoAns. They measure neither key latency nor total CPU stack usage.

| Input | FPS bytes before → after | Clocks before → after |
|---|---:|---:|
| 2+3 | 873 → 81 | 41,369 → 30,307 |
| 1/3 | 873 → 81 | 215,406 → 32,080 |
| 100/15 | 873 → 81 | 518,461 → 228,719 |
| 28 nines + 1 | 981 → 189 | 101,145 → 84,940 |
| 10²⁸ as a literal, minus 1 | 981 → 189 | 110,915 → 88,809 |
| 123456789012345 × 98765432109876 | 981 → 189 | 650,942 → 606,235 |
| 100000000000000000001 / 100000000000001 | 981 → 189 | 3,827,026 → 3,987,181 |

See [the later optimization pass](stabilization.md) for current timings.

The unsigned one-page image shrank from 11,326 to 11,133 bytes.
The last division got 4% slower. Computing guard digits with the
multi-cell shift and subtraction loop is expensive. The general parser
now uses 1,692 bytes instead of 4,104. It trades nibble access time
for space. The benchmark also forces this path as a numerical control.

## Lifetime and bounds

The hook reads the native temporary program by pointer. AllocFPS1 grows
the floating-point stack in the free gap. The calculator never resizes a
VAT object while reading this pointer. No input copy or new program is
required. The general parser stores two digits per byte, including its
intermediate magnitudes. Only individual digits, display characters and
small control fields are unpacked.

For two integer literals, N = floor(token length / 14) + 1. Reserve 18
bytes for the header including padding, 36N for four scratch chains,
18N for the two operands and 9 for the operator. At N=1 this is 81 bytes,
90.7% below the earlier 873. The extra 512-byte MemChk margin remains
unallocated. The tests inject 592 and 593 free bytes to check both sides.

After reduction, quotient and remainder scratch become text storage.
The output starts at offset 16. Its maximum 14N+2 characters fit before
the live product or operands. Z80 code indexes the packed digit directly,
rounds with DAA and draws rows from the flat result. For division inputs
up to 14 tokens both literals fit exactly in TI reals and the original
one-operation result supplies the numeric Ans. Larger inputs use packed
division with a guard digit. The display always uses the reduced fraction.
