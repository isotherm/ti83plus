# How much MathPrint can the TI-83 Plus get through hooks?

**Build structured entry on Home.** An app can own the fields being edited and still let TI-OS evaluate the finished line, set numeric Ans and retain ENTRY. A Z80 probe did this on emulated TI-83 Plus 1.16 and 1.19. The smallest useful next step is a variable-length fraction with nested powers and roots. Keep the current linear editor available whenever the app cannot own the screen or represent the input.

This is a feasibility test. It replaces the Home callback in a disposable copy of PlusSix in TilEm. No modified OS or installable app is produced.

## The 83+ round trip

![Eight 83 Plus LCD captures from the hook probe](entry.png)

Read across each row. The first row shows the completed template, MATH, deletion of the exponent after closing MATH and replacement with 2. The second shows the native result, native ENTRY, re-editing the exponent as 3 and the second native result. Both OS versions produced the same eight captures.

[The probe](entry.asm) opens a single fixed template on ÷ at an empty prompt. Enter 2, ^, 3, Down, √, 9, +, 1. Each of the four slots holds one digit. Left and Right move by slot. Up goes to the exponent and Down to the radicand. DEL empties a slot. ENTER with a hole leaves the editor open. Other unhandled keys reaching this editor are swallowed. These are diagnostic bindings.

| Operation | Evidence from [the keypad tests](probe.py) |
|---|---|
| Structured editing | The Home key callback consumes edits. The calculator draws glyphs, bars and an insertion mark. The native line stays empty until submission. |
| Native submission | With exponent 2, nine calls to BufInsert ($4909) insert `32 F0 32 83 BC 39 11 70 31`. Passing the original ENTER gives 2.333333333. |
| Native recall | 2nd ENTER returns those nine bytes. Up validates the full line against the pattern, extracts the digits and clears the linear editor with $4762. Changing 2 to 3 gives 3.666666667. |
| Numeric Ans | In a separate run, Ans × 3 after the exponent-3 case returned 11. Ordinary 1 ÷ 3 remained decimal. CLEAR followed by 2 + 3 returned 5. |
| Cursor | CursorOff alone is temporary. The Cursor callback returns Z on Home and NZ elsewhere. Three idle samples matched all 768 LCD bytes. Delegating the cursor in a control changed the LCD. The custom mark is steady. |
| Menu | MATH then CLEAR restored all pixels with the existing PlusSix Menu and cxRedisp hooks. Omitting just the cxRedisp installer lost the image until Up redrew it. This tests dismissal, not insertion from a menu. |
| Context switch | MODE bypassed Home key dispatch. The Cursor descriptor stayed enabled in MODE. Restricting suppression to Home and releasing our own descriptor on Home event 3 restored normal entry on return. This path discards the draft. |

The assembled overlay is 513 bytes. It uses six persistent bytes at $9872 in appBackUpScreen for the marker, slot and four digits. **This is borrowed scratch in the fixture.** It is unsafe to assume it survives arbitrary OS or app activity. The program also uses OS drawing routines, stack and existing PlusSix menu infrastructure. The size says little about a general editor.

TilEm clock deltas were identical on both versions. Regular repaints took 256,225–256,447 clocks (about 43 ms at 6 MHz), the first took 259,352, recall reconstruction took 327,129 and insertion on ENTER took 12,705. The interval starts at Home event 1 and ends immediately before the handler's RET. It excludes most OS processing, key scan latency and evaluation. Full-screen clearing is visible in the code. Test dirty rectangles and physical LCD flicker before adopting this redraw strategy.

## Comparing the same TI-84 Plus before and after MathPrint

![2.43, 2.53MP Classic and 2.53MP MathPrint in three rows](comparison.png)

Rows are 2.43, 2.53MP Classic and 2.53MP MathPrint. Columns show typing 2^3, Up after evaluation, ENTER after Up and ALPHA Y= on a fresh line. On 2.43 the second ENTER repeated evaluation. In both 2.53MP modes it copied 8 into the editor. Both new modes also opened the fraction shortcut menu. **History selection and shortcuts can be developed independently of two-dimensional editing.**

[The comparison](compare.py) boots each configuration on TilEm model 4 without PlusSix. Addresses below are physical page and logical PC in hex. The descriptions are inferred from execution and the [existing layout study](../mathprint/README.md).

| Observation | 2.43 | 2.53MP Classic | 2.53MP MathPrint |
|---|---|---|---|
| Power key call site | 38:7CA0 → $494E | 38:7DA1 → $494E | 38:7D88 → $5350, visits 34:43C4 |
| Gap after ^ | `32 F0` on left | Same | Empty left, `EF 1E` on right |
| Gap after 3 | `32 F0 33` | Same | Just `33`. Right exposes the outer field reference |
| Token dispatch sampled | 38:5A87 | 38:59CB | 38:59CB |
| Result writer at 37:6F36 on power submission | No visit | Visited | Visited |

At the sampled token loop, HL and BC tracked the same address and A held the token lead byte. The tests check every observed address and lead byte against the contiguous RAM preview, including the two-byte step over EF 2E. These are execution landmarks, not supported hook interfaces.

| Input | Bytes observed at token dispatch |
|---|---|
| 2^3 in all three configurations | `32 F0 33` |
| 1 ÷ 3 in all three | `31 83 33` |
| (1+2) ÷ 3 in all three | `10 31 70 32 11 83 33` |
| MathPrint template with 1+2 above 3 | `10 31 70 32 11 EF 2E 33` |
| MathPrint template with 2³ above √(9) | `10 32 F0 33 11 EF 2E 10 BC 10 39 11 11 11` |

The power's child reference disappeared before arithmetic. The fraction retained a distinct operator and grouping. The scan does **not** establish when a complete stream becomes available to a Home submit hook. In particular, an active child gap is insufficient. For the 83+ generate grouped division from known fields. Retain the template choice separately if exact fractions or faithful re-editing matter. An ordinary linear quotient can have either origin.

## Implementation boundary

1. **Share expression semantics.** Keep token runs and explicit field boundaries for editable drafts, including holes. Measure children and draw from the same geometry used by navigation. Save the draft separately from the simplified CAS result. On supported 84+ versions let TI edit and normalize its completed input. Keep the [native output experiment](../mathprint/results.md) version-gated.
2. **Start on full-screen Home.** Activate structured mode explicitly. Reserve arrows for child navigation while editing and history outside it. Preserve the normal gap until a complete stream fits. Serialize with explicit grouping, check free space and handle partial failure before handing ENTER to TI or the PlusSix CAS. The probe assumes room, fixed geometry and a clean prompt. It bypasses the regular CAS callback.
3. **Test ownership before broadening scope.** Reserve durable state, handle occupied hooks, restore the previous display on cancel, and test graph and app switches, errors, ON, low RAM, word wrapping, nesting limits and long history. The probe clears the LCD, assumes a fixed result row and does not preserve previous screen content. A menu or MODE can take control before the Home hook sees the key.
4. **Treat wider OS integration separately.** No evidence here establishes structured Y=, lists, matrices, program entry, new TI-BASIC tokens, native fraction types, symbolic Ans or compatibility with 84+ binaries. Native 83+ division is still numeric. Keep PlusSix exact-result handling for those semantics.

## Replay

Use a dedicated worktree with the [existing fixtures](../mathprint/README.md#replay), including the pinned six-page PlusSix build, TilEm, the family ISO, and the 83+ 1.16 update in the reference cache for the 1.19 check. Add Pillow and Pasmo. Place the [archived TI 2.43 update](https://tiplanet.org/forum/archives_voir.php?id=1926) in `build/243.8xu`. The loader checks the update digests and uses the same model 4 boot fixture for both versions. Run from plussix.

```sh
PYTHONPATH=tests python3 research/hooks/compare.py
PYTHONPATH=tests python3 research/hooks/probe.py
PLUS_OS=119 PYTHONPATH=tests python3 research/hooks/probe.py
```

Set PASMO to the assembler path if needed. Run serially because the runner is rebuilt. Stock logs and instruction traces go to build/hooks by configuration. The 83+ logs are prefixed 116 or 119 under build. Cursor rows give enable state and context, elapsed rows give clocks. Only the comparison and entry contact sheets are retained with the research. All conclusions are from emulation.
