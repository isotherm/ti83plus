# Native Home and symbolic Ans

Open **APPS → PlusSix → ENTER** once. Type expressions on the normal
flat Home line. TI-OS owns the cursor, insertion, deletion, menus and
ENTRY. PlusSix typesets results automatically on full-screen Home.
There is no separate editor. A busy hook slot prevents installation.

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
| `Ans`, **↓ MATH 2** | (X+2)(X) |
| `X²`, **↓ VARS 2** | An antiderivative with a stacked fraction and +C |
| `X²,0,2`, **↓ VARS 3**, then `Ans+1 ENTER` | 8/3 then 11/3 |

Use **2nd (−)** for the native Ans token. Follow it with parentheses
and a literal index from 1 to 99. Inside PlusSix this reserves syntax
that TI-OS otherwise interprets as implicit multiplication. Use an
explicit multiplication sign for `Ans × (2)`.

![Integral on Home](images/integral-home.png)
![Maclaurin polynomial on Home](images/series-home.png)

| Key | Action |
|---|---|
| **↑** | Open the newest input/result pair. Up moves older and Down newer. |
| **←** or **→** | Select input or result. ENTER copies it to the OS line for editing. |
| **TRACE** | Pan a long history result. |
| **↓** | Choose MATH, VARS, Y= or ZOOM for the current input. See [commands](desk.md). |
| **↓ Y=** on an empty line | Recall a native Y equation. |
| **↓ MODE** | Cycle Auto, Exact and Approx. CLEAR returns to Home. |
| **CLEAR** | Cancel a view. In a submenu it returns to the command list. |

![Home command list](images/editor-home.png)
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

The versioned **P6HIST** AppVar grows as you use it. The previous
P6HOME and standalone PLUS6H books are left untouched. Old entries
are not imported. Disable an older hook before replacing the app.

| Item | Bytes |
|---|---:|
| Fixed payload including mode, counters and native Ans fingerprint | 23 |
| AppVar length word and VAT entry | 15 |
| Empty total | 38 |
| First 1/3 pair | +9 |
| Six 1/3 pairs, including overhead | 92 |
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
A temporary command reply bridges events 2 and 0 and is released on
display. Reference expansion can temporarily add 130 bytes.

For a backup, select **2nd → MEM → Mem Mgmt/Del → AppVars → P6HIST**
and press ENTER. An asterisk marks the archived copy. Unarchive it
before further use, and after a RAM reset unarchive before launching
PlusSix. The archive tests recover mode, history and F(X), including
a reset during a menu. A RAM-only copy is lost on reset. If creation
fails or the AppVar is archived or incompatible, the editor remains
native and the history-dependent features are unavailable. Disable
and re-enable the hook to retry installation after freeing space.

## Implementation notes

* Event 1 presents the OS editing gap at $96F4–$96FB. Down reads the
  two lengths and leaves both sides untouched. The command returns
  ENTER to the OS. History recall uses fDel and finsDisp. Clearing
  bit 5 at IY+12 prevents automatic insertion of a second Ans.
* The open gap needs at least 1,024 free bytes to borrow and restore
  appBackUpScreen. At 1,792 bytes the hook can also use SaveDisp and
  RestoreDisp to preserve all 768 LCD bytes across menu cancellation.
  With less space the fallback repaints the OS shadow. TI screens can
  also restore their own plain-text shadow. On return via QUIT the
  hook repairs fraction bars. Other typesetting can revert to flat
  text after an OS redraw.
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
* The renderer measures proportional OS glyphs, draws raised literal
  exponents and radical roofs, and centers numerator and denominator
  runs on solid rules. Separate terms can have their own fractions.
  General nested layouts are limited. Wide results retain wrapped
  text. The native shadow remains readable if TI repaints the screen.

## TilEm measurements

The current unsigned image occupies 59,038 bytes across four Flash
pages. The first holds assembly and 13,731 bytes of compiled arithmetic
and history code. The Home bank uses 15,762 bytes, the polynomial and
calculus bank uses 12,002, and the sparse algebra bank uses 9,886.
The fourth page adds 16 KiB to installed Flash usage. It does not
reserve persistent RAM. See [Milestone 3](milestone-3.md) for the
workspace bounds. The preceding three-page build used 44,399 bytes.

On the clean fixture, MemChk reported 24,276 bytes at 1/3. Its packed
kernel reserved 81 FPS bytes and took 36,813 emulator clocks. Forcing
the general arithmetic path used 1,692 bytes and 226,137 clocks. These
times exclude TI parsing, history growth and LCD drawing.

The [pressure tests](../tests/compat.py) dimension two lists to 999
entries each, then vary a third. History growth changes free memory
between submissions. Below the safety margin a record may be skipped.

| Third list length | 2/3+1/7 | Next 1/3 |
|---:|---|---|
| 422 | 2,492 free, exact | 2,481 free, exact |
| 557 | 1,277 free, decimal | 1,260 free, exact |
| 627 | 647 free, decimal | 630 free, exact |
| 632 | 602 free, decimal | 585 free, decimal |
| 657 | 377 free, decimal | 381 free, decimal |

At 557 entries the derivative menu opened, the operation reported
No RAM, and 1/3 still worked afterward. [History tests](../tests/history.py)
inspect token bytes, evict the oldest record, retrieve Ans(99) and
recall a 58-byte input. [Home tests](../tests/home.py) compare actual
pixels, exercise formal chains and compare graph output to hand-entered
equations. Hardware installation, key timing and interrupted Flash
writes remain unverified.
