# TI-83 Plus BCALL reference

**Looking for the monochrome TI-84 Plus?** Its [OS 2.53MP reference](ti84plus/README.md) has a separate [quick reference for 288 additions](ti84plus/quick.md), [shared-selector comparison](ti84plus/shared.md) and [physical ROM index](ti84plus/rom.md). All counts and addresses below refer to the TI-83 Plus.

[Solver flags and remote keys](app-solver.md) · [Branch trials for 168 selectors](app-branches.md) · [Follow-up on 251 selectors](app-routes.md) · [235-app study of undocumented BCALLs on both models](app-callers.md) · [Call sites and register samples](app-sites.json)

**Baseline · TI-83 Plus OS 1.16, boot 1.00**  
[ROM entries and callers](rom.md) · [RAM cross-reference](ram.md) · [How to interpret the traces](methods.md)

[Quick reference for all 1,507 slots](quick-reference.md) · [Terminology and examples](terminology.md) · [37 installed application tests](applications.md) · [Observed application callers](applications.md#sitelist)

Every entry starts with **Purpose** and **Programming context**. The first summarizes the operation. The second explains when it matters, often by comparing nearby routines or working through an example. For instance, [Intgr](calls/40.md#s405D) and [Trunc](calls/40.md#s4060) disagree on negative fractions. [Why use a BCALL?](terminology.md#bcalls) explains the difference between an application entry point and an internal step in a longer OS operation.

[Official TI update and replay](live.md#update) · [Parser snapshots and replay](live.md#parser) · [Interactive keypad tests](live.md#monitor) · [TI-BASIC dispatchers](live.md#programs)

[Look up a name](names.md) · [Worked analyses](analysis.md) · [Unmatched source addresses](outside.md) · [Reproduce the tests](reproduce.md)

This reference covers every aligned slot in the two identified firmware tables, including unnamed entries. Each slot has a purpose description. The descriptions combine source terminology with observed behavior and may cover only the paths tested. Each record separates source labels, the destination reached through RST $28, the first assembly instructions, and observations from instrumented execution.

| Evidence | Coverage |
|---|---:|
| OS table, $4000–$50E9 | 1,444 |
| Boot table, $8018–$80D2 | 63 |
| Static destinations confirmed by TilEm | 1,507 of 1,507 |
| Distinct destination addresses | 1,496 |
| No name in the three symbol lists | 170 |
| Candidate code entries walked by Ghidra | 1,503 |
| Entry instructions checked across 3,006 runs | 17,777 |
| Constant slots with exact byte checks | 4 |
| Instrumented path samples | 3,006 |
| BCALL vs ordinary CALL pairs | 3,006 |
| Distinct entries seen during boot and keypad use | 453 |
| Physical targets with matched native CALL and RET | 264 |
| Selectors with specific behavior tests | 1,503 |
| Of those, selectors without an SDK routine heading | 970 |
| Immediate RET entries established statically | 8 |
| Source addresses outside the aligned tables | 78 |

**Behavior review is ongoing.** 4,543 behavior tests cover 1,503 code selectors, including the eight immediate returns. Four slots address numeric data. In this baseline suite, 1,426 have a checked normal return, 29 have a checked error unwind but no normal return, and 48 have only intermediate or nonreturning transfer checks. Of the 170 unlabeled slots, 168 have dedicated cases and 2 are data. Even tested routines can have unresolved paths and side effects.

The [debugger runs](live.md#limits), [official TI returns](live.md#update), [archive operations](live.md#archive), [full link transfers](applications.md#sends), [parser replays](live.md#parser) and [keypad tests](live.md#monitor) bring the normal-return total to **1,449**. In addition, four [TI-BASIC dispatchers](live.md#programs) have checked native continuations. Another 15 tests reached a working monitor, 27 entries explicitly dispatch errors and [$4C51 launched installed applications](applications.md). Three more tests verify [nested error frames](live.md#frames), [directory transfer](calls/4F.md#s4F21) and [low-battery shutdown](live.md#battery). The [official TI transfers](live.md#update) verified OS reception, two native boot returns and one application validation return. [Six contracts remain open](live.md#limits). Three returns involved protected reads. [$8081 replayed through Clear to Send](live.md#rts), $50CB has only failure outcomes and $802A has only an intermediate check. See the [review queue](review.md) for limitations.

The outcome tests also contain 721,469 matched internal calls and returns at 597 physical destinations. See the [remaining work](review.md) by ROM neighborhood and source coverage.

Of 3,006 paired runs, 1,709 agreed on tracked effects and paths, 8 returned with differences and 1,289 stopped before both calls returned. Of 684 native CALL frames replayed through the dispatcher, 656 matched, 22 differed and 6 did not complete within the budget. 256 selectors have at least one match, with an observed native caller. See [methods](methods.md) for limits and [relationships](relations.json) for the detailed observations.

## Browse by selector

[40xx](calls/40.md) · [41xx](calls/41.md) · [42xx](calls/42.md) · [43xx](calls/43.md) · [44xx](calls/44.md) · [45xx](calls/45.md) · [46xx](calls/46.md) · [47xx](calls/47.md) · [48xx](calls/48.md)  
[49xx](calls/49.md) · [4Axx](calls/4A.md) · [4Bxx](calls/4B.md) · [4Cxx](calls/4C.md) · [4Dxx](calls/4D.md) · [4Exx](calls/4E.md) · [4Fxx](calls/4F.md) · [50xx](calls/50.md) · [80xx boot](calls/80.md)

## Findings worth checking before use

- [Small font width](analysis.md#width) returns in B on the default path. The SDK specifies A.
- [Link input](analysis.md#wire) depends on whether the caller already sampled the first bit.
- [Graph clipping](analysis.md#clip) takes the same point via two interfaces, with a separate flag bit for each edge.

- [Squared magnitude](calls/4E.md#s4E9A) is an unnamed helper called directly by the complex magnitude routine.
- [Saved context](calls/45.md#s45E8) includes four bytes. The public restore tail reloads only two.
- [Installed callback](calls/4D.md#s4D7A) and [invocation](calls/4D.md#s4DEF) share a bank descriptor in RAM. The test installs a known ROM routine.
- [DivHLByA](analysis.md#division) loses a remainder bit for some inputs with divisors above 128. The worked example includes a counterexample to the unrestricted SDK description.
- [PushMCplxO1](analysis.md#complex) uses OP1/OP2 at $43CC. At $43CF it uses the caller’s HL. TI corrected the earlier include.
- [GetCSC and GetKey](analysis.md#keyboard) return different representations of a key.
- [PutS](analysis.md#text) can stop at the window boundary. The returned pointer and carry distinguish that case from a NUL terminator.
- [Error exits](analysis.md#errors) restore a saved stack and handler. A test expecting a normal return would miss this behavior.
- [Slot $4F2A](calls/4F.md#s4F2A) has active code in this image despite a WikiTI grouping with empty calls.

## Reading the records

<a id="provenance"></a>
### Name provenance

The reference omits leading underscores and preserves internal underscores. The [source records](sources.json) keep the original assembly symbols and SDK headings.

| Provenance | Meaning |
|---|---|
| TI | TI’s assembly include |
| TI SDK | A heading in TI’s System Routines reference |
| WikiTI | The community BCALL name index |
| Wilson | Brandon Wilson’s independent include |
| Research | A name assigned by this project from the available evidence |

The quick reference lists every source using the displayed spelling. Different capitalization or a different name gets its own row in the [name index](names.md) and the selector’s detailed record. For example, TI’s include gives `LdHLind` at [$4009](calls/40.md#s4009), while the SDK gives `LdHLInd`. The reference uses TI’s include first, followed by the SDK, WikiTI, Wilson and Research. The 187 research names cover 170 otherwise unnamed entries and 17 additional aliases. Provenance identifies the origin of a name. The test results describe what the firmware did.

### How to read the evidence

**Implementation** gives the physical Flash page, CPU address and file offset for this ROM. **Dispatch** gives the table entry. A native CALL or JP can reach the same implementation without executing a BCALL.

**Example input** and **Example checks** describe an individual test. **Changed on return** combines observed register changes across the checked cases. Unchanged registers can still change on other paths. The [test methods](methods.md) explain the RAM read and write markers, native frames and entry checks.

**Samples** use two synthetic starting states and stop after at most 512 instructions. A sample can stop on a return, a stack change, a jump outside ROM or an emulator stop. **Baseline exits** count the separate per-call tests. The quick reference also includes [longer tests](live.md) that reach outcomes beyond the baseline checkpoints.

## Source policy

1. Firmware observations take priority for the identified image. Retain discrepancies with the source and record the exact inputs.
2. Prefer TI’s September 27, 2002 `ti83plus.inc` from the Flash Debugger and [System Routines, third release](https://archive.org/download/83psdk/83psysroutines.pdf). The include provides 537 selectors. The SDK covers 533 across 413 heading pages, including grouped routines. Page links use PDF numbering.
3. Keep the [WikiTI name index](https://wikiti.brandonw.net/index.php/Category:83Plus:BCALLs:By_Name) and [Brandon Wilson’s June 2005 include](https://www.ticalc.org/pub/83plus/asm/source/include/ti83plus.zip) as lower-priority leads. The snapshot contains 454 WikiTI entries and 1,191 distinct Wilson addresses. Three WikiTI articles list 17 additional addresses. The $4CED article returned an internal error, so its WikiTI label comes from the index alone. No source alone establishes behavior.

[Source records](sources.json) · [Dispatch and test evidence](evidence.json) · [Case inputs and register results](cases.json) · [Control-flow and sample data](coverage.json) · [WikiTI snapshot](wikiti.json)
