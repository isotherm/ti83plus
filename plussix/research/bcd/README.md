# BCD quarter-square multiplication on PlusSix

The worktree now uses the compact primary-register loop with the three
general arithmetic shortcuts. Run `make test` for the linked multiplier
checks. See [current measurements](../../docs/arithmetic.md) for the signed
TI-OS comparison and combined results. The historical prototype generators
below operate on the pre-integration sources at commit `cb28655`.

**Base 100 works well for balanced products.** On the
signed Home evaluator compact indexing reduced the 15 × 14 digit example from 238,688
to 101,630 clocks and the 50 × 50 example from 1,330,983 to 414,384.
Cabamap-style indexing bought another 1% on the shorter example but
left only 92 bytes free on page one with zero padding. [Reusing the
gaps](#reusing-the-gaps) raises that to 506 bytes with shorter helpers
and reduces stack use compared with compact indexing. Keep the current loop available
for long operands times a single digit. The experiments below build
separate images and leave the release unchanged.

## What Cabamap does

I inspected Michael Vincent's Cabamap 1.02 source from the
[local archive used by PlusSix](../cabamap.py). In `mul.asm`,
`BCD_Multiply_InsideLoop` multiplies **two digits per operand byte**.
It forms the packed sum with ADD and DAA, carries the hundreds into a
second byte, and subtracts the smaller operand from the larger for the
absolute difference. It doubles each index to address a word in
`header.inc`'s `Multiply_Table`. It subtracts the two words with decimal
adjustment and accumulates the partial product, incoming carry and
previous output pair, working from the least significant end.

For Q(t) = floor(t²/4), Q(x+y) − Q(|x−y|) = xy. The two arguments have
the same parity, so both floors discard the same fraction. For example,
99 × 99 uses Q(198) − Q(0) = 9801. The BCD index for 198 is 0x198,
decimal 408. Cabamap stores 409 words including the holes. The build
script independently generates the values and verifies all 409 words
when the original ZIP is present. The experiment measures new PlusSix
implementations of the algorithm. Cabamap's own memory manager, break
polling and executable are outside these measurements.

## Implementations

* **Current** is the unmodified d3b3c39 core, byte-identical to the
  release build. Both paths use decimal Horner shifts and repeated
  packed additions. A multiplier digit of 9 costs nine additions.
* **Digit** expands the inputs to one decimal digit per byte, indexes
  19 packed one-byte squares by ordinary sums and differences, accumulates
  one digit per step, then repacks the product. The inner sum is at most
  81 + 9 + 9 = 99.
* **Compact** converts each packed pair once to an index from 0 to 99.
  Binary addition and subtraction index 199 packed BCD words. The
  product, output and carry remain decimal.
* **Padded** uses Cabamap's BCD indices and 409 packed words, eliminating
  conversion at the cost of DAA and a ninth index bit in the inner loop.
  Both base-100 methods accumulate at most 9801 + 99 + 99 = 9999.

All three variants skip zero rows. The general path keeps its zero,
identity and length checks and stages up to 51 product bytes to detect
overflow. The two-literal ES path reverses the seven-byte payloads into
its three unused scratch chains, then restores the tagged output layout.
Timings include those costs. These are implementation comparisons. In
particular the digit variant pays for unpacking and repacking.

## Direct multiplication clocks

[The runner](runner.c) calls the linked `mul` (general) and
`multiplyCells` (ES) routines in TilEm 2.0 with their SDCC calling
conventions. Values are rounded arithmetic means for 32 seeded pairs
per balanced width and 64 cases per unequal width including both orders.
Widths are decimal digits. A result over 100 digits is rejected by the
general evaluator. ES can form a wider intermediate before its caller
checks the display limit.

| Path and widths | Current | Digit | Compact | Padded |
|---|---:|---:|---:|---:|
| General 2 × 2 | 6,507 | 5,532 | 4,196 | 3,422 |
| General 7 × 7 | 25,012 | 19,491 | 10,784 | 9,639 |
| General 14 × 14 | 61,593 | 61,961 | 24,152 | 23,068 |
| General 28 × 28 | 183,511 | 221,622 | 79,417 | 80,036 |
| General 50 × 50 | 490,053 | 681,762 | 236,131 | 243,932 |
| General 50 × 1 | 10,905 | 22,691 | 15,516 | 12,770 |
| General 50 × 2 | 20,176 | 37,620 | 16,765 | 13,735 |
| ES 2 × 2 | 11,756 | 8,183 | 6,848 | 6,074 |
| ES 7 × 7 | 55,584 | 23,940 | 15,234 | 14,088 |
| ES 14 × 14 | 141,190 | 68,167 | 30,358 | 29,274 |
| ES 28 × 28 | 431,964 | 231,186 | 88,981 | 89,599 |
| ES 50 × 50 | 1,154,764 | 696,264 | 250,634 | 258,434 |
| ES 50 × 1 | 17,326 | 32,128 | 24,218 | 21,188 |
| ES 50 × 2 | 29,375 | 45,110 | 24,255 | 21,225 |

Digit values matter. Squaring 50 ones in the general path took 190,338
clocks with the current loop and 237,714 with compact base 100. Squaring
50 nines took 875,136 and 237,715 respectively. The width alone cannot
predict every crossover. A one-digit fallback is worth testing before
adoption, along with reusing scratch to reduce stack use.

## Signed application

[The keypad driver](home.py) ran OS 1.16 from reset with four separately
signed builds. It checked the rounded native answer against Python for
six expressions on each path. Timing spans evaluator entry to the
evaluated label, including parsing, rounding and formatting. TI's
prior evaluation, display drawing and key handling are excluded.
All timings are TilEm clocks. Physical hardware remains untested.

| Path and widths | Current | Digit | Compact | Padded |
|---|---:|---:|---:|---:|
| ES 15 × 14 | 238,688 | 145,925 | 101,630 | 100,600 |
| ES 28 × 28 | 656,871 | 360,528 | 193,111 | 193,780 |
| ES 50 × 50 | 1,330,983 | 876,100 | 414,384 | 422,346 |
| General 15 × 14 | 165,076 | 158,888 | 114,593 | 113,563 |
| General 28 × 28 | 366,734 | 389,557 | 221,179 | 221,848 |
| General 50 × 50 | 736,201 | 945,024 | 478,578 | 486,540 |

The 15 × 14 input is 123456789012345 × 98765432109876. The 28-digit
inputs repeat 1234567 and 9876543 four times, and the 50-digit inputs
repeat 1234567890 and 9876543210 five times.

## Space and verification

| Bytes | Current | Digit | Compact | Padded |
|---|---:|---:|---:|---:|
| Table alone | 0 | 19 | 398 | 818 |
| Core including journal | 13,359 | 14,106 | 14,445 | 14,769 |
| Increase over current | 0 | 747 | 1,086 | 1,410 |
| First page free before padding | 1,502 | 755 | 416 | 92 |
| General multiplier max stack descent | 17 | 361 | 167 | 101 |
| ES multiplier max stack descent | 20 | 310 | 116 | 50 |
| General signed evaluator max descent | 117 | 456 | 260 | 194 |
| ES signed evaluator max descent | 70 | 362 | 158 | 92 |

The stack rows are observed maxima for these tests. They do not establish
interrupt safety or a worst-case bound. No variant changes the FPS frame
size or the number of Flash pages. The direct runner checked 21,869
calls per build against Python integers, including every 0–99 pair on
both paths, zero, unity, long carries, odd lengths, asymmetric operands
and overflow. It checks IX, IY, SP, input preservation, ES tags and a
scratch guard. The prototypes have only been tested for multiplication.

## Reproduce

From plussix with the [normal build and emulator dependencies](../../README.md),
run the following commands. The original Cabamap ZIP is optional. The
scripts generate their own tables without it.

```sh
make all
python3 research/bcd/build.py
python3 research/bcd/bench.py
python3 research/bcd/home.py
```

The build directories under `build/bcd` use 0 for the control, 10 for
single digits, 100 for compact indices and 256 for padded byte indices.
The last two both multiply in base 100. Use `bench.py --quick` to omit
the exhaustive small inputs. The compiler was SDCC 4.2 with IY reserved
and size optimization, as in the release Makefile.


## Reusing the gaps

Every packed sum and absolute difference is valid BCD. A lookup can
therefore never read slots 0x0A–0x0F or their equivalents after other
decades. The 409-word table has 210 unused words. The range 0x9A–0xFF
holds 204 consecutive bytes, and 18 smaller gaps hold 12 bytes each.
All offsets here are word indices. Zero **values** at valid indices
such as Q(0) and Q(1) must remain intact.

[The layout experiment](gaps.py) moves functions in SDCC's assembly
output before assembly and linking. This keeps calls symbolic. The
script checks symbol placement, core size and all 199 reachable words
in the linked binary. It leaves the lookup instructions unchanged.

| Configuration | Core bytes | First page free | Max multiplier stack, general / ES |
|---|---:|---:|---:|
| Original padded | 14,769 | 92 | 101 / 50 |
| Relocate seven routines only (moved) | 14,536 | 325 | 101 / 50 |
| Relocate and shorten six helpers (short) | 14,355 | 506 | 101 / 50 |
| Compact table with identical short helpers (dense) | 14,369 | 492 | 167 / 116 |

The large gap holds qs, finishQS, flatten and scatter in 202 bytes.
Three smaller gaps hold copy, widthFor and zeroPairs. This recovers
233 bytes with identical direct multiplication timings across the
entire corpus. Rewriting number, isDigit, small, one, get and set
reduces those six routines from 181 to 105 bytes and lets them fit in
the smaller gaps. In total, **338 bytes come from relocation and 76
from shorter instructions**. That leaves 82 of the 420 gap bytes unused.

For a controlled comparison, dense keeps the same helper instructions
and branches together after the compact table. The 14-byte advantage
for short is specific to these builds. A compact implementation could
remove some jumps between adjacent fragments. The larger difference
is the 66 bytes of stack saved by avoiding the conversion buffer.

| Signed evaluator clocks | Padded with code in gaps (short) | Compact with same helpers (dense) |
|---|---:|---:|
| ES 15 × 14 | 100,256 | 101,286 |
| ES 28 × 28 | 193,150 | 192,481 |
| ES 50 × 50 | 421,232 | 413,270 |
| General 15 × 14 | 107,836 | 108,866 |
| General 28 × 28 | 213,256 | 212,587 |
| General 50 × 50 | 473,262 | 465,300 |

I would favor the gap layout when stack space matters. The compact
table still wins on long balanced products and is simpler to maintain.
The experimental packing step depends on SDCC 4.2 symbol names,
function boundaries and calling conventions. A release port should
keep explicit assembly sections and the post-link checks.

To reproduce after the original build, run these commands from plussix.
The last loop uses the linked-bank runner built by check_kernels.py.

```sh
python3 -B research/bcd/gaps.py
python3 research/bcd/bench.py --gaps
python3 research/bcd/home.py --gaps
python3 tests/check_kernels.py
for v in moved short dense; do
    cp build/kernels "build/bcd/$v/build/"
    (cd "build/bcd/$v" && python3 ../../../tests/check_math.py --linked)
done
```

Each additional build passed 21,869 direct calls, 3,031 general numeric
cases and the signed multiplication samples on OS 1.16 in TilEm.
These are research builds. The release and its build process are unchanged.

## Page-aligned lookup and module boundaries

The earlier gap layout mixed 209 bytes of multiplication helpers
(qs, finishQS, flatten, scatter and zeroPairs) with 129 bytes of other
code. Its hot row loop was outside the table. The new
[aligned experiment](aligned.py) places the multiplication module at
the start of the core, which already starts at $4400. No initial
alignment padding is needed.

The generated `build/multiply.inc` in each variant contains the table,
row kernel, packed-array entry point, product length and overflow check,
and ES payload adapters. It also contains the input conversion routine
for compact indexing. The build separately assembles and links that
module alone at $4400 and checks that its bytes match the application.
The entry point qs takes a packed destination, two little-endian packed
sources, and their nonzero decimal digit counts. It uses SDCC 4.2's
register ABI. The caller supplies space for the sum of the two rounded-up
pair counts. Sign, zero and unity handling and ES frame management stay
in the evaluator. The generated module depends on the specified load
address and calling convention.

### Why long products behave differently

In the original interleaved-word loop, packed indexing uses two extra
DAAs (8 clocks), an RL D (8) to capture the sum's hundreds digit and
an LD D,0 (7) to reset it for the difference. This adds 23 clocks
per pair product. Compact indexing pays once to convert each operand.
On a 50 × 50 digit example with all multiplier pairs nonzero, 625
pair products cost 14,375 extra clocks. Avoiding conversion and its
setup saves 6,413 clocks for that input, leaving a 7,962-clock deficit.
A zero multiplier pair skips a whole row.

Alignment alone would still require doubling a word index. Instead,
split each entry into low and high bytes, with the index in L. In
the packed build, LD H,$22 and RL H select $44 or $45 using the
decimal carry. The upper result byte is two pages higher, at $46 or
$47. The unsigned difference never exceeds 99. Compact indices 0–198
need just $44 and $45. Each lookup uses the same L for both bytes.

The packed module uses only multiplication code in three contiguous
holes. The other helpers live outside it.

| Address range | Contents |
|---|---|
| $449A–$44FF | qs and row initialization |
| $4599–$45FF | Product length check and ES input conversion |
| $469A–$46FF | Row and column loops and zeroPairs |
| $4799–$47BE | ES output conversion after the table |

The compact module puts indices and zeroPairs in $44C7–$44FF.
The packed loop saves 60 clocks per pair product with a 10-clock
setup jump per multiplication. The compact loop saves 61 per pair
product. The direct benchmark checks those differences for each
call against the matching interleaved version, including early exits.

| Measurement | Packed (planes) | Compact (linear) |
|---|---:|---:|
| Standalone module bytes | 959 | 838 |
| First-page bytes free | 370 | 491 |
| Maximum direct stack descent, general / ES | 101 / 50 | 167 / 116 |
| ES signed evaluator, 15 × 14 digits | 96,906 | 97,870 |
| ES signed evaluator, 28 × 28 digits | 181,400 | 180,525 |
| ES signed evaluator, 50 × 50 digits | 382,781 | 374,184 |
| General signed evaluator, 50 × 50 digits | 434,811 | 426,214 |

Each aligned variant passed 21,869 direct checks, 3,031 general
arithmetic checks and the signed OS 1.16 keypad samples. The two
layouts use identical shortened helpers outside the module. After
building the original variants and running gaps.py, reproduce with

```sh
python3 -B research/bcd/aligned.py
python3 research/bcd/bench.py --aligned
python3 research/bcd/home.py --aligned
python3 tests/check_kernels.py
for v in planes linear; do
    cp build/kernels "build/bcd/$v/build/"
    (cd "build/bcd/$v" && python3 ../../../tests/check_math.py --linked)
done
```

## Fewer saves and protected alternate registers

[fast.py](fast.py) builds four more self-contained modules. The primary
loop saves DE, HL and AF, then reuses DE for both table operands. BC
stays live. After adding the incoming carry to the low pair, increment
D on overflow and defer decimal correction to the final ADC and DAA.
The raw high pair is at most 98. If INC leaves a low nibble of A, the
second carry can only take it to B, so the final DAA still sees the
required correction. Compact indexing can step back one page with DEC H.
Packed indexing can select the high difference page directly with LD H,$46.

The shadow loop exchanges AF to park the incoming carry and uses EXX
to keep pointers and loop state separate from the lookup registers.
Even including DI and EI, this saves exactly 15 T-states per active
pair product over the corresponding primary loop. The benchmark checks
the delta on each call, including skipped rows and early returns.

Mean direct general-multiplier T-states, 32 deterministic samples per
balanced width, with separate single sparse and repeated-nine cases

| Digits | Packed old | Compact old | Packed primary | Compact primary | Packed shadow | Compact shadow |
|---|---:|---:|---:|---:|---:|---:|
| 14 × 14 | 20,165 | 21,190 | 18,359 | 19,288 | 17,631 | 18,559 |
| 20 × 20 | 37,385 | 37,878 | 33,664 | 33,957 | 32,164 | 32,457 |
| 28 × 28 | 68,417 | 67,595 | 61,204 | 59,994 | 58,297 | 57,087 |
| 50 × 50 | 206,864 | 198,435 | 183,857 | 174,192 | 174,587 | 164,923 |
| 50 nines squared | 208,187 | 199,590 | 184,486 | 174,639 | 175,111 | 165,264 |
| (10^49 + 1)² | 23,085 | 28,288 | 21,235 | 26,338 | 20,485 | 25,588 |

| Metric | mainb | mainc | shadowb | shadowc |
|---|---:|---:|---:|---:|
| Standalone bytes | 959 | 831 | 959 | 837 |
| First page free | 370 | 498 | 370 | 492 |
| Max direct stack bytes, general / ES | 99 / 48 | 165 / 114 | 93 / 42 | 159 / 108 |
| Signed ES 15 × 14, OS 1.16 | 94,826 | 95,678 | 93,986 | 94,838 |
| Signed ES 50 × 50, OS 1.16 | 359,456 | 349,609 | 350,081 | 339,273 |

Compact pays for converting both operands once, then saves 26 clocks per
active column. Its simpler two-page layout is attractive if the extra
66 bytes of stack are available. Sparse multipliers skip whole rows,
reducing the number of opportunities to recover the conversion cost.

### TI-OS interrupt contract

On the tested TI-83 Plus ROMs (1.16 and 1.19), $0038 jumps to $006A,
which executes EX AF,AF' and EXX before jumping back to $003A. The
return exchanges restore the interrupted primary registers. Alternate
registers can contain OS scratch values. [irq.py](irq.py) records the
alternate pairs at vector entry and compares them at the interrupted
PC after return. On both ROMs the guarded runs observed changes to
AF', BC' and HL' in aggregate. Never keep live values there across an IRQ.

Each guarded column starts with DI and ends with EXX, EI, DJNZ. The
EI delay covers DJNZ, leaving an interrupt opportunity before the next
DI. The longest path through DJNZ is 269 T-states packed or 243 compact,
about 45 or 41 microseconds at 6 MHz. In each guarded 50-digit test,
all 625 columns entered enabled and three interrupts returned to column
boundaries. Both the ES and forced general results matched. This is
emulator evidence for these paths only. **The shadow entry requires
interrupts enabled** since it executes EI unconditionally. Use the
primary loop for callers with unknown interrupt state.

After the aligned builds above, reproduce from the PlusSix directory

```sh
python3 -B research/bcd/fast.py
python3 -B research/bcd/bench.py --fast
python3 -B research/bcd/home.py --fast
python3 -B research/bcd/irq.py
PLUS_OS=119 python3 -B research/bcd/irq.py
sh research/bcd/linked.sh mainb mainc shadowb shadowc
```

The direct runners mask timer sources because they have no OS vector.
The signed keypad and interrupt runs leave the OS timers active.
Each new multiplier passed 21,869 direct and 3,031 linked evaluator checks.

## Division, Euclid and powers

[ops.py](ops.py) builds cumulative experiments with the original
multiplier so the timings isolate these changes. Run
`python3 -B research/bcd/ops.py` after `python3 tests/check_kernels.py`,
then `sh research/bcd/linked.sh both div`. Each column matched the
baseline on 81 expressions. The two power builds also passed 3,031
linked evaluator checks each.

| General evaluator T-states | Baseline | + Euclid | + powers | + short division |
|---|---:|---:|---:|---:|
| Core bytes | 13,359 | 13,390 | 13,474 | 13,541 |
| 9/7 | 97,280 | 88,985 | 89,039 | 86,297 |
| 355/113 | 121,136 | 114,629 | 114,683 | 109,599 |
| 832040/514229 | 319,439 | 182,824 | 182,878 | 176,872 |
| 2^99 | 258,440 | 258,250 | 218,743 | 218,743 |
| (2/3)^10 | 360,693 | 267,223 | 158,091 | 155,997 |
| (17/23)^12 | 1,244,668 | 813,293 | 291,936 | 286,036 |
| (2/3)^−9 | 314,205 | 242,055 | 146,735 | 146,823 |

* If the dividend has at most as many digits as the divisor, the
  quotient fits in one digit. Euclid can subtract in place and swap
  pointers, skipping quotient construction and the remainder copy.
  The Fibonacci example does this repeatedly. The final column applies
  the same bound to ordinary division, returning a one-digit quotient
  and a separate remainder. Its incremental benefit is smaller.
* The original power routine already uses binary exponentiation.
  Starting with the leading set bit eliminates the identity multiply.
  Every power of a reduced fraction is reduced, including powers of its
  reciprocal. Ordinary products and divisions still call reduce.
  Avoiding redundant GCDs also leaves more of the 255-step Euclid
  budget for later operations, so some formerly rejected expressions
  may now succeed. The budget limit itself is unchanged.

These are separate research images. The data favor the 31-byte Euclid
change and the additional 84-byte power change ahead of the 67-byte
general division shortcut.

## Seven-digit TI-OS products and cached calls

[The prototype](fp7.py) replaces only the multiplication backend in
isolated emulator builds. [Chunk preparation](fp7.h) converts each
operand once to normalized groups of seven decimal digits, least
significant group first. [The inner loop](fp7.asm) skips zero chunks,
loads two positive TI reals, calls [_FPMult](../../../bcall-reference/calls/40.md#s4084),
aligns OP1 by exponent and column parity, and adds its digits into the
packed result with ADC and DAA. Carry propagates past the partial product
as needed. The largest partial is 9,999,999² = 99,999,980,000,001, so
14 significant digits suffice. Accumulation stays in integer arithmetic.

The BCALL version uses RST $28 and selector $4084 on each partial.
The cached version calls [_FlashToRam](../../../bcall-reference/calls/50.md#s5017)
once per active multiplication to copy the descriptor at $1B:$4084 to
the stack. On the tested TI-83 Plus images it points into fixed page zero.
The prototype checks the page and address range before calling via JP (HL),
with ordinary BCALL as the fallback for a banked target. This assumes the
descriptor layout on these ROMs. A raw address is insufficient for a
banked target. No cached pointer survives the multiplication. Neither
prototype is intended for installation or for arbitrary OS versions.

### Direct general multiplier, mean T-states

The first four rows each average 32 deterministic products. The last
two are individual squares. The final column measures only the time
from entry into the cached ROM target to the instruction after return,
already included in the cached total. Direct timing masks timer sources.

| Digits | Compact BCD | BCALL | Cached | ROM alone |
|---|---:|---:|---:|---:|
| 7 × 7 | 9,245 | 25,602 | 27,469 | 14,182 |
| 14 × 14 | 19,288 | 78,087 | 77,419 | 54,763 |
| 28 × 28 | 59,994 | 282,811 | 272,003 | 221,619 |
| 50 × 50 | 174,192 | 986,507 | 935,139 | 797,111 |
| 50 nines squared | 174,639 | 1,618,258 | 1,566,890 | 1,423,598 |
| (10^49 + 1)² | 26,338 | 63,800 | 63,132 | 7,420 |

Resolution costs 2,712 clocks and each cached call saves 845 clocks
including the pointer loads and indirect call. Four nonzero partials
recover the setup cost. The harness checks this equation for every
product, including skipped rows and early returns. Even eliminating
all setup, alignment and accumulation would leave the ROM alone taking
4.58 times the compact loop's entire time at 50 × 50 random digits.
Sparse inputs can have very cheap ROM products but still pay conversion
and accumulation costs.

### Signed Home evaluator with interrupts enabled

| ES input or resource | Compact BCD | BCALL | Cached |
|---|---:|---:|---:|
| 9,999,999² | 60,239 | 86,968 | 88,835 |
| 123456789012345 × 98765432109876 | 96,022 | 207,595 | 205,237 |
| 50 × 50 dense digits | 350,753 | 1,171,484 | 1,119,155 |
| Core bytes | 14,621 | 14,799 | 14,852 |
| First page free | 240 | 62 | 9 |
| Direct peak stack bytes, general / ES | 165 / 114 | 222 / 171 | 224 / 173 |

Both ROMs gave identical timings. Each variant passed 21,869 direct
cases per ROM. The [probe](fp7_probe.h) checked all 52,216 nonzero
partial products per floating-point variant per ROM against host integer
multiplication. Direct tests seed RAM with the reference closed-editor
snapshot. Signed tests boot the selected ROM from reset and check both
the full decimal text and the rounded native answer on the ES and forced
general paths. These tests do not establish preservation of every OS
scratch register. The release continues to use compact BCD.

Run these commands from PlusSix after the normal build. Run sequentially
because the two ROMs reuse local scratch files.

```sh
python3 -B research/bcd/fp7.py --build
python3 -B research/bcd/bench.py --fp7
PLUS_OS=119 python3 -B research/bcd/bench.py --fp7
python3 -B research/bcd/fp7.py --home
PLUS_OS=119 python3 -B research/bcd/fp7.py --home
```
