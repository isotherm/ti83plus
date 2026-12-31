# Milestone 6 · Advanced mathematics

[Watch the real-time 83+ session](images/advanced6.gif). The same commands
run on the monochrome 84+ and 84+ Silver Edition with English 2.53MP.
The editor and result display on those machines belong to TI-OS.

## Working with matrices and complex numbers

Press **MATH** and **Right** four times to reach **ADV**. The menu inserts
a function at the cursor. Enter the arguments, close the parenthesis and
press **ENTER**. Use **2nd ×** for `[`, **2nd −** for `]`, **2nd .** for
the imaginary unit and the **(−)** key for a negative number.

| Example | Exact result |
|---|---|
| `inv([[1,2][3,4]])` | [[−2,1][3/2,−1/2]] |
| `prod(Ans,Ans)` immediately after that inverse | [[11/2,−5/2][−15/4,7/4]] |
| `det([[1/2,0][0,2]])` | 1 |
| `prod([[1,2][3,4]],[[1][2]])` | [[5][11]] |
| `linear([[1,1,1,6][1,−1,0,−1][0,1,1,5]])` | X=1, Y=2, Z=3 |
| `quot(1+2i,3+4i)` | 11/25 + 2i/25 |
| `prod(1/2+i,2+i)` | 5i/2 |

Each row of a linear system ends with the right-hand side. Variable
order is X, Y, Z, W. Determinants, inverses and unique linear solutions
support order 1 through 4. Matrix products accept compatible rectangular
operands up to 4×4. Supply integer or rational literals. The original
flat coefficient lists still work, including the four real components
for complex multiplication and division. Use the explicit functions for
exact operations. TI matrix variables and ordinary native matrix
calculations remain with the OS.

The solver swaps rows for zero pivots and reduces signed fractions during
elimination. A singular determinant is zero. Singular inverses, nonunique
systems, zero divisors and mismatched dimensions give Unevaluated. As in
the polynomial bank, checked intermediate magnitudes cannot exceed
30,000. A result can exceed that bound along the way even when its final
value would fit. Inputs and expanded calls have a 128-token-byte limit,
and output is limited to 105 glyphs. The calculator declines oversized
answers. It never rounds a matrix to fit.

Exact matrix results live in token history. A bare Ans can redisplay one,
and the matrix functions can consume it directly. Native real Ans is
updated for scalar numerical results. On the 83+, the small-font renderer
aligns columns, draws brackets and stacks fractions. Two-row integer
arguments can also appear as matrices. Taller layouts use a linear form
when the rows would exceed the viewport. Use **↑**, **TRACE** and the
horizontal arrows for wide entries. On 2.53MP the short display writer
reads byte $2C as a comma. Results containing imaginary i use the long
token writer to preserve the same byte as the imaginary unit.

## Algebra, calculus and differential equations

* **ALG → factor** tries monic quadratic factors of monic quartics
  after extracting content and rational roots. For example,
  `factor(X^4+5X²+4)` gives (X²+1)(X²+4). For the first factor
  X²+aX+b, the search bounds both a and b to ±32. A remaining factor
  can still be reducible.
* **ALG → solve** handles degree up to six when the existing rational
  root search (numerator ±24, denominator 1–12) reduces the equation
  to linear or quadratic pieces, including the quartic split above.
  `solve(X^3−X,X)` gives X=−1,1,0. Repeated linear factors give a single
  root. Complex conjugates are listed separately. If a factor cannot
  be solved, the operation declines the entire problem.
* **CALC → ∫** adds power reduction for squared sine and cosine of a
  linear argument in radians. It also completes the square for a linear
  numerator over (X+h)²+r² with integer h and nonnegative integer r,
  including repeated poles. Examples include
  ∫ sin²(X) dX = X/2 − sin(2X)/4 + C and
  ∫ 1/(X²+2X+5) dX = atan((X+1)/2)/2 + C.
  These extensions apply to indefinite integrals.
* **ADV → deSol** retains `deSol(a,b,c)` for Y′=aY+b, Y(0)=c.
  With four integer arguments, `deSol(a,b,c,d)` solves Y″=aY′+bY,
  Y(0)=c, Y′(0)=d. It handles distinct or repeated integer roots
  and conjugate roots with integer real and imaginary parts.
  `deSol(0,−4,1,0)` yields Y=cos(2X). A general ODE solver and
  arbitrary initial points remain outside this implementation.

## Native graph modes

Select **Pol** in **MODE**, then **MATH → GRAPH → plot** and enter
`8sin(2θ)`. The graph-variable key supplies θ. Press **GRAPH** for the
four-petal rose. In **Par** mode with an empty editor, submit `plot(T)`
and then `plot(T²)` for the two coordinates of a parabola.

The app uses the first empty equation in the selected mode. In Par it
fills one coordinate per submission, scanning X₁T, Y₁T, X₂T, Y₂T and so
on. Check the displayed destination when some slots already contain
equations. Existing slots are preserved. TI controls the graph window,
step sizes, tracing and drawing. Symbolic Y dependencies and the exact
CALC extensions remain specific to Func. Seq export is unsupported.

## Flash and RAM

The baseline is 5797148. Occupancy excludes runs of 16 or more erased
bytes in each 16 KiB bank of the unsigned binaries, using the same
estimator as milestone 5.8. Installed allocation is rounded to full pages.

| Build | Occupied before | Occupied now | Change | Installed before → now |
|---|---:|---:|---:|---:|
| 83+ | 86,111 B | 98,551 B | +12,440 B | 96 → 112 KiB |
| 84+ | 75,698 B | 86,402 B | +10,704 B | 80 → 96 KiB |

The 83+ pages use 16,283 / 11,198 / 13,966 / 15,629 / 15,957 /
15,181 / 10,337 bytes. The 84+ pages use 16,135 / 13,050 / 15,629 /
16,070 / 15,181 / 10,337. The extra page on each model holds the
shared advanced routines and graph slot selection. The 84+ omits
the PlusSix viewport page.

There is no new permanent RAM reservation or AppVar. Up to 20 reduced
fractions use 80 bytes of the existing 110-byte equation buffer. After
parsing, a 4×8 augmented matrix occupies 128 bytes of the existing
360-byte symbolic FPS reservation. History still grows by the record
header and token payloads within the 8,192-byte cap. The 83+ frame
remains 672 bytes. The 84+ long writer temporarily borrows 225 bytes
when necessary.

The measurements below saw a peak of 1,134 bytes on the OS FP stack
for all seven new runs in each column, including the enclosing Home
reservation. The old cubic and trig fallbacks reached 2,466 bytes.
Peak callback CPU stack use over this sample went from 248 to 214
bytes on the 83+ and 245 to 213 on the 84+ in either mode. These are
observations for the listed expressions, not universal stack bounds.

## Measured Home latency

Each cell is milliseconds before → after on a cold TilEm session at
6 MHz. All three columns use Home event 2 through first post-reply HALT,
including OS output. The previous build declined the three-variable
system, second-order ODE, cubic and squared sine. It left the quartic
unsplit. Only the inverse and complex quotient compare the same math.

| Input | 83+ 1.16 | 84+ Classic | 84+ MathPrint |
|---|---:|---:|---:|
| inv(1,2,3,4) | 211.36 → 269.19 | 109.01 → 159.65 | 427.08 → 531.32 |
| quot(1,2,3,4) | 181.99 → 201.67 | 100.81 → 120.37 | 351.90 → 362.44 |
| Three-variable system above, flat input | 215.03 → 306.56 | 108.47 → 194.93 | 197.89 → 358.84 |
| deSol(0,−4,1,0) | 168.86 → 183.16 | 95.85 → 104.82 | 183.89 → 272.58 |
| solve(X³−X) | 156.36 → 186.35 | 99.05 → 125.92 | 187.98 → 261.25 |
| factor(X⁴+5X²+4) | 197.02 → 285.91 | 128.40 → 212.75 | 349.43 → 456.50 |
| ∫(sin²(X),X) | 148.46 → 176.97 | 86.27 → 104.58 | 176.72 → 376.79 |

## Verification

* `make test-advanced` runs the linked arithmetic checks and signed app
  keypad tests. The 434 advanced cases include 407 matrix, system and
  Gaussian cases checked against independent Python Fraction arithmetic
  and rejection rules. The other 27 check roots, factors, integrals,
  initial conditions, literal parsing and failure handling.
* The keypad sessions exercise OS 1.16 and 1.19 on the 83+ and English
  2.53MP on both the 84+ and Silver Edition in Classic and MathPrint.
  They check answer tokens or the Home shadow, FP stack restoration,
  Ans reuse and actual polar and parametric LCDs against stock TI plots.
* The 1.16 and 1.19 regressions cover Home, entry, contextual keys,
  history, algebra, TI-BASIC, low memory, peer applications and archive
  persistence. Both passed the strict LCD scrolling tests. The graph
  suite also passed on both 83+ images and both 84+ display modes.
* For before/after measurements, save the older signed packages, .sym
  and .bin files under build/pre6. Run `python3 tests/advanced_cost.py pre6`
  and `python3 tests/home_cost.py pre6` after building both new packages
  and build/mp-runner. The latter uses the older event 1 through
  before-scan metric on the 83+.
* `make advanced-demo` records one uninterrupted 83+ session after
  activation. It samples the LCD every 120,000 cycles and checks the
  decoded GIF against all 4,303 samples. The final second must match
  the completed native graph. Playback covers 516,360,000 cycles in
  86.06 seconds. The labels outside the LCD are added by the recorder.

All device observations are from TilEm. No physical hardware was tested.
