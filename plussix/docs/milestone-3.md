# Milestone 3 · Algebra on native Home

Type a normal, flat expression. ENTER simplifies expressions involving
unassigned letters and supported radicals. For each **MATH** example below, [choose the function first](milestone-3.75.md),
type the listed arguments, close the parenthesis and press ENTER.

![Store X²+1 in A and compute A+1](images/alg-binding.png)
![Square a binomial with a radical](images/alg-surd-expand.png)

## Try these on a fresh calculator

Use **2nd x²** for the square-root token. That key includes the opening
parenthesis. Use **2nd (−)** for Ans. Use the calculator's negation key
for a negative operand.

| Input | Finish with | Result |
|---|---|---|
| `(A+X)²` | ENTER | A²+2AX+X² |
| `X/2+X/3` | ENTER | 5X/6 |
| `√(8)+√(18)` | ENTER | 5√2 |
| `1/(1+√(2))` | ENTER | −1+√2 |
| `(√(2)+√(3))²` | ENTER | 5+2√6 |
| `√(3+2√(2))` | ENTER | 1+√2 |
| `(X+√(2))²` | MATH → ALG 1 | X²+2X√2+2 |
| `X²−2` | MATH → ALG 2 | (X−√2)(X+√2) |
| `√(2)X−3` | MATH → ALG 3 | X=3√2/2 |
| `X²−2,X−√(2)` | MATH → ALG 4 | X+√2 with remainder zero |
| `X²+1,√(2)` | MATH → ALG 5 | 3 |
| `AX,A,√(8)` | MATH → ALG 5 | 2X√2 |

Value takes an expression, an optional letter and a replacement
expression. The default letter is X. It substitutes a polynomial value
during evaluation, so replacing X with Y+1 in X² squares the entire sum.
Use the menu to work formally in X even if native X has a value.

To define a function, choose **MATH → ALG 6** and finish `define(X²+1)` with ENTER. Type
`F(√(2))` and press ENTER to get 3. One persistent function slot is
available. Defining another replaces it. Direct calls must occupy the
whole input line. If a native F exists, TI's implicit multiplication
takes precedence. **MATH → ALG 7** still evaluates the saved function on
the current argument.

![Collect square roots on Home](images/alg-sum.png)
![Nested radical and principal square root](images/alg-nested.png)

## What the store arrow means

On a fresh calculator, enter `X²+1→A`, then `A+1`. PlusSix returns
X²+2. Disable PlusSix and read A. TI returns 1 because it evaluated
the unassigned X as zero. Likewise `√(8)→A` supplies 2.828427125 at
the normal TI display precision. With PlusSix enabled, `A²` gives 8.

* TI-OS owns the native real and performs the store. Programs, graphs
  and other apps see that numerical value at assignment time. It does
  not recalculate when another variable changes. Native domain errors
  still apply, including an attempted division by an unassigned X.
* PlusSix stores a snapshot of the simplified expression in P6HIST.
  Each pinned record costs 12 bytes plus the native result tokens.
  X²+1 uses 17 bytes including the nine-byte real fingerprint. Its
  ordinary history entry ages out independently. The complete AppVar
  still shares the 8 KiB budget.
* The next read compares all nine bytes. A different value or missing
  letter invalidates the binding. Assigning an ordinary number on Home
  removes the previous binding even when the real is unchanged. External
  writes that leave identical bytes between reads are indistinguishable.
* For a symbolic or indexed Ans store the hook expands the selected
  tokens into TI's temporary submission before evaluation. Otherwise
  TI could store an older numeric Ans or multiply it by the index.
  The history input for these stores can contain the expanded expression.
  A purely formal expression without a store can leave numeric Ans
  unchanged. Use explicit multiplication for `Ans×(2)`.
* Disabling the hook leaves the native numbers in place. Deleting
  P6HIST discards the symbolic definitions and history. Back up
  P6HIST with the corresponding variables to preserve the association.

## Rendering and Taylor input

The editable line stays flat. On completion, short radical inputs and
their results use a connected check and roof. The integral display adds
a drawn integral sign, the differential and space before +C. The
underlying TI text shadow stays flat for OS redraws. Very wide lines
keep the text display. Solution lists and quotient/remainder messages
are also text and do not become symbolic Ans.

For a fifth-order expansion choose **MATH → CALC 5** and enter `taylor(sin(X),X,5)`. This follows
the argument order of TI's
[Taylor command](https://education.ti.com/html/eguides/graphing/89-Titanium/PDFs/TI-89-Guidebook_EN.pdf#page=269).
The CALC tab supplies the function name. The old two-argument shortcut is
rejected. Only X, orders 0 through 6 and expansion at zero are
implemented. A fourth argument of zero is accepted.

## Arithmetic and limits

The integer polynomial path uses 360 temporary FPS bytes for formal
commands. On a miss, PlusSix releases the first frame before reserving
1,692 bytes for the sparse engine. Both reuse the existing 774-byte
Home backup mechanism. There is no permanent term pool. Each sparse
term holds a reduced signed rational, a square-free positive integer
and up to six sorted letter tokens. Multiplication extracts shared
prime factors by GCD. Division conjugates one prime at a time until
the denominator is rational. For two-term nested roots the norm must
have a rational square root.

The sparse parser accepts eight simultaneous operands and nine terms
per intermediate sum. Degree and power magnitude are limited to six.
Coefficients, denominators, radicands and checked intermediates must
fit ±30,000. A rational square root currently requires the product of
its reduced numerator and denominator to fit. The line limit is 128
token bytes after expansion and output is limited to 105 glyphs.
Overflow can reject a calculation even if its final answer is small.

Polynomial division and solving use X. Solving covers linear and
quadratic zero forms. Factoring searches bounded rational roots and
can split real quadratics with irrational roots. A remaining higher
degree factor need not be irreducible. Variable denominators require
the division command. General symbolic radicands, including √(X²),
remain unsupported because the sign matters. Unsupported formal cases
return Unevaluated. The native parser can also reject numeric input
before the display hook runs.

## Reproduction

Run `make run` for a clean GUI session or `make verify` for the full
suite. The launcher writes a private ROM copy and a TilEm state after
the same boot and APPS sequence used by the tests. It discards them
when the GUI closes. The installed ROM fixture stays untouched.

[Host checks](../tests/check_surds.py) exercise the portable bank,
including 750 seeded radical identities. [Keypad tests](../tests/algebra.py)
run the signed app from reset. They inspect LCD captures, token bytes,
real values after disabling the hook, TI-BASIC overwrite, and a
binding retained after 100 more submissions. The Home tests also
check individual pixels on both roofs, the integral and the spacing
around +C. The 31 algebra keypad sessions also cover disabling and
relaunching PlusSix, two simultaneous bindings, reassignment and
resizing F(X) while a binding is present. The [compatibility suite](../tests/compat.py) covers RAM
pressure, archive recovery and peer apps. These tests use emulation.
Physical calculator behavior remains unverified.
