# Tangents and slopes from TRACE

![TRACE on a TI-83 Plus and TI-84 Plus](images/trace.gif)

In full-screen **Func** mode, enter X² in Y₁ and press **GRAPH**.
When plotting is complete, press **TRACE**.

1. Move with **← / →**. With several equations, use **↑ / ↓** to
   select the curve. TI shows its name at the top of the graph.
2. To specify X directly, type a number and press **ENTER**. This is
   TI’s usual X prompt. For example, type **2 ENTER** to select (2, 4)
   or **. 5 ENTER** for (0.5, 0.25). The cursor need not land on an
   exact LCD column. TI applies its normal window limits.
3. Press **TRACE** again. The top line offers **1:Tang.** and
   **2:Slope**. The graph and coordinates stay visible. **CLEAR**
   dismisses the strip and leaves you tracing the same curve.
4. **1** saves the tangent in the first free Y slot. At X = 2 the
   confirmation on Home is Y2=4X−4 if Y₂ was free. Press **GRAPH**
   to see both curves. A long line gets a short SAVED confirmation.
   **2** returns the slope on Home. At X = 2 this gives 4 and native
   Ans becomes 4. No extra equation is allocated for a slope.

The existing [Y= and GRAPH menus](milestone-5.md) still let you
complete a point argument in Home. The new shortcut works from a
native function trace with the PlusSix GetCSC hook installed. The
83+ Classic Home setting disables these tools. TI-84 Plus Classic
and MathPrint both support the shortcut in PlusSixMP.

## What counts as exact

Typing X bypasses the pixel grid. PlusSix reads the native X real
through RclX, including the digits TI keeps beyond the visible label.
On the default window the first right step gave 0.21276596 and the
first left step gave −0.212765957. For X² the corresponding slopes
were 0.42553192 and −0.425531914. Using a fixed distance per pixel or
parsing the displayed label would lose information.

Integer points use the existing checked polynomial operations with
coefficients and intermediate values bounded by 30,000 in magnitude.
A decimal point uses TI’s packed BCD routines. PlusSix differentiates
the polynomial symbolically, evaluates P and P′ by Horner’s rule and
forms the intercept P(a) − aP′(a). At 0.5 this yields X−0.25.
Rounding can occur at each BCD operation, especially when subtracting
nearby values. TI evaluates a typed expression before the second TRACE.
For example, entering 1/3 produces X = 0.33333333333333 and a slope
of 0.66666666666666 for X². The original fraction is unavailable.

The same degree-six integer polynomial and leading scale restrictions
as the Home tools apply. A supported leading parameter stays in the
formula. Unsupported functions such as sin(X) return Unevaluated.
The shortcut accepts up to 80 source tokens, reserving space for the
function call and decimal expansion in the 128-byte submission.
Unsupported transfer tokens or longer sources can return to Home
without a result. Nonzero X must have decimal exponent −12 through 4.
An out-of-range prompt returns to TRACE on a keypress. Decimal output
outside exponents −24 through 24 is refused. The first free slot and
low-memory rules are unchanged.

## Implementation and measurements

The key hook observes the native graph context and trace flags, checks
the equation index at $8D1B and passes the first TRACE and numeric
editing to TI. The selection travels through QUIT in unused values of
the existing hook byte. Home inserts a complete tokenized call and
submits it. The native editor and graph renderer remain in control.
The 83+ uses the PlusSix result renderer. On 2.53MP TI renders the
result in Classic or MathPrint. A decimal slope retains its decimal
presentation even when the scalar engine reduces it for native Ans.

Compared with the equation-entry build at 2a6e091, both packages add
**1,895 bytes** of non-padding code. Counts exclude runs of at least
16 FF bytes per bank. Home adds 211 bytes, the shared polynomial and
context bank adds 1,674 and the language bank adds 10.

| Build | Before | With TRACE | Installed Flash |
|---|---:|---:|---:|
| PlusSix | 74,159 B | 76,054 B | 96 KiB |
| PlusSixMP | 63,984 B | 65,879 B | 80 KiB |

There is no new resident allocation or AppVar. The menu temporarily
uses the 768-byte appBackUpScreen for cancellation. RestoreDisp needs
BC = $4000 to restore all 64 lines at the correct offset. The input
conversion uses a 16-byte CPU stack buffer. Three nine-byte reals reuse
the polynomial parser’s value stack. The submission FPS peaks stayed
at 1,134 bytes for tangents and 2,466 for numeric slopes. On X² at 2
the CPU stack samples during tangent submission were 180, 178 and 192
bytes respectively in the order below. These samples exclude point
selection and input conversion. Tangents still cost the native equation
bytes, and normal Home history can grow.

| Submission | 83+ 1.16 | 84+ Classic | 84+ MathPrint |
|---|---:|---:|---:|
| Previous graph menu tangent at 2 | 116.6 ms | 97.1 ms | 225.1 ms |
| TRACE tangent at 2 | 114.2 ms | 92.6 ms | 222.6 ms |
| TRACE tangent at 0.5 | 126.0 ms | 106.6 ms | 253.2 ms |
| TRACE slope at −2 | 138.7 ms | 80.1 ms | 167.2 ms |
| TRACE slope one step right | 217.7 ms | 138.0 ms | 294.4 ms |

These are single TilEm 6 MHz samples from Home event 2 to the first
HALT after event 0, including Home rendering. They exclude choosing
the point, inserting tokens and the subsequent GRAPH redraw. Small
differences include OS scheduling and history state.

## Verification

Use the [device fixtures](device-tests.md) and run `make test-trace`.
Run `make trace-demo` to repeat those checks and animate the 83+ and
84+ MathPrint LCD captures. `make test-graph` covers the older tools.

The run included 17 TRACE sessions and 30 graph sessions per configuration,
**376 sessions** across TI-83 Plus and Silver Edition 1.16 and 1.19,
and monochrome TI-84 Plus and Silver Edition English 2.53MP in Classic
and MathPrint. Tests compare all 768 graph bytes with independently
entered native lines at 2, 0.5 and a cursor step. They check first
TRACE and typed entry against stock, positive and negative movement,
cancellation allowing only the five blinking cursor dots, Y₂ and Y₀
selection, a cubic, native Ans arithmetic and an unsupported curve.
Extra probes on 1.16 and both 84+ display modes checked 1/3, −0.5,
decimal Ans + 1 and range recovery. The linked polynomial and calculus
tests and both RabbitSign checks passed. Testing used TilEm and decoded
signed pages. Physical hardware and cable transfer remain unverified.
