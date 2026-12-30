# Milestone 4 · Calculus on Home and in TI-BASIC

See [Milestone 4.5](milestone-4.5.md) for current LCD captures, bank sizes and timings.

Press **MATH**, **Right**, **Right**. Choose **1** for a derivative
or **2** for an integral. Enter the arguments, close the parenthesis
and press **ENTER**. The edit line stays flat. Short first derivatives
and integrals get a stacked layout on submission. Use **2nd ENTER**
to change an argument. In history, **↑** selects a retained input and
**TRACE** switches to the result.

![Product rule on Home](images/calc-product.png)
![Partial derivative with respect to Y](images/calc-partial.png)
![Substitution on Home](images/calc-substitution.png)
![Integral from zero to pi](images/calc-circle.png)

## Worked examples

| Enter on CAS Home | Result | Method |
|---|---|---|
| `d(Xsin(X),X)` | sin(X)+Xcos(X) | Product rule |
| `d(e^(X²),X)` | 2Xe^(X²) | Chain rule. Use **2nd LN** for the exponential. |
| `d(cos(2X),X,3)` | 8sin(2X) | Higher derivative |
| `d((X+1)/(X−1),X)` | −2/(X−1)² | Quotient rule |
| `d(X²Y+XY²,Y)` | X²+2XY | Partial derivative |
| `∫(XY/2,Y)` | XY²/4+C | Exact rational coefficients |
| `∫(2Xcos(X²),X)` | sin(X²)+C | Substitution |
| `∫(Xsin(X),X)` | −Xcos(X)+sin(X)+C | Integration by parts |
| `∫(1/(1+X²),X)` | atan(X)+C | Rational integral |
| `∫(sin(X),X,0,π)` | 2 | Exact endpoints. Use **2nd ^** for π. |
| `limit(sin(3X)/X,X,0)` | 3 | Small-angle limit in radians |
| `limit(1/X,X,0,−1)` | −infinity | Approach from the left. Use the negation key. |
| `taylor(X^3,X,2,1)` | 3X²−3X+1 | Second-order expansion at 1, collected in X |
| `taylor(ln(1+X),X,4)` | X−X²/2+X³/3−X⁴/4 | Maclaurin expansion |

The argument order follows TI's [derivative examples](https://education.ti.com/customer-support/knowledge-base/other-graphing/product-usage/12162)
and [TI-89 guide, calculus chapter](https://education.ti.com/html/eguides/graphing/89-Titanium/PDFs/TI-89-Guidebook_EN.pdf#page=267).
Use `d` for partial derivatives too. The separate `partial` and `defInt`
items remain available for older entries. PlusSix includes +C in
indefinite results. A complete supported numeric result updates native
Ans. A formal result uses [symbolic Home history](home.md#what-ans-means).

## Calling calculus from a program

In the program editor, **MATH**, **Left**, **Left**, **2** inserts
`real(`. Use **ALPHA +** for a quote. Put the formula and its arguments
inside a single TI string. Use normal calculator keys for operations
and variables inside the string. The quotes protect the formal variable
from numeric evaluation. An installed PlusSix parser hook is required.

| BASIC expression | Returned TI object |
|---|---|
| `real(61,"X²,X")` | String containing 2X |
| `real(62,"X²,X,0,3")+5` | Real 14 |
| `real(63,"X²,0,3")` | Real 9 |
| `real(64,"sin(X)/X,X,0")` | Real 1 |
| `real(65,"sin(X),X,3")` | String containing X−X³/6 |
| `real(66,"X²Y,Y")` | String containing X² |

For example this program stores the definite integral as a native
real in X and returns 81.

```text
:real(62,"X²,X,0,3")→X
:X²
```

A formula can go straight into another call. For example,
`real(61,real(61,"X^3,X"))` returns the token string 6X. In the outer
call an omitted differentiation variable defaults to X.

A single-argument `real(7)` still returns 7. The bridge handles exactly
two arguments with integer ID 61 through 66 and a RAM string. The
[parser hook](../src/basic.inc) checks the earlier operand on the FPS
and the string in OP1. It removes the selector only after recognizing
the call. The result is an OS real when the scalar evaluator can
convert it, otherwise a temporary TI token string. TI controls program
Ans. The bridge does not append to Home history or resolve Home bindings.
Unsupported results that cannot be returned as a token string produce
a string containing `?`. Under 3,200 free bytes the hook declines the
call. TI can then report an argument error. Disable PlusSix to remove
the parser extension. Classic changes the Home interface only.

## What Omnicalc actually does

The [Omnicalc 1.26 distribution](https://www.ticalc.org/pub/83plus/flash/programs/omnicalc.zip)
contains the manual and the source archive. See the manual's additional
functions section, `keyhook.asm` at `Hook_Key_Prgm_Second_Real` and
`parser.asm` at `Hook_Parser`. The manual attributes the move away from
custom tokens to conflicts with OS 1.15 and newer. Its key hook inserts
the ordinary real function, digits and a comma. The parser checks
BC = $8A8A and reads a selector from the arguments. The independent
[registration trace](../../bcall-reference/applications.md) records
Omnicalc registering $5026. Its display-name table alone does not
explain BASIC execution.

PlusSix uses the same convention for programs with a different selector
range. The program consists of normal TI tokens, so it can be edited or
transferred without a custom token dictionary. A parser hook is still
needed to evaluate the additional calls. PlusSix leaves an occupied
hook slot alone. These IDs do not guarantee coexistence with arbitrary
third-party extensions.

Home has a separate representation to keep the TI-89 spelling. The
[decoder test](../research/tokens.py) compares the full strings for
all 256 BB suffixes in stock, CAS Home and Classic contexts. The
13 Home aliases are BB followed by 5C–63, 6D, 7E, AA, EF or BB, all hex.
Those positions showed only a question mark on both tested ROMs. Every
other spelling is preserved, including punctuation and subscripts.
Classic preserves the entire table. F6 through FF share an identity
and are left alone. This measures decoder behavior on the two tested
versions. It cannot establish an official reservation of these bytes.

The GRAPH and ADV commands use native letter sequences followed by
a parenthesis. These longer names edit letter by letter. The evaluator
recognizes whole spellings outside quoted strings and reduces them in
scratch. Algebra and calculus still move as one token. The original
3.75 input aliases for ALG and CALC are translated when recalled from
PlusSix history. Older GRAPH and ADV aliases and native ENTRY buffers
are not migrated. Re-enter those calls from the menu.

## Scope and resource limits

* [Polynomial calculus](../src/calculus.h) operates through degree six
  with checked integer intermediates of magnitude at most 30,000.
  Orders 1–9 are supported for polynomial derivatives and sine, cosine
  or exponential of affine arguments. The sparse fallback handles up
  to nine terms over letters A–Z with exact rational and real radical
  coefficients. An antiderivative must fit the resulting degree bound.
* [Function rules](../src/methods.h) handle a polynomial times sine,
  cosine or an exponential with a polynomial inner argument. The
  substitution test compares all coefficients with the inner derivative.
  Repeated parts handles unit slope and terminates as degree falls.
  General products of functions and arbitrary nested chains are outside
  this representation.
* [Rational rules](../src/quotients.h) include the quotient rule, simple
  logarithms, arctangent, logarithmic derivatives and partial fractions
  for selected monic quadratics with distinct integer roots. Group
  compound operands. This is a real-variable calculation on intervals
  where the original expression is defined. No domain conditions are saved.
* Definite integration supports integer polynomial bounds and
  [selected elementary endpoints](../src/endpoints.h), including sine
  and cosine at 0, π/2, π and 2π. Use native **MATH 9** for quadrature.
  Trigonometric identities assume radians. Definite integrals, limits,
  Taylor expansions and the elementary function rules bind X.
* Rational limits at integer points cancel successive zeros by
  differentiation. Use direction −1 or 1 at a pole. An unresolved
  two-sided pole gives `Unevaluated`. Infinity is a display message.
  Taylor orders 0–6 cover polynomials at integer centers and sin(X),
  cos(X), exp(X) and ln(1+X) at zero.
* The 128-byte token and 105-glyph output limits remain. Long results
  can retain the wrapped TI text layout. Unsupported Home calculations
  return `Unevaluated`. An exact result that exceeds the arithmetic or
  memory bounds is not guaranteed to be available.
* The unsigned image occupies 96,168 bytes across six Flash pages.
  The calculus bank uses 14,248 bytes. It shares the fixed 360-byte
  polynomial workspace. Sparse algebra can use 1,692 FPS bytes in a
  separate pass. The existing 774-byte screen backup is restored on
  return. No extra permanent calculus AppVar is needed.

## Reproduce

Run `make verify` with the [local ROM fixtures](../README.md).
[Calculus checks](../tests/check_calculus.py) compile the same C bank
and compare 345 examples including independently expanded Taylor
polynomials. [Home tests](../tests/entry.py) use the signed app and
physical key sequences. [Program tests](../tests/basic.py) create and
run programs through PRGM, check the result and stack and follow with
an ordinary fraction. The screenshots are scaled TilEm LCD captures.
Physical hardware and other OS versions remain unverified.

The signed release passed the full regression suite on OS 1.16 and
1.19 in TilEm, including 132 expression-stack arithmetic cases per ROM,
Home and graph transitions, MODE redraw, scroll fidelity, BASIC,
memory pressure, archive recovery and application fixtures. The
expanded 12-program suite also passed independently on both ROMs.
The peer tests exercise startup and hook ownership. They do not verify
simultaneous use with Omnicalc's parser.
