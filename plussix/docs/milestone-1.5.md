# PlusSix 1.5 · Packed decimal numbers on the TI-83 Plus

**Decision.** Use nine-byte records inside a private expression stack
frame. Bit 5 is available by our own convention only while the frame is
ours. TI-OS already uses it. The division operator gets an entire record
with its own type tag. There is no need for a floating-point NaN.

The signed [PlusSix app](../src/plussix.asm) selects this prototype for a
pair of signed integer literals joined by +, −, × or ÷. It still uses the
[general evaluator](../src/arithmetic.c) for compound expressions. The OS gets
a regular nine-byte real in Ans. This experiment does not extend the
OS variable format or add a private copy of Ans.

PlusSix keeps ordinary infix entry and right-aligned answers on Home.
The following RPN interface and keystrokes describe Cabamap alone.

## Cabamap

I inspected Michael Vincent's [Cabamap 1.02 release](https://www.ticalc.org/archives/files/fileinfo/323/32326.html),
including its nested source ZIP, and ran the supplied one-page 8xk
on a separate clean TilEm image. The external ZIP's SHA-256 is
`c8c4412a14ffb0d8c06c56497bcbc08fba3ff2a037eb2025eb00d8b1e910e06e`.
No Cabamap source, binary, or signing material is included in PlusSix.

| Files in cabamap_source.zip | Findings |
|---|---|
| cabamap.asm, equates.inc | Invalidates statistics storage and requests almost all free RAM as a temporary string, leaving 50 bytes. Uses appBackUpScreen for state. |
| interface.asm, equates.inc | A separate RPN stack holds up to 50 two-byte pointers starting at statVars. The UI reads the pointers to display up to five entries. |
| add.asm, sub.asm | Numbers start with a little-endian payload byte count, with bit 15 carrying the sign. High decimal pairs come first. Addition walks backward with ADC and DAA. |
| mul.asm | Multiplies pairs of digits using a table of quarter squares, then accumulates in packed decimal. |
| div.asm | Repeated subtraction forms quotient digits. Restores the overshoot and retains the remainder. |
| export.asm | Offers export as a string in Ans, which preserves digits but changes the native type. |

[The independent check](../research/cabamap.py) presses keys and reads the
first stack pointer from $8A3A. It compares the complete pointed-to
object against Python integer arithmetic, including the leading zero
nibble for odd digit counts. The LCD alone shows only part of a big
number. These are actual measurements on OS 1.16.

| RPN input | Pointer | Header | Verified payload |
|---|---|---|---|
| 2 ENTER 3 − | $FCB1 | 01 80 | 01, giving −1 |
| 2 ENTER 64 ^ | $FCA8 | 0A 00 | 18 44 67 44 07 37 09 55 16 16 |
| 2 ENTER 1024 ^ | $FC17 | 9B 00 | All 155 packed bytes, 309 digits |

The archive's timing file describes an older version on a Silver Edition.
Those stopwatch figures are not PlusSix benchmarks. Cabamap's approach
is space efficient for large individual integers. Its reservation and
reuse of statistics RAM would disrupt an application running briefly in
the middle of Home. PlusSix uses the OS stack for the duration of one
callback. Its private cells cost nine bytes for every 14 decimal digits,
plus padding and working space.

## What bit 5 means on OS 1.16

[bit5.py](../research/bit5.py) executes 90 BCALLs on isolated TilEm states.
The arithmetic and copy cases use all eight combinations of the three
high bits with low type bits zero. The test numbers are ±2 and +3.
The table distinguishes the data byte from the VAT entry's type byte.

| Path | Measured behavior |
|---|---|
| $40FF CkOP1Real | Accepted all eight. Code at 00:10A3 masks with $1F. |
| $412F OP1ToOP2, $43BA PushRealO1 | Preserved all nine value bytes. |
| $408D InvOP1S | Toggled bit 7 only. |
| $4072 FPAdd, $4084 FPMult | Correct arithmetic for the tested values. Both discarded bits 5 and 6. |
| $4ABF / $4AD7 Ans, $4AD1 / $4AE0 X | Stored all three high bits. Recall preserved bit 5 and sign but cleared bit 6. |
| $4FD8 Arc_Unarc | Tagged Q = 7 survived archive and unarchive. The recorder compared the full 22-byte Flash record, VAT location and nine restored bytes in two isolated passes. |
| $4B8B EqSelUnsel | Carry selects or clears bit 5 in the Y1 VAT entry. This is a different byte from the value. |
| $4A98 PlotPars | Y1 = 2+3 returned 00 80 50 followed by six zeros. Y1 = 1/0 returned 20 followed by eight zeros. |
| $47E9 ProcessSlot | An otherwise identical slot containing +2 took the normal Z path with tag 00 and the early NZ return with tag 20. |

The strongest evidence comes from the [plot parser](../../bcall-reference/calls/4A.md#s4A98).
At 18:58D2 the ROM loads HL with $8478 (OP1), then clears bit 5 at
18:58D5. A separate path at 18:58F8 loads the same address and sets
bit 5 at 18:58FB. [ProcessSlot](../../bcall-reference/calls/47.md#s47E9)
tests bit 5 at 04:4329 and returns immediately if set. Another path
sets it at 04:433F. The bit marks a non-plottable result on the
tested error path. This alone rules out relying on it as a universal
continuation flag. The findings are path-specific, not an exhaustive
classification of every bit-5 instruction or every OS version.

## Frame and arithmetic

The OS [expression stack boundary](../../bcall-reference/calls/42.md#s4294)
at $9302 is a pointer into the floating-point stack. It does not provide
another pool of memory. Ordinary TI-OS evaluation of 2/3+1/7 on our clean
image left ES at zero while FPS and OPS moved. PlusSix makes its own
frame after evaluation and restores the previous ES, even if nonzero.

1. [frameSize](../src/limbs.h) recognizes the token grammar before reservation.
   For L bytes, use N = floor(L/14) + 1 cells per operand. This gives
   space for the sum or product, including a carry. The largest input
   is 128 bytes. A 512-byte margin is checked separately with MemChk.
2. Reserve 810 + 9 × (6N + 1) bytes via $43A8 AllocFPS1.
   The 810-byte prefix includes the input, output rows, conversion scratch,
   and one unpacked rational for the existing renderer. A compile-time
   offset check protects this boundary. Four scratch chains precede two
   padded operand chains and one operator. OPS stays untouched.
3. Save ES and invoke $4294 to set ES to FPS. The top record is at
   ES−9. Retrieve it via [$46B4 CpyTo1EST](../../bcall-reference/calls/46.md#s46B4),
   check the tag and take its token. Clear the borrowed OP1 immediately.
   No numeric BCALL interprets the private record as a TI float.
4. [limbs.h](../src/limbs.h) uses sign and magnitude. Byte 0 carries sign on
   the first cell and $20 when a higher cell follows. Byte 1 is the
   zero-based block index. Bytes 2–8 are 14 packed digits, most
   significant pair first. Chains start with the least significant
   block. The known frame width bounds traversal and continuation flags
   are checked on unpack. Padding can make a high cell zero.
5. $41FE ADD14D and $4204 SUB14D take HL and DE at the low ends of
   the packed fields, writing to DE's operand. Carry or borrow crosses
   records explicitly. $41E9 SHL14 inserts a digit and returns the
   displaced digit. Multiplication uses decimal shifts and repeated
   additions. Division reduces by Euclid with decimal long division.
   Quotient accumulation is skipped during remainder-only steps.
   The reduced fraction uses the existing decimal conversion for Ans.
6. Restore ES before rendering. On either handled or declined input,
   release the actual reservation with $43A2 and restore OP1. Only a
   standard rounded BCD real crosses StoAns. If the exact result is
   too wide, the original TI result remains available.

Actual 1/3 frame observed at entry to 00:296C, low to high addresses:

```text
ES−27   00 00 00 00 00 00 00 00 01   numerator
ES−18   00 00 00 00 00 00 00 00 03   denominator
ES− 9   1F 83 00 00 00 00 00 00 00   operator, tDiv
```

The three records are 27 bytes. The complete reservation is 873 bytes,
including scratch and formatting. The $1F tag is private. $83 is the
ordinary division token in this context. The unrelated $83 hook marker
has a different role at the callback entry.

## Memory accounting

There are three representations of `1/3` during this callback. TI-OS
already has the three infix tokens `31 83 33` in its temporary program
`#` (hex, excluding its length word). PlusSix copies them into its input
buffer. The three private evaluation records above take 27 bytes.
The display uses the native input line and draws only the answer.

| Reserved area for `1/3` | Bytes |
|---|---:|
| Mode, length and 128-byte token buffer | 130 |
| Row count and seven output rows | 120 |
| Store flag and TI real for Ans | 10 |
| General parser fields skipped by the packed path | 35 |
| Unpacked quotient and remainder for conversion | 202 |
| Formatting and rounding buffer with position | 107 |
| Unpacked rational with two 100-digit magnitudes | 205 |
| Padding to a nine-byte boundary | 1 |
| Four packed scratch cells | 36 |
| Two packed operands and a tagged operator | 27 |
| **Temporary FPS reservation** | **873** |

The first eight rows are the 810-byte prefix. The separate 512-byte
free-space check is a margin. Neither the OS input nor the CPU call
stack is included in the FPS total. All 873 bytes are released before
the hook returns.

**Recommended next change.** Keep TI tokens for editing and recall.
Read the current token stream before any OS call that could move it,
or reacquire it afterwards. Pack only live operands. Keep the operator
in the parser when the OS stack copy operation is unnecessary. Render
from packed digits and round directly from packed remainders, reusing
dead cells. This would remove the need to expand into the general
evaluator's fixed buffers. A separate saved program would duplicate
the input and would still need arithmetic scratch space. Measure peak
FPS and CPU stack use separately before setting a new memory target.

## TilEm comparison

[The benchmark](../tests/stack_cases.py) uses the same signed page and key
sequence twice. The control forces the planner's return to 4,104 bytes
in the emulator, selecting the general evaluator. Both paths must emit
identical native real bytes. The recorder counts emulated clock ticks
from each evaluator's entry through the common return point. This
includes ES restoration in the new path, excludes setup and drawing,
and can include interrupts. Single-run figures are illustrative.

| Expression | ES bytes | ES ticks | General ticks |
|---|---:|---:|---:|
| 2+3 | 873 | 41,369 | 37,916 |
| 1/3 | 873 | 215,406 | 197,526 |
| 100/15 | 873 | 518,461 | 368,076 |
| (10²⁸−1) + 1 | 981 | 101,145 | 213,007 |
| 10²⁸ − 1 | 981 | 110,915 | 218,171 |
| 123456789012345 × 98765432109876 | 981 | 650,942 | 386,617 |
| 100000000000000000001 / 100000000000001 | 981 | 3,827,026 | 2,694,156 |

The powers in the carry and borrow rows denote fully typed integer
literals. The prototype saves 79% of reserved space for small pairs
and roughly halves evaluator time for these long carries and borrows.
It is slower on the other samples. Repeated BCALLs and shifts are
particularly expensive in long division. The slowest division in the 124-case corpus
took about 11.3 million ticks, roughly 1.9 s at 6 MHz. The separate
oversized fraction fallback took 20.3 million ticks before declining.
There is no cancel key inside the arithmetic loop. Keep the general
evaluator for compound input. The next optimization worth measuring
is direct packed-byte multiplication and division inside one bank,
along with a smaller streaming conversion buffer.

## Reproduction

Run `make -B test` as described in the [README](../README.md). For the
optional Cabamap comparison, place the pinned release ZIP under
`build/cabamap.zip` and run `make cabamap`. The archive is read locally
and never run on the host. Only its calculator binary runs in TilEm.

The keypad corpus checks the whole RPN input at the OS copy routine,
the actual arithmetic routine visits, displayed rows and the rounded
value prepared for Ans. It includes 124 seeded and boundary cases,
both signs, zero, carry and borrow up to 98 digits, common factors,
and long products. Separate tests cover a nonzero saved ES, both sides
of the minimum free-space threshold, the 128/129-byte input boundary
and a declined 108-character fraction followed by a fresh calculation.
The C arithmetic oracle tests the general engine. The new kernel runs
on the emulated Z80. Logs are generated under `build/`.
