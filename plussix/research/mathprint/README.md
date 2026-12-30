# MathPrint on the monochrome TI-84 Plus

**Let TI own structured entry and ordinary native results when MathPrint is active. Keep PlusSix responsible for symbolic operations and exact results that TI would approximate.** The Home hook can yield to TI on OS 2.53MP. The [symbolic result experiment](results.md) verified a native Home result path for a bounded set of PlusSix expressions, including history recall.

This is a TilEm model 4 study of selected paths through English OS 2.53MP. Addresses are hexadecimal physical Flash page and logical PC. In the update, page 14 maps to physical 34. Names below describe observed roles. They are not TI symbols or an ABI. The research changes no application source.

The follow-up [P6MP live prototype](live/README.md) runs native entry, the compiled algebra engine, native result rendering and symbolic Ans in one calculator session. The comparisons below describe the earlier release build.

## What went wrong on Home

![Stock, PlusSix and pass-through LCD captures](handoff.png)

Rows show stock TI, the unmodified PlusSix build at 1148b57 and the diagnostic that yields key and result events. Columns show editing 2³, its answer, editing 2³ over √(9), and its answer. The middle row shows why testing the final value alone misses editor errors.

The [Home hook](../../src/plussix.asm) sees key event 1, submission 2 and display 0. The [linear editor](../../src/entry.inc) calls InsDisp and left/right/delete services on the live gap. On this OS that gap can represent **just one child**. With PlusSix active, the power key put a caret beside a stale cursor. After ENTER the LCD showed Done even though OP1 at event 0 already held 8. With only display yielded the answer was correct but the editing artifact remained.

Each cell compares all 768 LCD bytes to a cold stock run after the same keys. A mismatch is not necessarily a math error. Each diagnostic redirects only the named routines in a disposable RAM-hosted copy of the app image to its existing pass return. No patched package is written.

| Yielded to TI | 2³ edit | 8 | n/d edit | 1/3 stacked | ordinary 1 ÷ 3 | nested edit | 8/3 stacked |
|---|---|---|---|---|---|---|---|
| Nothing, release build | differs | differs | same | same | differs | differs | same |
| editorKey only | same | differs | same | same | differs | same | same |
| All keys, with or without submit | same | differs | same | same | differs | same | same |
| Display only | differs | same | same | same | same | differs | same |
| Keys and display, submit still active | same | same | same | same | same | same | same |
| Entire Home callback | same | same | same | same | same | same | same |

Stock 1 ÷ 3 returned a **decimal**. The n/d template returned a stacked fraction. Both have the same trailing eight OP1 bytes at display, but the first byte was 00 for division and 18 for the template. The nested 8/3 result also began with 18. The current hook masks bit 7, then passes nonzero types through. This explains why the fraction can survive even with the display hook installed. These observations do not establish how to manufacture an exact TI result from an arbitrary rational.

At event 2 in the keys-and-display diagnostic, both sides of the gap were empty. Memory at the gap start showed `03 00 32 F0 33` for the power and `03 00 31 83 33` for ordinary division. For the template it began with `64 00`, not a comparable three-token expression. Treat these as snapshots, not a parser contract. The active field and stale bytes cannot substitute for finding the submitted expression.

## Editor disassembly

- **06:7CA3** tests bit 2 of (IY+44), then jumps to 7EE9 on the MathPrint cursor path. Classic fell through to 7CAA. In the paired digit traces the corresponding bit at 8A34 was set and clear respectively. This is a candidate for a model- and version-gated mode check. It is not a universal capability flag.
- **34:43C4** saves the pointer from 8DC2 to 8529 and dispatches translated keys. Right (01) reaches 4181, Left (02) 4293, Up (03) 407C and Down (04) 4102. The latter checks template kinds including 20 at 4125 before selecting a child. These are translated values, different from raw keypad codes. Classic did not enter 43C4 on the paired digit.
- **34:4B7F** searches fields by ID. At 4BAB the active field can skip to the edit tail at (96FA). Otherwise 4BC0 adds 17 decimal, reads a little-endian length with 4C14, advances two bytes and adds the length. The next ordinary field is therefore at `base + 19 + length`. Operator lookup at 4BCA has a different stride.
- **34:795A** clears bit 3 of (IY−1), checks editing and sets the bit when (8DF4) equals (8DC2). The frequently called 6ACA tests this bit. At 7A6E the forward iterator increments HL and, for the active field, replaces (96F6) with (96F8) when HL reaches the gap. The reverse path at 7A81 maps (96F8)−1 to (96F6)−1. The token reader at 79F7 uses these helpers and can back up one byte. The active path at 79D3 checks the end at (96FA), while the contiguous path tests BC.
- **The gap moves between fields.** In the power probe the visible sides progressed from empty | EF 1E to 33 | empty. Right exposed the outer stream `32 EF 2A 04 00 EF 2D`. In the fraction probe the numerator held 31. Down replaced it with the EF 1E placeholder and typing 3 replaced that with 33. Up returned to 31. Down then landed before 33. The placeholder and EF 2D appear to mark an empty slot and the end of a reference respectively.

### Two linked record types

Trace the field pointer at (8DF4) on entry to 795A and the operator pointer at (8DF2) on entry to 61C4. Words below are little-endian. Offsets in this table are **decimal**. Geometry roles follow the measured layouts and address arithmetic. Some fields change across passes.

| Offset | Field | Operator |
|---|---|---|
| 0 | ID | ID |
| 2 | 00 in sampled fields | kind, e.g. 20 fraction, 27 radical, 2A exponent |
| 3 | owning operator ID | containing field ID |
| 5 | height | child count in these cases |
| 7 | width | height |
| 9 | vertical reference, inferred | width |
| 11 | relative x | vertical reference, inferred |
| 13 | relative y | relative x |
| 15 | varies during editing | relative y |
| 17 | stored payload length | additional metadata, not decoded |
| 19 | token stream, possibly split by gap | do not assume the field layout |

In nested step 27 the outer field 03 contains `EF 20 04 00 EF 2D`. Fraction 04 owns fields 05 and 06. Field 05 contains `32 EF 2A 07 00 EF 2D`, with 33 in field 08 owned by exponent 07. Field 06 references radical 09 whose child 0A contains 39. The base 2 stays in the surrounding stream. This is a hierarchy of token runs with references, not evidence for a separate syntax node per character. IDs and addresses vary across sessions.

## Layout and painting

The common dispatcher at **34:6201** indexes a word table in HL by twice the difference between the kind at 8DE7 and 1F. It loads the target via 0033 and transfers with PUSH HL, LD HL,0 and RET. Several passes use this tail. Only the paint entry at 61FE supplies table 6215. Sampling the target at 6210 avoids interpreting table data as instructions.

| Kind | Width | Height | Child y | Child x | Paint |
|---|---|---|---|---|---|
| Fraction 20 | 6E83 | 7166 | 772E | 7507 | 6306 |
| Radical 27 | 6E9F | 7183 | 77A0 | 7532 | 639D |
| Exponent 2A | 6EC9 | 71BD | 7743 | 7551 | 6471 |

Column roles are inferred from the fraction routines and the parallel targets in the nested trace. At 61C4 the renderer increments depth (8515) and adds operator offsets 13 and 15 decimal to 8DFE and 8E00. The caller around 677A preserves state across nested painting. The exponent handler jumps to the first-child path. The radical handler also draws a roof. The fraction handler visits both children via 6468 and 6474, reads their widths and calls the unsigned maximum routine at 6E97.

For the three sampled editing layouts, in pixels,

```text
width  = max(top.width, bottom.width) + 4
height = top.height + 3 + bottom.height
child.x = floor((width - child.width) / 2)
top.y = 0
bottom.y = top.height + 3
```

The halving helper at 6695 uses SRL H and RR L. The active field includes space for the cursor, so measure after each focus change. The following sizes are width × height.

| Trace | Top | Bottom | Fraction | Top x | Bottom x |
|---|---|---|---|---|---|
| mp/27, 1 over 3 | 4×5 | 9×5 | 13×13 | 4 | 2 |
| wide/23, 123 over 4 | 12×5 | 9×5 | 16×13 | 2 | 3 |
| nested/27, 2³ over √(9) | 8×8 | 20×7 | 24×18 | 8 | 2 |

**LCD evidence.** The bar path at 5EB6 calls fixed-page 3496, whose bank gate selects 04:4382. The pixel loop writes to port 11 at 04:4285. While entering the fraction, the observed inclusive x ranges changed from 1…10 to 1…7 to 1…10 after typing 1, pressing Down and typing 3. On ENTER two calls each painted five pixels, consistent with the input and right-aligned result. Both use fraction handler 6306. The wide case painted 13. Another path at 01:6384 emits glyph rows. In each of these five key windows 04:61D6 also sent **744 zero bytes** (62 rows × 12). These samples support a large clear and repaint even on a field change. They do not establish the behavior of every edit or blink.

## Implications for PlusSix

1. **Separate capability, mode and ownership.** Qualify the OS and check active mode at each Home transition. Keep Classic and 83 paths independent. In MathPrint yield editing, including arrows, deletion, shifted templates and ordinary insertion. Up and Down already navigate fields. Give explicit CAS commands a separate gesture or menu.
2. **Keep ordinary submission and display native together.** The diagnostic retaining event 2 worked for the four numeric examples. It does not prove safe CAS interception. Verify the fully flattened input at a supported submission boundary, including nested precedence, before consuming an explicit command. Preserve native Ans, replay, scrolling and history on pass-through.
3. **Keep exact semantics explicit.** In Exact mode, blindly yielding 1 ÷ 3 would lose a fraction. Preserve a CAS display path for exact or symbolic results, including unassigned variables and radicals. The result writer can preserve formatting and recall while numeric Ans remains separate. A production adapter needs an explicit policy for both. Do not call 34:6306 directly or inject private node records. The renderer needs the object graph, edit state, scratch memory, viewport and balanced traversal.
4. **Borrow the layout algorithm on older models.** A compact token run plus references, measured child boxes and a separate paint pass are useful. Test cursor width, odd centering and over-wide children. Compare selective redraw against a full clear. Copying the observed metadata would cost at least 95 header bytes for five fields alone in the nested case.

No production change is included. Untested areas include 2.55MP, other models, hardware timing, mode changes with the hook live, malformed or deep templates, low RAM, long scrolling, end-to-end symbolic command handoff and custom results outside the [tested cases](results.md). The Z80 traces establish behavior, not the original source language.

## Replay

From the PlusSix directory use the [reference dependencies](../../../bcall-reference/reproduce.md), including the local debugger fixture, TilEm 2.0 core, z80dasm 1.1.6, 7z and the family ISO two directories above. Supply the model 4 boot fixture in `build/bf84pbe.hex`. [run.py](run.py) checks the boot and 2.53MP update hashes. The full comparison also checks the signed six-page build and symbol hashes from 1148b57 before redirecting any code. Put the matching package and symbols in `build/mp/1148b57/` to keep the current release intact. A historical checkout can still use `build/` directly. Run these probes serially with other tests because they rebuild the same runner.

```sh
PYTHONPATH=tests python3 research/mathprint/run.py --stock-only
# With the pinned PlusSix.8xk and PlusSix.sym from 1148b57
PYTHONPATH=tests python3 research/mathprint/run.py
```

[trace.c](trace.c) boots the assembled fixture in memory. Negative scan codes in the script enable tracing for that key. The traces use TilEm pre-execution callbacks, including prefix fetches, not clock counts. [check.py](check.py) generates `build/mp/annotated.asm` locally with physical addresses and visit counts for 35 selected blocks. Zero means unobserved in the sampled windows. It also verifies the editor, geometry, dispatch, LCD and comparison table. No ROM or generated listing belongs in Git.

Each session directory under `build/mp` contains numbered PBM screenshots, a log and selected binary traces (eight native-endian 16-bit words per row, page, PC, AF, BC, DE, HL, IX, SP). Log records include the key step, gap descriptor, preceding bytes and left|right halves, IY flags and LCD. Node and object rows capture headers and a short memory preview which may extend beyond the valid payload. Event rows give step, A, BC, OP1, gap pointers and a memory preview. The comparison prints one bit per table column, 1 for identical pixels.
