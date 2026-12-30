# Worked BCALL analyses

[Reference](README.md) · TI-83 Plus, OS 1.16, boot 1.00

CPU addresses below are in hexadecimal. Register and memory observations come from TilEm runs through the real dispatcher. Each linked record gives the source candidates and entry point. The [test cases](tools/probes.py) preserve the inputs and assertions.

<a id="division"></a>
## Integer division

[`$400F` DivHLBy10](calls/40.md#s400F) · [`$4012` DivHLByA](calls/40.md#s4012)

**Use an unsigned divisor from 1 through 128 for a correct result across all 16-bit dividends.** HL receives the quotient, A the remainder. BC is saved and restored. F changes. The constant-divisor entry at `00:01AD` loads 10 into A and falls into the general entry at `00:01AF`.

The ROM copies the divisor to C, clears A and runs 16 iterations with B as counter. Each pass shifts the next dividend bit out of HL and into the partial remainder in A. A comparison at `$01B6` decides whether to subtract C and set the new low quotient bit in L. The shift left ensures that incrementing L cannot carry into H.

For divisor *d*, the largest next partial remainder is 2(*d* − 1) + 1. That fits in eight bits for *d* ≤ 128. For larger divisors, RLA can shift a ninth bit into carry, then CP C overwrites carry before the routine uses it. With dividend 256 and any divisor 129–255 the last shift doubles 128 to zero. The correct quotient is 1. The ROM returns HL=0 and A=0.

| HL on entry | A on entry | HL on exit | A on exit | Observation |
|---:|---:|---:|---:|---|
| 1234 | 7 | 176 | 2 | Ordinary case |
| 256 | 128 | 2 | 0 | Safe boundary |
| 256 | 129 | 0 | 0 | Expected 1 and 127 |
| 4660 | 0 | 65535 | 52 | No divide-by-zero trap here |

The test sweeps all 255 nonzero divisors at HL=256. The general bound follows from the loop, not exhaustive input enumeration. [TI SDK p. 194](https://archive.org/download/83psdk/83psysroutines.pdf#page=194) omits the restriction. [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:4012) warns of overflow. The assembly narrows the failing range.

<a id="complex"></a>
## Complex floating-point stack pushes

[`$43CC` PushMCplxO1](calls/43.md#s43CC) · [`$43CF` PushMCplx](calls/43.md#s43CF) · [`$43C6` PushMCplxO3](calls/43.md#s43C6)

The first instruction at `00:2295` sets HL to `$8478` (OP1). The next instruction at `00:2298` is the independent HL entry. This explains the three-byte discrepancy between the June and September TI includes. Calling the HL variant with an uninitialized HL reads the wrong source.

The shared path saves HL, checks for 18 free bytes via `$2427`, then loads DE from FPS at `$9824`. The helper at `$11EF` executes nine LDI instructions. Two increments skip the source guard bytes before the second nine-byte copy. The code stores the advanced DE in FPS. With FPS initially `$A200`, real 2 and imaginary 3 land at `$A200` and `$A209`. FPS becomes `$A212`. The tests use nonzero padding to catch an incorrect nine-byte source stride. The insufficient-memory path needs its own fixture.

<a id="keyboard"></a>
## Scan codes and key codes

[`$4018` GetCSC](calls/40.md#s4018) · [`$4972` GetKey](calls/49.md#s4972) · [`$500B` GetKeyRetOff](calls/50.md#s500B)

At `00:038C`, GetCSC loads HL with `$843F`, disables interrupts, reads the byte into A, writes zero, clears bit 3 at IY+0 and executes EI before returning. **An initially disabled interrupt state is not preserved.** HL points at the scan byte on exit. The watchpoint log shows the read and write at `$843F` followed by a read and write at `$89F0` when IY has its standard value.

GetKey reaches this same reader at `06:49D8` after checking hook state. Both higher-level entries consumed queued scan code `$09` and returned key code `$05` in A. This covers one queued key. It does not establish wait timing, modifier handling, link activity or the OFF path.

<a id="text"></a>
## Large-font string output

[`$450A` PutS](calls/45.md#s450A)

At `01:5795`, the routine saves BC and AF, then caches winBtm from `$97A6` in B. It reads the byte at HL and increments HL **before** testing for zero. A terminator exits with carry set. For a nonzero byte it calls `01:56A8`, compares curRow at `$844B` with B, and continues only while the row is below the limit. The epilogue restores A and BC while retaining the new flags.

Starting at row 0 and column 0 with winBtm=8, an empty string advances HL by one. Hello followed by NUL advances it by six and leaves column 5. At row 7 and column 15 the same string advances HL by one with carry clear. A caller resuming after this boundary should use the returned HL. These tests check cursor state and pointer movement, not pixel accuracy.

<a id="errors"></a>
## Error transfers and the saved stack

[`$4000` JErrorNo](calls/40.md#s4000) · [`$44D7` JError](calls/44.md#s44D7) · [`$4495` ErrOverflow](calls/44.md#s4495)

JError stores A in errNo at `$86DD` before entering JErrorNo. The latter uses the existing byte. Twenty-two fixed-error selectors from `$4495` through `$44D4` supply their own codes. They converge on the same recovery path. At `00:25ED` SP is replaced by errSP from `$86DE`. The following words are consumed from that saved frame.

| Byte offset | Use | Test value |
|---:|---|---|
| 0 | Offset added to OPBase to restore OPS | 6 |
| 2 | Offset added to fpBase to restore FPS | 9 |
| 4 | Previous errSP | `$AAAA` |
| 6 | Saved AF, with A used to restore port 6 | `$01FF` |
| 8 | Handler PC | `$9D99` |

The synthetic frame starts at `$FC00`. Each test requires SP=`$FC0A`, bank 1, and transfer to `$9D99` instead of the ordinary return at `$9D98`. It also checks errNo, A, previous errSP, OPS and FPS. The frame is a test fixture. It does not describe all state required by an application error handler.

<a id="width"></a>
## Small font width on the no-hook path

[$4786 SFont_Len](calls/47.md#s4786) · [$4783 Load_SFont](calls/47.md#s4783)

TI specifies the accumulator as the width result. With the two hook tests at `03:4D99` and `03:4DA7` falling through to the default lookup, `03:4DB5` loads DE with $4E74, adds it to HL and reads **B** from the resulting address. The RET at `03:4DBA` leaves A alone. The input HL is eight times the character code.

| Character | Input HL | Final HL | Final B | Final A |
|---|---|---|---:|---|
| Space | $0100 | $4F74 | 1 | $3A |
| 1 | $0188 | $4FFC | 4 | $3A |
| A | $0208 | $507C | 4 | $3A |
| i | $0348 | $51BC | 2 | $3A |

Each width agrees with byte zero of the eight-byte record returned at $8462 by the corresponding Load_SFont test. Hooks may intercept this path.

<a id="clip"></a>
## Graph clipping and world coordinates

[$47EC CheckTOP](calls/47.md#s47EC) enters at `04:4343`. It obtains Y at FPS−9 and X at FPS−18, then falls through to [$47EF CheckXY](calls/47.md#s47EF) at `04:434D`. That entry accepts DE pointing at X and HL pointing at Y. Both call the same comparison helper twice. Shifting the X result left twice before the Y comparison explains the bit ordering.

| A mask | Condition |
|---|---|
| $08 | X below Xmin |
| $04 | X above Xmax |
| $02 | Y below Ymin |
| $01 | Y above Ymax |

[The fixtures](tools/window.py) compare all 25 pairs across below, minimum, interior, maximum and above for X and Y. With X in [−20,74] and Y in [−10,52], (−21,53) yields $09 and (74,52) yields zero. The graph coordinates in this unit-scale window have X pixel 0 at Xmin and Y pixel 1 at Ymin. The LCD bitmap instead counts rows downward from the top.

<a id="wire"></a>
## Receiving the first bit

[$4F03](calls/4F.md#s4F03) starts a byte by sampling the link lines. [$4F00](calls/4F.md#s4F00) enters the same receiver after that sample. At `1C:43E6` it loads B with 8 and calls `1C:44AD`, where CP 2 classifies A. For a low first bit the expected line state is 2. For a high first bit it is 1.

Using the virtual cable, feeding $A5 with an unrelated A=$73 produced $A4. Setting A=1 returned $A5 in both A and C. The tests cover $00, $01, $5A, $81, $A5 and $FF. The complete byte receiver succeeds without a caller-supplied first sample. The alternative hardware-assist branch is outside the TI-83 Plus baseline.

<a id="cdf"></a>
## Normal distribution precision

[$467B FourExec](calls/46.md#s467B) with A=$DE, lower bound −1, upper bound 1, mean 0 and standard deviation 1 returned 0.68268948087374. The reference value erf(1/√2) is 0.6826894921370859. The difference is about −1.13×10⁻⁸. This particular check uses relative tolerance 2×10⁻⁸. It also checks that the three earlier arguments are removed from the floating-point stack. A single interval cannot establish a general error bound.

<a id="compare-names"></a>
## Comparing names in reverse

[`$4A4A` CmpSyms](calls/4A.md#s4A4A) · [`07:5231`](rom.md#p075231)

Point HL and DE at the **last** bytes of two strings and put the length in B. For equal-length strings of 1–255 bytes, compare the returned C with the original length to test equality. Both pointers finish one byte before the respective starts. B finishes at zero.

The SDK's description of C as the number of matching characters needs qualification. The routine clears carry once, then subtracts (HL) and the incoming borrow from (DE) at `$5235`. It increments C for a zero result. INC C changes Z but preserves carry. Neither the pointer decrements nor DJNZ clears that borrow.

The [three-byte tests](tools/variables.py) put ABC at `$A000` and the other string at `$A100`. ABC against ABD yields C=2. ABC against ABB yields **C=0**, with carry set. The first comparison borrows, so each subsequent equal pair produces $FF. ABC against ABC gives C=3. The equality idiom still works because the first unequal pair must miss before any borrow can distort a later comparison.

<a id="receiving-a-list"></a>
## Receiving a list

[`$4F1E`](calls/4F.md#s4F1E) converts records in place. The test allocates 90 payload bytes with a live VAT entry, sets the count to nine and supplies nine ten-byte values with exponent bytes `00 FC`. It checks every output byte against TI reals 1 through 9, the retained count and all three allocation boundaries at `$9820–$9825`. Each boundary moves down nine bytes. This establishes compaction for this input. Negative, exceptional and out-of-range encodings remain separate questions.

<a id="indirect-sort"></a>
## Sorting observations without moving the source list

[`$47CB`](calls/47.md#s47CB) sorts **indices**. DE and HL are the inclusive bounds in the index array, with the first word at offset 0. The word at `$84D9` points to this array. Each word is a one-based element number in the list pointed to by `$84D3`.

The shared reader [`$47C8`](calls/47.md#s47C8) starts at [`03:69DA`](rom.md#p0369DA). It doubles BC, adds the base and loads the selected word into HL. [`$42E2`](calls/42.md#s42E2) calls it via the gate at $3E89, then calls [`$4633`](calls/46.md#s4633) through $3E8F. That second routine converts HL to an element address and loads OP1. The sort also fetches an operand into OP2 for comparisons.

With list [2,4,1] and bounds 0…2, three different permutations all ended as [3,1,2]. The [tests](tools/collections83.py) compare the entire original list and index array, and separately exercise each indirect read. For an unweighted three-element list, [`$4BA9`](calls/4B.md#s4BA9) also produced a sorted index array and five values on the FP stack in the order minimum, maximum, median, first quartile and third quartile.

<a id="tags"></a>
## Tagged fields in the boot bank

The [tests](tools/bootfields.py) supply two consecutive fields in RAM with byte sequence `12 21 01 12 32 03 04 FF`. The first tag is $1220, with one data byte. The second is $1230, with two. DE supplies the tag, with the low nibble clear. The two scan routines share an entry convention but have different outputs.

| Search for $1230 starting at $A000 | HL | Other result |
|---|---|---|
| [`$80B4`](calls/80.md#s80B4) | $A003 | Z set, header address |
| [`$8030`](calls/80.md#s8030) | $A005 | Z set, BC=2, data address |

Both reached the terminator with Z clear when asked for $1240. A change in the first tag byte can end a group. These tests do not establish an unrestricted search across groups.

[`$805A`](calls/80.md#s805A) reads the second tag byte. For low nibbles 0–12 the nibble gives the size. D and E request one and two additional bytes respectively. F advances past four additional bytes, but the tested descriptor `5F 12 34 56 78` returned **BC=$1250**. The code at $4D21 reads only $12 into B and leaves the tag bits $50 in C. Do not interpret BC as a four-byte length on this path.

## Mean and sample variance

The stack effect alone does not distinguish the two routines. With the real list ABC, set the data pointer at $84D3, zero the frequency pointer at $84D5 and pass three elements. [The mean helper](calls/46.md#s4666) iterates backwards, decrementing the word at $84AF. [The variance entry](calls/4B.md#s4BA6) copies the frequency pointer to $84DB, then calls that same mean implementation through the fixed gate at $39BB. The next pass accumulates squared deviations. Both tests check OP1 and restoration of FPS.

| ABC | Mean | Sample variance |
|---|---:|---:|
| 1, 2, 3 | 2 | 1 |
| 2, 4, 6 | 4 | 4 |
| 4, 1, 3 | 8/3 | 7/3 |

Doubling each value distinguishes variance from standard deviation. The last example checks order independence against Python’s statistics library. The [fixtures](tools/variables.py) also compare the separate standard deviations stored by $4BA3.

## Two financial operations in the binary evaluator

[Selector $507A](calls/50.md#s507A) reads the rate r from the top real on FPS and the number of compounding periods n from OP1. Both rates are percentages. With A=$D3 the observed result is 100n × ((1 + r/100)^(1/n) − 1). With A=$D4 it is 100 × ((1 + r/(100n))^n − 1). The [numeric tests](tools/numeric.py) use log1p and expm1 for independent reference values. For r=4 and n=2 the first operation returns approximately 3.96078054 and the second returns 4.04. Both paths consume nine bytes from FPS. The tests cover one, two, four and twelve periods.

## Graph database round trip

[Store](calls/47.md#s47CE) takes the name in OP1, calls a sizing routine and reloads OP1 from OP4 at 03:6B21. Supplying the new-object marker in OP1 alone is insufficient. The test supplies $FF, $61, $01 in both operands, then checks the type-8 VAT entry and the 108-byte database length. [Recall](calls/47.md#s47D1) reads the database through the pointer at $84DD. After both Xmin copies were changed to −20, the active copy at $8F50 returned to −10 and the user copy at $8E7E remained −20. The fixture checks the remaining active range and scale fields as well.

## Differentiation and polar coordinates

The [parser fixtures](tools/calculus.py) allocate a tokenized Y₁, evaluate it via [$4A95](calls/4A.md#s4A95) and pause at the physical destination of an inner operation. This preserves the OS temporary expression and variable table. Each replay installs a fresh dispatcher frame. The same method checks bounded and unbounded solve, four- and five-argument integration and minimization.

[$4FFC](calls/4F.md#s4FFC) at [02:69C1](rom.md#p0269C1) recalls the named variable, sets A to $25 and calls [02:5FD9](rom.md#p025FD9) directly. Using the expression from nDeriv(X²,X,3) and independently assigning X = 0, 1, 2 and 3 gives OP1 = 0, 2, 4 and 6. FPS moves from $9E2C to $9E23. Changing X distinguishes the recalled point from the constant 3 in the original input.

[$4FFF](calls/4F.md#s4FFF) at [02:69D1](rom.md#p0269D1) calls 02:69B3, whose setup branches from 02:69B9 to the preceding derivative routine with θ selected. With θ² as the expression, let d = 2θ. In radians the tests check both components independently.

| Register | Result | θ = 1 and R = 2 |
|---|---|---|
| OP1 | dy/dθ = d sin θ + R cos θ | 2.76354658135 |
| OP2 | dx/dθ = d cos θ − R sin θ | −0.60233735788 |

At θ = 0 and R = 2 the result is (2, 0). Holding θ = 1 and changing R from 2 to 7 isolates the stored radius contribution. These calls use real arguments and do not establish precision or behavior near discontinuities.

<a id="parser-source"></a>
## The parser source descriptor

[$4AA7](calls/4A.md#s4AA7) saves nine bytes starting at [$9652](ram.md#m9652) on the floating-point stack and saves the cursor offset on the operator stack. [$4AA4](calls/4A.md#s4AA4) restores the Y₁ descriptor and reconstructs the cursor from a saved offset. The test sets that offset to 1 and checks the first token at $9DC1 and the cursor at $9DC2. [$4AA1](calls/4A.md#s4AA1) clears all nine name bytes. These observations identify the surrounding structure.

| RAM | Observed use |
|---|---|
| $9652–$965A | Type byte followed by the source name |
| $965B–$965C | First token address |
| $965D–$965E | Current parser position, which can be outside the token range |
| $965F–$9660 | Last token address for the Y₁ fixture |

[$4C57](calls/4C.md#s4C57) and [$4C5A](calls/4C.md#s4C5A) share a store at 1B:7049, between PUSH AF and POP AF. The former writes zero, the latter writes 6. TI's include assigns 5 and 6 to ProgObj and ProtProgObj. At 18:7039 the ROM loads $9652, masks the low nibble and jumps to 00:182A, where 5 and 6 both take equality returns. The check at 07:6CE7 specifically compares the low nibble against 6. The descriptor interpretation is inferred. Setting this byte alone does not convert a stored program.

<a id="tangent-tests"></a>
## How two tangent entries select a point

With Y₁=X−2 and X=3, the slope is 1. At [04:7C14](rom.md#p047C14) the caller supplies the equation name on the floating-point stack and the vertical coordinate in OP1. The [TI SDK entry for TanLnF](https://archive.org/download/83psdk/83psysroutines.pdf#page=175) describes those inputs. The tests check one byte of graph RAM and the terminal X and Y variables.

| Entry | Input vertical coordinate | Row at column 73 | Final (X,Y) |
|---|---|---|---|
| [$48BB](calls/48.md#s48BB) | OP1 = 1 | 20 | (10,8) |
| [$48BB](calls/48.md#s48BB) | OP1 = 4 | 11 | (10,11) |
| [$4BFA](calls/4B.md#s4BFA) | Y = 2 with OP1 initially 1 | 17 | (10,9) |

The third run selects equation 1 through $8D1B. The ROM executes 04:7C11 and continues directly at 04:7C14. Using Y=2 separates the stored point from the point on the curve. This linear example establishes how the vertical coordinate is selected. A curved example would be needed to establish how the slope varies.

<a id="archive-q"></a>
## Moving a real between RAM and the archive

[$4FD8](calls/4F.md#s4FD8) sets bit 0 of $8A14 at [07:66F0](rom.md#p0766F0) and continues at [$50B9](calls/50.md#s50B9). Starting directly at 07:66F4 with the bit clear leaves it clear. Both entries stored Q=7 and retrieved it. The two direct calls below also have their own tests with the VAT and data pointers supplied by the caller.

| VAT page before lookup | Native call | Destination | Checked result |
|---|---|---|---|
| 0 | 07:671A | [07:65B6 · $4FDB](rom.md#p0765B6) | VAT now records page $0C, address $4001. FPS falls from $9DFE to $9DF5. |
| $0C | 07:6712 | [07:6695 · $4FDE](rom.md#p076695) | VAT now records page 0, address $9DB7. FPS returns to $9DFE. Q still equals 7. |

The [test harness](tools/trace.c) compares the full emulated Flash image. The store creates a 22-byte prefix at offset $30000 with a page marker, record status, size, name and data. Recall changes the status byte at $30001 from $FC to $F0. The other 21 bytes remain in place. No source ROM bytes are written to disk.
