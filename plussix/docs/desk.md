# Home math commands

Enter the expression on the normal Home line. Press **MATH**. Use Right
to move from MATH to ALG, CALC, GRAPH and ADV in that order. Use
Left from MATH to reach PRB, CPX and NUM. The tab names in this guide
refer to these columns. Choose a numbered command after typing its
arguments, before pressing ENTER. CLEAR backs out without changing the native line.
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
| 1 | (X+1)² | X²+2X+1 |
| 2 | X²−9 | (X+3)(X−3) |
| 3 | X²−9 | X=3,−3 |
| 4 | X²−1,X−1 | X+1 with remainder 0 |
| 5 | X²+1,3 | 10 |
| 6 | X²+1 | Save as F(X) immediately |
| 7 | 4 | 17 with this definition. You can also type F(4) on Home. |

ENTER simplifies sums, products, powers and quotients of square roots. Use the calculator's
negation key for negative inputs. Polynomial coefficients and intermediate
integers are limited to ±30,000 and degree six. Division accepts rational and real radical
coefficients. Factoring extracts common content and searches
rational roots with numerator magnitude up to 24 and denominator up to 12.
The quadratic path also factors over real square roots. Residual factors may be reducible.
Solving accepts linear and quadratic equations in zero form.

SDCC's 16-by-16 to 32-bit library multiply used IY even with the
compiler's IY reservation option. In TilEm this stopped the calculator
during a square. The algebra code checks magnitude before using 16-bit
multiply. The bank packer rejects the offending helper at link time.

## Calculus

Type the arguments, press **MATH**, press **Right twice** to
select CALC and choose a number. Results are exact within the
algebra bounds above. Trigonometric formulas assume radians.

| Key | Example | Scope |
|---|---|---|
| 1 | X^4,2 → 12X² | Polynomial derivative of order 1–9, default 1. First derivative of sin and cos with affine arguments, ln(X). |
| 2 | sin(2X),X → −cos(2X)/2+C | Polynomials, sin and cos with affine arguments, ln(X), Xsin(X), Xcos(X), constant divided by a linear polynomial. |
| 3 | X²,0,2 → 8/3 | Polynomial definite integral at integer endpoints |
| 4 | (X²−1)/(X−1),1 → 2 | Polynomial or rational limit at an integer. Repeated differentiation resolves removable zeros. Group compound sides of a quotient. |
| 5 | sin(X),X,5 → X−X³/6+X⁵/120 | Taylor polynomial at zero, with optional fourth argument 0, through order 0–6 for polynomials, sin(X) and cos(X) |
| 6 | X²Y → (2X)Y | Partial derivative in X of a product P(X)Y^m, with one digit m |

CALC 2 accepts either `X²,X` for an antiderivative or `X²,X,0,2`
for an exact definite integral. The argument order follows the
[TI-89 integral](https://education.ti.com/html/eguides/graphing/89-Titanium/PDFs/TI-89-Guidebook_EN.pdf#page=267).
Only X is supported. The original single expression for CALC 2
and the three arguments for CALC 3 still work. For a numerical result
use **MATH 9** and complete `fnInt(X²,X,0,2)` with ENTER.

The comma separates arguments. Close parentheses explicitly. A rejected
problem displays Unevaluated. Use native ENTRY to recall the input. No numerical
sampling is used to guess a limit or a symbolic identity.

## Native graph workflow

Open **MATH → GRAPH** with three Right presses. With an empty line,
choose 1 and a digit to recall a short polynomial from the native
function editor. With a nonempty line, the same tab exports equations. Choose 1 to send a polynomial or 2 to add
its derivative. For commands 3–5 enter P,a. They give the tangent at
a, horizontal shift P(X+a) and slope at a. Command 6 solves P=0.
After export, press GRAPH from Home.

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
to choose an operation and a source equation. See [CAS graph
controls](milestone-3.5.md#from-a-curve-to-an-expression).

[Graph3's registrations](../../bcall-reference/applications.md) use
the graph, Y=, WINDOW and application change hooks. PlusSix leaves
these available by writing ordinary Y tokens. Edits or shifts generate
independent equations. They do not update earlier exports automatically.

## Advanced menu

Use **MATH → ADV** after entering comma-separated integers. Negative operands
use the negation key. Standard coefficient and intermediate limits apply.

| Key | Argument order | Operation |
|---|---|---|
| 1 | Four or nine entries, row by row | Determinant |
| 2 | a,b,c,d | Inverse of a 2×2 matrix |
| 3 | a,b,c,d,e,f | Solve aX+bY=c and dX+eY=f |
| 4 or 5 | a,b,c,d | Multiply or divide a+bi and c+di |
| 6 | a,b,c | Solve Y′=aY+b with Y(0)=c |

Singular inverses, nonunique systems and zero divisors decline. Factor
now tests coprime rational roots with numerator magnitude through 24
and denominator through 12. Solve includes complex conjugate roots.
The integral command also handles a linear numerator over 1+X².
Graph options 7 and 8 export P(−X) and the even part of P respectively.
These are transformations in native Function mode.
