# 4.95 · Native Home on monochrome TI-84 Plus

Use **PlusSixMP.8xk** on English 2.53MP in TilEm. The same five-page
app handles MathPrint and Classic. Choose either in TI's MODE screen.
Open **APPS → PlusSix** for Auto, Exact, Approx or Disable. The six-page
TI-83 Plus package is unchanged. Both packages identify as PlusSix.
Disable any older hook before replacing the app.

![TilEm LCD captures with MathPrint above Classic](images/home495.png)

From left to right, the captures show 1/3, expansion of (X+1)², then
factorization and integration. Each column uses identical input keys
in both modes. The LCDs are enlarged three times.

## What TI owns

TI runs the editor, templates, cursor, scrolling, visible history and
recall. Enter an ordinary division or use the n/d template. **↑ ENTER**
inserts the selected result. **2nd ENTER** retrieves the input. To see
both ends of a long MathPrint result, recall it and use **2nd ←** and
**2nd →**. Right alone on the highlighted history row did not pan the
sixth-degree test. Classic may abbreviate a previous entry with an
ellipsis when navigating history. Recall preserved the whole expression.

The Home MATH menu inserts CAS functions. For example, choose **MATH →
ALG 2**, type X²−9) and press ENTER. TI's Y= and GRAPH keys keep their
ordinary behavior. The 83+ viewport, scan hook, redisplay hook, double-key
shortcuts and Recall Y overlay are absent. There is no separate CAS editor.

## Integration details

* Home event 2 sees the closed temporary program #. A live MathPrint
  gap can describe just one child. The adapter checks token boundaries,
  then compacts supported EF 2E divisions to 83 in the temporary program.
  TI supplies the grouping. Approx bypasses this conversion. Other
  templates have no general translator.
* Both builds use the same exact arithmetic, algebra, calculus, variables,
  BASIC dispatch and v3 P6HIST format. A formal answer reuses the tokens
  made by the evaluator. TI still owns numeric Ans. A native result,
  including a program result with no recordable input or a list, cancels
  a stale formal overlay. Event 3 detects changes of presentation mode
  even with no intervening ENTER. After 7, X+1 and a round trip through
  Classic, Ans+1 gives 8. Indexed records remain available.
* At event 0 a handled result goes through TI's $53C8 writer once and
  clears the pending Done flag. Short expressions use type $18 and OP3,
  allowing for in-place expansion of fractions. Above 28 bytes the
  adapter uses the length-prefixed path, type $02 at $9891 in MathPrint
  or $04 at $82B5 in Classic. It restores the borrowed bytes and words.
* The native long types can display a result without letting ENTER
  insert it. Following the [writer study](../research/mathprint/live/README.md),
  the adapter compares the type, length, 11-byte header and entire payload
  with the newest record at RAM page $83, address $577E. Only a match
  permits changing its one type byte at $5785 to $18. Otherwise display
  stands and editable recall is not guaranteed.
* In Classic the writer advanced one row even for a two-row answer.
  Typing 1 changed a visible coefficient from 20 to 21. The adapter now
  measures expanded tokens with Get_Tok_Strng, scrolls via NewLine before
  output and advances the prompt over continuation rows. The regression
  compares both answer rows against the fresh-screen LCD after typing
  below the same answer at the very bottom of Home.

## Flash and RAM

Counts exclude runs of at least 16 FF bytes within each bank, as in
[4.9](milestone-4.9.md). Logical functions are aligned across builds.

| Function | 4.9 bytes | 4.95 bytes | Change |
|---|---:|---:|---:|
| Home and arithmetic | 14,937 | 14,653 | −284 |
| Viewport and typesetting | 9,454 | 0 | −9,454 |
| Context hooks and algebra | 10,053 | 8,648 | −1,405 |
| Sparse algebra | 10,617 | 10,617 | 0 |
| Language and state | 15,329 | 15,749 | +420 |
| Calculus | 12,305 | 12,305 | 0 |
| **Total** | **72,695** | **61,972** | **−10,723** |

The unsigned image shrank from 94,225 to 77,841 bytes. Installed Flash
fell from 96 to 80 KiB. The signed transfer file is 187,716 bytes.
Removing the idle viewport bank saved a whole page. The gate maps the
remaining banks and keeps page zero for arithmetic.

**Added persistent RAM is zero.** The mode marker reuses a byte in the
formal Ans fingerprint. The existing [journal](home.md) still costs
44 bytes empty including VAT overhead and nine more for the first 1/3.
It supports exact recall, definitions and bindings independently of
TI's visible history. There is no new framebuffer or second AppVar.
The closed editor path still saves the 768-byte appBackUpScreen in a
774-byte FPS reservation. The separate long writer borrows 225 FPS
bytes with a 512-byte free-space margin. These peaks need not coincide.

| First submission | FPS observed in app banks | CPU stack below event 2, Classic / MathPrint |
|---|---:|---:|
| 1/3 | 81 B | 189 / 189 B |
| (X+1)² | 1,134 B | 157 / 167 B |
| (X+1)⁶ | 1,134 B | 173 / 169 B |
| √8 | 1,134 / 2,466 B | 167 / 169 B |

The old control also reached 81 and 1,134 FPS bytes for the first two
examples. Its CPU stack depths were 189 / 195 and 161 / 161 bytes.
The meter samples FPS minus FPBase while executing in the app and
tracks SP through the first return from event 0. This excludes TI's
private history, VAT allocations and later editor work. The final
FPS and FPBase agreed in every session. With list dimensions 999,
999 and 557, X+1 returned No RAM and 2+3 immediately returned 5.

## Performance

TilEm model 4, 6 MHz, cold boot per row and mode. Times run from Home
event 2 to the first HALT instruction after event 0, including native
redraw. They exclude key debounce and host delays. The old 4.9 package
on this same OS produced extra Done output and stale pixels. It is a
failure control, so the difference includes eliminating that work.

| Input | Classic 4.9 → 4.95 | MathPrint 4.9 → 4.95 |
|---|---:|---:|
| 1/3 | 259 → 66 ms | 430 → 246 ms |
| (X+1)² | 254 → 83 ms | 274 → 234 ms |
| (X+1)⁶ | — → 146 ms | — → 472 ms |

The native MathPrint writer is the main tradeoff. For the square, time
through event 0 alone rose from 635,254 to 1,183,416 clocks, while time
through idle fell from 1,646,810 to 1,401,450. The first 1+1 took 184 ms
and the sixteenth took 432 ms as TI redrew history. A 105-byte fraction
and radical sum took 1.81 s, then 2.42 s when recalled and resubmitted.
The full result matched both times. Two copies expanded into Ans−Ans
exceeded the shared 128-byte input budget and returned Unevaluated.

## Reproduction and scope

Use the [device fixtures](device-tests.md) and local signing tools.
Run from the PlusSix directory.

```sh
make all mp
make test-mp
make verify
make test-devices
make run-mp
```

The signed-app suite passed 31 MathPrint and 25 Classic cold boots per
model on TilEm 4 and z, including stock and 4.9 controls. The optional
2.43 fixture also passed rejection with no hook installed. Tests cover
native and indexed Ans, numeric and symbolic stores, all three modes,
BASIC programs including a CAS derivative, menus, radicals, templates,
large integers, error recovery, repeated results, recall and disable.
The 2+3 LCD and the disabled 1/3 LCD matched stock byte for byte.
Logs and per-key PBMs are in build/495. Cost lines contain step, clocks,
kHz, CPU stack depth and FPS bytes. Idle lines contain step and total
clocks. The 83+ verification passed. The older device matrix intentionally
uses PlusSix.8xk and still reports its known 2.53MP display failures.

RabbitSign verified the 4.95 package. SHA-256 is
`b29fb12ebfdd7405776c47fe7fe46e47bb666c2e34b4c6ad3feb64c9cc0edeb6`.
The 83+ build retained SHA-256
`f3f4cdbf7010a7bee1d8a3e2f87ab41baf2ed9924919f1ab300cbba12b029f77`.

**Emulator scope.** The loader places signed app pages in a disposable
image. Cable installation and physical hardware remain untested. The
version string and bank-copy entry check are partial guards. They do not check a ROM
hash or identify the language. The private RAM layout is verified only on
the English 2.53MP fixture. Other languages, 2.55MP and color models
are outside this test matrix.
