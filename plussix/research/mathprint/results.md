# Writing symbolic results to TI-84 Plus MathPrint

**Yes. BCALL $53C8 can put an unevaluated expression on the right side of Home and into native recall history.** On English OS 2.53MP the calculator built the field hierarchy, sized the expression, painted it and later restored it for editing. The call did not bind the expression to numeric Ans.

This is a research result from TilEm model 4. The [test hook](feed.asm) replaces the Home callback in a disposable image. The release app is unchanged. Nothing here establishes a supported interface across OS versions.

The subsequent [live integration](live/README.md) replaces the split experiment with a signed app that computes each result on the calculator and handles exact Ans. Its [length-based writer and recall tests](live/README.md#longer-results-and-recall) cover answers through 105 native bytes. The short-buffer observations below describe the original probe.

## What the calculator drew

![Seven PlusSix results and two diagnostic cases](results.png)

Read across each row. The 8 at left is the test trigger. Everything at right was drawn by TI. The first six panels and the bottom middle panel use real PlusSix answers. Bottom left is a hand-encoded nesting test. Bottom right intentionally leaves an extra Done line.

| PlusSix input | Native result | Recalled with X set to 2 |
|---|---|---|
| (X+1)² | X²+2X+1 | 9 |
| (X+√2)² | X²+2X√2+2 | about 11.65685425 |
| X/2+X/3 | 5X over 6 | 5/3 |
| 1/√2 | √2 over 2 | about 0.7071067812 |
| (X+2)(X−2) | X²−4 | 0 |
| (X²+1)/3 | X²/3 + 1/3 as two stacked fractions | 5/3 |
| (X+1)⁵ | X⁵+5X⁴+10X³+10X²+5X+1 | 243 |

The fifth-power expansion was 25 bytes. Its right edge showed a scroll indicator. Recall and evaluation retained the offscreen terms.

![Output, Up, ENTER to recall, ENTER to evaluate](recall.png)

From left to right, TI displays the result, selects it with Up, copies it into the editor on ENTER and evaluates it on the next ENTER. The input was 8 in every case. In separate runs immediately evaluating Ans+1 returned 9 in all seven cases. This distinguishes the history record from the last numeric value. Passing a symbolic answer to the writer does not implement symbolic Ans.

### What ran where

1. [feed.py](feed.py) extracts the fourth page of the hash-checked six-page build at 1148b57. The existing [kernel runner](../../tests/kernels.c) executes the linked Z80 algebra bank at $4000 in a separate TilEm process. Each answer is checked against the expected PlusSix bytes before conversion.
2. The host translates that answer and assembles it as a constant in the diagnostic hook. A fresh TI-84 Plus fixture launches the app and uses the keypad to enter 8. The hook passes key and submit events through. At display event 0 it supplies the chosen expression instead of the numeric display. The trigger checks only the leading bytes of 8 and is specific to the fixture.
3. All painting, result insertion, recall and reevaluation happen inside 2.53MP. The host does not write the LCD, fabricate a history record or patch the OS. This split test does not yet run the CAS and renderer in the same callback or prove their scratch RAM can coexist.

## Recovered call path

Addresses use physical page and logical PC. These roles come from the local disassembly and executed traces. They are descriptive labels, not published routine names.

| Site | Observation |
|---|---|
| 38:7B78 | The Home hook's Z flag selects normal formatting or the handled path. The normal path sets bit 2 and clears bit 6 of (IY+$49) before the formatter. |
| 06:4E6E | Native result formatting reaches RST $28 followed by selector $53C8. A stock n/d answer of 1/3 supplied A=$18, HL=$848E and BC=3 with bytes 31 F6 33. |
| 37:6F36 | Target of $53C8. Saves working state, stages output, converts display bytes and constructs a Home record. The path at 6F8B saves 30 bytes starting at $848E. This does not prove a 30-byte API limit. |
| 37:6FF6 and 7016 | The converted length goes to $86F5 and the stream to $86F7. With ordinary real type 00 the stock path used fixed text metrics. Type 18 took the structured path in these runs. |
| 37:7164 | Stores the buffer address in OP1+3 and $FFFF in OP1+1. Calls $537D at 716D. The probe saw two visits with HL=$86F5, first for measurement and later for drawing. |
| 34:4DD7 and 506F | $537D initializes expression state. The $FFFF test selects RAM input. It reads a little-endian byte count and sets up the parser bounds. $5380 at 34:4E03 releases state. Let the result writer handle this pairing. |
| 37:70E1 and 7101 | Appends metadata following the converted bytes and calls the history path. The later draw at 37:747B uses the same buffer. |
| 38:7B96 | If bit 5 of (IY+0) remains set on the tested handled path, TI calls $53C8 again with A=$15 and prints Done. Clearing this bit after drawing prevented the second write. |

The [probe](feed.asm) stages zero-terminated bytes at $848E, sets HL to that address, BC to the byte count excluding the terminator and A to $18. It mirrors the formatter flags, executes RST $28 / DW $53C8, clears bit 2 of (IY+$49) and bit 5 of (IY+0), restores saved registers and returns NZ. The observed recipe is sufficient for these cases. Individual register requirements, all clobbers and error unwinding have not been isolated. A=$18 was borrowed from the native fraction display path. It is not a declaration of a new symbolic data type.

### Encoding matters

| PlusSix output | Probe bytes (hex) | Observed use |
|---|---|---|
| X and digits | 58, 30–39 | literal variable and digits |
| +, −, ^ | 70, 71, F0 | binary operators and exponent |
| internal root marker 10 28 | BC | radical opener |
| closing parenthesis | 11 | closes the radical |
| fraction separator | F6 | writer expands it to EF 2E |

For 5X/6 the hook sent `35 58 F6 36`. At 37:7164 the buffer was `05 00 35 58 EF 2E 36`. The extra byte matters. ASCII slash 2F instead displayed QuartReg. In the hand-built nested sample `10 58 F0 32 70 31 11 F6 BC 32 11`, parentheses keep X²+1 together above √2. Without grouping, X²+1 followed by a fraction separator and 3 rendered X² plus one third. Never translate all slashes without considering the boundaries of the numerator and denominator.

## Recommendation

Use this as a **version-gated output option** after native editing, with the existing PlusSix renderer available for unsupported cases. Encode from known expression structure. Preserve an independent exact result for CAS chaining. A numeric Ans that disagrees with the screen is a release blocker unless the app explicitly handles that distinction. Native history recall is valuable because the user can select the original expression and edit it.

Before integration, test real callback workspace ownership, prior hook state, error exits, low RAM, repeated custom answers, mode changes, long or deeply nested results and each target OS on hardware. Only enable the call on verified versions. The probe rejects encodings reaching 30 bytes after expansion by design. That bound and the small operator whitelist are experimental safeguards, not TI specifications.

## Replay and references

Use the [same fixtures as the editor study](README.md#replay) and Pasmo 0.5.3. From the PlusSix directory run the following with pasmo on PATH or PASMO set to its executable.

```sh
PYTHONPATH=tests python3 research/mathprint/run.py
PYTHONPATH=tests python3 research/mathprint/feed.py
```

The first script produces the local annotated listing. Its visit counts cover selected stock keys. The second checks seven linked results, the hand-built nested case, two negative controls, normalized streams, observed node kinds, LCD hashes, numeric Ans and seven history round trips. Per-session logs under `build/mp` include result rows with step, PC on page 37, AF, BC, HL, SP, bytes at $848E and bytes at $86F0. These contain temporary memory beyond the payload. Use the length words. The screenshots are enlarged TilEm LCD captures.

The $4000 table on physical page $3B appears to extend through $5449, or 288 aligned candidate slots beyond the 1.16 endpoint $50E9. This is a comparison across models and versions, not a count of unique MathPrint APIs. [TI's product page](https://education.ti.com/en/products/calculators/graphing-calculators/ti-84-plus) lists an App SDK. The [TI SDK documentation located](https://education.ti.com/en/guidebook/details/en/830D08FF31804AEAA2F03B8F5E89AD14/83psdk) covers the 83 Plus family. [WikiTI's 2.53MP notes](https://wikiti.brandonw.net/index.php?title=83Plus%3AOS%3AOS_2.53MP_Changes) discuss MathPrint, history and complexity limits. No published contract for this writer was identified.
