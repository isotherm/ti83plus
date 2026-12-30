# Home math commands

Press **MATH** on the normal Home line. Use Right
to move from MATH to ALG, CALC, GRAPH and ADV in that order. Use
Left from MATH to reach PRB, CPX and NUM. The tab names in this guide
refer to these columns. Choose a numbered function to insert its name and opening
parenthesis at the cursor. Type its arguments, close it and press ENTER. CLEAR backs out without changing the native line.
[Home controls](home.md) covers history, symbolic Ans and settings.

![Algebra tab](images/algebra-menu.png)
![Calculus tab](images/calc-menu.png)

## Algebra

**MATH → ALG 1** expands and collects polynomials in the formal variable X,
regardless of the value of native X. Ordinary ENTER uses an assigned X numerically and expands supported
polynomials in unassigned letters A through Z. See the
[algebra guide](milestone-3.md) for worked examples.

| Key | Input | Result |
|---|---|---|
| 1 | `expand((X+1)²)` | X²+2X+1 |
| 2 | `factor(X²−9)` | (X+3)(X−3) |
| 3 | `solve(X²−9=0,X)` | X=3,−3 |
| 4 | `divide(X²−1,X−1)` | X+1 with remainder 0 |
| 5 | `value(X²+1,3)` | 10 |
| 6 | `define(X²+1)` | Save as F(X) immediately |
| 7 | `F(4)` | 17 with this definition. You can also type F(4) on Home. |

ENTER simplifies sums, products, powers and quotients of square roots. Use the calculator's
negation key for negative inputs. Polynomial coefficients and intermediate
integers are limited to ±30,000 and degree six. Division accepts rational and real radical
coefficients. Factoring extracts common content and searches
rational roots with numerator magnitude up to 24 and denominator up to 12.
The quadratic path also factors over real square roots. Residual factors may be reducible.
Solving accepts linear and quadratic equations, including `solve(X²=9,X)`.

SDCC's 16-by-16 to 32-bit library multiply used IY even with the
compiler's IY reservation option. In TilEm this stopped the calculator
during a square. The algebra code checks magnitude before using 16-bit
multiply. The bank packer rejects the offending helper at link time.

## Calculus

Press **MATH**, press **Right twice** to
select CALC and choose a number. Results are exact within the
algebra bounds above. Trigonometric formulas assume radians.

| Key | Example | Scope |
|---|---|---|
| 1 | `d(X^4,X,2)` → 12X² | First, higher and partial derivatives, products, quotients and chain rule |
| 2 | `∫(2Xcos(X²),X)` → sin(X²)+C | Exact polynomial and selected elementary integrals, substitution, parts and rational functions |
| 3 | `defInt(X²,0,2)` → 8/3 | Short form of `∫(X²,X,0,2)` |
| 4 | `limit((X²−1)/(X−1),X,1)` → 2 | Polynomial and rational limits, selected trigonometric limits, directions −1 or 1 |
| 5 | `taylor(sin(X),X,5)` → X−X³/6+X⁵/120 | Through order six. Optional integer center for polynomials. |
| 6 | `partial(X²Y,Y)` → X² | Also available as `d(X²Y,Y)` |

Use `∫(X²,X)` for an antiderivative and `∫(X²,X,0,2)` for a definite
integral. For numerical quadrature use **MATH 9** and complete
`fnInt(X²,X,0,2)`. See [calculus examples, limits and TI-BASIC calls](milestone-4.md).

The comma separates arguments. Close parentheses explicitly. A rejected
problem displays Unevaluated. Use native ENTRY to recall the input. No numerical
sampling is used to guess a limit or a symbolic identity.

## Native graph workflow

Open **MATH → GRAPH** with three Right presses. On the 83+ use **9** and a digit
to recall a native Y equation. Entries 1–8 insert `plot(P)`, `plotD(P)`,
`tangent(P,a)`, `shift(P,a)`, `slope(P,a)`, `solve(P,X)`, `mirror(P)` and
`even(P)`. Replace P with your polynomial and a with an integer.
Press ENTER to evaluate. After export, press GRAPH from Home.

![Native graph of X squared and its derivative](images/overlay.png)

Every export uses the first empty Y slot in Function mode. Existing
curves stay selected or unselected as they were. A full editor, low
memory or another graph mode declines export. The OS creates empty
Y records at reset, so the app checks the size word and uses InsertMem
at data+2. It updates the size, enables that equation with VAT bit 5,
then calls SetTblGraphDraw. The next native graph rebuilds the table
and curves. The graph test compares all 768 LCD bytes to a run that
enters X^2 and 2X by hand.

From the Y= editor or a completed graph, press the same key again
to use the current row or Y₁ respectively. Left and Right change the
source before you choose an operation. See [CAS graph
controls](milestone-5.md).

[Graph3's registrations](../../bcall-reference/applications.md) use
the graph, Y=, WINDOW and application change hooks. PlusSix leaves
the first three available and uses AppChange for [symbolic Y= rows](milestone-5.75.md)
when free. In Y=, use **MATH → CALC** for derivatives and primitives.
From the graph, **2nd TRACE → EXACT** offers exact analysis. Home exports stay independent. Native parameters are shared, so changing A redraws all formulas
that still contain it.

## Advanced menu

Use **MATH → ADV** to insert a function, then enter comma-separated integers. Negative operands
use the negation key. Standard coefficient and intermediate limits apply.

| Key | Argument order | Operation |
|---|---|---|
| 1 | `det(a,b,c,d)` or nine entries, row by row | Determinant |
| 2 | `inv(a,b,c,d)` | Inverse of a 2×2 matrix |
| 3 | `linear(a,b,c,d,e,f)` | Solve aX+bY=c and dX+eY=f |
| 4 or 5 | `prod(a,b,c,d)` or `quot(a,b,c,d)` | Multiply or divide a+bi and c+di |
| 6 | `deSol(a,b,c)` | Solve Y′=aY+b with Y(0)=c |

Singular inverses, nonunique systems and zero divisors decline. Factor
now tests coprime rational roots with numerator magnitude through 24
and denominator through 12. Solve includes complex conjugate roots.
The integral command also handles a linear numerator over 1+X².
Graph options 7 and 8 export P(−X) and the even part of P respectively.
These are transformations in native Function mode.
