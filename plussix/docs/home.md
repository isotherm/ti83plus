# Native Home and symbolic Ans

Open **APPS → PlusSix → ENTER** once. Type expressions on the normal
flat Home line. PlusSix handles [token editing](milestone-3.75.md) in the TI-OS
edit buffer. TI supplies the blinking cursor, menus and ENTRY. PlusSix typesets results automatically on full-screen Home.
There is no separate editor. A busy Home hook prevents installation.
See [calculus and program calls](milestone-4.md). A busy Menu slot leaves the standard MATH columns unchanged. A busy
cxRedisp slot allows TI to repaint the text shadow when MATH closes.

Press **MODE** again to choose CAS Home or Classic. On the native Y=
or GRAPH screen, repeat that key to open graph tools. See the
[mode, graph and scrolling guide](milestone-3.5.md).

![Continuous fraction bar on Home](images/bar-home.png)
![Simplified square root on Home](images/root-home.png)

## Try it

| Keys on Home | Result |
|---|---|
| `1/3 ENTER`, `2 ENTER`, `Ans(2)+1 ENTER` | 4/3 |
| `1/3 → A ENTER`, `A+1 ENTER` | 4/3 using native A |
| `√(8) ENTER` | 2√2 with the TI real in numeric Ans |
| `(X+1)² ENTER` with unassigned X | X²+2X+1 |
| `Ans−1 ENTER` | X²+2X |
| `factor(Ans) ENTER` | (X+2)(X) |
| `∫(X²,X) ENTER` | An antiderivative with a stacked fraction and +C |
| `∫(X²,X,0,2) ENTER`, then `Ans+1 ENTER` | 8/3 then 11/3 |

To reach CALC, press **MATH**, then **Right** twice. Select **2**
to insert `∫(` before typing the arguments. For the usual TI numerical
integrator, press **MATH 9** and complete `fnInt(X²,X,0,2)`.

Use **2nd (−)** for the native Ans token. Follow it with parentheses
and a literal index from 1 to 99. Inside PlusSix this reserves syntax
that TI-OS otherwise interprets as implicit multiplication. Use an
explicit multiplication sign for `Ans × (2)`.

![Integral on Home](images/integral-home.png)
![Maclaurin polynomial on Home](images/series-home.png)

| Key | Action |
|---|---|
| **↑** | Highlight the latest input on Home. Up moves older, Down newer. |
| **←** or **→** | Pan a wide selection or choose input or result. ENTER recalls it. |
| **TRACE** | Switch between the input and result. |
| **+** or **−** | Scroll four pixels toward older or newer history. |
| **↓** | Return to the working line from the newest pair. Outside recall, TI handles Down. |
| **MATH** | Right cycles through ALG, CALC, GRAPH and ADV. See [commands](desk.md). |
| **MATH → GRAPH 9** on an empty line | Recall a native Y equation. |
| **APPS → PlusSix** | Select Auto, Exact, Approx or Disable. |
| **CLEAR** | Leave recall or close the native menu without submitting. |

![Native MATH tabs](images/preview-home.png)

### Superscripts and automatic scrolling

![Aligned powers in a partial derivative](images/home-power.png)

The [TI-84 Plus MathPrint examples](https://education.ti.com/-/media/TI84Plus_guidebook_EN.pdf#page=44)
show readable five-pixel exponents beside a larger base. PlusSix uses
TI’s small font for both. In the answer above, the exponent occupies
scanlines 16–20 and both Xs occupy 18–22. This raises the original
digit two pixels and leaves scanline 23 clear. A simple power fits
in one Home row, including in a fraction numerator.

Live entry still wraps vertically at 16 display cells. In history the
left and right arrows pan a wide selection horizontally. At the bottom
of Home, PlusSix moves all eight scanlines for submitted results and
finishes native editor wraps. The eighth scanline now carries the
derivative bar and the lower hook of the integral sign. See
[Milestone 4.8](milestone-4.8.md) for timing and memory measurements.

![Scrolling powers on Home](images/scroll-home.png)
![Token history](images/history-home.png)

## What Ans means

Bare Ans follows the newest usable result. A symbolic expression
can be used directly, fed into a formal command, or combined with
other terms supported by the polynomial engine. A bare reference
can also recall a radical or antiderivative without trying to expand
it. Indexed Ans selects a retained result by age. The history limit
is 99 pairs or approximately 8 KiB, whichever fills first.

The TI-83 Plus has no native general symbolic expression type for Ans.
PlusSix resolves symbolic references during Home submission. Native
numeric Ans remains available to TI-BASIC and other applications.
A purely formal answer leaves that real alone. Explicit formal commands
treat X as a symbol even if assigned. Ordinary typing reads native X
when present. For example, after storing 3 in X and differentiating
X², `Ans+X` gives 2X+3. Real stores still go through TI-OS. For a symbolic
store, PlusSix keeps the exact expression with a fingerprint of the
native real. [See assignment examples](milestone-3.md).

For numeric results, bare Ans checks the current native real against
a nine-byte fingerprint. Numeric letter stores use their latest
retained store record. Symbolic bindings use the same check and survive
history eviction. A changed value invalidates reuse.
Rewriting the same bytes cannot be detected. Native integers with
up to 14 digits can also be read without a previous record. Decimal
fallback history uses TI's formatted precision. Bare numeric Ans can
therefore be more precise than a recalled decimal.

History is a record of supported expressions. A graph confirmation,
solution list, matrix display, error, unsupported tokens or program
execution may produce no reusable expression. These do not supply a
new indexed result. Indexed references outside the retained range
display Unevaluated. Nested radicals, arbitrary functions and
integration constants have limited support. The native editor can
accept longer input than PlusSix can process. The current CAS bounds
are 128 input or expanded token bytes and 105 output glyphs. Most
supported tokens are single-byte. See [algebra limits](desk.md).

## RAM and persistence

The **P6HIST** AppVar grows in small blocks and wraps between complete
pairs. Launch PlusSix with an unarchived v2 file to migrate the old
history in place. The older application cannot open v3. The previous
P6HOME and standalone PLUS6H books are left untouched. Old entries
are not imported. Disable an older hook before replacing the app.

| Item | Bytes |
|---|---:|
| Fixed payload including mode, counters and native Ans fingerprint and ring offsets | 29 |
| AppVar length word and VAT entry | 15 |
| Empty total | 44 |
| First 1/3 pair | +9 |
| Six 1/3 pairs, including overhead and three spare bytes | 101 |
| Function F(X) | Length of the current definition |
| Numeric letter store | Nine additional bytes for the real |
| Pinned symbolic binding | 12 bytes plus the result tokens, independent of history |

A pair consists of kind, input length, output length, the two native
token streams, and an optional store fingerprint. The emulator reads
back `02 03 03 31 83 33 31 83 33` for 1/3. The earlier implementation
reserved 1,261 bytes before the first key. Display strings were easy to
send to PutC but lost the distinction between TI tokens and characters.
History now keeps division as $83 and power as $F0. The renderer computes
positions when drawing. The evaluators still emit temporary glyphs.
A temporary reply bridges events 2 and 0. Up to 16 bytes of short
reply space can remain allocated for reuse. Reference expansion can
temporarily add 130 bytes. See the [ring format and timings](milestone-4.75.md).

For a backup, select **2nd → MEM → Mem Mgmt/Del → AppVars → P6HIST**
and press ENTER. An asterisk marks the archived copy. Unarchive it
before further use, and after a RAM reset unarchive before launching
PlusSix. The archive tests recover mode, history and F(X), including
a reset during a menu. A RAM-only copy is lost on reset. If creation
fails or the AppVar is archived or incompatible, the editor remains
native and the history-dependent features are unavailable. Disable
and re-enable the hook to retry installation after freeing space.

## Implementation notes

* Event 1 presents the OS editing gap at $96F4–$96FB. A selection from
  [the Menu hook](../src/menu.inc) returns a key to the Home hook.
  The hook passes ENTER to the OS with both sides of the gap intact. History recall copies whole tokens to the right side of the gap and
  uses JCursorLast to wrap the recalled line. Clearing
  bit 5 at IY+12 prevents automatic insertion of a second Ans.
* The open gap needs at least 1,024 free bytes to borrow and restore
  appBackUpScreen. At 1,792 bytes the hook can also use SaveDisp and
  RestoreDisp to preserve all 768 LCD bytes across history cancellation.
  With less space the fallback repaints the OS shadow. TI screens can
  also restore their own plain-text shadow. On return via QUIT the
  hook repairs fraction bars and matching short typeset pairs.
  Wrapped or partial pairs can still revert to plain text. At 2,560
  bytes a second temporary frame supports pixel scrolling.
* The [TI scroll routine](../../bcall-reference/calls/4A.md#s4A5F)
  moves only the first seven scanlines of each eight-line band.
  [PlusSix](../src/scroll.asm) moves the eighth after native scrolls.
  Up highlights the existing LCD rows and preserves the native editor.
  [Older pairs](../src/scroll.h) are laid out again from their tokens
  as they enter the screen. No per-entry bitmap is stored. Entries too
  wide for one screen or too tall for the remaining space may reflow.
* On Home, [Menu hook](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9BC0)
  events supply a temporary menu table in the editor gap. TI still
  handles key navigation, digits, scrolling and cancellation. When the
  cxRedisp slot is available, opening MATH saves the LCD and cursor
  beyond the table in that same gap. Returning to Home restores both
  before accepting the next key. With less than 1,024 bytes in the gap
  PlusSix leaves the menu alone. The hooks do not alter program menus.
* Event 2 reads the completed temporary program #. Symbolic and indexed
  requests run before TI can evaluate X or multiply by the index.
  For ordinary numeric input TI evaluates first. The display hook
  simplifies supported numeric radicals after TI produces a real.
  Formal operations reserve 774 FPS bytes for the screen backup, then
  360 for integer polynomials or 1,692 for general arithmetic and
  sparse algebra. The short bank switch saves 46 bytes on the CPU stack.
* InsertMem and DelMem relocate live FPS data. The numeric hook recovers
  its frame from the new FPS using the saved distance. The emulator
  checks the displacement of FPBase and FPS against the actual AppVar
  size change. It also compares the borrowed screen bytes before and
  after the hook.
* Closed-editor display temporarily reserves a 387-byte FPS strip
  when at least 899 bytes are free. Direct drawing remains available.
  The renderer measures proportional OS glyphs, draws raised literal
  exponents and radical roofs, and centers numerator and denominator
  runs on solid rules. Separate terms can have their own fractions.
  General nested layouts are limited. Wide results retain wrapped
  text. The native shadow remains readable if TI repaints the screen.

## TilEm measurements

The [Milestone 4.75 build](milestone-4.75.md) uses 94,225 bytes before
signing. See its [callback timings](milestone-4.75.md#benchmarks)
for costs including history and drawing. The following kernel timings
are baseline measurements from the earlier four-page release.

On the clean fixture, MemChk reported 24,276 bytes at 1/3. Its packed
kernel reserved 81 FPS bytes and took 36,813 emulator clocks. Forcing
the general arithmetic path used 1,692 bytes and 226,137 clocks. These
times exclude TI parsing, history growth and LCD drawing.

The 4.75 [pressure tests](../tests/compat.py) dimension two lists to 999
entries each, then vary a third. History growth changes free memory
between submissions. Below the safety margin a record may be skipped.

| Third list length | 2/3+1/7 | Next 1/3 |
|---:|---|---|
| 422 | 2,486 free, exact | 2,475 free, exact |
| 557 | 1,271 free, decimal | 1,254 free, exact |
| 627 | 641 free, decimal | 624 free, exact |
| 632 | 596 free, decimal | 579 free, decimal |
| 657 | 371 free, decimal | 375 free, decimal |

At 557 entries the derivative menu opened, the operation reported
No RAM, and 1/3 still worked afterward. [History tests](../tests/history.py)
inspect token bytes, evict the oldest record, retrieve Ans(99) and
recall a 58-byte input. [Home tests](../tests/home.py) compare actual
pixels, exercise formal chains and compare graph output to hand-entered
equations. Hardware installation, key timing and interrupted Flash
writes remain unverified.
