# Monochrome TI-84 Plus · 451 changed entry blocks beyond simple relocations

[2.53MP overview](README.md) · [Quick reference](quick.md) · [Added selectors](added.md) · [Shared selectors](shared.md) · [MathPrint traces](mathprint.md) · [ROM index](rom.md) · [Changed calls](comparison.md) · [Caller replays](callers.md) · [Trials](trials.md)

The [shared index](shared.md) compares the code. This table compares **observed outcomes**. Start with the exceptions, then check the rows where the selected assertions matched. A match covers the specific inputs and outputs checked. It cannot rule out differences on other paths.

The [replay harness](replay.py) ran 926 examples on both models. All 926 passed on 1.16. On 2.53MP, 844 passed the same assertions. Two graph examples required a longer instruction budget. Another 79 examples use 1.16 program counters and six require the older archive layout. The separate [adaptations](ports.py) passed 142 checks, including revised expectations and replacement checkpoints. These counts overlap. They cannot be added to obtain a pass rate.

Each row links to both physical addresses. **Original** and **Adapted** give passes / attempts. The last column lists unmatched original examples by their one-based position in the selector’s [case list](../cases.json), including skipped checkpoints and archive cases. Source locations identify the fixture. The old tests use synthetic RAM or a closed TI-83 Plus home screen, sometimes with a complete old editor state overlaid. Selected failures were repeated with both 2.53MP home snapshots, first with the update alone and then with the replacement boot fixture. The six 1.16 archive records were replaced by [native round trips](archive.h) outside the replay totals. The [installed model tests](menu_query.h) also recreate the program and menu state. [Targeted probes](changes.h), [service tests](services.h) and the [native MODE and WINDOW run](run.sh) supply independent checks.

Link tests synchronized the peer at $6BF4 and $6C03. Some stale inputs caused TilEm execution or read warnings at $42A6, $44F2, $45DF, $4A6E, $4E7C and $5080. Port warnings also occurred at $44F8, $5008, $50B3 and $50B6. The emulator’s protections were left in place.

**Beyond the assertions.** In 177 passing examples across 105 selectors, at least one of A, F, BC, DE, HL, IX, IY or the LCD image still differed. The table gives the first example and covers further differences in the [case details](observations.md). F includes undocumented flag bits. Scratch registers, addresses and flags can change even when the promised result is preserved. Follow-up [paired tests](paired.py) confirmed additional state changes at $4345, $4348, $4F72 and $4F75.

## Zero and carry flags in passing examples

F differed in 73 passing examples. In 11 of these only the undocumented flag bits changed. The following 22 examples across 12 selectors changed Z or carry, which can affect a conditional jump immediately after the call. Check the input and the documented outputs before relying on either flag. Some examples stop at an internal checkpoint.

| Selector | Case and changed flags (1.16 → 2.53MP) |
|---|---|
| [$4366](comparison.md#flags4366) DelVarEntry | [1 (NZ→Z)](observations.md#obs4366-1), [2 (NZ→Z)](observations.md#obs4366-2) |
| [$485B](comparison.md#flags485B) ZmFit | [1 (NC→C)](observations.md#obs485B-1) |
| [$49B7](comparison.md#flags49B7) FORMTOTOK | [1 (Z→NZ)](observations.md#obs49B7-1) |
| [$49DE](comparison.md#flags49DE) DispErrorScreen | [1 (Z→NZ)](observations.md#obs49DE-1), [2 (Z→NZ)](observations.md#obs49DE-2) |
| [$4A17](comparison.md#flags4A17) SendScreenshot | [1 (Z→NZ, NC→C)](observations.md#obs4A17-1), [2 (Z→NZ, NC→C)](observations.md#obs4A17-2) |
| [$4B3D](comparison.md#flags4B3D) CKPARSEND | [3 (C→NC)](observations.md#obs4B3D-3) |
| [$4B49](comparison.md#flags4B49) AHEADEQUAL | [2 (NZ→Z)](observations.md#obs4B49-2) |
| [$4B4F](comparison.md#flags4B4F) PARSAHEAD | [1 (Z→NZ)](observations.md#obs4B4F-1), [2 (NZ→Z)](observations.md#obs4B4F-2), [3 (NZ→Z)](observations.md#obs4B4F-3) |
| [$4BC7](comparison.md#flags4BC7) GRPPutAway | [1 (NZ→Z, NC→C)](observations.md#obs4BC7-1) |
| [$4EE2](comparison.md#flags4EE2) Send4Bytes | [1 (Z→NZ)](observations.md#obs4EE2-1), [2 (Z→NZ)](observations.md#obs4EE2-2) |
| [$4EF1](comparison.md#flags4EF1) SendAck | [1 (Z→NZ)](observations.md#obs4EF1-1), [2 (Z→NZ)](observations.md#obs4EF1-2), [3 (Z→NZ)](observations.md#obs4EF1-3), [4 (Z→NZ)](observations.md#obs4EF1-4), [5 (Z→NZ)](observations.md#obs4EF1-5) |
| [$50BF](comparison.md#flags50BF) SetExSpeed | [1 (NZ→Z)](observations.md#obs50BF-1) |

## Where the flags came from

The [paired instruction traces](flags.py) rerun those 22 examples and check the final F byte and the cited instruction in both ROMs. Each address identifies an instruction that contributes to the result or a common exit. A CALL can return flags that are incidental to the operation. The notes distinguish an observed branch from one identified in the ROM only.

| Selector | 1.16 | 2.53MP | Interpretation |
|---|---|---|
| <a id="flags4366"></a>[$4366](comparison.md#diff4366) | 00:2148 | 00:147C | DelVarEntry adjusts pointers byte by byte on 2.53MP. ADC A,B at $147C sets Z from the high byte of the final updated pointer. On 1.16 ADD HL,BC leaves Z from the preceding 16-bit comparison. The pointer assertions agreed. A native 2.53MP deletion reached $00:12F1, an unconditional RET. |
| <a id="flags485B"></a>[$485B](comparison.md#diff485B) | 00:019D | 00:0259 | ZmFit tests a display flag with BIT. BIT preserves carry. The earlier error-handler cleanup popped the internal return address into AF, so $6022 versus $7AAB supplied different low bits. Both runs took RET Z with the same cursor coordinates. Carry gives no reliable fit status here. |
| <a id="flags49B7"></a>[$49B7](comparison.md#diff49B7) | 06:5F4E | 3A:7F3C | FORMTOTOK on 1.16 finishes by ORing the zero terminator into A. The newer code subtracts pointers with SBC HL,DE and copies the length to BC. For this eight-byte result BC = 8 and Z is clear. Both generated the expected tokens. |
| <a id="flags49DE"></a>[$49DE](comparison.md#diff49DE) | 01:579E | 07:6AA8 | DispErrorScreen on 1.16 kept Z and carry from the display routine. The newer code restores AF and immediately uses JR NZ at $07:6AA9 to choose cursor restoration. Both examples took that branch. The saved cursor matched despite the change in AF. |
| <a id="flags4A17"></a>[$4A17](comparison.md#diff4A17) | 00:263F | 00:2826 | SendScreenshot unwinds its error handler using POP AF on the return address. The low byte changes from $F2 to $31. Later LCD output saves and restores AF. Both blank and black captures still sent the expected 768 bytes and checksum. Z and carry do not encode the transfer result here. |
| <a id="flags4B3D"></a>[$4B3D](comparison.md#diff4B3D) | 18:70A4 | 38:72C7 | CKPARSEND compares BC against two parser continuations. The second subtraction changed from $5A5F − $5A66 to $5AB9 − $5A66. Z stayed clear but the subtraction no longer borrowed. A home expression reached RET Z at $38:6933 with BC = $5AB9. Use Z for equality with the current OS continuations. |
| <a id="flags4B49"></a>[$4B49](comparison.md#diff4B49) | 18:7357 | 34:5D9A | AHEADEQUAL found the right parenthesis at the same address. The old exit set carry with SCF after decrementing nesting depth. The new exit adds $FF to a status byte of 1, setting both Z and carry, then returns the delimiter in A. The input cursor was restored. |
| <a id="flags4B4F"></a>[$4B4F](comparison.md#diff4B4F) | 18:734F | 34:5D9A | PARSAHEAD leaves BC at the same separator and preserves the parse cursor. The newer ADD A,$FF gives Z and carry together for status 1, neither for 0. The three cases kept carry but changed Z. The ROM instructions following the calls at $38:4483 and $38:4A0A are JR C. These branches depend on carry. |
| <a id="flags4BC7"></a>[$4BC7](comparison.md#diff4BC7) | 04:5D0C | 04:5EC4 | GRPPutAway restores a saved AF with POP AF after clearing the graph display state. The saved flags differ. In the native graph transition, the caller at $00:08EA immediately popped AF again, discarding the returned flags. The checked text shadow and cursor flags agreed. |
| <a id="flags4EE2"></a>[$4EE2](comparison.md#diff4EE2) | 1C:4246 | 3C:6BB8 | Send4Bytes on 1.16 leaves Z from comparing the two link lines with 3. On 2.53MP BIT 5,A tests port $09 before writing the last byte to port $0D. The emulator supplied $20. Z was clear for both headers although the peer received every byte. |
| <a id="flags4EF1"></a>[$4EF1](comparison.md#diff4EF1) | 1C:4246 | 3C:6BB8 | SendAck uses the same final send operation as Send4Bytes. The LDI instructions restoring the header preserve Z and carry. All five device-ID cases changed Z while transmitting the same ACK packet and restoring the expected header. |
| <a id="flags50BF"></a>[$50BF](comparison.md#diff50BF) | 00:2519 | 00:1856 | SetExSpeed tests bit 7 of port 2 with AND $80 then XOR $80. For A = 0 the TI-83 Plus returned NZ and the TI-84 Plus returned Z. On the latter, the port $20 write is bracketed by PUSH AF and POP AF. This reflects the hardware path, not a speed measurement. |

## Differences, adaptations and limitations (79)

| Selector | Original | Adapted | What the evidence establishes | Fixture · exceptions |
|---|---|---|---|---|
| <a id="diff401B"></a>[$401B](shared.md#os401B) coorMon | — | 1/1 | Follow the monitor handoff to $00:0539. | monitor.py:75 · [Case 1](observations.md#obs401B-1) |
| <a id="diff401E"></a>[$401E](shared.md#os401E) Mon | — | 1/1 | Follow the monitor handoff to $00:0539. | monitor.py:75 · [Case 1](observations.md#obs401E-1) |
| <a id="diff4027"></a>[$4027](shared.md#os4027) JForceCmdNoChar | — | 1/1 | Follow the context handoff to $00:0786. | monitor.py:71 · [Case 1](observations.md#obs4027-1) |
| <a id="diff402A"></a>[$402A](shared.md#os402A) JForceCmd | — | 1/1 | Follow the context handoff to $00:0786. | monitor.py:71 · [Case 1](observations.md#obs402A-1) |
| <a id="diff4048"></a>[$4048](shared.md#os4048) monErrHand | — | 1/1 | Monitor destination moved to $00:04F9. | monitor.py:82 · [Case 1](observations.md#obs4048-1) |
| <a id="diff404E"></a>[$404E](shared.md#os404E) Initialize | — | 1/1 | RAM initialization leaves bit 6 of $8A2F set. Checked through $00:0BE1. | monitor.py:85 · [Case 1](observations.md#obs404E-1) |
| <a id="diff42A6"></a>[$42A6](shared.md#os42A6) GETLASTENTRY | 0/2 | — | The history has moved. With XY followed by abc on RAM page 3, advancing from entry 1 copied the second record to $86EC and set currLastEntry to 2. | collections83.py:88 · [Case 1](observations.md#obs42A6-1), [Case 2](observations.md#obs42A6-2) |
| <a id="diff42A9"></a>[$42A9](shared.md#os42A9) GETLASTENTRYPTR | 0/1 | — | History now starts at RAM page 3, address $577E. Index 2 skips a two-byte length and its payload. Lengths 2 and 1 produced $577E, $5782 and $5785 for indices 1–3. | operands.py:65 · [Case 1](observations.md#obs42A9-1) |
| <a id="diff4345"></a>[$4345](shared.md#os4345) AdjMath | 3/3 | — | The pointer adjustment also covers $9D1E. DE = $A100 and BC = 3 moved $A101 to $A0FE only on 2.53MP. Values equal to or below DE stayed put on both models. [Case 1](observations.md#obs4345-1) also differed in A, HL. | editing.py:65 · — |
| <a id="diff4348"></a>[$4348](shared.md#os4348) ADJM7 | 3/3 | — | The pointer adjustment also covers $9D1E. DE = $A100 and BC = 3 moved $A101 to $A0FE only on 2.53MP. Values equal to or below DE stayed put on both models. [Case 1](observations.md#obs4348-1) also differed in A, HL. | editing.py:65 · — |
| <a id="diff44F2"></a>[$44F2](shared.md#os44F2) OffPageJump | 0/2 | 2/2 | The old inline descriptor points into different code. Substituting $0269 restored the expected transfer. | stack83.py:16 · [Case 1](observations.md#obs44F2-1), [Case 2](observations.md#obs44F2-2) |
| <a id="diff44F8"></a>[$44F8](shared.md#os44F8) sFAIL | 0/2 | 2/2 | The old inline descriptor points into different code. Substituting $0269 restored the expected transfer. | stack83.py:16 · [Case 1](observations.md#obs44F8-1), [Case 2](observations.md#obs44F8-2) |
| <a id="diff4597"></a>[$4597](shared.md#os4597) GETTOKSTRING | 0/4 | 4/4 | HL moved by +$02D2. The length byte and all bytes of the selected string match. | text83.py:72 · [Case 1](observations.md#obs4597-1), [Case 2](observations.md#obs4597-2), [Case 3](observations.md#obs4597-3), [Case 4](observations.md#obs4597-4) |
| <a id="diff45D3"></a>[$45D3](shared.md#os45D3) ZIfCatalog | 0/1 | 1/1 | MenuCurrent ($85DE) changes from $45 to $46 for CATALOG. | probes.py:170 · [Case 1](observations.md#obs45D3-1) |
| <a id="diff45DF"></a>[$45DF](shared.md#os45DF) MenCatRet | 1/2 | — | The zero-filled menu example did not return. With the [installed model and native home RAM](menu_query.h), both menus cleared bit 1 of $8A05 and selected 1 or $FF at the expected cursor positions. | related.py:16 · [Case 1](observations.md#obs45DF-1) |
| <a id="diff474A"></a>[$474A](shared.md#os474A) setTitlE | 0/1 | — | Native WINDOW call from $03:4056 with IX = $5654 wrote Xmin=−10 to row 1, cursor (1,6), matching the older display despite the snapshot mismatch. | from_session.py:19 · [Case 1](observations.md#obs474A-1) |
| <a id="diff4789"></a>[$4789](shared.md#os4789) InitNumVec | 0/1 | 1/1 | The saved callback now contains 12 bytes from $03:5632 followed by page $03. | internal.py:83 · [Case 1](observations.md#obs4789-1) |
| <a id="diff482B"></a>[$482B](shared.md#os482B) GRPUTAWAY | 0/1 | 1/1 | The saved error address changes to $27F2, still the implementation of $44DA. | plot83.py:45 · [Case 1](observations.md#obs482B-1) |
| <a id="diff48C4"></a>[$48C4](shared.md#os48C4) SHADECMD | 2/2 | — | With the 2.53MP limit raised from 3 to 15 million instructions, the graph point, final X and Y and Floating Point Stack matched the original checks. IX differed. The earlier stop was a timeout. [Case 2](observations.md#obs48C4-2) also differed in IX. | context83.py:107, calculus.py:98 · — |
| <a id="diff4984"></a>[$4984](shared.md#os4984) wscrollLeft | 1/1 | 1/1 | Retarget the shared continuation to $06:547D. [Case 2](observations.md#obs4984-2) also differed in HL. | internal.py:109, internal.py:111 · [Case 1](observations.md#obs4984-1) |
| <a id="diff4987"></a>[$4987](shared.md#os4987) wscrollUp | 1/1 | 1/1 | Retarget the shared continuation to $06:547D. [Case 2](observations.md#obs4987-2) also differed in HL. | internal.py:109, internal.py:111 · [Case 1](observations.md#obs4987-1) |
| <a id="diff498A"></a>[$498A](shared.md#os498A) wscrollDown | 1/1 | 1/1 | Retarget the shared continuation to $06:547D. [Case 2](observations.md#obs498A-2) also differed in HL. | internal.py:109, internal.py:111 · [Case 1](observations.md#obs498A-1) |
| <a id="diff498D"></a>[$498D](shared.md#os498D) wscrollRight | 1/1 | 1/1 | Retarget the shared continuation to $06:547D. [Case 2](observations.md#obs498D-2) also differed in HL. | internal.py:109, internal.py:111 · [Case 1](observations.md#obs498D-1) |
| <a id="diff49E4"></a>[$49E4](shared.md#os49E4) loadnoeentry | 0/1 | 1/1 | The saved error address changes to $27F2, still the implementation of $44DA. | leaves.py:39 · [Case 1](observations.md#obs49E4-1) |
| <a id="diff49EA"></a>[$49EA](shared.md#os49EA) RETSCREEN | 1/1 | — | AF and the saved flags matched but the LCD differed. With bit 0 at $89F9 clear, 2.53MP copied the display from RAM page 3 offset $1A7E. Nonzero $858A restored only the bottom half from $1BFE. [Case 1](observations.md#obs49EA-1) also differed in BC, HL, LCD. | ui83.py:50 · — |
| <a id="diff49F6"></a>[$49F6](shared.md#os49F6) SolveDisp | 0/1 | 1/1 | The saved banked pointer now selects $02:681C. | frames.py:38 · [Case 1](observations.md#obs49F6-1) |
| <a id="diff49F9"></a>[$49F9](shared.md#os49F9) itemName | 0/1 | — | MODE uses IX = $63A8 for its first descriptor in a call from $37:5BD0. It returned with cursor bytes 0,0 and spaces in textShadow. The old Normal text assertion does not describe this path. | from_session.py:28 · [Case 1](observations.md#obs49F9-1) |
| <a id="diff4A11"></a>[$4A11](shared.md#os4A11) GetVarCmd | 1/1 | 1/1 | Retarget the continuation to $3C:4E76. [Case 2](observations.md#obs4A11-2) also differed in BC. | link83.py:87, link83.py:95 · [Case 1](observations.md#obs4A11-1) |
| <a id="diff4A20"></a>[$4A20](shared.md#os4A20) DelRes | 0/1 | 1/1 | Invalidating 53 statistics values now resets every nine-byte slot to $0E $80 and seven zeros. On 1.16 only their type bytes changed. Do not recover stale digits from an invalid result. | variables.py:303 · [Case 1](observations.md#obs4A20-1) |
| <a id="diff4A65"></a>[$4A65](shared.md#os4A65) ZIfRclHandler | 0/3 | 3/3 | The recall handler constant is $5B49. The preceding, matching and following addresses give HL = −1, 0, 1. Only a match sets Z. | leaves.py:31 · [Case 1](observations.md#obs4A65-1), [Case 2](observations.md#obs4A65-2), [Case 3](observations.md#obs4A65-3) |
| <a id="diff4A6E"></a>[$4A6E](shared.md#os4A6E) RCLREGEQ_CALL | 0/1 | — | The original recall assertions passed with either model 4 home snapshot. The old RAM image caused the failure. | archive83.py:32 · [Case 1](observations.md#obs4A6E-1) |
| <a id="diff4A89"></a>[$4A89](shared.md#os4A89) RequireTwoRealStackValues | 1/2 | 1/1 | The successful stack checks left HL = $43D9 after using banked scratch space. The older tests expected addresses on the Floating Point Stack. The error cases still matched. | cells.py:47, cells.py:49 · [Case 1](observations.md#obs4A89-1) |
| <a id="diff4A8C"></a>[$4A8C](shared.md#os4A8C) ErrNonReal | 1/2 | 1/1 | The successful stack checks left HL = $43D9 after using banked scratch space. The older tests expected addresses on the Floating Point Stack. The error cases still matched. | cells.py:47, cells.py:49 · [Case 1](observations.md#obs4A8C-1) |
| <a id="diff4AA4"></a>[$4AA4](shared.md#os4AA4) GETPARSE | 0/2 | 2/2 | GETPARSE consumes the extra byte. At $38:5AE3, $9CCD held the saved value and BC held the position for three distinct records. The subsequent Y1 lookup can change $9CCD again. | variables.py:266 · [Case 1](observations.md#obs4AA4-1), [Case 2](observations.md#obs4AA4-2) |
| <a id="diff4AA7"></a>[$4AA7](shared.md#os4AA7) SAVEPARSE | 0/1 | 1/1 | SAVEPARSE pushes the extra byte at $9CCD as well as the 16-bit position. Starting at $B000, the stack pointer at $9828 ends at $AFFD. The nine-byte source name still goes on the Floating Point Stack. | parser83.py:51 · [Case 1](observations.md#obs4AA7-1) |
| <a id="diff4AFE"></a>[$4AFE](shared.md#os4AFE) DispatchParserToken | 3/3 | 1/1 | The captured parser path now reaches $38:5FFD. | frames.py:17, frames.py:77 · [Case 1](observations.md#obs4AFE-1) |
| <a id="diff4B3D"></a>[$4B3D](shared.md#os4B3D) CKPARSEND | 2/4 | — | The parser checks BC against $5AC1 and $5AB9. Both set Z. The old constants $5A67 and $5A5F now clear it. [Flag analysis](comparison.md#flags4B3D). [Case 3](observations.md#obs4B3D-3) also differed in F, HL. | parser83.py:41 · [Case 1](observations.md#obs4B3D-1), [Case 2](observations.md#obs4B3D-2) |
| <a id="diff4B9A"></a>[$4B9A](shared.md#os4B9A) ExTest_INT | — | 15/15 | Dispatch table at $3A:5D2F indexed by 2 × (E − $22). Checked selected handler addresses and HL. | plot83.py:64 · [Case 1](observations.md#obs4B9A-1), [Case 2](observations.md#obs4B9A-2), [Case 3](observations.md#obs4B9A-3), [Case 4](observations.md#obs4B9A-4), [Case 5](observations.md#obs4B9A-5), [Case 6](observations.md#obs4B9A-6), [Case 7](observations.md#obs4B9A-7), [Case 8](observations.md#obs4B9A-8), [Case 9](observations.md#obs4B9A-9), [Case 10](observations.md#obs4B9A-10), [Case 11](observations.md#obs4B9A-11), [Case 12](observations.md#obs4B9A-12), [Case 13](observations.md#obs4B9A-13), [Case 14](observations.md#obs4B9A-14), [Case 15](observations.md#obs4B9A-15) |
| <a id="diff4B9D"></a>[$4B9D](shared.md#os4B9D) DispatchByByteOffset | — | 21/21 | Dispatch table at $3A:5EFA indexed by byte offset A. Checked selected handler addresses and HL. | stack83.py:25 · [Case 1](observations.md#obs4B9D-1), [Case 2](observations.md#obs4B9D-2), [Case 3](observations.md#obs4B9D-3), [Case 4](observations.md#obs4B9D-4), [Case 5](observations.md#obs4B9D-5), [Case 6](observations.md#obs4B9D-6), [Case 7](observations.md#obs4B9D-7), [Case 8](observations.md#obs4B9D-8), [Case 9](observations.md#obs4B9D-9), [Case 10](observations.md#obs4B9D-10), [Case 11](observations.md#obs4B9D-11), [Case 12](observations.md#obs4B9D-12), [Case 13](observations.md#obs4B9D-13), [Case 14](observations.md#obs4B9D-14), [Case 15](observations.md#obs4B9D-15), [Case 16](observations.md#obs4B9D-16), [Case 17](observations.md#obs4B9D-17), [Case 18](observations.md#obs4B9D-18), [Case 19](observations.md#obs4B9D-19), [Case 20](observations.md#obs4B9D-20), [Case 21](observations.md#obs4B9D-21) |
| <a id="diff4BFA"></a>[$4BFA](shared.md#os4BFA) MATHTANLN | 2/2 | — | With the 2.53MP limit raised from 3 to 15 million instructions, the graph point, final X and Y and Floating Point Stack matched the original checks. IX differed. The earlier stop was a timeout. [Case 2](observations.md#obs4BFA-2) also differed in IX. | context83.py:64, calculus.py:98 · — |
| <a id="diff4C36"></a>[$4C36](shared.md#os4C36) ReloadAppEntryVecs | 0/1 | 1/1 | Handler bytes copied from the new page $3B match the model-specific record. | collections83.py:79 · [Case 1](observations.md#obs4C36-1) |
| <a id="diff4C4E"></a>[$4C4E](shared.md#os4C4E) FindApp | 1/1 | — | The missing application still returns carry. A changed from $16 to $2A, one above the top application page on each image. [Case 1](observations.md#obs4C4E-1) also differed in A, F. | archive83.py:9 · — |
| <a id="diff4C54"></a>[$4C54](shared.md#os4C54) MonReset | 0/1 | 1/1 | Handler bytes copied from the new page $3B match the model-specific record. | monitor.py:40 · [Case 1](observations.md#obs4C54-1) |
| <a id="diff4C6F"></a>[$4C6F](shared.md#os4C6F) GetBaseVer | 0/1 | 1/1 | GetBaseVer now returns 2 and 53 decimal in A and B respectively, previously 1 and 16. | probes.py:121 · [Case 1](observations.md#obs4C6F-1) |
| <a id="diff4C75"></a>[$4C75](shared.md#os4C75) AppGetCbl | 1/1 | 1/1 | Retarget the continuation to $3C:4E76. [Case 2](observations.md#obs4C75-2) also differed in BC. | link83.py:87, link83.py:95 · [Case 1](observations.md#obs4C75-1) |
| <a id="diff4C78"></a>[$4C78](shared.md#os4C78) AppGetCalc | 1/1 | 1/1 | Retarget the continuation to $3C:4E76. [Case 2](observations.md#obs4C78-2) also differed in BC. | link83.py:87, link83.py:95 · [Case 1](observations.md#obs4C78-1) |
| <a id="diff4CA5"></a>[$4CA5](shared.md#os4CA5) initsmalleditline | 0/2 | 2/2 | The selected callbacks now use page $3B with addresses $6036 and $6850 respectively. | related.py:73 · [Case 1](observations.md#obs4CA5-1), [Case 2](observations.md#obs4CA5-2) |
| <a id="diff4CDB"></a>[$4CDB](shared.md#os4CDB) initsmalleditBox | 0/2 | 2/2 | The selected callbacks now use page $3B with addresses $6036 and $6850 respectively. | related.py:73 · [Case 1](observations.md#obs4CDB-1), [Case 2](observations.md#obs4CDB-2) |
| <a id="diff4E1F"></a>[$4E1F](shared.md#os4E1F) startsmalleditreturn | 0/1 | 1/1 | The stored return address is the new banked-call return at $2B5A. | related.py:48 · [Case 1](observations.md#obs4E1F-1) |
| <a id="diff4E7C"></a>[$4E7C](shared.md#os4E7C) ExecutePrgm | 0/1 | — | The 1.16 program record failed. Creating ABC through $4339 on the [installed model](menu_query.h) let it run in both modes. It wrote 42 to appBackUpScreen ($9872), returned and freed its temporary allocation. The test uses the native VAT and a different marker address. | variables.py:336 · [Case 1](observations.md#obs4E7C-1) |
| <a id="diff4EFA"></a>[$4EFA](shared.md#os4EFA) Rec1stByte | 0/6 | 6/6 | The six link bytes matched in A and C. B ended at $12 instead of zero with the test inputs. The peer waited at the new receive instructions. | link83.py:16 · [Case 1](observations.md#obs4EFA-1), [Case 2](observations.md#obs4EFA-2), [Case 3](observations.md#obs4EFA-3), [Case 4](observations.md#obs4EFA-4), [Case 5](observations.md#obs4EFA-5), [Case 6](observations.md#obs4EFA-6) |
| <a id="diff4EFD"></a>[$4EFD](shared.md#os4EFD) Rec1stByteNC | 0/6 | 6/6 | The six link bytes matched in A and C. B ended at $12 instead of zero with the test inputs. The peer waited at the new receive instructions. | link83.py:16 · [Case 1](observations.md#obs4EFD-1), [Case 2](observations.md#obs4EFD-2), [Case 3](observations.md#obs4EFD-3), [Case 4](observations.md#obs4EFD-4), [Case 5](observations.md#obs4EFD-5), [Case 6](observations.md#obs4EFD-6) |
| <a id="diff4F00"></a>[$4F00](shared.md#os4F00) ContinueGetByte | 0/6 | 6/6 | The six link bytes matched in A and C. B ended at $12 instead of zero with the test inputs. The peer waited at the new receive instructions. | link83.py:16 · [Case 1](observations.md#obs4F00-1), [Case 2](observations.md#obs4F00-2), [Case 3](observations.md#obs4F00-3), [Case 4](observations.md#obs4F00-4), [Case 5](observations.md#obs4F00-5), [Case 6](observations.md#obs4F00-6) |
| <a id="diff4F03"></a>[$4F03](shared.md#os4F03) RecAByteIO | 0/6 | 6/6 | The six link bytes matched in A and C. B ended at $08 instead of zero. Do not use BC as a zero-extended result. | link83.py:16 · [Case 1](observations.md#obs4F03-1), [Case 2](observations.md#obs4F03-2), [Case 3](observations.md#obs4F03-3), [Case 4](observations.md#obs4F03-4), [Case 5](observations.md#obs4F03-5), [Case 6](observations.md#obs4F03-6) |
| <a id="diff4F21"></a>[$4F21](shared.md#os4F21) SendDirectoryContents | — | 2/2 | With bit 5 at IY+$25 set, the first ACK reached $3C:6240. Waiting for each complete outgoing packet allowed the full directory transfer. All 126 bytes matched, including six list headers and the end command. Eight ACKs led to $00:073F, SP = $FEFA. | link83.py:104, link83.py:109 · [Case 1](observations.md#obs4F21-1), [Case 2](observations.md#obs4F21-2) |
| <a id="diff4F2A"></a>[$4F2A](shared.md#os4F2A) ConditionalLinkTransfer | 0/1 | — | The first instruction is RET. Neither selector performs its former link operation. Two independent register patterns were preserved. | parser83.py:94 · [Case 1](observations.md#obs4F2A-1) |
| <a id="diff4F72"></a>[$4F72](shared.md#os4F72) ResetHookBytes | 1/1 | — | ResetHookBytes copies 24 hook pages instead of 23. It now copies the USB activity hook page at $9BD6 to $9BD7. The old tests only covered the first 23 descriptors. [Case 1](observations.md#obs4F72-1) also differed in A, HL. | paging.py:37 · — |
| <a id="diff4F75"></a>[$4F75](shared.md#os4F75) AdjustAllHooks | 2/2 | — | AdjustAllHooks now includes the USB activity descriptor at $9BD4. With A = 15 and C = 3, pages 8 and 12 moved up by 3, page 15 became $FF and pages 7 and 16 stayed put. [Case 1](observations.md#obs4F75-1) also differed in HL. | paging.py:43 · — |
| <a id="diff4FC3"></a>[$4FC3](shared.md#os4FC3) InitializeWindowContext | — | 1/1 | The new continuation is $03:5581 and the copied record begins at $03:5632. | frames.py:9 · [Case 1](observations.md#obs4FC3-1) |
| <a id="diff4FD8"></a>[$4FD8](shared.md#os4FD8) Arc_Unarc | 2/2 | — | Both [archive round trips](archive.h) stored real Q = 7 at $08:4001 on this image instead of $0C:4001. Nine bytes of RAM became available, then recall restored the value and changed the record status from $FC to $F0. Only $4FD8 set bit 0 of $8A14. | context83.py:68, calculus.py:108, calculus.py:112 · [Case 3](observations.md#obs4FD8-3), [Case 4](observations.md#obs4FD8-4) |
| <a id="diff4FDB"></a>[$4FDB](shared.md#os4FDB) ArchiveVar | — | 1/1 | [ArchiveVar](archive.h) moved Q = 7 to $08:4001, updated its Symbol Table entry and reduced the Floating Point Stack pointer by nine. The entire 22-byte page prefix matched in both modes. | context83.py:77, calculus.py:108 · [Case 1](observations.md#obs4FDB-1), [Case 2](observations.md#obs4FDB-2) |
| <a id="diff4FDE"></a>[$4FDE](shared.md#os4FDE) UnarchiveVar | — | 1/1 | [UnarchiveVar](archive.h) restored the nine-byte real Q = 7 and its original RAM address, cleared the VAT page and changed the Flash status byte to $F0 in both modes. | context83.py:77, calculus.py:112 · [Case 1](observations.md#obs4FDE-1), [Case 2](observations.md#obs4FDE-2) |
| <a id="diff5008"></a>[$5008](shared.md#os5008) PowerOff | — | 1/1 | Follow the handoff to $00:0A51. TilEm warned about a port read. | monitor.py:88 · [Case 1](observations.md#obs5008-1) |
| <a id="diff5011"></a>[$5011](shared.md#os5011) FillBasePageTable | 0/1 | — | The base-page table moves from $8230 to RAM page 3 offset zero. On an empty application area the OS wrote indices 8 through 41 and returned DE = $8007. Both neighboring sentinel bytes survived. | archive83.py:13 · [Case 1](observations.md#obs5011-1) |
| <a id="diff5014"></a>[$5014](shared.md#os5014) ArcChk | 1/2 | 1/1 | The empty archive count at $839F is 557,056 bytes (34 pages), previously 163,840 bytes (10 pages). This is the test image capacity. | archive83.py:15, archive83.py:17 · [Case 1](observations.md#obs5014-1) |
| <a id="diff501D"></a>[$501D](shared.md#os501D) LoadCIndPaged | 2/3 | 1/1 | The example reads a byte from ROM. The 2.53MP result matches the byte at the selected page and offset in this image. | paging.py:12 · [Case 1](observations.md#obs501D-1) |
| <a id="diff5062"></a>[$5062](shared.md#os5062) PrepareMenuRows | 0/2 | 2/2 | The returned menu pointers moved by −$0495. | related.py:13 · [Case 1](observations.md#obs5062-1), [Case 2](observations.md#obs5062-2) |
| <a id="diff5065"></a>[$5065](shared.md#os5065) DispMenuTitle | 0/2 | 2/2 | The returned menu pointers moved by −$0495. | related.py:13 · [Case 1](observations.md#obs5065-1), [Case 2](observations.md#obs5065-2) |
| <a id="diff5080"></a>[$5080](shared.md#os5080) DisplayVarInfo | 0/2 | — | The first variable display passed with native home RAM. The second required the installed image in this setup. Both cases passed their original assertions in Classic and MathPrint with that image. | context83.py:49 · [Case 1](observations.md#obs5080-1), [Case 2](observations.md#obs5080-2) |
| <a id="diff5098"></a>[$5098](shared.md#os5098) CopyFlashPage | 1/2 | 2/2 | The example reads a byte from ROM. The 2.53MP result matches the byte at the selected page and offset in this image. | context83.py:73 · [Case 1](observations.md#obs5098-1) |
| <a id="diff50B0"></a>[$50B0](shared.md#os50B0) IsFragmented | 0/1 | 1/1 | A and B returned the top application page $29 instead of $15 on the empty image. | archive83.py:23 · [Case 1](observations.md#obs50B0-1) |
| <a id="diff50B3"></a>[$50B3](shared.md#os50B3) Chk_Batt_Low | 1/1 | — | TilEm warned about port input. These examples cannot establish physical battery behavior. [Case 1](observations.md#obs50B3-1) also differed in A. | paging.py:59 · — |
| <a id="diff50B6"></a>[$50B6](shared.md#os50B6) DelayedBatteryCheck | 1/1 | — | TilEm warned about port input. These examples cannot establish physical battery behavior. [Case 1](observations.md#obs50B6-1) also differed in A. | editing.py:98 · — |
| <a id="diff50B9"></a>[$50B9](shared.md#os50B9) Arc_Unarc2 | 2/2 | — | Both [archive round trips](archive.h) stored real Q = 7 at $08:4001 on this image instead of $0C:4001. Nine bytes of RAM became available, then recall restored the value and changed the record status from $FC to $F0. Only $4FD8 set bit 0 of $8A14. | context83.py:68, calculus.py:108, calculus.py:112 · [Case 3](observations.md#obs50B9-3), [Case 4](observations.md#obs50B9-4) |
| <a id="diff50BC"></a>[$50BC](shared.md#os50BC) GetAppBasePage | 0/5 | — | Read the application base page from RAM page 3 at the supplied index. With different bytes in the old table, indices 0–2 returned the banked values and HL = $8000 + index. | paging.py:47 · [Case 1](observations.md#obs50BC-1), [Case 2](observations.md#obs50BC-2), [Case 3](observations.md#obs50BC-3), [Case 4](observations.md#obs50BC-4), [Case 5](observations.md#obs50BC-5) |
| <a id="diff50C2"></a>[$50C2](shared.md#os50C2) RestorePromptDisplayState | 2/2 | 1/1 | Reached $07:5B08 with SP = $FEF6. Both the continuation and stack depth changed. | frames.py:14, frames.py:71 · [Case 1](observations.md#obs50C2-1) |
| <a id="diff50CB"></a>[$50CB](shared.md#os50CB) PrepareFlashOperation | — | 1/1 | The new dispatcher branches on A. Codes 0–6 have separate targets. The test with $34 reached $3D:6E36 before the error transfer. This checks rejection only. | frames.py:11 · [Case 1](observations.md#obs50CB-1) |
| <a id="diff50DA"></a>[$50DA](shared.md#os50DA) DispatchParserSubtable | — | 21/21 | Parser table at $38:4FDB indexed by 2 × A. Checked selected handler addresses and HL. | stack83.py:25 · [Case 1](observations.md#obs50DA-1), [Case 2](observations.md#obs50DA-2), [Case 3](observations.md#obs50DA-3), [Case 4](observations.md#obs50DA-4), [Case 5](observations.md#obs50DA-5), [Case 6](observations.md#obs50DA-6), [Case 7](observations.md#obs50DA-7), [Case 8](observations.md#obs50DA-8), [Case 9](observations.md#obs50DA-9), [Case 10](observations.md#obs50DA-10), [Case 11](observations.md#obs50DA-11), [Case 12](observations.md#obs50DA-12), [Case 13](observations.md#obs50DA-13), [Case 14](observations.md#obs50DA-14), [Case 15](observations.md#obs50DA-15), [Case 16](observations.md#obs50DA-16), [Case 17](observations.md#obs50DA-17), [Case 18](observations.md#obs50DA-18), [Case 19](observations.md#obs50DA-19), [Case 20](observations.md#obs50DA-20), [Case 21](observations.md#obs50DA-21) |
| <a id="diff50E6"></a>[$50E6](shared.md#os50E6) BranchOnVariableRequest | 0/1 | — | The first instruction is RET. Neither selector performs its former link operation. Two independent register patterns were preserved. | cells.py:102 · [Case 1](observations.md#obs50E6-1) |

## Assertions passed with other observed differences (87)

| Selector | Original | Adapted | What the evidence establishes | Fixture · exceptions |
|---|---|---|---|---|
| <a id="diff4240"></a>[$4240](shared.md#os4240) GETCONOP2 | 7/7 | — | Selected assertions matched. [Case 1](observations.md#obs4240-1) also differed in HL. | families.py:79 · — |
| <a id="diff42A3"></a>[$42A3](shared.md#os42A3) IsA2ByteTok | 19/19 | — | Selected assertions matched. [Case 2](observations.md#obs42A3-2) also differed in F. | operands.py:58 · — |
| <a id="diff42DC"></a>[$42DC](shared.md#os42DC) Rcl_StatVar | 7/7 | — | Selected assertions matched. [Case 1](observations.md#obs42DC-1) also differed in F. | sdkcases.py:16 · — |
| <a id="diff42EE"></a>[$42EE](shared.md#os42EE) FINDPROGSYM | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs42EE-1) also differed in F. | variables.py:56 · — |
| <a id="diff4303"></a>[$4303](shared.md#os4303) CREATEPVAR4 | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4303-1) also differed in BC. | variables.py:169 · — |
| <a id="diff4306"></a>[$4306](shared.md#os4306) CREATEPVAR3 | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4306-1) also differed in BC. | variables.py:169 · — |
| <a id="diff4309"></a>[$4309](shared.md#os4309) CREATEVAR3 | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4309-1) also differed in BC. | variables.py:172 · — |
| <a id="diff430C"></a>[$430C](shared.md#os430C) CreateCplx | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs430C-1) also differed in BC. | variables.py:20 · — |
| <a id="diff430F"></a>[$430F](shared.md#os430F) CreateReal | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs430F-1) also differed in BC. | variables.py:20 · — |
| <a id="diff4324"></a>[$4324](shared.md#os4324) CreateTempString | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4324-1) also differed in A. | variables.py:32 · — |
| <a id="diff432D"></a>[$432D](shared.md#os432D) CreateTempEqu | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs432D-1) also differed in A. | variables.py:32 · — |
| <a id="diff4351"></a>[$4351](shared.md#os4351) DelVar | 2/2 | — | Selected assertions matched. [Case 1](observations.md#obs4351-1) also differed in A. | variables.py:59, variables.py:85 · — |
| <a id="diff4360"></a>[$4360](shared.md#os4360) DelVar3DC | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4360-1) also differed in A. | variables.py:159 · — |
| <a id="diff4366"></a>[$4366](shared.md#os4366) DelVarEntry | 2/2 | — | Selected assertions matched. [Flag analysis](comparison.md#flags4366). [Case 1](observations.md#obs4366-1) also differed in A, F, HL. | variables.py:181 · — |
| <a id="diff436C"></a>[$436C](shared.md#os436C) DataSize | 10/10 | — | Selected assertions matched. [Case 7](observations.md#obs436C-7) also differed in F. | editing.py:53, editing.py:56 · — |
| <a id="diff4594"></a>[$4594](shared.md#os4594) Get_Tok_Strng | 4/4 | — | Selected assertions matched. [Case 1](observations.md#obs4594-1) also differed in DE. | text83.py:74 · — |
| <a id="diff45D9"></a>[$45D9](shared.md#os45D9) LoadMenuNum | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs45D9-1) also differed in HL. | internal.py:46 · — |
| <a id="diff45DC"></a>[$45DC](shared.md#os45DC) LoadMenuNumL | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs45DC-1) also differed in HL. | internal.py:46 · — |
| <a id="diff4603"></a>[$4603](shared.md#os4603) CompareContext | 3/3 | — | Selected assertions matched. [Case 1](observations.md#obs4603-1) also differed in HL. | families.py:74 · — |
| <a id="diff4657"></a>[$4657](shared.md#os4657) ToFrac | 3/3 | — | Selected assertions matched. [Case 3](observations.md#obs4657-3) also differed in F, HL. | sdkcases.py:48, sdkcases.py:50 · — |
| <a id="diff4672"></a>[$4672](shared.md#os4672) UnOPExec | 4/4 | — | Selected assertions matched. [Case 4](observations.md#obs4672-4) also differed in BC, DE, HL. | sdkcases.py:33 · — |
| <a id="diff4741"></a>[$4741](shared.md#os4741) CPYO1TOES15 | 2/2 | — | Selected assertions matched. [Case 2](observations.md#obs4741-2) also differed in A, BC. | context83.py:109, calculus.py:86 · — |
| <a id="diff4750"></a>[$4750](shared.md#os4750) RecallEd | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4750-1) also differed in A. | variables.py:178 · — |
| <a id="diff4765"></a>[$4765](shared.md#os4765) fClear | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4765-1) also differed in BC. | internal.py:68 · — |
| <a id="diff4771"></a>[$4771](shared.md#os4771) ReleaseBuffer | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4771-1) also differed in A. | variables.py:176 · — |
| <a id="diff47BC"></a>[$47BC](shared.md#os47BC) NEXTPLOT | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs47BC-1) also differed in HL. | internal.py:86 · — |
| <a id="diff47BF"></a>[$47BF](shared.md#os47BF) PREVPLOT | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs47BF-1) also differed in HL. | internal.py:86 · — |
| <a id="diff47D4"></a>[$47D4](shared.md#os47D4) CircCmd | 2/2 | — | Selected assertions matched. [Case 2](observations.md#obs47D4-2) also differed in BC. | plot83.py:80, plot83.py:86 · — |
| <a id="diff484F"></a>[$484F](shared.md#os484F) ZmDecml | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs484F-1) also differed in A. | window.py:49 · — |
| <a id="diff4855"></a>[$4855](shared.md#os4855) ZmUsr | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4855-1) also differed in A. | window.py:41 · — |
| <a id="diff485B"></a>[$485B](shared.md#os485B) ZmFit | 1/1 | — | Selected assertions matched. [Flag analysis](comparison.md#flags485B). [Case 1](observations.md#obs485B-1) also differed in A, F, BC. | context83.py:96 · — |
| <a id="diff4861"></a>[$4861](shared.md#os4861) ZmTrig | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4861-1) also differed in A. | window.py:49 · — |
| <a id="diff4870"></a>[$4870](shared.md#os4870) RestoreDisp | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4870-1) also differed in BC. | graphics.py:53 · — |
| <a id="diff4885"></a>[$4885](shared.md#os4885) NBCURSOR | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4885-1) also differed in HL. | plot83.py:42 · — |
| <a id="diff4888"></a>[$4888](shared.md#os4888) STATMARK | 2/2 | — | Selected assertions matched. [Case 1](observations.md#obs4888-1) also differed in HL. | graphics.py:95 · — |
| <a id="diff4897"></a>[$4897](shared.md#os4897) YRES | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4897-1) also differed in A, IX. | plot83.py:23 · — |
| <a id="diff48A6"></a>[$48A6](shared.md#os48A6) HorizCmd | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs48A6-1) also differed in BC. | graphics.py:74 · — |
| <a id="diff48A9"></a>[$48A9](shared.md#os48A9) VertCmd | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs48A9-1) also differed in BC. | graphics.py:74 · — |
| <a id="diff48DF"></a>[$48DF](shared.md#os48DF) DSPGRTBL | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs48DF-1) also differed in BC. | frames.py:58 · — |
| <a id="diff48F7"></a>[$48F7](shared.md#os48F7) dispListNameY | 3/3 | — | Selected assertions matched. [Case 1](observations.md#obs48F7-1) also differed in A, HL. | ui83.py:54 · — |
| <a id="diff491E"></a>[$491E](shared.md#os491E) BUFPEEK3 | 3/3 | — | Selected assertions matched. [Case 1](observations.md#obs491E-1) also differed in F. | editing.py:24 · — |
| <a id="diff4969"></a>[$4969](shared.md#os4969) SetEmptyEditPtr | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4969-1) also differed in A. | variables.py:290 · — |
| <a id="diff496F"></a>[$496F](shared.md#os496F) GetPrevTok | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs496F-1) also differed in F. | text83.py:115 · — |
| <a id="diff49B7"></a>[$49B7](shared.md#os49B7) FORMTOTOK | 1/1 | — | Selected assertions matched. [Flag analysis](comparison.md#flags49B7). [Case 1](observations.md#obs49B7-1) also differed in F, BC. | related.py:23 · — |
| <a id="diff49C3"></a>[$49C3](shared.md#os49C3) EditEqu | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs49C3-1) also differed in A. | from_session.py:21 · — |
| <a id="diff49CC"></a>[$49CC](shared.md#os49CC) DISPYEOS | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs49CC-1) also differed in DE. | frames.py:41 · — |
| <a id="diff49DE"></a>[$49DE](shared.md#os49DE) DispErrorScreen | 2/2 | — | Selected assertions matched. [Flag analysis](comparison.md#flags49DE). [Case 1](observations.md#obs49DE-1) also differed in A, F. | context83.py:41 · — |
| <a id="diff49E1"></a>[$49E1](shared.md#os49E1) POPCX | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs49E1-1) also differed in HL. | ui83.py:45 · — |
| <a id="diff49FC"></a>[$49FC](shared.md#os49FC) SetNorm_Vals | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs49FC-1) also differed in HL. | sdkcases.py:69 · — |
| <a id="diff49FF"></a>[$49FF](shared.md#os49FF) SetYOffset | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs49FF-1) also differed in HL. | internal.py:115 · — |
| <a id="diff4A0B"></a>[$4A0B](shared.md#os4A0B) TokToKey | 3/3 | — | Selected assertions matched. [Case 1](observations.md#obs4A0B-1) also differed in DE. | ui83.py:53 · — |
| <a id="diff4A14"></a>[$4A14](shared.md#os4A14) SendVarCmd | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4A14-1) also differed in BC. | link83.py:100 · — |
| <a id="diff4A17"></a>[$4A17](shared.md#os4A17) SendScreenshot | 2/2 | — | Selected assertions matched. [Flag analysis](comparison.md#flags4A17). [Case 1](observations.md#obs4A17-1) also differed in F, BC. | link83.py:81 · — |
| <a id="diff4A32"></a>[$4A32](shared.md#os4A32) EditProg | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4A32-1) also differed in A. | variables.py:325 · — |
| <a id="diff4AB0"></a>[$4AB0](shared.md#os4AB0) OP2Set60 | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4AB0-1) also differed in BC, HL. | probes.py:73 · — |
| <a id="diff4AB3"></a>[$4AB3](shared.md#os4AB3) GETSTATPTR | 8/8 | — | Selected assertions matched. [Case 1](observations.md#obs4AB3-1) also differed in F. | sdkcases.py:13, sdkcases.py:18 · — |
| <a id="diff4AB6"></a>[$4AB6](shared.md#os4AB6) CMP_STATPTR | 7/7 | — | Selected assertions matched. [Case 1](observations.md#obs4AB6-1) also differed in F. | sdkcases.py:13 · — |
| <a id="diff4B2B"></a>[$4B2B](shared.md#os4B2B) NXTFETCH | 7/7 | — | Selected assertions matched. [Case 1](observations.md#obs4B2B-1) also differed in HL. | parser83.py:24, parser83.py:38 · — |
| <a id="diff4B49"></a>[$4B49](shared.md#os4B49) AHEADEQUAL | 3/3 | — | Selected assertions matched. [Flag analysis](comparison.md#flags4B49). [Case 1](observations.md#obs4B49-1) also differed in F. | parser83.py:64 · — |
| <a id="diff4B4C"></a>[$4B4C](shared.md#os4B4C) PARSAHEADS | 3/3 | — | Selected assertions matched. [Case 1](observations.md#obs4B4C-1) also differed in F. | parser83.py:64 · — |
| <a id="diff4B4F"></a>[$4B4F](shared.md#os4B4F) PARSAHEAD | 3/3 | — | Selected assertions matched. [Flag analysis](comparison.md#flags4B4F). [Case 1](observations.md#obs4B4F-1) also differed in F. | parser83.py:64 · — |
| <a id="diff4B7F"></a>[$4B7F](shared.md#os4B7F) RandInit | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4B7F-1) also differed in HL. | leaves.py:54 · — |
| <a id="diff4BA3"></a>[$4BA3](shared.md#os4BA3) OneVar | 3/3 | — | Selected assertions matched. [Case 1](observations.md#obs4BA3-1) also differed in F. | variables.py:190 · — |
| <a id="diff4BAC"></a>[$4BAC](shared.md#os4BAC) INITSTATANS2 | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4BAC-1) also differed in HL. | variables.py:210 · — |
| <a id="diff4BAF"></a>[$4BAF](shared.md#os4BAF) ANOVA_SPEC | 2/2 | — | Selected assertions matched. [Case 1](observations.md#obs4BAF-1) also differed in HL. | variables.py:208 · — |
| <a id="diff4BB2"></a>[$4BB2](shared.md#os4BB2) OutputExpr | 2/2 | — | Selected assertions matched. [Case 1](observations.md#obs4BB2-1) also differed in F, BC. | variables.py:235 · — |
| <a id="diff4BC7"></a>[$4BC7](shared.md#os4BC7) GRPPutAway | 1/1 | — | Selected assertions matched. [Flag analysis](comparison.md#flags4BC7). [Case 1](observations.md#obs4BC7-1) also differed in A, F. | variables.py:238 · — |
| <a id="diff4C06"></a>[$4C06](shared.md#os4C06) DialogInit | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4C06-1) also differed in A, F, HL. | monitor.py:18 · — |
| <a id="diff4C51"></a>[$4C51](shared.md#os4C51) ExecuteApp | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4C51-1) also differed in BC. | context83.py:106 · — |
| <a id="diff4C72"></a>[$4C72](shared.md#os4C72) OPSet0DE | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4C72-1) also differed in HL. | graphics.py:125 · — |
| <a id="diff4C7B"></a>[$4C7B](shared.md#os4C7B) SaveDisp | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4C7B-1) also differed in F, BC. | graphics.py:55 · — |
| <a id="diff4CBA"></a>[$4CBA](shared.md#os4CBA) RestoreEditorDisplay | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4CBA-1) also differed in BC, DE, HL. | text83.py:61 · — |
| <a id="diff4CC3"></a>[$4CC3](shared.md#os4CC3) SaveEditorDisplay | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4CC3-1) also differed in BC. | editing.py:70 · — |
| <a id="diff4CDE"></a>[$4CDE](shared.md#os4CDE) RestoreEditorDisplay | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4CDE-1) also differed in BC, DE, HL. | text83.py:61 · — |
| <a id="diff4CE7"></a>[$4CE7](shared.md#os4CE7) SaveEditorDisplay | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4CE7-1) also differed in BC. | editing.py:70 · — |
| <a id="diff4D56"></a>[$4D56](shared.md#os4D56) InitializeMouseState | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4D56-1) also differed in HL. | cells.py:30 · — |
| <a id="diff4D74"></a>[$4D74](shared.md#os4D74) DrawCellFromB | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4D74-1) also differed in F. | cells.py:25 · — |
| <a id="diff4DA1"></a>[$4DA1](shared.md#os4DA1) PreservePenAroundDraw | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4DA1-1) also differed in F. | cells.py:25 · — |
| <a id="diff4DCB"></a>[$4DCB](shared.md#os4DCB) DeleteApp | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4DCB-1) also differed in F. | archive83.py:11 · — |
| <a id="diff4E46"></a>[$4E46](shared.md#os4E46) LoadRelocatedRecord | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4E46-1) also differed in A, F. | leaves.py:98 · — |
| <a id="diff4E64"></a>[$4E64](shared.md#os4E64) WaitAfterResult | 2/2 | — | Selected assertions matched. [Case 1](observations.md#obs4E64-1) also differed in DE. | plot83.py:71 · — |
| <a id="diff4EE2"></a>[$4EE2](shared.md#os4EE2) Send4Bytes | 2/2 | — | Selected assertions matched. [Flag analysis](comparison.md#flags4EE2). [Case 1](observations.md#obs4EE2-1) also differed in A, F, BC, DE. | link83.py:22 · — |
| <a id="diff4EF1"></a>[$4EF1](shared.md#os4EF1) SendAck | 5/5 | — | Selected assertions matched. [Flag analysis](comparison.md#flags4EF1). [Case 1](observations.md#obs4EF1-1) also differed in A, F, BC. | link83.py:19 · — |
| <a id="diff4F48"></a>[$4F48](shared.md#os4F48) SendGetKeyPress | 2/2 | — | Selected assertions matched. [Case 1](observations.md#obs4F48-1) also differed in BC, DE. | link83.py:57 · — |
| <a id="diff4FC6"></a>[$4FC6](shared.md#os4FC6) DelVarArc | 1/1 | — | Selected assertions matched. [Case 1](observations.md#obs4FC6-1) also differed in A. | variables.py:59 · — |
| <a id="diff507D"></a>[$507D](shared.md#os507D) SaveLinkDisplayState | 2/2 | — | Selected assertions matched. [Case 1](observations.md#obs507D-1) also differed in HL. | context83.py:47 · — |
| <a id="diff50BF"></a>[$50BF](shared.md#os50BF) SetExSpeed | 2/2 | — | Selected assertions matched. [Flag analysis](comparison.md#flags50BF). [Case 1](observations.md#obs50BF-1) also differed in F. | paging.py:61 · — |

## Matching examples (285)

| Selector | Original | Adapted | What the evidence establishes | Fixture · exceptions |
|---|---|---|---|---|
| <a id="diff4000"></a>[$4000](shared.md#os4000) JErrorNo | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff4015"></a>[$4015](shared.md#os4015) KbdScan | 3/3 | — | Selected assertions matched. | related.py:4 · — |
| <a id="diff403F"></a>[$403F](shared.md#os403F) SizeWind | 1/1 | — | Selected assertions matched. | monitor.py:60 · — |
| <a id="diff4042"></a>[$4042](shared.md#os4042) ErrorEP | 1/1 | — | Selected assertions matched. | monitor.py:60 · — |
| <a id="diff4045"></a>[$4045](shared.md#os4045) callMain | 1/1 | — | Selected assertions matched. | monitor.py:60 · — |
| <a id="diff4054"></a>[$4054](shared.md#os4054) Min | 2/2 | — | Selected assertions matched. | numeric.py:23 · — |
| <a id="diff4057"></a>[$4057](shared.md#os4057) Max | 2/2 | — | Selected assertions matched. | numeric.py:23 · — |
| <a id="diff405D"></a>[$405D](shared.md#os405D) Intgr | 2/2 | — | Selected assertions matched. | numeric.py:99 · — |
| <a id="diff406F"></a>[$406F](shared.md#os406F) FPSub | 1/1 | — | Selected assertions matched. | probes.py:113 · — |
| <a id="diff4072"></a>[$4072](shared.md#os4072) FPAdd | 1/1 | — | Selected assertions matched. | probes.py:113 · — |
| <a id="diff4075"></a>[$4075](shared.md#os4075) DToR | 2/2 | — | Selected assertions matched. | numeric.py:31 · — |
| <a id="diff4078"></a>[$4078](shared.md#os4078) RToD | 2/2 | — | Selected assertions matched. | numeric.py:31 · — |
| <a id="diff407E"></a>[$407E](shared.md#os407E) TimesPt5 | 1/1 | — | Selected assertions matched. | probes.py:113 · — |
| <a id="diff4084"></a>[$4084](shared.md#os4084) FPMult | 1/1 | — | Selected assertions matched. | probes.py:113 · — |
| <a id="diff4087"></a>[$4087](shared.md#os4087) LJRND | 4/4 | — | Selected assertions matched. | parser83.py:87 · — |
| <a id="diff4099"></a>[$4099](shared.md#os4099) FPDiv | 2/2 | — | Selected assertions matched. | probes.py:113, numeric.py:83 · — |
| <a id="diff40A5"></a>[$40A5](shared.md#os40A5) Int | 2/2 | — | Selected assertions matched. | numeric.py:99 · — |
| <a id="diff40A8"></a>[$40A8](shared.md#os40A8) Round | 2/2 | — | Selected assertions matched. | numeric.py:99 · — |
| <a id="diff40B4"></a>[$40B4](shared.md#os40B4) EToX | 2/2 | — | Selected assertions matched. | numeric.py:31 · — |
| <a id="diff40B7"></a>[$40B7](shared.md#os40B7) TenX | 2/2 | — | Selected assertions matched. | numeric.py:31 · — |
| <a id="diff40D8"></a>[$40D8](shared.md#os40D8) ATan2Rad | 10/10 | — | Selected assertions matched. | numeric.py:91, numeric.py:94 · — |
| <a id="diff40DE"></a>[$40DE](shared.md#os40DE) ACos | 3/3 | — | Selected assertions matched. | numeric.py:31, numeric.py:66 · — |
| <a id="diff40E4"></a>[$40E4](shared.md#os40E4) ASin | 3/3 | — | Selected assertions matched. | numeric.py:31, numeric.py:66 · — |
| <a id="diff40E7"></a>[$40E7](shared.md#os40E7) ATan2 | 10/10 | — | Selected assertions matched. | numeric.py:91, numeric.py:94 · — |
| <a id="diff40EA"></a>[$40EA](shared.md#os40EA) ATanH | 2/2 | — | Selected assertions matched. | numeric.py:31 · — |
| <a id="diff41B3"></a>[$41B3](shared.md#os41B3) OP5Set0 | 1/1 | — | Selected assertions matched. | probes.py:73 · — |
| <a id="diff41B6"></a>[$41B6](shared.md#os41B6) OP4Set0 | 1/1 | — | Selected assertions matched. | probes.py:73 · — |
| <a id="diff41B9"></a>[$41B9](shared.md#os41B9) OP3Set0 | 1/1 | — | Selected assertions matched. | probes.py:73 · — |
| <a id="diff41BF"></a>[$41BF](shared.md#os41BF) OP1Set0 | 1/1 | — | Selected assertions matched. | probes.py:73 · — |
| <a id="diff41C2"></a>[$41C2](shared.md#os41C2) SetNum0 | 1/1 | — | Selected assertions matched. | operands.py:16 · — |
| <a id="diff41CB"></a>[$41CB](shared.md#os41CB) ZeroOP3 | 1/1 | — | Selected assertions matched. | probes.py:77 · — |
| <a id="diff41CE"></a>[$41CE](shared.md#os41CE) ZeroOP | 1/1 | — | Selected assertions matched. | probes.py:104 · — |
| <a id="diff41EF"></a>[$41EF](shared.md#os41EF) SHRDRND | 6/6 | — | Selected assertions matched. | collections83.py:69 · — |
| <a id="diff420A"></a>[$420A](shared.md#os420A) OP5ExOP6 | 1/1 | — | Selected assertions matched. | probes.py:68 · — |
| <a id="diff420D"></a>[$420D](shared.md#os420D) OP1ExOP5 | 1/1 | — | Selected assertions matched. | probes.py:68 · — |
| <a id="diff4210"></a>[$4210](shared.md#os4210) OP1ExOP6 | 1/1 | — | Selected assertions matched. | probes.py:68 · — |
| <a id="diff4216"></a>[$4216](shared.md#os4216) OP2ExOP5 | 1/1 | — | Selected assertions matched. | probes.py:68 · — |
| <a id="diff4219"></a>[$4219](shared.md#os4219) OP1ExOP3 | 1/1 | — | Selected assertions matched. | probes.py:68 · — |
| <a id="diff421C"></a>[$421C](shared.md#os421C) OP1ExOP4 | 1/1 | — | Selected assertions matched. | probes.py:68 · — |
| <a id="diff4270"></a>[$4270](shared.md#os4270) CkValidNum | 3/3 | — | Selected assertions matched. | numeric.py:112, numeric.py:113 · — |
| <a id="diff4279"></a>[$4279](shared.md#os4279) EOP1NotReal | 2/2 | — | Selected assertions matched. | numeric.py:112 · — |
| <a id="diff4297"></a>[$4297](shared.md#os4297) MarkTempDirty | 1/1 | — | Selected assertions matched. | variables.py:299 · — |
| <a id="diff42A0"></a>[$42A0](shared.md#os42A0) CHKERRBREAK | 2/2 | — | Selected assertions matched. | internal.py:6, internal.py:7 · — |
| <a id="diff42AC"></a>[$42AC](shared.md#os42AC) REGCLRCHNG | 1/1 | — | Selected assertions matched. | frames.py:49 · — |
| <a id="diff42B8"></a>[$42B8](shared.md#os42B8) ISO1NONTLSTorPROG | 6/6 | — | Selected assertions matched. | collections83.py:85 · — |
| <a id="diff42E2"></a>[$42E2](shared.md#os42E2) GET_X_INDIRECT | 9/9 | — | Selected assertions matched. | collections83.py:112 · — |
| <a id="diff42F1"></a>[$42F1](shared.md#os42F1) ChkFindSym | 2/2 | — | Selected assertions matched. | variables.py:51, variables.py:52 · — |
| <a id="diff42F4"></a>[$42F4](shared.md#os42F4) FindSym | 2/2 | — | Selected assertions matched. | variables.py:51, variables.py:52 · — |
| <a id="diff4300"></a>[$4300](shared.md#os4300) CMPMEMNEED | 3/3 | — | Selected assertions matched. | internal.py:9 · — |
| <a id="diff4312"></a>[$4312](shared.md#os4312) CreateTempRList | 1/1 | — | Selected assertions matched. | variables.py:32 · — |
| <a id="diff4315"></a>[$4315](shared.md#os4315) CreateRList | 1/1 | — | Selected assertions matched. | variables.py:28 · — |
| <a id="diff4318"></a>[$4318](shared.md#os4318) CreateTempCList | 1/1 | — | Selected assertions matched. | variables.py:32 · — |
| <a id="diff431B"></a>[$431B](shared.md#os431B) CreateCList | 1/1 | — | Selected assertions matched. | variables.py:28 · — |
| <a id="diff431E"></a>[$431E](shared.md#os431E) CreateTempRMat | 1/1 | — | Selected assertions matched. | variables.py:32 · — |
| <a id="diff4327"></a>[$4327](shared.md#os4327) CreateStrng | 1/1 | — | Selected assertions matched. | variables.py:20 · — |
| <a id="diff434E"></a>[$434E](shared.md#os434E) GET_FORM_NUM | 3/3 | — | Selected assertions matched. | internal.py:14 · — |
| <a id="diff4363"></a>[$4363](shared.md#os4363) IsFixedName | 9/9 | — | Selected assertions matched. | parser83.py:83 · — |
| <a id="diff4369"></a>[$4369](shared.md#os4369) DataSizeA | 6/6 | — | Selected assertions matched. | editing.py:53 · — |
| <a id="diff43AB"></a>[$43AB](shared.md#os43AB) PushRealO6 | 1/1 | — | Selected assertions matched. | probes.py:97 · — |
| <a id="diff43AE"></a>[$43AE](shared.md#os43AE) PushRealO5 | 1/1 | — | Selected assertions matched. | probes.py:97 · — |
| <a id="diff43B1"></a>[$43B1](shared.md#os43B1) PushRealO4 | 1/1 | — | Selected assertions matched. | probes.py:97 · — |
| <a id="diff43B4"></a>[$43B4](shared.md#os43B4) PushRealO3 | 1/1 | — | Selected assertions matched. | probes.py:97 · — |
| <a id="diff43B7"></a>[$43B7](shared.md#os43B7) PushRealO2 | 1/1 | — | Selected assertions matched. | probes.py:97 · — |
| <a id="diff43C0"></a>[$43C0](shared.md#os43C0) PushOP5 | 1/1 | — | Selected assertions matched. | probes.py:97 · — |
| <a id="diff43C3"></a>[$43C3](shared.md#os43C3) PushOP3 | 1/1 | — | Selected assertions matched. | probes.py:97 · — |
| <a id="diff44AA"></a>[$44AA](shared.md#os44AA) ErrDataType | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44AD"></a>[$44AD](shared.md#os44AD) ErrArgument | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44B0"></a>[$44B0](shared.md#os44B0) ErrDimMismatch | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44B3"></a>[$44B3](shared.md#os44B3) ErrDimension | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44B6"></a>[$44B6](shared.md#os44B6) ErrUndefined | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44B9"></a>[$44B9](shared.md#os44B9) ErrMemory | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44BC"></a>[$44BC](shared.md#os44BC) ErrInvalid | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44BF"></a>[$44BF](shared.md#os44BF) ErrBreak | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44C2"></a>[$44C2](shared.md#os44C2) ErrStat | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44C5"></a>[$44C5](shared.md#os44C5) ErrSignChange | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44C8"></a>[$44C8](shared.md#os44C8) ErrIterations | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44CB"></a>[$44CB](shared.md#os44CB) ErrBadGuess | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44CE"></a>[$44CE](shared.md#os44CE) ErrTolTooSmall | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44D1"></a>[$44D1](shared.md#os44D1) ErrStatPlot | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44D4"></a>[$44D4](shared.md#os44D4) ErrLinkXmit | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44D7"></a>[$44D7](shared.md#os44D7) JError | 1/1 | — | Selected assertions matched. | probes.py:215 · — |
| <a id="diff44E9"></a>[$44E9](shared.md#os44E9) isInSet | 6/6 | — | Selected assertions matched. | operands.py:100 · — |
| <a id="diff451C"></a>[$451C](shared.md#os451C) wputc | 1/1 | — | Selected assertions matched. | text83.py:36 · — |
| <a id="diff452E"></a>[$452E](shared.md#os452E) NewLine | 1/1 | — | Selected assertions matched. | operands.py:112 · — |
| <a id="diff4534"></a>[$4534](shared.md#os4534) scrollUp | 1/1 | — | Selected assertions matched. | text83.py:107 · — |
| <a id="diff4558"></a>[$4558](shared.md#os4558) HomeUp | 1/1 | — | Selected assertions matched. | operands.py:103 · — |
| <a id="diff455B"></a>[$455B](shared.md#os455B) getcurloc | 1/1 | — | Selected assertions matched. | operands.py:104 · — |
| <a id="diff455E"></a>[$455E](shared.md#os455E) VPutMap | 1/1 | — | Selected assertions matched. | graphics.py:60 · — |
| <a id="diff4564"></a>[$4564](shared.md#os4564) VPutSN | 1/1 | — | Selected assertions matched. | text83.py:44 · — |
| <a id="diff456A"></a>[$456A](shared.md#os456A) vputsnT | 1/1 | — | Selected assertions matched. | text83.py:44 · — |
| <a id="diff456D"></a>[$456D](shared.md#os456D) RunIndicOn | 1/1 | — | Selected assertions matched. | text83.py:108 · — |
| <a id="diff4570"></a>[$4570](shared.md#os4570) RunIndicOff | 1/1 | — | Selected assertions matched. | text83.py:107 · — |
| <a id="diff457C"></a>[$457C](shared.md#os457C) rstrpartial | 1/1 | — | Selected assertions matched. | internal.py:25 · — |
| <a id="diff459D"></a>[$459D](shared.md#os459D) PUTBPATBUF | 1/1 | — | Selected assertions matched. | text83.py:115 · — |
| <a id="diff45A6"></a>[$45A6](shared.md#os45A6) DispEOL | 1/1 | — | Selected assertions matched. | text83.py:33 · — |
| <a id="diff45BE"></a>[$45BE](shared.md#os45BE) CursorOff | 1/1 | — | Selected assertions matched. | text83.py:112 · — |
| <a id="diff45D0"></a>[$45D0](shared.md#os45D0) MenuCatCommon | 2/2 | — | Selected assertions matched. | related.py:19 · — |
| <a id="diff45E2"></a>[$45E2](shared.md#os45E2) ClassifyMenuKey | 2/2 | — | Selected assertions matched. | internal.py:50 · — |
| <a id="diff45F7"></a>[$45F7](shared.md#os45F7) RstrOScreen | 1/1 | — | Selected assertions matched. | text83.py:107 · — |
| <a id="diff4627"></a>[$4627](shared.md#os4627) ROWECH_POLY | 2/2 | — | Selected assertions matched. | collections83.py:103 · — |
| <a id="diff462A"></a>[$462A](shared.md#os462A) ROWECHELON | 2/2 | — | Selected assertions matched. | collections83.py:103 · — |
| <a id="diff462D"></a>[$462D](shared.md#os462D) AdrLEle | 6/6 | — | Selected assertions matched. | collections83.py:37 · — |
| <a id="diff463F"></a>[$463F](shared.md#os463F) GETL2TOP1A | 3/3 | — | Selected assertions matched. | collections83.py:44 · — |
| <a id="diff4663"></a>[$4663](shared.md#os4663) BinOPExec | 5/5 | — | Selected assertions matched. | sdkcases.py:30 · — |
| <a id="diff4669"></a>[$4669](shared.md#os4669) SET2MVLPTRS | 2/2 | — | Selected assertions matched. | variables.py:202 · — |
| <a id="diff466C"></a>[$466C](shared.md#os466C) SETMAT1 | 2/2 | — | Selected assertions matched. | variables.py:200 · — |
| <a id="diff466F"></a>[$466F](shared.md#os466F) CREATETLIST | 2/2 | — | Selected assertions matched. | variables.py:205 · — |
| <a id="diff4675"></a>[$4675](shared.md#os4675) ThreeExec | 1/1 | — | Selected assertions matched. | sdkcases.py:37 · — |
| <a id="diff4678"></a>[$4678](shared.md#os4678) RESTOREERRNO | 1/1 | — | Selected assertions matched. | context83.py:58 · — |
| <a id="diff4687"></a>[$4687](shared.md#os4687) CPYTO1ES1 | 2/2 | — | Selected assertions matched. | families.py:23 · — |
| <a id="diff4693"></a>[$4693](shared.md#os4693) CPYTO1ES2 | 2/2 | — | Selected assertions matched. | families.py:23 · — |
| <a id="diff46B4"></a>[$46B4](shared.md#os46B4) CPYTO1EST | 2/2 | — | Selected assertions matched. | families.py:23 · — |
| <a id="diff46F9"></a>[$46F9](shared.md#os46F9) CPYO1TOEST | 2/2 | — | Selected assertions matched. | families.py:23 · — |
| <a id="diff475F"></a>[$475F](shared.md#os475F) Leftmore | 1/1 | — | Selected assertions matched. | internal.py:68 · — |
| <a id="diff4762"></a>[$4762](shared.md#os4762) fDel | 1/1 | — | Selected assertions matched. | ui83.py:16 · — |
| <a id="diff476B"></a>[$476B](shared.md#os476B) FinsDisp02 | 1/1 | — | Selected assertions matched. | ui83.py:18 · — |
| <a id="diff477A"></a>[$477A](shared.md#os477A) numPPutAway | 1/1 | — | Selected assertions matched. | ui83.py:20 · — |
| <a id="diff477D"></a>[$477D](shared.md#os477D) numRedisp | 1/1 | — | Selected assertions matched. | ui83.py:22 · — |
| <a id="diff479B"></a>[$479B](shared.md#os479B) CLineS | 1/1 | — | Selected assertions matched. | graphics.py:81 · — |
| <a id="diff47A1"></a>[$47A1](shared.md#os47A1) YToX | 2/2 | — | Selected assertions matched. | numeric.py:105 · — |
| <a id="diff47A4"></a>[$47A4](shared.md#os47A4) ZmStats | 1/1 | — | Selected assertions matched. | plot83.py:31 · — |
| <a id="diff47A7"></a>[$47A7](shared.md#os47A7) POINT_STAT_HLP | 1/1 | — | Selected assertions matched. | plot83.py:33 · — |
| <a id="diff47AA"></a>[$47AA](shared.md#os47AA) DRAWSPLOT | 1/1 | — | Selected assertions matched. | plot83.py:35 · — |
| <a id="diff47AD"></a>[$47AD](shared.md#os47AD) INITNEWTRACEP | 3/3 | — | Selected assertions matched. | variables.py:344 · — |
| <a id="diff47B0"></a>[$47B0](shared.md#os47B0) SPLOTCOORD | 1/1 | — | Selected assertions matched. | plot83.py:38 · — |
| <a id="diff47B3"></a>[$47B3](shared.md#os47B3) SPLOTRIGHT | 3/3 | — | Selected assertions matched. | variables.py:344 · — |
| <a id="diff47B6"></a>[$47B6](shared.md#os47B6) SPLOTLEFT | 3/3 | — | Selected assertions matched. | variables.py:344 · — |
| <a id="diff47B9"></a>[$47B9](shared.md#os47B9) CMPBOXINFO | 4/4 | — | Selected assertions matched. | frames.py:25 · — |
| <a id="diff47C2"></a>[$47C2](shared.md#os47C2) CLRPREVPLOT | 4/4 | — | Selected assertions matched. | frames.py:28 · — |
| <a id="diff47E0"></a>[$47E0](shared.md#os47E0) ILine | 2/2 | — | Selected assertions matched. | graphics.py:35 · — |
| <a id="diff47E3"></a>[$47E3](shared.md#os47E3) IPoint | 9/9 | — | Selected assertions matched. | graphics.py:31 · — |
| <a id="diff47EC"></a>[$47EC](shared.md#os47EC) CheckTOP | 25/25 | — | Selected assertions matched. | window.py:18 · — |
| <a id="diff47EF"></a>[$47EF](shared.md#os47EF) CheckXY | 25/25 | — | Selected assertions matched. | window.py:18 · — |
| <a id="diff47F5"></a>[$47F5](shared.md#os47F5) CPointS | 1/1 | — | Selected assertions matched. | graphics.py:90 · — |
| <a id="diff47FB"></a>[$47FB](shared.md#os47FB) VtoWHLDE | 9/9 | — | Selected assertions matched. | window.py:24 · — |
| <a id="diff4801"></a>[$4801](shared.md#os4801) YftoI | 3/3 | — | Selected assertions matched. | window.py:31 · — |
| <a id="diff4807"></a>[$4807](shared.md#os4807) TraceOff | 1/1 | — | Selected assertions matched. | graphics.py:123 · — |
| <a id="diff4810"></a>[$4810](shared.md#os4810) GRDECODA | 1/1 | — | Selected assertions matched. | plot83.py:38 · — |
| <a id="diff4813"></a>[$4813](shared.md#os4813) LABCOOR | 1/1 | — | Selected assertions matched. | plot83.py:42 · — |
| <a id="diff481F"></a>[$481F](shared.md#os481F) YPIXSET | 6/6 | — | Selected assertions matched. | window.py:34 · — |
| <a id="diff4822"></a>[$4822](shared.md#os4822) XPIXSET | 6/6 | — | Selected assertions matched. | window.py:34 · — |
| <a id="diff4837"></a>[$4837](shared.md#os4837) ZOOMXYCMD | 1/1 | — | Selected assertions matched. | context83.py:93 · — |
| <a id="diff483D"></a>[$483D](shared.md#os483D) CPTDELX | 3/3 | — | Selected assertions matched. | window.py:39 · — |
| <a id="diff4843"></a>[$4843](shared.md#os4843) SetSeqM | 1/1 | — | Selected assertions matched. | graphics.py:16 · — |
| <a id="diff4846"></a>[$4846](shared.md#os4846) SetPolM | 1/1 | — | Selected assertions matched. | graphics.py:16 · — |
| <a id="diff4849"></a>[$4849](shared.md#os4849) SetParM | 1/1 | — | Selected assertions matched. | graphics.py:16 · — |
| <a id="diff484C"></a>[$484C](shared.md#os484C) ZmInt | 1/1 | — | Selected assertions matched. | window.py:44 · — |
| <a id="diff4858"></a>[$4858](shared.md#os4858) SETUZM | 1/1 | — | Selected assertions matched. | window.py:42 · — |
| <a id="diff4867"></a>[$4867](shared.md#os4867) ZooDefault | 1/1 | — | Selected assertions matched. | window.py:49 · — |
| <a id="diff488E"></a>[$488E](shared.md#os488E) Regraph | 2/2 | — | Selected assertions matched. | plot83.py:86, context83.py:96 · — |
| <a id="diff4894"></a>[$4894](shared.md#os4894) INITNSEQ | 2/2 | — | Selected assertions matched. | internal.py:100 · — |
| <a id="diff489D"></a>[$489D](shared.md#os489D) PutXY | 1/1 | — | Selected assertions matched. | plot83.py:38 · — |
| <a id="diff48A0"></a>[$48A0](shared.md#os48A0) PUTEQUNO | 3/3 | — | Selected assertions matched. | variables.py:225 · — |
| <a id="diff48CD"></a>[$48CD](shared.md#os48CD) dspmattable | 1/1 | — | Selected assertions matched. | plot83.py:57 · — |
| <a id="diff48D0"></a>[$48D0](shared.md#os48D0) dsplsts | 1/1 | — | Selected assertions matched. | frames.py:54 · — |
| <a id="diff48D6"></a>[$48D6](shared.md#os48D6) parseEditBuf | 3/3 | — | Selected assertions matched. | context83.py:64, calculus.py:67 · — |
| <a id="diff48DC"></a>[$48DC](shared.md#os48DC) DspCurTbl | 1/1 | — | Selected assertions matched. | frames.py:58 · — |
| <a id="diff48E2"></a>[$48E2](shared.md#os48E2) zeroTemplate | 1/1 | — | Selected assertions matched. | leaves.py:24 · — |
| <a id="diff48EE"></a>[$48EE](shared.md#os48EE) dispTblbody | 1/1 | — | Selected assertions matched. | frames.py:63 · — |
| <a id="diff48F1"></a>[$48F1](shared.md#os48F1) VPUTBLANK | 1/1 | — | Selected assertions matched. | plot83.py:59 · — |
| <a id="diff4906"></a>[$4906](shared.md#os4906) BufRight | 4/4 | — | Selected assertions matched. | editing.py:29, editing.py:38 · — |
| <a id="diff494E"></a>[$494E](shared.md#os494E) InsDisp | 1/1 | — | Selected assertions matched. | ui83.py:26 · — |
| <a id="diff4954"></a>[$4954](shared.md#os4954) FDISPBOL | 1/1 | — | Selected assertions matched. | text83.py:33 · — |
| <a id="diff4963"></a>[$4963](shared.md#os4963) setupEditCmd | 1/1 | — | Selected assertions matched. | frames.py:47 · — |
| <a id="diff4978"></a>[$4978](shared.md#os4978) LCD_DRIVERON | 3/3 | — | Selected assertions matched. | internal.py:107 · — |
| <a id="diff497E"></a>[$497E](shared.md#os497E) FormDisp | 1/1 | — | Selected assertions matched. | ui83.py:28 · — |
| <a id="diff4990"></a>[$4990](shared.md#os4990) FormEReal | 3/3 | — | Selected assertions matched. | sdkcases.py:63 · — |
| <a id="diff4999"></a>[$4999](shared.md#os4999) FormReal | 3/3 | — | Selected assertions matched. | sdkcases.py:63 · — |
| <a id="diff499C"></a>[$499C](shared.md#os499C) formScrollUp | 1/1 | — | Selected assertions matched. | frames.py:51 · — |
| <a id="diff49B1"></a>[$49B1](shared.md#os49B1) RCLENTRYTOEDIT | 1/1 | — | Selected assertions matched. | ui83.py:38 · — |
| <a id="diff49BD"></a>[$49BD](shared.md#os49BD) DisplstName | 1/1 | — | Selected assertions matched. | frames.py:54 · — |
| <a id="diff49C0"></a>[$49C0](shared.md#os49C0) dispSLstNameHL | 1/1 | — | Selected assertions matched. | ui83.py:56 · — |
| <a id="diff49CF"></a>[$49CF](shared.md#os49CF) dispNumEOS | 1/1 | — | Selected assertions matched. | frames.py:41 · — |
| <a id="diff49D8"></a>[$49D8](shared.md#os49D8) DispYPrompt2 | 1/1 | — | Selected assertions matched. | frames.py:43 · — |
| <a id="diff49DB"></a>[$49DB](shared.md#os49DB) stringwidth | 1/1 | — | Selected assertions matched. | variables.py:286 · — |
| <a id="diff49E7"></a>[$49E7](shared.md#os49E7) SaveScreen | 1/1 | — | Selected assertions matched. | ui83.py:47 · — |
| <a id="diff49ED"></a>[$49ED](shared.md#os49ED) RetScreenErr | 1/1 | — | Selected assertions matched. | ui83.py:50 · — |
| <a id="diff49F0"></a>[$49F0](shared.md#os49F0) CheckSplitFlag | 4/4 | — | Selected assertions matched. | leaves.py:41 · — |
| <a id="diff4A1A"></a>[$4A1A](shared.md#os4A1A) keyscnlnk | 2/2 | — | Selected assertions matched. | archive83.py:41 · — |
| <a id="diff4A1D"></a>[$4A1D](shared.md#os4A1D) DeselectAllVars | 1/1 | — | Selected assertions matched. | variables.py:301 · — |
| <a id="diff4A26"></a>[$4A26](shared.md#os4A26) RedimMat | 1/1 | — | Selected assertions matched. | variables.py:136 · — |
| <a id="diff4A2C"></a>[$4A2C](shared.md#os4A2C) InsertList | 4/4 | — | Selected assertions matched. | variables.py:102 · — |
| <a id="diff4A41"></a>[$4A41](shared.md#os4A41) RESTOREDATA | 1/1 | — | Selected assertions matched. | variables.py:311 · — |
| <a id="diff4A62"></a>[$4A62](shared.md#os4A62) ScreenUpDown | 1/1 | — | Selected assertions matched. | related.py:67 · — |
| <a id="diff4A77"></a>[$4A77](shared.md#os4A77) NamePrompt2 | 1/1 | — | Selected assertions matched. | archive83.py:36 · — |
| <a id="diff4A7A"></a>[$4A7A](shared.md#os4A7A) CATALOGCHK | 1/1 | — | Selected assertions matched. | internal.py:75 · — |
| <a id="diff4A83"></a>[$4A83](shared.md#os4A83) GRAPHQUAD | 3/3 | — | Selected assertions matched. | plot83.py:67, calculus.py:46 · — |
| <a id="diff4A92"></a>[$4A92](shared.md#os4A92) FORSEQINIT | 1/1 | — | Selected assertions matched. | plot83.py:27 · — |
| <a id="diff4A95"></a>[$4A95](shared.md#os4A95) GRPHPARS | 2/2 | — | Selected assertions matched. | variables.py:260 · — |
| <a id="diff4A98"></a>[$4A98](shared.md#os4A98) PLOTPARS | 2/2 | — | Selected assertions matched. | variables.py:260 · — |
| <a id="diff4A9E"></a>[$4A9E](shared.md#os4A9E) PARSEOFF | 2/2 | — | Selected assertions matched. | variables.py:260 · — |
| <a id="diff4AA1"></a>[$4AA1](shared.md#os4AA1) PARSESCAN | 2/2 | — | Selected assertions matched. | variables.py:264 · — |
| <a id="diff4AAA"></a>[$4AAA](shared.md#os4AAA) InitPFlgs | 1/1 | — | Selected assertions matched. | leaves.py:45 · — |
| <a id="diff4AB9"></a>[$4AB9](shared.md#os4AB9) VARSYSADR | 8/8 | — | Selected assertions matched. | sdkcases.py:24 · — |
| <a id="diff4ABF"></a>[$4ABF](shared.md#os4ABF) StoAns | 2/2 | — | Selected assertions matched. | variables.py:75 · — |
| <a id="diff4AD4"></a>[$4AD4](shared.md#os4AD4) StoOther | 1/1 | — | Selected assertions matched. | variables.py:125 · — |
| <a id="diff4AF8"></a>[$4AF8](shared.md#os4AF8) ScanExpressionSpan | 2/2 | — | Selected assertions matched. | variables.py:275 · — |
| <a id="diff4B04"></a>[$4B04](shared.md#os4B04) ResumeFormulaParser | 2/2 | — | Selected assertions matched. | variables.py:260 · — |
| <a id="diff4B07"></a>[$4B07](shared.md#os4B07) EvaluateScratchProgram | 2/2 | — | Selected assertions matched. | variables.py:269 · — |
| <a id="diff4B10"></a>[$4B10](shared.md#os4B10) PUSHNUM | 4/4 | — | Selected assertions matched. | parser83.py:48 · — |
| <a id="diff4B1F"></a>[$4B1F](shared.md#os4B1F) STEQARG2 | 1/1 | — | Selected assertions matched. | variables.py:282 · — |
| <a id="diff4B22"></a>[$4B22](shared.md#os4B22) STEQARG | 1/1 | — | Selected assertions matched. | variables.py:282 · — |
| <a id="diff4B40"></a>[$4B40](shared.md#os4B40) STOTYPEARG | 2/2 | — | Selected assertions matched. | variables.py:123, parser83.py:81 · — |
| <a id="diff4B43"></a>[$4B43](shared.md#os4B43) ConvDim | 3/3 | — | Selected assertions matched. | parser83.py:73, parser83.py:72 · — |
| <a id="diff4B46"></a>[$4B46](shared.md#os4B46) ConvDim00 | 3/3 | — | Selected assertions matched. | parser83.py:73, parser83.py:72 · — |
| <a id="diff4B64"></a>[$4B64](shared.md#os4B64) POPOPER | 1/1 | — | Selected assertions matched. | leaves.py:51 · — |
| <a id="diff4B6D"></a>[$4B6D](shared.md#os4B6D) FINDEOL | 2/2 | — | Selected assertions matched. | parser83.py:67 · — |
| <a id="diff4B79"></a>[$4B79](shared.md#os4B79) Random | 4/4 | — | Selected assertions matched. | sdkcases.py:57 · — |
| <a id="diff4B85"></a>[$4B85](shared.md#os4B85) Factorial | 2/2 | — | Selected assertions matched. | numeric.py:104 · — |
| <a id="diff4B8E"></a>[$4B8E](shared.md#os4B8E) ITSOLVER | 2/2 | — | Selected assertions matched. | context83.py:64, calculus.py:84 · — |
| <a id="diff4B94"></a>[$4B94](shared.md#os4B94) ITSOLVERB | 2/2 | — | Selected assertions matched. | plot83.py:67, calculus.py:46 · — |
| <a id="diff4B97"></a>[$4B97](shared.md#os4B97) ITSOLVERNB | 3/3 | — | Selected assertions matched. | plot83.py:67, calculus.py:46 · — |
| <a id="diff4BA6"></a>[$4BA6](shared.md#os4BA6) ONEVARS_0 | 3/3 | — | Selected assertions matched. | variables.py:350 · — |
| <a id="diff4BA9"></a>[$4BA9](shared.md#os4BA9) ORDSTAT | 2/2 | — | Selected assertions matched. | variables.py:215 · — |
| <a id="diff4BB8"></a>[$4BB8](shared.md#os4BB8) TEXT | 1/1 | — | Selected assertions matched. | context83.py:98 · — |
| <a id="diff4BBB"></a>[$4BBB](shared.md#os4BBB) FINISHSPEC | 1/1 | — | Selected assertions matched. | variables.py:238 · — |
| <a id="diff4BC1"></a>[$4BC1](shared.md#os4BC1) RCL_SEQ_X | 3/3 | — | Selected assertions matched. | variables.py:244 · — |
| <a id="diff4BDF"></a>[$4BDF](shared.md#os4BDF) PLOTPT | 1/1 | — | Selected assertions matched. | plot83.py:23 · — |
| <a id="diff4BE2"></a>[$4BE2](shared.md#os4BE2) NEWINDEP | 1/1 | — | Selected assertions matched. | plot83.py:25 · — |
| <a id="diff4BEE"></a>[$4BEE](shared.md#os4BEE) setPenT | 1/1 | — | Selected assertions matched. | window.py:53 · — |
| <a id="diff4BF1"></a>[$4BF1](shared.md#os4BF1) TAN_EQU_DISP | 1/1 | — | Selected assertions matched. | plot83.py:51 · — |
| <a id="diff4BF4"></a>[$4BF4](shared.md#os4BF4) PutAns | 1/1 | — | Selected assertions matched. | variables.py:231 · — |
| <a id="diff4BF7"></a>[$4BF7](shared.md#os4BF7) DispOP1A | 1/1 | — | Selected assertions matched. | variables.py:231 · — |
| <a id="diff4C1B"></a>[$4C1B](shared.md#os4C1B) ForceDialogKeypress | 1/1 | — | Selected assertions matched. | monitor.py:22 · — |
| <a id="diff4C39"></a>[$4C39](shared.md#os4C39) PointOn | 1/1 | — | Selected assertions matched. | graphics.py:90 · — |
| <a id="diff4C42"></a>[$4C42](shared.md#os4C42) VPutMapRec | 1/1 | — | Selected assertions matched. | graphics.py:119 · — |
| <a id="diff4C48"></a>[$4C48](shared.md#os4C48) FindAppUp | 1/1 | — | Selected assertions matched. | archive83.py:9 · — |
| <a id="diff4C5D"></a>[$4C5D](shared.md#os4C5D) MatchDialogByte | 3/3 | — | Selected assertions matched. | families.py:74 · — |
| <a id="diff4C63"></a>[$4C63](shared.md#os4C63) IOffset | 15/15 | — | Selected assertions matched. | graphics.py:25 · — |
| <a id="diff4CA2"></a>[$4CA2](shared.md#os4CA2) ReleaseSedit | 1/1 | — | Selected assertions matched. | related.py:80 · — |
| <a id="diff4CB4"></a>[$4CB4](shared.md#os4CB4) SStringLength | 3/3 | — | Selected assertions matched. | text83.py:78 · — |
| <a id="diff4CC6"></a>[$4CC6](shared.md#os4CC6) EnterSmallEditor | 1/1 | — | Selected assertions matched. | context83.py:17 · — |
| <a id="diff4CC9"></a>[$4CC9](shared.md#os4CC9) InitializeEditorZero | 2/2 | — | Selected assertions matched. | related.py:52 · — |
| <a id="diff4CCC"></a>[$4CCC](shared.md#os4CCC) RenderEditorTail | 1/1 | — | Selected assertions matched. | text83.py:54 · — |
| <a id="diff4CD2"></a>[$4CD2](shared.md#os4CD2) RenderBeforeCursor | 1/1 | — | Selected assertions matched. | internal.py:73 · — |
| <a id="diff4CD5"></a>[$4CD5](shared.md#os4CD5) MeasureEditorToken | 1/1 | — | Selected assertions matched. | text83.py:54 · — |
| <a id="diff4CEA"></a>[$4CEA](shared.md#os4CEA) InitializeEquationEditor | 1/1 | — | Selected assertions matched. | context83.py:20 · — |
| <a id="diff4CED"></a>[$4CED](shared.md#os4CED) ClearRow | 4/4 | — | Selected assertions matched. | text83.py:85 · — |
| <a id="diff4CF3"></a>[$4CF3](shared.md#os4CF3) PrepareEditorCursor | 1/1 | — | Selected assertions matched. | text83.py:57 · — |
| <a id="diff4CF6"></a>[$4CF6](shared.md#os4CF6) InitializeEditorWithMode | 2/2 | — | Selected assertions matched. | related.py:52 · — |
| <a id="diff4CFC"></a>[$4CFC](shared.md#os4CFC) SeekEditorStart | 1/1 | — | Selected assertions matched. | editing.py:76 · — |
| <a id="diff4CFF"></a>[$4CFF](shared.md#os4CFF) SeekEditorEnd | 1/1 | — | Selected assertions matched. | editing.py:76 · — |
| <a id="diff4D02"></a>[$4D02](shared.md#os4D02) CursorLeftRedraw | 1/1 | — | Selected assertions matched. | internal.py:73 · — |
| <a id="diff4D05"></a>[$4D05](shared.md#os4D05) RedrawFollowingText | 1/1 | — | Selected assertions matched. | text83.py:54 · — |
| <a id="diff4D08"></a>[$4D08](shared.md#os4D08) RenderSmallTokenString | 1/1 | — | Selected assertions matched. | text83.py:54 · — |
| <a id="diff4D0B"></a>[$4D0B](shared.md#os4D0B) RedrawAfterInsert | 1/1 | — | Selected assertions matched. | text83.py:54 · — |
| <a id="diff4D1D"></a>[$4D1D](shared.md#os4D1D) ScrollEditorUpOrDown | 2/2 | — | Selected assertions matched. | related.py:84 · — |
| <a id="diff4D20"></a>[$4D20](shared.md#os4D20) RenderTailToBottom | 1/1 | — | Selected assertions matched. | text83.py:54 · — |
| <a id="diff4D41"></a>[$4D41](shared.md#os4D41) ErrCustom1 | 1/1 | — | Selected assertions matched. | parser83.py:8 · — |
| <a id="diff4D44"></a>[$4D44](shared.md#os4D44) ErrCustom2 | 1/1 | — | Selected assertions matched. | parser83.py:8 · — |
| <a id="diff4D5F"></a>[$4D5F](shared.md#os4D5F) InvertRect | 2/2 | — | Selected assertions matched. | graphics.py:43 · — |
| <a id="diff4D6B"></a>[$4D6B](shared.md#os4D6B) RestoreTextState | 1/1 | — | Selected assertions matched. | families.py:36 · — |
| <a id="diff4D7D"></a>[$4D7D](shared.md#os4D7D) DrawRectBorder | 2/2 | — | Selected assertions matched. | graphics.py:43 · — |
| <a id="diff4D89"></a>[$4D89](shared.md#os4D89) FillRectPattern | 1/1 | — | Selected assertions matched. | graphics.py:113 · — |
| <a id="diff4D9B"></a>[$4D9B](shared.md#os4D9B) DisplayImage | 3/3 | — | Selected assertions matched. | graphics.py:111 · — |
| <a id="diff4DC5"></a>[$4DC5](shared.md#os4DC5) ApplyMouseColumnMask | 1/1 | — | Selected assertions matched. | graphics.py:116 · — |
| <a id="diff4E25"></a>[$4E25](shared.md#os4E25) ResolveCellNeighbor | 6/6 | — | Selected assertions matched. | cells.py:18 · — |
| <a id="diff4E70"></a>[$4E70](shared.md#os4E70) CreateVar | 1/1 | — | Selected assertions matched. | variables.py:315 · — |
| <a id="diff4E73"></a>[$4E73](shared.md#os4E73) AsmComp | 1/1 | — | Selected assertions matched. | variables.py:331 · — |
| <a id="diff4E7F"></a>[$4E7F](shared.md#os4E7F) ChkFindSymAsm | 1/1 | — | Selected assertions matched. | variables.py:317 · — |
| <a id="diff4E88"></a>[$4E88](shared.md#os4E88) CAdd | 2/2 | — | Selected assertions matched. | numeric.py:59 · — |
| <a id="diff4E94"></a>[$4E94](shared.md#os4E94) CDiv | 2/2 | — | Selected assertions matched. | numeric.py:59 · — |
| <a id="diff4E97"></a>[$4E97](shared.md#os4E97) CAbs | 2/2 | — | Selected assertions matched. | numeric.py:53 · — |
| <a id="diff4EAF"></a>[$4EAF](shared.md#os4EAF) ComplexPowerContinuation | 3/3 | — | Selected assertions matched. | frames.py:21 · — |
| <a id="diff4ED9"></a>[$4ED9](shared.md#os4ED9) ReceiveAck | 1/1 | — | Selected assertions matched. | link83.py:31 · — |
| <a id="diff4EDC"></a>[$4EDC](shared.md#os4EDC) Send4BytePacket | 1/1 | — | Selected assertions matched. | link83.py:33 · — |
| <a id="diff4F0C"></a>[$4F0C](shared.md#os4F0C) ReceiveVarData | 1/1 | — | Selected assertions matched. | variables.py:358 · — |
| <a id="diff4F15"></a>[$4F15](shared.md#os4F15) SendVariable | 1/1 | — | Selected assertions matched. | link83.py:100 · — |
| <a id="diff4F51"></a>[$4F51](shared.md#os4F51) GetHookByte | 4/4 | — | Selected assertions matched. | paging.py:30, paging.py:34 · — |
| <a id="diff4FA2"></a>[$4FA2](shared.md#os4FA2) ComparePlotType2 | 3/3 | — | Selected assertions matched. | cells.py:41 · — |
| <a id="diff4FA5"></a>[$4FA5](shared.md#os4FA5) EmitDecimalByte | 3/3 | — | Selected assertions matched. | cells.py:96 · — |
| <a id="diff4FC0"></a>[$4FC0](shared.md#os4FC0) RenderWindowValue | 1/1 | — | Selected assertions matched. | related.py:90 · — |
| <a id="diff4FCC"></a>[$4FCC](shared.md#os4FCC) SetAllPlots | 2/2 | — | Selected assertions matched. | paging.py:50 · — |
| <a id="diff4FFF"></a>[$4FFF](shared.md#os4FFF) PolarDerivativeComponents | 6/6 | — | Selected assertions matched. | context83.py:64, calculus.py:60 · — |
| <a id="diff500E"></a>[$500E](shared.md#os500E) FindGroupSym | 1/1 | — | Selected assertions matched. | archive83.py:12 · — |
| <a id="diff5038"></a>[$5038](shared.md#os5038) PointWithoutHook | 1/1 | — | Selected assertions matched. | graphics.py:62 · — |
| <a id="diff503E"></a>[$503E](shared.md#os503E) WindowCoordinateCalculation | 2/2 | — | Selected assertions matched. | context83.py:51 · — |
| <a id="diff5056"></a>[$5056](shared.md#os5056) ReadCatalogWord | 4/4 | — | Selected assertions matched. | cells.py:99 · — |
| <a id="diff5068"></a>[$5068](shared.md#os5068) ConditionalGraphRestore | 1/1 | — | Selected assertions matched. | cells.py:101 · — |
| <a id="diff5077"></a>[$5077](shared.md#os5077) UnaryOperandDispatch | 7/7 | — | Selected assertions matched. | numeric.py:125, cells.py:109 · — |
| <a id="diff507A"></a>[$507A](shared.md#os507A) BinaryOperandDispatch | 9/9 | — | Selected assertions matched. | numeric.py:130, cells.py:109 · — |
| <a id="diff50A4"></a>[$50A4](shared.md#os50A4) ForceGraphKeypress | 1/1 | — | Selected assertions matched. | archive83.py:29 · — |
| <a id="diff50AA"></a>[$50AA](shared.md#os50AA) FormBase | 3/3 | — | Selected assertions matched. | sdkcases.py:63 · — |
| <a id="diff50AD"></a>[$50AD](shared.md#os50AD) FormatBaseContinuation | 1/1 | — | Selected assertions matched. | frames.py:6 · — |
| <a id="diff50C8"></a>[$50C8](shared.md#os50C8) UngroupVar | 1/1 | — | Selected assertions matched. | archive83.py:24 · — |
