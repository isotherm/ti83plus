# Flash app callers of undocumented BCALLs

**[Follow-up on all 251 outstanding selectors](app-routes.md)** · 83 more reached their ROM entries. [Branch trials](app-branches.md) added 19 more, then [link trials](app-solver.md) added two. Of 360 selectors with candidate sites, 206 have natural app traces. The seven original prepared callers and 25 solver controls are separate. The tables below preserve the first pass.

[TI-83 Plus](README.md) · [TI-84 Plus](ti84plus/README.md) · [All sites and register samples](app-sites.json) · [Checks](ti84plus/appchecks.py) · [Reproduction](ti84plus/README.md#appstudy)

The scan covered **235 distinct app packages** and **1,258 code selectors**. It found 3,424 candidate sites for 360 selectors. TilEm confirmed **102 selectors** during app launches and keypad use. Prepared tests ran the original app instructions for 7 more.

Undocumented here means no routine heading in the TI SDK used by this project. That includes 970 code entries on 1.16 and all 288 additional entries on 2.53MP. Include-only, WikiTI and Wilson names are retained. Each selector links to its name sources. The four numeric data slots are excluded. Shared selectors are counted once, with separate physical targets and results by model. A selector present only in 1.16 is never assigned a 2.53MP target.

Of the 3,424 candidate sites, 3,184 use shared selectors, 161 use TI-84 Plus additions and 79 use TI-83 Plus boot selectors. Launch and keypad runs confirmed 618 distinct sites in 146 packages, counting the same instruction on both machines once. These reached 95 shared selectors and seven TI-84 Plus additions. None of the boot matches executed in these runs. The prepared tests add seven TI-84 Plus selectors. The first pass left 251 selectors with matching bytes only and 898 with no matching operand.

| Model | Launch attempts | Reached app code | Selectors reached | Entry samples | Matched app returns |
|---|---:|---:|---:|---:|---:|
| TI-83 Plus 1.16 | 224 | 223 | 95 | 717 | 679 |
| TI-84 Plus 2.53MP | 235 | 235 | 102 | 816 | 767 |

The 1,533 entries preserved AF, BC, DE, HL, IX and IY through dispatch. At the first ROM instruction the stack was six bytes deeper for RST $28. CALL $0050 transferred with the original SP. The 1,446 matched returns across 96 selectors resumed on the original page at the instruction after the operand with SP restored. Each has a register, memory or display check below. Some checks concern only a side effect. A sampled value is not a general preservation guarantee.

The recorder samples up to two dispatches per app site per run. The 11 apps with header ID $010A were tested only on the TI-84 Plus. The other 224 were tried on both machines. The TI-83 Plus run of usb8x did not reach app code. On the TI-84 Plus it installed the USB activity hook at $29:4B18. The other apps reaching their entry does not imply full compatibility.

## Calling conventions that matter

* **HomeUp ($4558)** uses winTop. In molweight the active window began at row 1, so HomeUp changed (row 0, column 15) to (row 1, column 0) on both machines.
* **saveCmdShadow ($4573)** behaves differently in MathPrint. Grammer calls at PC $5E1B on page $15 for 1.16 and $29 for 2.53MP. Both 1.16 and 2.53MP Classic copied all 128 text cells. On 2.53MP MathPrint, all 128 still differed from cmdShadow. Instead the 768 LCD bytes matched RAM page 3 at offset $1A7E, up from 486 matching bytes before the call. The mode check is at $01:5EBA. The extra Classic run is separate from the counts above.
* **TokToKey ($4A0B)** translated DE = $00B2 (`abs(`) to A = $FE and keyExtend = $09 in Catalog Help. C was $5F. Use the extension byte at $8446 for this key.
* **Small-font editing** passed through $4D2F, $4CA8 and $4CAB. The callback address returned in A:HL changed with the model. The applications used a tail transfer for $4CAB inside the active editor, so expecting a local RET at that site would miss the continuation.
* **Catalog Help** uses $53FB to load $46 on the newer path. The BCALL is at app PC $443D. The alternate branch loads $45 at $4442. The app compares the selected value with C. See the [paste tests](ti84plus/callers.md#capture53FE) for the enclosing operation.

<a id="blocks"></a>
## Prepared app callers on 2.53MP

These tests boot the app, stop at its first USB check, supply SP = $FF00 and start at the indicated block in the installed app. They verify the app’s actual instructions and ROM results. They do not establish that a connected device selected this path.

SmartPad started at $29:446D. It claimed the timer, copied B to A, waited with DE = 100 decimal and then used B again to release it. The emulated hardware timer caused one visit to the OS expiration handler at $03:7F25. The app reached $29:448B with the timer free. No assertion about elapsed wall time is made.

EasyData supplied A:HL = $28:6EA7 to $5254. The normal disconnected run returned $FC and carry. With simulated port status, $FE and carry instead returned the three saved words in BC, HL and DE. The app explicitly tests $FD and $FE. It compares BC with $08F7 in the $FE path. $525A wrote the eight-byte USB setup request `21 09 00 02 00 00 08 00`. $525D marked a receive record pending. Neither test includes a peer completing the transfer.

| Trial | BCALL | App PC | Before AF BC DE HL | After AF BC DE HL |
|---|---|---|---|---|
| 1 | [$526C](ti84plus/added.md#os526C) `ReserveTimer` | 29:446D | `0242 0300 8599 8480` | `0044 7000 8599 8480` |
| 1 | [$527B](ti84plus/added.md#os527B) `WaitForTimer` | 29:4477 | `7044 7000 0064 8480` | `0044 7000 0064 8480` |
| 1 | [$526F](ti84plus/added.md#os526F) `ReleaseTimer` | 29:447E | `7044 7000 0064 8480` | `0044 7000 0064 8480` |
| 2 | [$5254](ti84plus/added.md#os5254) `RegisterUSBCallback` | 28:676F | `2844 0000 80D5 6EA7` | `FEA9 08F7 1234 0003` |
| 3 | [$525D](ti84plus/added.md#os525D) `StartUSBReportRead` | 28:67BF | `2844 0000 80D5 80C6` | `0044 08F7 1234 0003` |
| 7 | [$525D](ti84plus/added.md#os525D) `StartUSBReportRead` | 28:67BF | `2844 0000 80D5 80C6` | `FFAD 0000 80D5 80C6` |
| 4 | [$525A](ti84plus/added.md#os525A) `StartUSBReportWrite` | 28:6C02 | `2844 0000 80D5 80CC` | `0044 08F7 1234 0003` |
| 8 | [$525A](ti84plus/added.md#os525A) `StartUSBReportWrite` | 28:6C02 | `2844 0000 80D5 80CC` | `FFAD 0000 80D5 80CC` |
| 5 | [$5260](ti84plus/added.md#os5260) `ClearUSBReceivePointer` | 28:67DD | `2844 0000 80D5 6EA7` | `0044 08F7 1234 0003` |
| 6 | [$5257](ti84plus/added.md#os5257) `ClearUSBCallback` | 28:67D2 | `2844 0000 80D5 6EA7` | `0044 08F7 1234 0003` |

## Verified entries by selector

The example shows one observed app and issuing address. Counts are samples on 1.16 and 2.53MP, respectively. The [site index](app-sites.json) includes both model traces, every static candidate and empty lists for selectors without a match.

| Selector | App and call site | 1.16 | 2.53MP | What the callers verified |
|---|---|---:|---:|---|
| <a id="app4015"></a>[$4015](calls/40.md#s4015) `KbdScan` | ctlghelp.8xk `15:50B5` | 4 | 4 | No key was pending. A and kbdScanCode were zero on return. |
| <a id="app401E"></a>[$401E](calls/40.md#s401E) `Mon` | molweight.8xk `15:4C5E` | 3 | 3 | The applications entered the monitor via RST $28. No local return was observed. |
| <a id="app402A"></a>[$402A](calls/40.md#s402A) `JForceCmd` | rpn3.8xk `15:40D4` | 5 | 5 | Both RST $28 and CALL $0050 reached the command-screen entry. Neither resumed at the next app instruction. |
| <a id="app41D4"></a>[$41D4](calls/41.md#s41D4) `ShRAcc` | Norsk_v240.8xk `29:4087` | 60 | 80 | A returned the upper nibble of the original A, right justified. |
| <a id="app42AF"></a>[$42AF](calls/42.md#s42AF) `RESETWINTOP` | Axe.8xk `14:6855` | 1 | 1 | winTop was zero and AF was preserved. |
| <a id="app42EB"></a>[$42EB](calls/42.md#s42EB) `CMPPRGNAMLEN` | learnchk.8xk `15:6D33` | 1 | 1 | The empty name returned length zero in A and preserved HL. |
| <a id="app4312"></a>[$4312](calls/43.md#s4312) `CreateTempRList` | easydata_swedish.8xk `14:60E1` | 21 | 21 | DE addressed a two-byte length equal to incoming HL. HL returned a RAM address. |
| <a id="app432D"></a>[$432D](calls/43.md#s432D) `CreateTempEqu` | conicgrz.8xk `15:470F` | 2 | 2 | DE addressed a two-byte length equal to incoming HL. HL returned a RAM address. |
| <a id="app4336"></a>[$4336](calls/43.md#s4336) `CreateGDB` | BatLib.8xk `15:6289` | 1 | 1 | DE addressed a two-byte length equal to incoming HL. HL returned a RAM address. |
| <a id="app454F"></a>[$454F](calls/45.md#s454F) `ClrWindow` | startup.8xk `15:7226` | 6 | 6 | The column was zero and the row matched winTop. |
| <a id="app4558"></a>[$4558](calls/45.md#s4558) `HomeUp` | Seeker.8xk `15:408B` | 63 | 64 | curCol became zero and curRow matched winTop, including row 1. AF, BC, DE and HL were preserved. |
| <a id="app4573"></a>[$4573](calls/45.md#s4573) `saveCmdShadow` | grammer.8xk `15:5E1B` | 1 | 1 | The 1.16 app copied all 128 text cells to cmdShadow. On 2.53MP the MathPrint path returned HL = $5D7E and all 128 cells still differed. See the display notes above. |
| <a id="app4576"></a>[$4576](calls/45.md#s4576) `saveShadow` | 3DEngine.8xk `29:41E0` | 4 | 5 | HL returned curCol in H and curRow in L. |
| <a id="app4579"></a>[$4579](calls/45.md#s4579) `rstrShadow` | ctlghelp.8xk `15:5BB2` | 7 | 7 | The saved screen returned with the cursor at row and column zero in these runs. |
| <a id="app4588"></a>[$4588](calls/45.md#s4588) `saveTR` | mimas.8xk `14:4550` | 7 | 5 | BC, DE and HL were preserved. The site check does not compare the saved corner pixels. |
| <a id="app458B"></a>[$458B](calls/45.md#s458B) `restoreTR` | mimas.8xk `15:4FF6` | 5 | 6 | BC, DE and HL were preserved. The site check does not compare the saved corner pixels. |
| <a id="app45F1"></a>[$45F1](calls/45.md#s45F1) `SetMenuFlags` | ctlghelp.8xk `15:5BB5` | 1 | 1 | A returned the current context byte. |
| <a id="app45F7"></a>[$45F7](calls/45.md#s45F7) `RstrOScreen` | manual.8xk `15:416E` | 8 | 9 | All 768 LCD bytes matched saveSScreen on return. |
| <a id="app45FA"></a>[$45FA](calls/45.md#s45FA) `SaveOScreen` | mimas.8xk `15:5054` | 5 | 5 | All 768 LCD bytes matched saveSScreen on return. |
| <a id="app4744"></a>[$4744](calls/47.md#s4744) `EVALF3A` | Pipack.8xk `15:4140` | 9 | 9 | A matched kbdScanCode and both input latches were clear on return. |
| <a id="app4756"></a>[$4756](calls/47.md#s4756) `CallCommonPreserveAF` | sctoolpt.8xk `15:53AE` | 14 | 14 | The editor preserved AF across common-key handling. |
| <a id="app4789"></a>[$4789](calls/47.md#s4789) `InitNumVec` | ctlghelp.8xk `15:57D7` | 1 | 1 | The numeric editor returned page 3 with HL = $5820 on 1.16 or $563E on 2.53MP. |
| <a id="app483A"></a>[$483A](calls/48.md#s483A) `CPTDELY` | guescoef019.8xk `15:6151` | 1 | 1 | Both images left the TI floating-point value 5 in OP1 in this graph setup. |
| <a id="app483D"></a>[$483D](calls/48.md#s483D) `CPTDELX` | guescoef019.8xk `15:6154` | 1 | 1 | Both images left the TI floating-point value −9.4 in OP1 in this graph setup. |
| <a id="app48F1"></a>[$48F1](calls/48.md#s48F1) `VPUTBLANK` | mimas.8xk `14:456B` | 2 | 2 | penCol advanced by one pixel and penRow was unchanged. |
| <a id="app4903"></a>[$4903](calls/49.md#s4903) `BufLeft` | rpn3.8xk `15:4D37` | 2 | 2 | The cursor was at editTop on return. These examples started there. |
| <a id="app4921"></a>[$4921](calls/49.md#s4921) `BufToBtm` | sctoolpt.8xk `15:53C9` | 16 | 16 | The edit gap ended at editBtm. This includes buffers already at the end. |
| <a id="app4927"></a>[$4927](calls/49.md#s4927) `BufToTop` | mimas.8xk `15:542E` | 2 | 2 | The cursor was at editTop on return. These examples started there. |
| <a id="app492A"></a>[$492A](calls/49.md#s492A) `isEditFull` | mimas.8xk `14:4536` | 2 | 2 | Z matched the test editCursor = editTail. |
| <a id="app4930"></a>[$4930](calls/49.md#s4930) `IsAtTop` | rpn3.8xk `15:43D7` | 1 | 1 | Z matched the test editCursor = editTop. |
| <a id="app4948"></a>[$4948](calls/49.md#s4948) `CursorDown` | molweight.8xk `15:4DE0` | 1 | 1 | The edit gap ended at editBtm. This includes buffers already at the end. |
| <a id="app494E"></a>[$494E](calls/49.md#s494E) `InsDisp` | ctlghelp.8xk `15:414A` | 4 | 2 | The insertion advanced editCursor by one byte. |
| <a id="app4957"></a>[$4957](calls/49.md#s4957) `DispEOW` | molweight.8xk `15:4C80` | 2 | 2 | All four edit pointers and the small-font pen were unchanged. |
| <a id="app495D"></a>[$495D](calls/49.md#s495D) `DispTail` | rpn3.8xk `15:4D1D` | 2 | 1 | The edit gap ended at editBtm. This includes buffers already at the end. |
| <a id="app4969"></a>[$4969](calls/49.md#s4969) `SetEmptyEditPtr` | molweight.8xk `15:4C29` | 3 | 2 | The buffer opened empty with the full edit area available. |
| <a id="app4975"></a>[$4975](calls/49.md#s4975) `canIndic` | ctlghelp.8xk `15:5B00` | 4 | 4 | The active indicator bit in $8A05 was clear. |
| <a id="app4978"></a>[$4978](calls/49.md#s4978) `LCD_DRIVERON` | ODOMETER.8XK `15:416A` | 11 | 10 | A matched the LCD command formed from the contrast byte. |
| <a id="app49B7"></a>[$49B7](calls/49.md#s49B7) `FORMTOTOK` | sctoolpt.8xk `15:49D0` | 7 | 7 | The single digit 2 in OP3 remained unchanged and BC returned length 1. |
| <a id="app49D5"></a>[$49D5](calls/49.md#s49D5) `DispForward` | rpn3.8xk `15:4D1A` | 2 | 1 | The end pointer HL and the flag byte at $89FD were restored. |
| <a id="app4A0B"></a>[$4A0B](calls/4A.md#s4A0B) `TokToKey` | ctlghelp.8xk `15:4147` | 2 | 1 | Token $B2 for abs( returned A = $FE (kExtendEcho) and keyExtend = $09. C held $5F. |
| <a id="app4A53"></a>[$4A53](calls/4A.md#s4A53) `MoveToNextSym` | learnchk.8xk `15:6D02` | 2 | 2 | The next symbol was ten bytes below the incoming HL in these examples. |
| <a id="app4B73"></a>[$4B73](calls/4B.md#s4B73) `IncFetch` | Packjeux.8xk `15:42D8` | 4 | 4 | The cursor at $965D advanced by one. BC pointed at the new byte and A contained it. |
| <a id="app4C03"></a>[$4C03](calls/4C.md#s4C03) `StartDialog` | a_cbl.8xk `15:506B` | 4 | 4 | Completed dialogs left HL = $8033 and DE = $859B. Two entries did not resume at the app site. |
| <a id="app4C06"></a>[$4C06](calls/4C.md#s4C06) `DialogInit` | a_cbl.8xk `15:5068` | 4 | 4 | The callback at $8003 contained HL followed by A. |
| <a id="app4C42"></a>[$4C42](calls/4C.md#s4C42) `VPutMapRec` | easydata_swedish.8xk `12:4347` | 43 | 43 | The first glyph byte at HL gave the advance in pixels. HL and penRow were preserved. |
| <a id="app4C8A"></a>[$4C8A](calls/4C.md#s4C8A) `EnterKeyLoop` | Norsk_v240.8xk `29:431F` | 12 | 22 | All sites used CALL $0050 to transfer control to the monitor. |
| <a id="app4CA8"></a>[$4CA8](calls/4C.md#s4CA8) `startsmalledit` | sctoolpt.8xk `15:421A` | 16 | 16 | The terminating key in A was kDown, kEnter or kQuit. |
| <a id="app4CAB"></a>[$4CAB](calls/4C.md#s4CAB) `RouteEditorKey` | sctoolpt.8xk `15:5558` | 16 | 16 | Editors used CALL $0050 to hand off a key, including A = 0, kDown and kEnter. |
| <a id="app4CCF"></a>[$4CCF](calls/4C.md#s4CCF) `BlankToEditorEdge` | timespan.8xk `15:4AD8` | 2 | 2 | All four edit pointers and the small-font pen were unchanged. |
| <a id="app4CD8"></a>[$4CD8](calls/4C.md#s4CD8) `SeekErrorOffset` | molweight.8xk `15:4C89` | 2 | 2 | For these empty fields HL and DE pointed to editTop on return. |
| <a id="app4CF3"></a>[$4CF3](calls/4C.md#s4CF3) `PrepareEditorCursor` | conicgrz.8xk `15:46D6` | 2 | 2 | Cursor widths at $81A0 and $81A8 were both four pixels. |
| <a id="app4D2F"></a>[$4D2F](calls/4D.md#s4D2F) `initsmalleditlinevar` | sctoolpt.8xk `15:53A4` | 16 | 16 | A and HL returned the editor callback at 1B:5A7B on 1.16 or 3B:6036 on 2.53MP. |
| <a id="app4E70"></a>[$4E70](calls/4E.md#s4E70) `CreateVar` | StkNinja.8xk `15:6B7D` | 28 | 31 | BC echoed the requested size in HL. DE pointed to that size stored as a little-endian word. |
| <a id="app4E7C"></a>[$4E7C](calls/4E.md#s4E7C) `ExecutePrgm` | Formula Manager v0.2.8xk `15:42D7` | 1 | 1 | The app resumed with DE = $9D95 and the original eleven bytes at OP1. |
| <a id="app4F60"></a>[$4F60](calls/4F.md#s4F60) `EnableCursorHook` | startup.8xk `15:537F` | 9 | 9 | A and HL became the page and address at $9B7C. Bit 7 of $8A24 was set. |
| <a id="app4F66"></a>[$4F66](calls/4F.md#s4F66) `EnableRawKeyHook` | ODOMETER.8XK `15:4091` | 37 | 39 | A and HL became the page and address at $9B84. Bit 5 of $8A24 was set. |
| <a id="app4F69"></a>[$4F69](calls/4F.md#s4F69) `ClrCursorHook` | PlySmlt2.8xk `15:4EB3` | 9 | 9 | Bit 7 of $8A24 was clear afterward. The saved hook table was unchanged. |
| <a id="app4F6C"></a>[$4F6C](calls/4F.md#s4F6C) `ClearLibraryHook` | NoteFlio.8xk `15:443D` | 1 | 1 | Bit 1 of $8A24 was clear afterward. The saved hook table was unchanged. |
| <a id="app4F6F"></a>[$4F6F](calls/4F.md#s4F6F) `ClrRawKeyHook` | ctlghelp.8xk `15:56C6` | 24 | 24 | Bit 5 of $8A24 was clear afterward. The saved hook table was unchanged. |
| <a id="app4F7B"></a>[$4F7B](calls/4F.md#s4F7B) `EnableGetCSCHook` | ctlghelp.8xk `15:57DF` | 11 | 11 | A and HL became the page and address at $9B88. Bit 0 of $8A24 was set. |
| <a id="app4F7E"></a>[$4F7E](calls/4F.md#s4F7E) `ClrGetKeyHook` | ctlghelp.8xk `15:56C3` | 7 | 7 | Bit 0 of $8A24 was clear afterward. The saved hook table was unchanged. |
| <a id="app4F8D"></a>[$4F8D](calls/4F.md#s4F8D) `EnableCatalog2Hook` | Norsk_v240.8xk `29:4306` | 12 | 22 | A and HL became the page and address at $9BC4. Bit 6 of $8A24 was set. |
| <a id="app4F90"></a>[$4F90](calls/4F.md#s4F90) `ClearCatalog2Hook` | por83f.8xk `15:40F9` | 3 | 6 | Bit 6 of $8A24 was clear afterward. The saved hook table was unchanged. |
| <a id="app4F93"></a>[$4F93](calls/4F.md#s4F93) `EnableLocalizeHook` | Norsk_v240.8xk `29:4316` | 15 | 28 | A and HL became the page and address at $9BCC. Bit 1 of $8A25 was set. |
| <a id="app4F96"></a>[$4F96](calls/4F.md#s4F96) `ClearLocalizeHook` | por83f.8xk `15:40F6` | 3 | 6 | Bit 1 of $8A25 was clear afterward. The saved hook table was unchanged. |
| <a id="app4F99"></a>[$4F99](calls/4F.md#s4F99) `EnableTokenHook` | Norsk_v240.8xk `29:430E` | 18 | 28 | A and HL became the page and address at $9BC8. Bit 0 of $8A25 was set. |
| <a id="app4F9C"></a>[$4F9C](calls/4F.md#s4F9C) `ClearTokenHook` | por83f.8xk `15:40FC` | 3 | 6 | Bit 0 of $8A25 was clear afterward. The saved hook table was unchanged. |
| <a id="app4FAB"></a>[$4FAB](calls/4F.md#s4FAB) `EnableHomescreenHook` | 3DEngine.8xk `15:40F4` | 15 | 15 | A and HL became the page and address at $9B8C. Bit 4 of $8A24 was set. |
| <a id="app4FAE"></a>[$4FAE](calls/4F.md#s4FAE) `DisableHomescreenHook` | NoteFlio.8xk `15:4440` | 1 | 1 | Bit 4 of $8A24 was clear afterward. The saved hook table was unchanged. |
| <a id="app4FB1"></a>[$4FB1](calls/4F.md#s4FB1) `EnableWindowHook` | graph3.8xk `15:4140` | 1 | 1 | A and HL became the page and address at $9B90. Bit 2 of $8A25 was set. |
| <a id="app4FB4"></a>[$4FB4](calls/4F.md#s4FB4) `ClearWindowHook` | NoteFlio.8xk `15:4443` | 1 | 1 | Bit 2 of $8A25 was clear afterward. The saved hook table was unchanged. |
| <a id="app4FB7"></a>[$4FB7](calls/4F.md#s4FB7) `EnableGraphHook` | graph3.8xk `15:4146` | 1 | 1 | A and HL became the page and address at $9B94. Bit 3 of $8A25 was set. |
| <a id="app4FBA"></a>[$4FBA](calls/4F.md#s4FBA) `ClearGraphHook` | NoteFlio.8xk `15:4431` | 1 | 1 | Bit 3 of $8A25 was clear afterward. The saved hook table was unchanged. |
| <a id="app4FCF"></a>[$4FCF](calls/4F.md#s4FCF) `EnableYEquHook` | graph3.8xk `15:413A` | 1 | 1 | A and HL became the page and address at $9B98. Bit 4 of $8A25 was set. |
| <a id="app4FD2"></a>[$4FD2](calls/4F.md#s4FD2) `ClearYEquHook` | NoteFlio.8xk `15:4446` | 1 | 1 | Bit 4 of $8A25 was clear afterward. The saved hook table was unchanged. |
| <a id="app4FE4"></a>[$4FE4](calls/4F.md#s4FE4) `EnableFontHook` | easydata_swedish.8xk `12:483B` | 23 | 23 | A and HL became the page and address at $9B9C. Bit 5 of $8A25 was set. |
| <a id="app4FE7"></a>[$4FE7](calls/4F.md#s4FE7) `ClrFontHook` | NoteFlio.8xk `15:4464` | 1 | 1 | Bit 5 of $8A25 was clear afterward. The saved hook table was unchanged. |
| <a id="app4FED"></a>[$4FED](calls/4F.md#s4FED) `ClearRegraphHook` | NoteFlio.8xk `15:4449` | 1 | 1 | Bit 6 of $8A25 was clear afterward. The saved hook table was unchanged. |
| <a id="app4FF6"></a>[$4FF6](calls/4F.md#s4FF6) `ClearTraceHook` | NoteFlio.8xk `15:4452` | 1 | 1 | Bit 0 of $8A26 was clear afterward. The saved hook table was unchanged. |
| <a id="app5008"></a>[$5008](calls/50.md#s5008) `PowerOff` | Calclock.8Xk `15:41B2` | 1 | 1 | The apps entered the power-off path. No local return was observed. |
| <a id="app500B"></a>[$500B](calls/50.md#s500B) `GetKeyRetOff` | Portal  .8Xk `15:7974` | 12 | 12 | The observed key in A was kDown, kEnter or kQuit. |
| <a id="app5011"></a>[$5011](calls/50.md#s5011) `FillBasePageTable` | BH83.8xk `15:44D2` | 1 | 1 | A matched the first app page on each model. This does not check every entry in the table. |
| <a id="app5026"></a>[$5026](calls/50.md#s5026) `EnableParserHook` | grammer.8xk `15:7999` | 27 | 27 | A and HL became the page and address at $9BAC. Bit 1 of $8A26 was set. |
| <a id="app5029"></a>[$5029](calls/50.md#s5029) `ClearParserHook` | sctoolpt.8xk `15:4A61` | 12 | 12 | Bit 1 of $8A26 was clear afterward. The saved hook table was unchanged. |
| <a id="app502C"></a>[$502C](calls/50.md#s502C) `EnableAppChangeHook` | graph3.8xk `15:414C` | 1 | 1 | A and HL became the page and address at $9BB0. Bit 2 of $8A26 was set. |
| <a id="app502F"></a>[$502F](calls/50.md#s502F) `ClearAppChangeHook` | NoteFlio.8xk `15:4434` | 1 | 1 | Bit 2 of $8A26 was clear afterward. The saved hook table was unchanged. |
| <a id="app5035"></a>[$5035](calls/50.md#s5035) `ClearGraphicsHook` | NoteFlio.8xk `15:444F` | 1 | 1 | Bit 7 of $8A25 was clear afterward. The saved hook table was unchanged. |
| <a id="app5041"></a>[$5041](calls/50.md#s5041) `DeleteTempPrograms` | grammer.8xk `15:79B1` | 2 | 2 | Bit 6 at $8A23 was clear and DE pointed to OP2 on return. |
| <a id="app5047"></a>[$5047](calls/50.md#s5047) `ClearCatalog1Hook` | NoteFlio.8xk `15:4455` | 1 | 1 | Bit 3 of $8A26 was clear afterward. The saved hook table was unchanged. |
| <a id="app504A"></a>[$504A](calls/50.md#s504A) `EnableHelpHook` | ctlghelp.8xk `15:40B6` | 3 | 3 | A and HL became the page and address at $9BB8. Bit 4 of $8A26 was set. |
| <a id="app5056"></a>[$5056](calls/50.md#s5056) `ReadCatalogWord` | ctlghelp.8xk `15:4104` | 1 | 1 | With Catalog Help active, BC = $09FE, A = $FE and Z was clear. The bytes visible at the catalog pointer after return were different. |
| <a id="app506B"></a>[$506B](calls/50.md#s506B) `EnablecxRedispHook` | ctlghelp.8xk `15:442B` | 1 | 1 | A and HL became the page and address at $9BBC. Bit 5 of $8A26 was set. |
| <a id="app506E"></a>[$506E](calls/50.md#s506E) `ClearcxRedispHook` | ctlghelp.8xk `15:56C9` | 2 | 2 | Bit 5 of $8A26 was clear afterward. The saved hook table was unchanged. |
| <a id="app5086"></a>[$5086](calls/50.md#s5086) `ClearMenuHook` | NoteFlio.8xk `15:4437` | 2 | 2 | Bit 6 of $8A26 was clear afterward. The saved hook table was unchanged. |
| <a id="app50D1"></a>[$50D1](calls/50.md#s50D1) `ResSilentLink` | learnchk.8xk `15:72AE` | 3 | 3 | Bit 7 of $8A26 was clear afterward. The saved hook table was unchanged. |
| <a id="app5254"></a>[$5254](ti84plus/added.md#os5254) `RegisterUSBCallback` | easydata_swedish.8xk `28:676F` | 0 | 21 | EasyData supplied page $28 and HL = $6EA7. A returned $FC with carry set on the disconnected emulator. |
| <a id="app528A"></a>[$528A](ti84plus/added.md#os528A) `EnableUSBActivityHook` | usb8x.8xk `29:4B13` | 0 | 1 | A and HL became the page and address at $9BD4. Bit 0 of $8A2A was set. |
| <a id="app530E"></a>[$530E](ti84plus/added.md#os530E) `TestUSBStatus6` | SmartPad_v21.8xk `29:408F` | 0 | 1 | SmartPad saw Z set with A and BC intact and took its exit path. |
| <a id="app5395"></a>[$5395](ti84plus/added.md#os5395) `LoadExpressionFromHL` | ctlghelp.8xk `29:5BF8` | 0 | 1 | HL pointed to a one-byte expression, abs(. Carry was clear on return. |
| <a id="app53F8"></a>[$53F8](ti84plus/added.md#os53F8) `RestoreEditorScreen` | ctlghelp.8xk `29:5BAD` | 0 | 1 | The edit buffer boundaries and cursor survived the display restore. |
| <a id="app53FB"></a>[$53FB](ti84plus/added.md#os53FB) `LoadA46` | ctlghelp.8xk `29:443D` | 0 | 1 | A returned $46. Catalog Help compares it with C immediately afterward. |
| <a id="app53FE"></a>[$53FE](ti84plus/added.md#os53FE) `RedisplayMathPrintField` | ctlghelp.8xk `29:5C03` | 0 | 1 | Catalog Help tail-transferred to the MathPrint display routine. The [editor replay](ti84plus/callers.md#capture53FE) checks the continuation. |

## Other matching bytes

The scanner checks RST $28 plus a little-endian selector and CALL $0050 plus a selector at every byte, including across Intel HEX records. It can match text, compressed bytes or operands inside another instruction. For example, the apparent $50EF in CookClik overlaps text. Exclude these rows from live call counts. The page number is relative to the app’s first page. Any prepared checks are linked separately.

| Selector | Distinct packages | Sites | First candidate | Evidence |
|---|---:|---:|---|---|
| <a id="app4021"></a>[$4021](calls/40.md#s4021) `MonForceKey` | 1 | 1 | BatLib.8xk page 0, $642B | [Unresolved](app-branches.md#gate4021) |
| <a id="app4024"></a>[$4024](calls/40.md#s4024) `SendKPress` | 1 | 3 | graph3.8xk page 0, $4167 | [Executed](app-routes.md#route4024) |
| <a id="app4030"></a>[$4030](calls/40.md#s4030) `NewContext` | 16 | 17 | startup.8xk page 0, $71DF | [Executed](app-routes.md#route4030) |
| <a id="app4033"></a>[$4033](calls/40.md#s4033) `NewContext0` | 4 | 8 | graph3.8xk page 0, $4163 | [Executed](app-routes.md#route4033) |
| <a id="app4036"></a>[$4036](calls/40.md#s4036) `PPutAwayPrompt` | 4 | 4 | graph3.8xk page 0, $473F | [App dispatch](app-branches.md#gate4036) |
| <a id="app4039"></a>[$4039](calls/40.md#s4039) `PPutAway` | 16 | 16 | sctoolpt.8xk page 1, $47B7 | [App dispatch](app-branches.md#gate4039) |
| <a id="app403F"></a>[$403F](calls/40.md#s403F) `SizeWind` | 1 | 1 | ab5.8xk page 4, $49FD | [Unresolved](app-branches.md#gate403F) |
| <a id="app4045"></a>[$4045](calls/40.md#s4045) `callMain` | 1 | 4 | CalcUtil.8xk page 0, $6AE6 | [Branch path](app-branches.md#gate4045) |
| <a id="app4051"></a>[$4051](calls/40.md#s4051) `LCD_BUSY` | 10 | 37 | Nspire8x.8xk page 0, $40D6 | [Branch path](app-branches.md#gate4051) |
| <a id="app41E0"></a>[$41E0](calls/41.md#s41E0) `SHR16` | 1 | 1 | timespan.8xk page 0, $5CAD | [Branch path](app-branches.md#gate41E0) |
| <a id="app41F5"></a>[$41F5](calls/41.md#s41F5) `ADDPROP` | 1 | 1 | a_cbl.8xk page 0, $451F | [Branch path](app-branches.md#gate41F5) |
| <a id="app4261"></a>[$4261](calls/42.md#s4261) `FDiv100` | 1 | 1 | PlySmlt2.8xk page 1, $5C00 | [Solver control](app-solver.md#solver4261) |
| <a id="app426A"></a>[$426A](calls/42.md#s426A) `IncO1Exp` | 22 | 106 | easydata_swedish.8xk page 1, $6756 | [Branch path](app-branches.md#gate426A) |
| <a id="app4282"></a>[$4282](calls/42.md#s4282) `RegEqName` | 1 | 1 | MtSQTrue.8xk page 4, $67E3 | [Unresolved](app-branches.md#gate4282) |
| <a id="app4297"></a>[$4297](calls/42.md#s4297) `MarkTempDirty` | 1 | 1 | PlySmlt2.8xk page 1, $41C6 | [Solver control](app-solver.md#solver4297) |
| <a id="app429D"></a>[$429D](calls/42.md#s429D) `OP1EXPMinusE` | 1 | 1 | PlySmlt2.8xk page 1, $46D3 | [Executed](app-routes.md#route429D) |
| <a id="app42A0"></a>[$42A0](calls/42.md#s42A0) `CHKERRBREAK` | 2 | 6 | PlySmlt2.8xk page 1, $4B27 | [Executed](app-routes.md#route42A0) |
| <a id="app42B2"></a>[$42B2](calls/42.md#s42B2) `LCDSetYAutoInc` | 2 | 2 | Nspire8x.8xk page 0, $40C6 | [Branch path](app-branches.md#gate42B2) |
| <a id="app42B5"></a>[$42B5](calls/42.md#s42B5) `LCDSetXAutoInc` | 2 | 2 | Nspire8x.8xk page 0, $415D | [Branch path](app-branches.md#gate42B5) |
| <a id="app42D6"></a>[$42D6](calls/42.md#s42D6) `FINDSYM_GET_SIZE` | 1 | 1 | learnchk.8xk page 1, $412E | [Unresolved](app-branches.md#gate42D6) |
| <a id="app42EE"></a>[$42EE](calls/42.md#s42EE) `FINDPROGSYM` | 2 | 6 | startup.8xk page 0, $5583 | [Branch path](app-branches.md#gate42EE) |
| <a id="app4318"></a>[$4318](calls/43.md#s4318) `CreateTempCList` | 2 | 2 | PlySmlt2.8xk page 1, $4298 | [Executed](app-routes.md#route4318) |
| <a id="app431E"></a>[$431E](calls/43.md#s431E) `CreateTempRMat` | 3 | 6 | PlySmlt2.8xk page 0, $6B46 | [Executed](app-routes.md#route431E) |
| <a id="app4324"></a>[$4324](calls/43.md#s4324) `CreateTempString` | 6 | 9 | PlySmlt2.8xk page 1, $42A3 | [Executed](app-routes.md#route4324) |
| <a id="app434E"></a>[$434E](calls/43.md#s434E) `GET_FORM_NUM` | 1 | 1 | datamin2.8xk page 2, $4EBC | [Data likely](app-branches.md#gate434E) |
| <a id="app435D"></a>[$435D](calls/43.md#s435D) `DELVAR3C` | 1 | 1 | Axio    .8Xk page 0, $7E9C | [Data likely](app-branches.md#gate435D) |
| <a id="app4363"></a>[$4363](calls/43.md#s4363) `IsFixedName` | 11 | 11 | Axio    .8Xk page 0, $6A7D | [Branch path](app-branches.md#gate4363) |
| <a id="app4399"></a>[$4399](calls/43.md#s4399) `FPOPREAL` | 2 | 3 | PlySmlt2.8xk page 1, $5C46 | [Solver control](app-solver.md#solver4399) |
| <a id="app4405"></a>[$4405](calls/44.md#s4405) `CPYCTO1FPS3` | 1 | 1 | PlySmlt2.8xk page 1, $5962 | [Solver control](app-solver.md#solver4405) |
| <a id="app44E9"></a>[$44E9](calls/44.md#s44E9) `isInSet` | 1 | 1 | ourworld.8xk page 3, $663C | [Unresolved](app-branches.md#gate44E9) |
| <a id="app44F2"></a>[$44F2](calls/44.md#s44F2) `OffPageJump` | 3 | 5 | noshell.8xk page 0, $4718 | [Branch path](app-branches.md#gate44F2) |
| <a id="app44F8"></a>[$44F8](calls/44.md#s44F8) `sFAIL` | 1 | 1 | learnchk.8xk page 1, $4630 | [Unresolved](app-branches.md#gate44F8) |
| <a id="app44FE"></a>[$44FE](calls/44.md#s44FE) `sOK` | 1 | 1 | a_cbl.8xk page 0, $446E | [Branch path](app-branches.md#gate44FE) |
| <a id="app4522"></a>[$4522](calls/45.md#s4522) `WPutSEOL` | 2 | 3 | graph3.8xk page 0, $4E12 | [Executed](app-routes.md#route4522) |
| <a id="app452B"></a>[$452B](calls/45.md#s452B) `setNumWindow` | 3 | 4 | graph3.8xk page 0, $4D7E | [Executed](app-routes.md#route452B) |
| <a id="app4534"></a>[$4534](calls/45.md#s4534) `scrollUp` | 3 | 3 | omnicalc.8xk page 0, $770C | [Branch path](app-branches.md#gate4534) |
| <a id="app4555"></a>[$4555](calls/45.md#s4555) `EraseEOW` | 9 | 14 | omnicalc.8xk page 0, $5EE4 | [Executed](app-routes.md#route4555) |
| <a id="app457F"></a>[$457F](calls/45.md#s457F) `rstrCurRow` | 1 | 1 | a_cbl.8xk page 0, $437B | [Unresolved](app-branches.md#gate457F) |
| <a id="app459D"></a>[$459D](calls/45.md#s459D) `PUTBPATBUF` | 2 | 2 | zstart 1.3.013_83.8xk page 0, $7328 | [Branch path](app-branches.md#gate459D) |
| <a id="app45A9"></a>[$45A9](calls/45.md#s45A9) `fdispEOL` | 1 | 2 | molweight.8xk page 0, $4C48 | [App dispatch](app-branches.md#gate45A9) |
| <a id="app45CD"></a>[$45CD](calls/45.md#s45CD) `PullDownChk` | 3 | 10 | PlySmlt2.8xk page 0, $5BD2 | [App dispatch](app-branches.md#gate45CD) |
| <a id="app45DF"></a>[$45DF](calls/45.md#s45DF) `MenCatRet` | 2 | 2 | Omnicalc.8xk page 0, $64BB | [App dispatch](app-branches.md#gate45DF) |
| <a id="app45E2"></a>[$45E2](calls/45.md#s45E2) `ClassifyMenuKey` | 2 | 2 | Weather.8xk page 0, $737D | [Branch path](app-branches.md#gate45E2) |
| <a id="app461B"></a>[$461B](calls/46.md#s461B) `PUTTOMA1` | 1 | 3 | PlySmlt2.8xk page 1, $4004 | [Executed](app-routes.md#route461B) |
| <a id="app4630"></a>[$4630](calls/46.md#s4630) `GETL1TOOP1` | 1 | 1 | PlySmlt2.8xk page 1, $4072 | [Executed](app-routes.md#route4630) |
| <a id="app4633"></a>[$4633](calls/46.md#s4633) `GETL1TOP1A` | 1 | 4 | PlySmlt2.8xk page 1, $4063 | [Executed](app-routes.md#route4633) |
| <a id="app4639"></a>[$4639](calls/46.md#s4639) `GETL1TOOP2` | 1 | 1 | PlySmlt2.8xk page 1, $41DF | [Unresolved](app-branches.md#gate4639) |
| <a id="app463C"></a>[$463C](calls/46.md#s463C) `GETL1TOP2A` | 1 | 2 | PlySmlt2.8xk page 1, $40CA | [Executed](app-routes.md#route463C) |
| <a id="app463F"></a>[$463F](calls/46.md#s463F) `GETL2TOP1A` | 1 | 1 | PlySmlt2.8xk page 1, $41AE | [Solver control](app-solver.md#solver463F) |
| <a id="app4642"></a>[$4642](calls/46.md#s4642) `PUTTOLA1` | 1 | 2 | PlySmlt2.8xk page 1, $40D3 | [Executed](app-routes.md#route4642) |
| <a id="app466C"></a>[$466C](calls/46.md#s466C) `SETMAT1` | 1 | 1 | PlySmlt2.8xk page 1, $4266 | [Executed](app-routes.md#route466C) |
| <a id="app466F"></a>[$466F](calls/46.md#s466F) `CREATETLIST` | 1 | 2 | PlySmlt2.8xk page 1, $4093 | [Executed](app-routes.md#route466F) |
| <a id="app4681"></a>[$4681](calls/46.md#s4681) `CPYTO2ES1` | 1 | 4 | PlySmlt2.8xk page 1, $4DCA | [Executed](app-routes.md#route4681) |
| <a id="app4687"></a>[$4687](calls/46.md#s4687) `CPYTO1ES1` | 1 | 6 | PlySmlt2.8xk page 1, $4CE9 | [Executed](app-routes.md#route4687) |
| <a id="app468D"></a>[$468D](calls/46.md#s468D) `CPYTO3ES2` | 1 | 1 | PlySmlt2.8xk page 1, $572D | [Solver control](app-solver.md#solver468D) |
| <a id="app4690"></a>[$4690](calls/46.md#s4690) `CPYTO2ES2` | 1 | 6 | PlySmlt2.8xk page 1, $4CCF | [Executed](app-routes.md#route4690) |
| <a id="app4693"></a>[$4693](calls/46.md#s4693) `CPYTO1ES2` | 1 | 7 | PlySmlt2.8xk page 1, $4C79 | [Executed](app-routes.md#route4693) |
| <a id="app4696"></a>[$4696](calls/46.md#s4696) `CPYTO2ES3` | 1 | 14 | PlySmlt2.8xk page 1, $4C14 | [Executed](app-routes.md#route4696) |
| <a id="app4699"></a>[$4699](calls/46.md#s4699) `CPYTO1ES3` | 1 | 7 | PlySmlt2.8xk page 1, $4ED1 | [Executed](app-routes.md#route4699) |
| <a id="app469C"></a>[$469C](calls/46.md#s469C) `CPYTO3ES4` | 1 | 2 | PlySmlt2.8xk page 1, $5632 | [Solver control](app-solver.md#solver469C) |
| <a id="app46A2"></a>[$46A2](calls/46.md#s46A2) `CPYTO2ES4` | 1 | 5 | PlySmlt2.8xk page 1, $4C08 | [Executed](app-routes.md#route46A2) |
| <a id="app46A5"></a>[$46A5](calls/46.md#s46A5) `CPYTO1ES4` | 1 | 2 | PlySmlt2.8xk page 1, $503C | [Solver control](app-solver.md#solver46A5) |
| <a id="app46A8"></a>[$46A8](calls/46.md#s46A8) `CPYTO2ES5` | 1 | 10 | PlySmlt2.8xk page 1, $4BBC | [Executed](app-routes.md#route46A8) |
| <a id="app46AB"></a>[$46AB](calls/46.md#s46AB) `CPYTO1ES5` | 1 | 8 | PlySmlt2.8xk page 1, $4C11 | [Executed](app-routes.md#route46AB) |
| <a id="app46B1"></a>[$46B1](calls/46.md#s46B1) `CPYTO2EST` | 1 | 7 | PlySmlt2.8xk page 1, $4C26 | [Executed](app-routes.md#route46B1) |
| <a id="app46B4"></a>[$46B4](calls/46.md#s46B4) `CPYTO1EST` | 1 | 5 | PlySmlt2.8xk page 1, $4CF2 | [Executed](app-routes.md#route46B4) |
| <a id="app46B7"></a>[$46B7](calls/46.md#s46B7) `CPYTO2ES6` | 1 | 5 | PlySmlt2.8xk page 1, $4C3B | [Executed](app-routes.md#route46B7) |
| <a id="app46BA"></a>[$46BA](calls/46.md#s46BA) `CPYTO1ES6` | 1 | 5 | PlySmlt2.8xk page 1, $506D | [Executed](app-routes.md#route46BA) |
| <a id="app46BD"></a>[$46BD](calls/46.md#s46BD) `CPYTO2ES7` | 1 | 2 | PlySmlt2.8xk page 1, $4EED | [Executed](app-routes.md#route46BD) |
| <a id="app46C0"></a>[$46C0](calls/46.md#s46C0) `CPYTO1ES7` | 1 | 2 | PlySmlt2.8xk page 1, $53CA | [Solver control](app-solver.md#solver46C0) |
| <a id="app46C3"></a>[$46C3](calls/46.md#s46C3) `CPYTO2ES8` | 1 | 2 | PlySmlt2.8xk page 1, $5264 | [Solver control](app-solver.md#solver46C3) |
| <a id="app46C6"></a>[$46C6](calls/46.md#s46C6) `CPYTO1ES8` | 1 | 6 | PlySmlt2.8xk page 1, $4B4A | [Executed](app-routes.md#route46C6) |
| <a id="app46CC"></a>[$46CC](calls/46.md#s46CC) `CPYTO2ES9` | 1 | 2 | PlySmlt2.8xk page 1, $52B9 | [Solver control](app-solver.md#solver46CC) |
| <a id="app46CF"></a>[$46CF](calls/46.md#s46CF) `CPYTO2ES10` | 1 | 1 | PlySmlt2.8xk page 1, $5A30 | [Solver control](app-solver.md#solver46CF) |
| <a id="app46D2"></a>[$46D2](calls/46.md#s46D2) `CPYTO1ES10` | 1 | 3 | PlySmlt2.8xk page 1, $5270 | [Solver control](app-solver.md#solver46D2) |
| <a id="app46D5"></a>[$46D5](calls/46.md#s46D5) `CPYTO2ES11` | 1 | 2 | PlySmlt2.8xk page 1, $51D6 | [Solver control](app-solver.md#solver46D5) |
| <a id="app46D8"></a>[$46D8](calls/46.md#s46D8) `CPYTO1ES11` | 1 | 3 | PlySmlt2.8xk page 1, $51F3 | [Solver control](app-solver.md#solver46D8) |
| <a id="app46DB"></a>[$46DB](calls/46.md#s46DB) `CPYTO2ES12` | 1 | 3 | PlySmlt2.8xk page 1, $51E0 | [Solver control](app-solver.md#solver46DB) |
| <a id="app46DE"></a>[$46DE](calls/46.md#s46DE) `CPYTO1ES12` | 1 | 2 | PlySmlt2.8xk page 1, $5298 | [Solver control](app-solver.md#solver46DE) |
| <a id="app46E1"></a>[$46E1](calls/46.md#s46E1) `CPYTO2ES13` | 1 | 3 | PlySmlt2.8xk page 1, $4F6D | [Solver control](app-solver.md#solver46E1) |
| <a id="app46F9"></a>[$46F9](calls/46.md#s46F9) `CPYO1TOEST` | 2 | 9 | PlySmlt2.8xk page 1, $4C1A | [Executed](app-routes.md#route46F9) |
| <a id="app46FC"></a>[$46FC](calls/46.md#s46FC) `CPYO1TOES1` | 1 | 10 | PlySmlt2.8xk page 1, $4CC6 | [Executed](app-routes.md#route46FC) |
| <a id="app4705"></a>[$4705](calls/47.md#s4705) `CPYO1TOES2` | 1 | 6 | PlySmlt2.8xk page 1, $4C32 | [Executed](app-routes.md#route4705) |
| <a id="app4708"></a>[$4708](calls/47.md#s4708) `CPYO2TOES2` | 1 | 1 | PlySmlt2.8xk page 1, $5142 | [Solver control](app-solver.md#solver4708) |
| <a id="app470B"></a>[$470B](calls/47.md#s470B) `CPYO1TOES3` | 1 | 9 | PlySmlt2.8xk page 1, $4C05 | [Executed](app-routes.md#route470B) |
| <a id="app470E"></a>[$470E](calls/47.md#s470E) `CopyOP1ToES4` | 1 | 5 | PlySmlt2.8xk page 1, $4BF1 | [Executed](app-routes.md#route470E) |
| <a id="app4711"></a>[$4711](calls/47.md#s4711) `CPYO1TOES5` | 1 | 6 | PlySmlt2.8xk page 1, $4BEE | [Executed](app-routes.md#route4711) |
| <a id="app4714"></a>[$4714](calls/47.md#s4714) `CPYO1TOES6` | 1 | 4 | PlySmlt2.8xk page 1, $4B88 | [Executed](app-routes.md#route4714) |
| <a id="app4717"></a>[$4717](calls/47.md#s4717) `CPYO1TOES7` | 1 | 5 | PlySmlt2.8xk page 1, $4BAA | [Executed](app-routes.md#route4717) |
| <a id="app472C"></a>[$472C](calls/47.md#s472C) `CPYO1TOES8` | 1 | 1 | PlySmlt2.8xk page 1, $5816 | [Solver control](app-solver.md#solver472C) |
| <a id="app472F"></a>[$472F](calls/47.md#s472F) `CPYO1TOES9` | 1 | 1 | PlySmlt2.8xk page 1, $5232 | [Solver control](app-solver.md#solver472F) |
| <a id="app4732"></a>[$4732](calls/47.md#s4732) `CPYO1TOES10` | 1 | 5 | PlySmlt2.8xk page 1, $5245 | [Solver control](app-solver.md#solver4732) |
| <a id="app4735"></a>[$4735](calls/47.md#s4735) `CPYO1TOES11` | 1 | 2 | PlySmlt2.8xk page 1, $51BE | [Solver control](app-solver.md#solver4735) |
| <a id="app4738"></a>[$4738](calls/47.md#s4738) `CPYO1TOES12` | 1 | 1 | PlySmlt2.8xk page 1, $51C8 | [Solver control](app-solver.md#solver4738) |
| <a id="app473B"></a>[$473B](calls/47.md#s473B) `CPYO1TOES13` | 1 | 1 | PlySmlt2.8xk page 1, $53A5 | [Solver control](app-solver.md#solver473B) |
| <a id="app474A"></a>[$474A](calls/47.md#s474A) `setTitlE` | 2 | 26 | datamin1.8xk page 0, $5B17 | [Operand](app-branches.md#gate474A) |
| <a id="app4750"></a>[$4750](calls/47.md#s4750) `RecallEd` | 2 | 4 | datamin1.8xk page 1, $661C | [Branch path](app-branches.md#gate4750) |
| <a id="app4753"></a>[$4753](calls/47.md#s4753) `createNumEditBuf` | 1 | 1 | a_cbl.8xk page 0, $42D4 | [Branch path](app-branches.md#gate4753) |
| <a id="app4759"></a>[$4759](calls/47.md#s4759) `CallCommon` | 1 | 2 | a_cbl.8xk page 0, $4306 | [Unresolved](app-branches.md#gate4759) |
| <a id="app4762"></a>[$4762](calls/47.md#s4762) `fDel` | 1 | 1 | a_cbl.8xk page 0, $4338 | [Unresolved](app-branches.md#gate4762) |
| <a id="app4765"></a>[$4765](calls/47.md#s4765) `fClear` | 1 | 1 | ctlghelp.8xk page 0, $5C2D | [Branch path](app-branches.md#gate4765) |
| <a id="app4780"></a>[$4780](calls/47.md#s4780) `numError02` | 5 | 5 | cabrijr200.8xk page 2, $433F | [Branch path](app-branches.md#gate4780) |
| <a id="app4807"></a>[$4807](calls/48.md#s4807) `TraceOff` | 1 | 1 | a_cbl.8xk page 0, $539C | [Branch path](app-branches.md#gate4807) |
| <a id="app4810"></a>[$4810](calls/48.md#s4810) `GRDECODA` | 1 | 2 | a_cbl.8xk page 0, $533D | [Branch path](app-branches.md#gate4810) |
| <a id="app4816"></a>[$4816](calls/48.md#s4816) `COORDISP` | 1 | 1 | graph3.8xk page 0, $67C6 | [Executed](app-routes.md#route4816) |
| <a id="app4831"></a>[$4831](calls/48.md#s4831) `GRReset` | 1 | 1 | Reuben3.8xk page 0, $75D5 | [Unresolved](app-branches.md#gate4831) |
| <a id="app489A"></a>[$489A](calls/48.md#s489A) `Ceiling` | 1 | 2 | graph3.8xk page 0, $5FCC | [Executed](app-routes.md#route489A) |
| <a id="app48CD"></a>[$48CD](calls/48.md#s48CD) `dspmattable` | 1 | 1 | Swords2.8Xk page 0, $489A | [Operand](app-branches.md#gate48CD) |
| <a id="app48D6"></a>[$48D6](calls/48.md#s48D6) `parseEditBuf` | 1 | 1 | a_cbl.8xk page 0, $4340 | [Unresolved](app-branches.md#gate48D6) |
| <a id="app4906"></a>[$4906](calls/49.md#s4906) `BufRight` | 6 | 8 | PlySmlt2.8xk page 0, $54B7 | [Executed](app-routes.md#route4906) |
| <a id="app4909"></a>[$4909](calls/49.md#s4909) `bufInsert` | 4 | 8 | PlySmlt2.8xk page 0, $54DC | [Executed](app-routes.md#route4909) |
| <a id="app490F"></a>[$490F](calls/49.md#s490F) `BufReplace` | 3 | 5 | PlySmlt2.8xk page 0, $54E8 | [Executed](app-routes.md#route490F) |
| <a id="app4912"></a>[$4912](calls/49.md#s4912) `BufDelete` | 6 | 9 | PlySmlt2.8xk page 0, $5644 | [Executed](app-routes.md#route4912) |
| <a id="app491E"></a>[$491E](calls/49.md#s491E) `BUFPEEK3` | 1 | 2 | learnchk.8xk page 0, $4CD4 | [Branch path](app-branches.md#gate491E) |
| <a id="app4933"></a>[$4933](calls/49.md#s4933) `IsAtBtm` | 4 | 4 | molweight.8xk page 0, $4E66 | [App dispatch](app-branches.md#gate4933) |
| <a id="app4936"></a>[$4936](calls/49.md#s4936) `BufClear` | 6 | 8 | graph3.8xk page 0, $4C94 | [Executed](app-routes.md#route4936) |
| <a id="app4939"></a>[$4939](calls/49.md#s4939) `JcursorFirst` | 1 | 1 | graph3.8xk page 0, $4C78 | [Executed](app-routes.md#route4939) |
| <a id="app493F"></a>[$493F](calls/49.md#s493F) `CursorLeft` | 7 | 12 | omnicalc.8xk page 0, $6DFA | [Executed](app-routes.md#route493F) |
| <a id="app4942"></a>[$4942](calls/49.md#s4942) `cursorRight` | 7 | 11 | omnicalc.8xk page 0, $784D | [Executed](app-routes.md#route4942) |
| <a id="app4945"></a>[$4945](calls/49.md#s4945) `cursorUp` | 3 | 3 | molweight.8xk page 0, $4E6F | [Executed](app-routes.md#route4945) |
| <a id="app494B"></a>[$494B](calls/49.md#s494B) `cursorToOffset` | 2 | 2 | datamin1.8xk page 2, $65C4 | [Branch path](app-branches.md#gate494B) |
| <a id="app495A"></a>[$495A](calls/49.md#s495A) `DispHead` | 2 | 2 | molweight.8xk page 0, $4E27 | [App dispatch](app-branches.md#gate495A) |
| <a id="app4963"></a>[$4963](calls/49.md#s4963) `setupEditCmd` | 2 | 4 | zstart 1.3.013_83.8xk page 0, $4E62 | [App dispatch](app-branches.md#gate4963) |
| <a id="app496F"></a>[$496F](calls/49.md#s496F) `GetPrevTok` | 2 | 2 | PlySmlt2.8xk page 0, $5593 | [Executed](app-routes.md#route496F) |
| <a id="app497E"></a>[$497E](calls/49.md#s497E) `FormDisp` | 1 | 1 | units.8xk page 0, $56AA | [Unresolved](app-branches.md#gate497E) |
| <a id="app4993"></a>[$4993](calls/49.md#s4993) `formERealTOK` | 8 | 29 | sctoolpt.8xk page 0, $5DC6 | [Executed](app-routes.md#route4993) |
| <a id="app49A5"></a>[$49A5](calls/49.md#s49A5) `OP1toEdit` | 2 | 3 | graph3.8xk page 0, $4B6B | [Executed](app-routes.md#route49A5) |
| <a id="app49BD"></a>[$49BD](calls/49.md#s49BD) `DisplstName` | 1 | 1 | ab5.8xk page 2, $54EC | [Unresolved](app-branches.md#gate49BD) |
| <a id="app49C3"></a>[$49C3](calls/49.md#s49C3) `EditEqu` | 1 | 2 | graph3.8xk page 0, $4C91 | [Executed](app-routes.md#route49C3) |
| <a id="app49C9"></a>[$49C9](calls/49.md#s49C9) `AutoSelect` | 1 | 1 | ctlghelp.8xk page 0, $5C44 | [Executed](app-routes.md#route49C9) |
| <a id="app49CC"></a>[$49CC](calls/49.md#s49CC) `DISPYEOS` | 1 | 1 | graph3.8xk page 0, $4CA3 | [Executed](app-routes.md#route49CC) |
| <a id="app49DE"></a>[$49DE](calls/49.md#s49DE) `DispErrorScreen` | 4 | 4 | ctlghelp.8xk page 0, $565F | [Branch path](app-branches.md#gate49DE) |
| <a id="app49E1"></a>[$49E1](calls/49.md#s49E1) `POPCX` | 1 | 1 | graph3.8xk page 0, $46F4 | [Unresolved](app-branches.md#gate49E1) |
| <a id="app4A02"></a>[$4A02](calls/4A.md#s4A02) `ConvKeyToTok` | 1 | 1 | Grammer.8xk page 0, $4741 | [Unresolved](app-branches.md#gate4A02) |
| <a id="app4A0E"></a>[$4A0E](calls/4A.md#s4A0E) `SendSkipExitPacket` | 2 | 2 | datamin1.8xk page 0, $5CAF | [Branch path](app-branches.md#gate4A0E) |
| <a id="app4A1A"></a>[$4A1A](calls/4A.md#s4A1A) `keyscnlnk` | 4 | 4 | cabrijr200.8xk page 1, $46CE | [Link peer](app-solver.md#solver4A1A) |
| <a id="app4A65"></a>[$4A65](calls/4A.md#s4A65) `ZIfRclHandler` | 2 | 2 | Omnicalc.8xk page 0, $62A2 | [App dispatch](app-branches.md#gate4A65) |
| <a id="app4A7D"></a>[$4A7D](calls/4A.md#s4A7D) `CatalogChk` | 2 | 2 | zstart 1.3.013_83.8xk page 0, $62FA | [App dispatch](app-branches.md#gate4A7D) |
| <a id="app4A80"></a>[$4A80](calls/4A.md#s4A80) `QUAD` | 1 | 1 | rage.8xk page 1, $7F8B | [Unresolved](app-branches.md#gate4A80) |
| <a id="app4B5B"></a>[$4B5B](calls/4B.md#s4B5B) `PUSH2BOPER` | 1 | 2 | mimas.8xk page 0, $5E78 | [Unresolved](app-branches.md#gate4B5B) |
| <a id="app4B82"></a>[$4B82](calls/4B.md#s4B82) `ResetStacks` | 4 | 6 | startup.8xk page 0, $71D2 | [App dispatch](app-branches.md#gate4B82) |
| <a id="app4BA0"></a>[$4BA0](calls/4B.md#s4BA0) `LogGamma` | 3 | 3 | omnicalc.8xk page 0, $54E3 | [Unresolved](app-branches.md#gate4BA0) |
| <a id="app4C1B"></a>[$4C1B](calls/4C.md#s4C1B) `ForceDialogKeypress` | 1 | 1 | a_cbl.8xk page 0, $54E4 | [Executed](app-routes.md#route4C1B) |
| <a id="app4C21"></a>[$4C21](calls/4C.md#s4C21) `StartDialog_Override` | 1 | 2 | a_cbl.8xk page 0, $51E2 | [Executed](app-routes.md#route4C21) |
| <a id="app4C3C"></a>[$4C3C](calls/4C.md#s4C3C) `ExecuteNewPrgm` | 1 | 1 | a_cbl.8xk page 0, $50A2 | [Executed](app-routes.md#route4C3C) |
| <a id="app4C45"></a>[$4C45](calls/4C.md#s4C45) `GetCurrentPageSub` | 1 | 1 | chihelp.8xk page 1, $4015 | [Executed](app-routes.md#route4C45) |
| <a id="app4C51"></a>[$4C51](calls/4C.md#s4C51) `ExecuteApp` | 8 | 14 | omnicalc.8xk page 0, $61EA | [App dispatch](app-branches.md#gate4C51) |
| <a id="app4C5D"></a>[$4C5D](calls/4C.md#s4C5D) `MatchDialogByte` | 1 | 1 | a_cbl.8xk page 0, $54CB | [Executed](app-routes.md#route4C5D) |
| <a id="app4C6C"></a>[$4C6C](calls/4C.md#s4C6C) `cxRedisp` | 2 | 2 | a_cbl.8xk page 0, $40E9 | [Branch path](app-branches.md#gate4C6C) |
| <a id="app4C9C"></a>[$4C9C](calls/4C.md#s4C9C) `HandleLinkActivity` | 1 | 1 | SmartPad_v21.8xk page 0, $4117 | [Branch path](app-branches.md#gate4C9C) |
| <a id="app4CA2"></a>[$4CA2](calls/4C.md#s4CA2) `ReleaseSedit` | 24 | 54 | easydata_swedish.8xk page 0, $4389 | [Executed](app-routes.md#route4CA2) |
| <a id="app4CA5"></a>[$4CA5](calls/4C.md#s4CA5) `initsmalleditline` | 24 | 26 | easydata_swedish.8xk page 0, $47E8 | [Branch path](app-branches.md#gate4CA5) |
| <a id="app4CAE"></a>[$4CAE](calls/4C.md#s4CAE) `SGetTokString` | 1 | 2 | learnchk.8xk page 0, $4CDA | [Branch path](app-branches.md#gate4CAE) |
| <a id="app4CBA"></a>[$4CBA](calls/4C.md#s4CBA) `RestoreEditorDisplay` | 30 | 30 | easydata_swedish.8xk page 0, $485F | [Pointer table](app-branches.md#gate4CBA) |
| <a id="app4CC0"></a>[$4CC0](calls/4C.md#s4CC0) `RestoreEditorFrame` | 21 | 21 | easydata_swedish.8xk page 0, $4855 | [Stub sequence](app-branches.md#gate4CC0) |
| <a id="app4CC3"></a>[$4CC3](calls/4C.md#s4CC3) `SaveEditorDisplay` | 30 | 30 | easydata_swedish.8xk page 0, $485A | [Pointer table](app-branches.md#gate4CC3) |
| <a id="app4CC6"></a>[$4CC6](calls/4C.md#s4CC6) `EnterSmallEditor` | 30 | 30 | easydata_swedish.8xk page 0, $4864 | [Pointer table](app-branches.md#gate4CC6) |
| <a id="app4CCC"></a>[$4CCC](calls/4C.md#s4CCC) `RenderEditorTail` | 1 | 1 | learnchk.8xk page 1, $424F | [Branch path](app-branches.md#gate4CCC) |
| <a id="app4CDB"></a>[$4CDB](calls/4C.md#s4CDB) `initsmalleditBox` | 1 | 1 | learnchk.8xk page 1, $418B | [Indexed displacement](app-branches.md#gate4CDB) |
| <a id="app4CEA"></a>[$4CEA](calls/4C.md#s4CEA) `InitializeEquationEditor` | 1 | 1 | learnchk.8xk page 1, $475C | [Unresolved](app-branches.md#gate4CEA) |
| <a id="app4D05"></a>[$4D05](calls/4D.md#s4D05) `RedrawFollowingText` | 1 | 1 | learnchk.8xk page 1, $424A | [Branch path](app-branches.md#gate4D05) |
| <a id="app4D0E"></a>[$4D0E](calls/4D.md#s4D0E) `WalkCountedField` | 1 | 2 | Elimination.8xk page 8, $66A7 | [Unresolved](app-branches.md#gate4D0E) |
| <a id="app4D26"></a>[$4D26](calls/4D.md#s4D26) `AppScreenUpDown` | 2 | 2 | learnchk.8xk page 0, $5882 | [Indexed displacement](app-branches.md#gate4D26) |
| <a id="app4D29"></a>[$4D29](calls/4D.md#s4D29) `AppScreenUpDown1` | 8 | 24 | sctoolpt.8xk page 0, $42DE | [App dispatch](app-branches.md#gate4D29) |
| <a id="app4D2C"></a>[$4D2C](calls/4D.md#s4D2C) `CheckEditorRestore` | 30 | 30 | easydata_swedish.8xk page 0, $4869 | [Pointer table](app-branches.md#gate4D2C) |
| <a id="app4D32"></a>[$4D32](calls/4D.md#s4D32) `initsmalleditlineop1` | 21 | 21 | easydata_swedish.8xk page 0, $47DA | [Branch path](app-branches.md#gate4D32) |
| <a id="app4D3B"></a>[$4D3B](calls/4D.md#s4D3B) `ResetAndQueueEditorText` | 1 | 1 | learnchk.8xk page 1, $40DF | [Unresolved](app-branches.md#gate4D3B) |
| <a id="app4D3E"></a>[$4D3E](calls/4D.md#s4D3E) `StartDialogWithIndex` | 1 | 1 | 3DEngine.8xk page 0, $526B | [Unresolved](app-branches.md#gate4D3E) |
| <a id="app4D47"></a>[$4D47](calls/4D.md#s4D47) `AppStartMouse` | 1 | 1 | calcsys.8xk page 0, $490C | [Unresolved](app-branches.md#gate4D47) |
| <a id="app4D4A"></a>[$4D4A](calls/4D.md#s4D4A) `PrepareThenWaitForKey` | 1 | 1 | Reuben3.8xk page 2, $4C8F | [Unresolved](app-branches.md#gate4D4A) |
| <a id="app4D65"></a>[$4D65](calls/4D.md#s4D65) `AppUpdateMouse` | 1 | 1 | calcsys.8xk page 0, $490F | [Unresolved](app-branches.md#gate4D65) |
| <a id="app4D6B"></a>[$4D6B](calls/4D.md#s4D6B) `RestoreTextState` | 2 | 2 | ctlghelp.8xk page 0, $421E | [Branch path](app-branches.md#gate4D6B) |
| <a id="app4DCB"></a>[$4DCB](calls/4D.md#s4DCB) `DeleteApp` | 1 | 1 | Axe.8xk page 0, $747B | [Branch path](app-branches.md#gate4DCB) |
| <a id="app4DEF"></a>[$4DEF](calls/4D.md#s4DEF) `InvokeCellOverride` | 1 | 1 | ourworld.8xk page 3, $4694 | [Unresolved](app-branches.md#gate4DEF) |
| <a id="app4DFE"></a>[$4DFE](calls/4D.md#s4DFE) `BlinkCell` | 1 | 1 | theone.8xk page 6, $599F | [Unresolved](app-branches.md#gate4DFE) |
| <a id="app4E07"></a>[$4E07](calls/4E.md#s4E07) `BlinkCellToOn` | 22 | 22 | Norsk_v240.8xk page 0, $6316 | [Executed](app-routes.md#route4E07) |
| <a id="app4E13"></a>[$4E13](calls/4E.md#s4E13) `BlinkCellToOffNoLookUp` | 1 | 1 | ab5.8xk page 5, $76A8 | [Unresolved](app-branches.md#gate4E13) |
| <a id="app4E25"></a>[$4E25](calls/4E.md#s4E25) `ResolveCellNeighbor` | 22 | 22 | Norsk_v240.8xk page 0, $6387 | [Executed](app-routes.md#route4E25) |
| <a id="app4E28"></a>[$4E28](calls/4E.md#s4E28) `CellkHandle` | 22 | 22 | Norsk_v240.8xk page 0, $639A | [Executed](app-routes.md#route4E28) |
| <a id="app4E31"></a>[$4E31](calls/4E.md#s4E31) `ReadTableHeaderOrRecord` | 22 | 22 | Norsk_v240.8xk page 0, $6279 | [Executed](app-routes.md#route4E31) |
| <a id="app4E34"></a>[$4E34](calls/4E.md#s4E34) `DrawCellsDescending` | 22 | 22 | Norsk_v240.8xk page 0, $6280 | [Executed](app-routes.md#route4E34) |
| <a id="app4E5E"></a>[$4E5E](calls/4E.md#s4E5E) `ReadProgramString` | 1 | 1 | Axe.8xk page 1, $661F | [Unresolved](app-branches.md#gate4E5E) |
| <a id="app4E67"></a>[$4E67](calls/4E.md#s4E67) `HorizontalLine` | 1 | 1 | a_cbl.8xk page 0, $4F52 | [Executed](app-routes.md#route4E67) |
| <a id="app4E82"></a>[$4E82](calls/4E.md#s4E82) `ParsePrgmName` | 1 | 4 | CalcUtil.8xk page 0, $638C | [Branch path](app-branches.md#gate4E82) |
| <a id="app4EF1"></a>[$4EF1](calls/4E.md#s4EF1) `SendAck` | 8 | 8 | PlySmlt2.8xk page 0, $4E53 | [Link peer](app-solver.md#solver4EF1) |
| <a id="app4F3C"></a>[$4F3C](calls/4F.md#s4F3C) `FlashWriteDisable` | 3 | 5 | zstart 1.3.013_83.8xk page 0, $4FD9 | [Executed](app-routes.md#route4F3C) |
| <a id="app4F51"></a>[$4F51](calls/4F.md#s4F51) `GetHookByte` | 1 | 2 | learnchk.8xk page 1, $6362 | [Branch path](app-branches.md#gate4F51) |
| <a id="app4F54"></a>[$4F54](calls/4F.md#s4F54) `GetBytePaged` | 3 | 4 | noshell.8xk page 0, $46F9 | [App dispatch](app-branches.md#gate4F54) |
| <a id="app4F9F"></a>[$4F9F](calls/4F.md#s4F9F) `CompareMasked92C5` | 20 | 20 | Norsk_v240.8xk page 0, $461A | [Executed](app-routes.md#route4F9F) |
| <a id="app4FA2"></a>[$4FA2](calls/4F.md#s4FA2) `ComparePlotType2` | 20 | 20 | Norsk_v240.8xk page 0, $4626 | [Executed](app-routes.md#route4FA2) |
| <a id="app4FA5"></a>[$4FA5](calls/4F.md#s4FA5) `EmitDecimalByte` | 22 | 22 | Norsk_v240.8xk page 0, $47A8 | [Branch path](app-branches.md#gate4FA5) |
| <a id="app4FC3"></a>[$4FC3](calls/4F.md#s4FC3) `InitializeWindowContext` | 1 | 1 | fin83f.8xk page 0, $61A5 | [Branch byte](app-branches.md#gate4FC3) |
| <a id="app4FDE"></a>[$4FDE](calls/4F.md#s4FDE) `UnarchiveVar` | 2 | 2 | mimas.8xk page 1, $436B | [Branch path](app-branches.md#gate4FDE) |
| <a id="app4FEA"></a>[$4FEA](calls/4F.md#s4FEA) `EnableRegraphHook` | 1 | 1 | graph3.8xk page 0, $501A | [Executed](app-routes.md#route4FEA) |
| <a id="app4FF0"></a>[$4FF0](calls/4F.md#s4FF0) `RunGraphingHook` | 1 | 1 | Elimination.8xk page 4, $5177 | [Unresolved](app-branches.md#gate4FF0) |
| <a id="app5014"></a>[$5014](calls/50.md#s5014) `ArcChk` | 9 | 11 | Nspire8x.8xk page 0, $50F7 | [App dispatch](app-branches.md#gate5014) |
| <a id="app5044"></a>[$5044](calls/50.md#s5044) `EnableCatalog1Hook` | 1 | 1 | Reuben3.8xk page 2, $6E5B | [Unresolved](app-branches.md#gate5044) |
| <a id="app504D"></a>[$504D](calls/50.md#s504D) `ClearHelpHook` | 3 | 8 | ctlghelp.8xk page 0, $638F | [Executed](app-routes.md#route504D) |
| <a id="app5050"></a>[$5050](calls/50.md#s5050) `DisplayCatalogEnd` | 2 | 2 | ctlghelp.8xk page 0, $53AD | [Executed](app-routes.md#route5050) |
| <a id="app5053"></a>[$5053](calls/50.md#s5053) `CheckIndexedEntry` | 2 | 2 | ctlghelp.8xk page 0, $4297 | [Executed](app-routes.md#route5053) |
| <a id="app505F"></a>[$505F](calls/50.md#s505F) `RedrawMenuAtCursor` | 4 | 4 | ctlghelp.8xk page 0, $564C | [Executed](app-routes.md#route505F) |
| <a id="app5065"></a>[$5065](calls/50.md#s5065) `DispMenuTitle` | 4 | 4 | ctlghelp.8xk page 0, $5664 | [Executed](app-routes.md#route5065) |
| <a id="app5077"></a>[$5077](calls/50.md#s5077) `UnaryOperandDispatch` | 1 | 1 | PlySmlt2.8xk page 1, $42C0 | [Executed](app-routes.md#route5077) |
| <a id="app5083"></a>[$5083](calls/50.md#s5083) `EnableMenuHook` | 2 | 3 | graph3.8xk page 0, $5026 | [Executed](app-routes.md#route5083) |
| <a id="app5095"></a>[$5095](calls/50.md#s5095) `FindSwapSector` | 4 | 4 | zstart 1.3.013_83.8xk page 0, $49E3 | [Branch path](app-branches.md#gate5095) |
| <a id="app50A4"></a>[$50A4](calls/50.md#s50A4) `ForceGraphKeypress` | 23 | 25 | easydata_swedish.8xk page 0, $6032 | [Branch path](app-branches.md#gate50A4) |
| <a id="app50BC"></a>[$50BC](calls/50.md#s50BC) `GetAppBasePage` | 3 | 3 | ctlghelp.8xk page 0, $62A7 | [App dispatch](app-branches.md#gate50BC) |
| <a id="app50CB"></a>[$50CB](calls/50.md#s50CB) `PrepareFlashOperation` | 1 | 6 | Nspire8x.8xk page 0, $6131 | [Unresolved](app-branches.md#gate50CB) |
| <a id="app50CE"></a>[$50CE](calls/50.md#s50CE) `EnableSilentLinkHook` | 5 | 6 | zstart 1.3.013_83.8xk page 0, $5EDD | [Branch path](app-branches.md#gate50CE) |
| <a id="app50EF"></a>[$50EF](ti84plus/added.md#os50EF) `FindAppLibraryEntry` | 1 | 1 | CookClik.8xk page 0, $5949 | [Data likely](app-branches.md#gate50EF) |
| <a id="app50F2"></a>[$50F2](ti84plus/added.md#os50F2) `SendUSBBuffer` | 1 | 1 | DoorsCS7.8xk page 0, $63DB | [Unresolved](app-branches.md#gate50F2) |
| <a id="app5125"></a>[$5125](ti84plus/added.md#os5125) `InitializeHomePrograms` | 2 | 6 | zstart 1.3.013_83.8xk page 0, $4E68 | [App dispatch](app-branches.md#gate5125) |
| <a id="app514F"></a>[$514F](ti84plus/added.md#os514F) `getDate` | 2 | 2 | usb8x.8xk page 0, $5B69 | [Unresolved](app-branches.md#gate514F) |
| <a id="app515B"></a>[$515B](ti84plus/added.md#os515B) `getTime` | 2 | 2 | usb8x.8xk page 0, $5BAC | [Unresolved](app-branches.md#gate515B) |
| <a id="app516A"></a>[$516A](ti84plus/added.md#os516A) `SetCalendarDate` | 1 | 1 | BBC BASIC.8xk page 2, $703F | [Unresolved](app-branches.md#gate516A) |
| <a id="app5170"></a>[$5170](ti84plus/added.md#os5170) `SetClockTime` | 1 | 1 | BBC BASIC.8xk page 2, $706C | [Unresolved](app-branches.md#gate5170) |
| <a id="app520C"></a>[$520C](ti84plus/added.md#os520C) `CheckYEditorDown` | 1 | 1 | ourworld.8xk page 4, $6648 | [Unresolved](app-branches.md#gate520C) |
| <a id="app5221"></a>[$5221](ti84plus/added.md#os5221) `Chk_Batt_Level` | 4 | 4 | CMDv2.8xk page 0, $52F9 | [Branch path](app-branches.md#gate5221) |
| <a id="app5257"></a>[$5257](ti84plus/added.md#os5257) `ClearUSBCallback` | 23 | 23 | easydata_swedish.8xk page 1, $67D2 | [Prepared caller](app-callers.md#blocks) |
| <a id="app525A"></a>[$525A](ti84plus/added.md#os525A) `StartUSBReportWrite` | 21 | 21 | easydata_swedish.8xk page 1, $6C02 | [Prepared caller](app-callers.md#blocks) |
| <a id="app525D"></a>[$525D](ti84plus/added.md#os525D) `StartUSBReportRead` | 21 | 21 | easydata_swedish.8xk page 1, $67BF | [Prepared caller](app-callers.md#blocks) |
| <a id="app5260"></a>[$5260](ti84plus/added.md#os5260) `ClearUSBReceivePointer` | 21 | 21 | easydata_swedish.8xk page 1, $67DD | [Prepared caller](app-callers.md#blocks) |
| <a id="app526C"></a>[$526C](ti84plus/added.md#os526C) `ReserveTimer` | 2 | 2 | Nspire8x.8xk page 0, $55C1 | [Prepared caller](app-callers.md#blocks) |
| <a id="app526F"></a>[$526F](ti84plus/added.md#os526F) `ReleaseTimer` | 2 | 3 | Nspire8x.8xk page 0, $55D9 | [Prepared caller](app-callers.md#blocks) |
| <a id="app5272"></a>[$5272](ti84plus/added.md#os5272) `StartTimer` | 1 | 1 | Nspire8x.8xk page 0, $55CA | [Unresolved](app-branches.md#gate5272) |
| <a id="app527B"></a>[$527B](ti84plus/added.md#os527B) `WaitForTimer` | 1 | 1 | SmartPad_v21.8xk page 0, $4477 | [Prepared caller](app-callers.md#blocks) |
| <a id="app528D"></a>[$528D](ti84plus/added.md#os528D) `DisableUSBHook` | 2 | 3 | Nspire8x.8xk page 0, $59CD | [Executed](app-routes.md#route528D) |
| <a id="app5293"></a>[$5293](ti84plus/added.md#os5293) `StartUSBTransfer` | 2 | 3 | usb8x.8xk page 0, $4446 | [Branch path](app-branches.md#gate5293) |
| <a id="app52ED"></a>[$52ED](ti84plus/added.md#os52ED) `DeleteInvalidApps` | 1 | 1 | mimas.8xk page 0, $6FAA | [Branch byte](app-branches.md#gate52ED) |
| <a id="app5302"></a>[$5302](ti84plus/added.md#os5302) `SetupHome` | 1 | 1 | Passutil.8Xk page 1, $48B1 | [Unresolved](app-branches.md#gate5302) |
| <a id="app5308"></a>[$5308](ti84plus/added.md#os5308) `QueueEightByteReport` | 1 | 2 | SmartPad_v21.8xk page 0, $4423 | [Branch path](app-branches.md#gate5308) |
| <a id="app530B"></a>[$530B](ti84plus/added.md#os530B) `Set9C75Bit3` | 1 | 3 | SmartPad_v21.8xk page 0, $40A5 | [Branch path](app-branches.md#gate530B) |
| <a id="app5311"></a>[$5311](ti84plus/added.md#os5311) `ResetDeviceRequest` | 1 | 2 | SmartPad_v21.8xk page 0, $40A8 | [Branch path](app-branches.md#gate5311) |
| <a id="app531D"></a>[$531D](ti84plus/added.md#os531D) `GetRestrictionsOptions` | 1 | 1 | Passutil.8Xk page 1, $46F7 | [Unresolved](app-branches.md#gate531D) |
| <a id="app5326"></a>[$5326](ti84plus/added.md#os5326) `FindAppCustom` | 1 | 1 | Elimination.8xk page 8, $46E8 | [Unresolved](app-branches.md#gate5326) |
| <a id="app540D"></a>[$540D](ti84plus/added.md#os540D) `PutAwayFirst` | 1 | 1 | ab5.8xk page 2, $5BBA | [Unresolved](app-branches.md#gate540D) |
| <a id="app5410"></a>[$5410](ti84plus/added.md#os5410) `ShowShortcutTip` | 1 | 1 | Passutil.8Xk page 1, $4716 | [Unresolved](app-branches.md#gate5410) |
| <a id="app8021"></a>[$8021](calls/80.md#s8021) `WriteAByte` | 3 | 5 | zstart 1.3.013_83.8xk page 0, $4A0C | [Unresolved](app-branches.md#gate8021) |
| <a id="app802A"></a>[$802A](calls/80.md#s802A) `ZeroToCertificate` | 2 | 2 | MtSQTrue.8xk page 4, $4091 | [Operand](app-branches.md#gate802A) |
| <a id="app8039"></a>[$8039](calls/80.md#s8039) `ImmediateReturn` | 1 | 1 | DsrtBus2.8xk page 0, $5B97 | [Unresolved](app-branches.md#gate8039) |
| <a id="app8042"></a>[$8042](calls/80.md#s8042) `Mult8By8` | 2 | 18 | zstart 1.3.013_83.8xk page 0, $436D | [App dispatch](app-branches.md#gate8042) |
| <a id="app804B"></a>[$804B](calls/80.md#s804B) `Divide16By16` | 2 | 2 | zstart 1.3.013_83.8xk page 0, $696F | [Branch path](app-branches.md#gate804B) |
| <a id="app8051"></a>[$8051](calls/80.md#s8051) `LoadAIndPaged` | 3 | 3 | zstart 1.3.013_83.8xk page 0, $4F38 | [Executed](app-routes.md#route8051) |
| <a id="app8054"></a>[$8054](calls/80.md#s8054) `FlashToRAM2` | 2 | 2 | zstart 1.3.013_83.8xk page 0, $46D3 | [Unresolved](app-branches.md#gate8054) |
| <a id="app8057"></a>[$8057](calls/80.md#s8057) `GetCertificateStart` | 1 | 1 | Axe.8xk page 0, $7545 | [Branch path](app-branches.md#gate8057) |
| <a id="app805A"></a>[$805A](calls/80.md#s805A) `GetFieldSize` | 1 | 1 | noshell.8xk page 0, $603E | [Replacement boot only](app-branches.md#gate805A) |
| <a id="app8075"></a>[$8075](calls/80.md#s8075) `FindOSHeaderSubField` | 3 | 3 | ctlghelp.8xk page 0, $6505 | [Branch path](app-branches.md#gate8075) |
| <a id="app807E"></a>[$807E](calls/80.md#s807E) `GetCalcSerial` | 5 | 8 | MtSQTrue.8xk page 0, $45D1 | [Branch path](app-branches.md#gate807E) |
| <a id="app8084"></a>[$8084](calls/80.md#s8084) `EraseFlashPage` | 3 | 11 | zstart 1.3.013_83.8xk page 0, $484E | [Branch path](app-branches.md#gate8084) |
| <a id="app808D"></a>[$808D](calls/80.md#s808D) `MD5Init` | 1 | 1 | krolypto.8xk page 0, $61F3 | [Branch path](app-branches.md#gate808D) |
| <a id="app8090"></a>[$8090](calls/80.md#s8090) `MD5Update` | 1 | 1 | krolypto.8xk page 0, $61FC | [Branch path](app-branches.md#gate8090) |
| <a id="app809F"></a>[$809F](calls/80.md#s809F) `SetupAppPubKey` | 3 | 4 | ctlghelp.8xk page 0, $5DA6 | [Unresolved](app-branches.md#gate809F) |
| <a id="app80AB"></a>[$80AB](calls/80.md#s80AB) `FindAppHeaderSubField` | 3 | 3 | noshell.8xk page 0, $6035 | [Replacement boot only](app-branches.md#gate80AB) |
| <a id="app80B1"></a>[$80B1](calls/80.md#s80B1) `Div32By16` | 5 | 5 | noshell.8xk page 0, $53C8 | [App dispatch](app-branches.md#gate80B1) |
| <a id="app80B7"></a>[$80B7](calls/80.md#s80B7) `GetBootVer` | 1 | 1 | worldgeo.8xk page 2, $56D2 | [Unresolved](app-branches.md#gate80B7) |
| <a id="app80BA"></a>[$80BA](calls/80.md#s80BA) `GetHWVer` | 3 | 3 | CMDv2.8xk page 0, $63C0 | [Branch path](app-branches.md#gate80BA) |
| <a id="app80C6"></a>[$80C6](calls/80.md#s80C6) `WriteAByteSafe` | 1 | 3 | Axe.8xk page 1, $5574 | [Unresolved](app-branches.md#gate80C6) |
| <a id="app80CF"></a>[$80CF](calls/80.md#s80CF) `SetFlashLowerBound` | 1 | 1 | Axe.8xk page 1, $55B0 | [Unresolved](app-branches.md#gate80CF) |
