# Math desk

Open APPS → PlusSix → 5. The standard Home hook remains available after
leaving the desk. The desk is a separate exact editor with its own
history. Its results leave the native numeric Ans unchanged.

![TilEm Math desk](images/desk.png)

Enter up to 40 tokens with the usual keys. ENTER evaluates. Left and
right move the insertion point, DEL removes the current token or the
last one at the end. Up and Down recall six recent submissions for
editing. CLEAR empties the line, then exits. MODE toggles Exact and
Auto for decimal input. TRACE advances one line through answers longer than 30 characters.

TI-OS VPutMap draws proportional characters directly on the LCD. The
editor raises literal powers and square tokens and draws a radical
glyph. SFont_Len supplies actual pixel widths for centering fractions
and aligning short results. Results with sides up to 14 characters use
three lines. The desk raises simple integer exponents on output.
The input is a token editor, with linear division and parentheses.
This is a bounded display, without arbitrary nested mathematical boxes.

To preserve a book across RAM loss, exit the desk first. In TI-OS
open 2nd → MEM → Mem Mgmt/Del → AppVars and press ENTER on PLUS6H.
An asterisk marks the archived book. Unarchive it there before using
it again. Changes made while the book is archived cannot be saved.

A versioned 295-byte PLUS6H AppVar holds history, a definition slot
and settings. It is created on normal desk exit. The app checks type,
length, signature and record bounds before loading. An archived or
incompatible book is left alone and the desk reports a failed save.
The active desk uses appBackUpScreen. A short RAM trampoline calls
other Flash pages relative to the installed app page. The ordinary
Home callback never needs the desk's RAM or history.

## Algebra

Enter an expression first. ENTER expands and collects polynomials in
the independent variable X, regardless of the value of native X.
MATH opens a command list.

| Key | Input | Result |
|---|---|---|
| 1 | (X+1)² | X²+2X+1 |
| 2 | X²−9 | (X+3)(X−3) |
| 3 | X²−9 | X=3,−3 |
| 4 | X²−1,X−1 | X+1 with remainder 0 |
| 5 | X²+1,3 | 10 |
| 6 | X²+1 | Save as F(X) on normal desk exit |
| 7 | 4 | 17 with this definition |

ENTER also simplifies square roots of integers. Use the calculator's
negation key for negative inputs. Polynomial coefficients and intermediate
integers are limited to ±30,000 and degree six. Division requires integral
quotient coefficients. Factoring extracts common content and searches
integer roots between −24 and 24. Residual factors may be reducible.
Solving accepts linear and quadratic equations in zero form.

SDCC's 16-by-16 to 32-bit library multiply used IY even with the
compiler's IY reservation option. In TilEm this stopped the calculator
during a square. The algebra code checks magnitude before using 16-bit
multiply. The bank packer rejects the offending helper at link time.

## Calculus

Enter the problem, then press VARS. Results are exact within the
algebra bounds above. Trigonometric formulas assume radians.

| Key | Example | Scope |
|---|---|---|
| 1 | X^4,2 → 12X² | Polynomial derivative of order 1–9, default 1. First derivative of sin and cos with affine arguments, ln(X). |
| 2 | sin(2X) → −cos(2X)/2+C | Polynomials, sin and cos with affine arguments, ln(X), Xsin(X), Xcos(X), constant divided by a linear polynomial. |
| 3 | X²,0,2 → 8/3 | Polynomial definite integral at integer endpoints |
| 4 | (X²−1)/(X−1),1 → 2 | Polynomial or rational limit at an integer. Repeated differentiation resolves removable zeros. Group compound sides of a quotient. |
| 5 | sin(X),5 → X−X³/6+X⁵/120 | Maclaurin polynomial through order 0–6 for polynomials, sin(X) and cos(X) |
| 6 | X²Y → (2X)Y | Partial derivative in X of a product P(X)Y^m, with one digit m |

The comma separates arguments. Close parentheses explicitly. A rejected
problem stays in the editor and displays Unevaluated. No numerical
sampling is used to guess a limit or a symbolic identity.

## Native graph workflow

With an empty line press Y= and choose a digit to recall a short
polynomial from the native function editor. With a nonempty line Y=
opens the graph commands. Choose 1 to send a polynomial or 2 to add
its derivative. For commands 3–5 enter P,a. They give the tangent at
a, horizontal shift P(X+a) and slope at a. Command 6 solves P=0.
Leave the desk, return to Home and press GRAPH.

![Native graph of X squared and its derivative](images/overlay.png)

Every export uses the first empty Y slot in Function mode. Existing
curves stay selected or unselected as they were. A full editor, low
memory or another graph mode declines export. The OS creates empty
Y records at reset, so the app checks the size word and uses InsertMem
at data+2. It updates the size, enables that equation with VAT bit 5,
then calls SetTblGraphDraw. The next native graph rebuilds the table
and curves. The graph test compares all 768 LCD bytes to a run that
enters X^2 and 2X by hand.

[Graph3's registrations](../../bcall-reference/applications.md) use
the graph, Y=, WINDOW and application change hooks. PlusSix leaves
these available by writing ordinary Y tokens. Edits or shifts generate
independent equations. They do not update earlier exports automatically.

## Advanced menu

Use ZOOM after entering comma-separated integers. Negative operands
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
