# Following app branches to undocumented BCALLs

[Latest results for the remaining 168](app-branches.md) · [235-app baseline](app-callers.md) · [All paths, keys and registers](app-routes.json) · [Package IDs](app-sites.json) · [Reproduction](ti84plus/README.md#routes)

The first scan left 251 selectors with matching bytes only. The follow-up checked each of their 1,419 candidate sites in 125 packages. Across 394 keypad runs, **83 more selectors reached their mapped ROM entry** at 197 distinct app sites in 33 packages. Including the original 102, that gives 185 selectors observed through normal app execution. Seven other selectors still have prepared tests only.

| Model | Additional selectors | Dispatch samples | Matched returns |
|---|---:|---:|---:|
| TI-83 Plus 1.16 | 81 | 1,858 | 1,850 |
| TI-84 Plus 2.53MP | 81 | 1,947 | 1,938 |

Every sample matched the ROM page and PC for its selector. AF, BC, DE, HL, IX and IY matched at dispatch. The stack was six bytes deeper at RST $28 destinations and unchanged at B_JUMP destinations. The 3,788 returns across 80 selectors matched the app page, next instruction and original SP. Fifteen B_JUMPs have no local return. Two dialog calls had no matched return before the run ended. Checks below cover the stated effects only.

## Reproducing the useful paths

* **PlySmlt2** · Dismiss the splash, choose Polynomial Root Finder, select order 1, then NEXT. Enter 2 and 4 and choose SOLVE. This reached $5077 with opcode $B0 and changed +4 to −4 in OP1. Quadratic and higher orders exercised expression-stack copies. All 2,632 sampled copies matched all nine operand bytes and left the stack pointer at ($9302) unchanged. ES0 here means the top entry, also called EST.
* **Graph3** · Dismiss the message, press Y= twice and choose 2 for differential equations. This enters the equation editor. Choose 3 instead and press GRAPH, then TRACE to reach the coordinate display. The standard mode alone missed those calls.
* **Norwegian language apps** · Select 1 to enable Norwegian, then open CATALOG with 2nd 0 and choose Tegn. It was first in nor83f on 1.16. Norsk v2.40 on 2.53MP required 20 Down presses. Press Right then Down in the symbol grid. Both ROMs loaded a 23-cell table, then selected cells 2 and 10 from cell 1. The app registered the CATALOG 2 hook through $4F8D. The callback tested A = 8, B = 5 or 6 and the selected catalog pointer before opening this grid.
* **Nspire8x** · Install usb8x below Nspire8x in the private 2.53MP image. Dismiss the splash and choose 6 (Dummy Test). After waiting, the app cleared the USB activity hook through $528D. No external USB device participated.
* **CBL/CBR** · After the splash, 2 opens Data Logger and 3 selects Ranger. Data Logger handed keys to the dialog by B_JUMP. Ranger used a different B_JUMP with HL pointing to its program name.
* **Chinese Help** · After the introduction, open MATH and press + for help. Closing help from a function menu took the branch at $40EC to $40F4. That reached $5053, $505F and $5065 on both models. The CATALOG route alone reached $5050.
* **EasyData** · Quit the disconnected prompt to reach $4CA2. Choosing None and File → Save As opened the name field but did not execute the nearby small-editor jump table. A visible text field alone does not prove which editor implements it.

## New executions

Counts are samples, limited to two dispatches per site per run. The example uses the mapped app page. The route name identifies the exact post-launch sequence in the [key index](app-routes.json). The machine-readable records retain each model’s physical destination.

| Selector | Example caller and route | 1.16 | 2.53MP | What the trial checked |
|---|---|---:|---:|---|
| <a id="route4024"></a>[$4024](calls/40.md#s4024) `SendKPress` | graph3.8xk `15:4415` · diff · step 11 | 4 | 5 | Graph3 sent A = 0 by B_JUMP. |
| <a id="route4030"></a>[$4030](calls/40.md#s4030) `NewContext` | scitools.8xk `14:4992` · lists · step 9 | 1 | 1 | Science Tools passed context $43 in A and resumed with HL = $0101. |
| <a id="route4033"></a>[$4033](calls/40.md#s4033) `NewContext0` | graph3.8xk `15:4411` · diff · step 10 | 4 | 5 | Graph3 supplied context $49 in A. Control returned to the app. |
| <a id="route429D"></a>[$429D](calls/42.md#s429D) `OP1EXPMinusE` | PlySmlt2.8xk `14:46D3` · poly · step 16 | 30 | 30 | A returned the biased exponent byte of OP1 minus E. OP1 stayed intact. |
| <a id="route42A0"></a>[$42A0](calls/42.md#s42A0) `CHKERRBREAK` | PlySmlt2.8xk `14:4B27` · poly · step 16 | 25 | 25 | The no-break path preserved A, BC, DE and HL. |
| <a id="route4318"></a>[$4318](calls/43.md#s4318) `CreateTempCList` | PlySmlt2.8xk `14:4298` · poly · step 16 | 15 | 15 | HL supplied the count. BC echoed HL. OP1 held type $0D and DE at OP1+3. DE pointed to the two header bytes. |
| <a id="route431E"></a>[$431E](calls/43.md#s431E) `CreateTempRMat` | PlySmlt2.8xk `14:42CB` · poly · step 16 | 11 | 17 | HL supplied the two dimension bytes. BC echoed HL. OP1 held type $02 and DE at OP1+3. DE pointed to the two header bytes. |
| <a id="route4324"></a>[$4324](calls/43.md#s4324) `CreateTempString` | PlySmlt2.8xk `14:42A3` · poly · step 16 | 15 | 15 | HL supplied the count. BC echoed HL. OP1 held type $04 and DE at OP1+3. DE pointed to the two header bytes. |
| <a id="route4522"></a>[$4522](calls/45.md#s4522) `WPutSEOL` | graph3.8xk `15:4E12` · diff · step 15 | 4 | 4 | Graph3 received identical DE and HL after drawing. No pixel comparison. |
| <a id="route452B"></a>[$452B](calls/45.md#s452B) `setNumWindow` | graph3.8xk `15:4D7E` · diff · step 15 | 4 | 4 | Graph3 received DE = 6 and HL = −6 after window setup. |
| <a id="route4555"></a>[$4555](calls/45.md#s4555) `EraseEOW` | a_cbl.8xk `15:4FB8` · gauge · step 25 | 1 | 1 | Erasing the window preserved AF. |
| <a id="route461B"></a>[$461B](calls/46.md#s461B) `PUTTOMA1` | PlySmlt2.8xk `14:410C` · poly · step 16 | 60 | 60 | After the matrix store HL pointed just past OP1 and DE was in RAM. |
| <a id="route4630"></a>[$4630](calls/46.md#s4630) `GETL1TOOP1` | PlySmlt2.8xk `14:4072` · linear · step 16 | 18 | 19 | DE ended just past the nine-byte OP1. |
| <a id="route4633"></a>[$4633](calls/46.md#s4633) `GETL1TOP1A` | PlySmlt2.8xk `14:4063` · linear · step 16 | 48 | 48 | DE ended just past the nine-byte OP1. |
| <a id="route463C"></a>[$463C](calls/46.md#s463C) `GETL1TOP2A` | PlySmlt2.8xk `14:40CA` · linear · step 16 | 31 | 31 | DE ended just past the nine-byte OP2. |
| <a id="route4642"></a>[$4642](calls/46.md#s4642) `PUTTOLA1` | PlySmlt2.8xk `14:425D` · linear · step 16 | 4 | 4 | After the list store HL pointed just past OP1 and DE was in RAM. |
| <a id="route466C"></a>[$466C](calls/46.md#s466C) `SETMAT1` | PlySmlt2.8xk `14:4266` · poly · step 16 | 15 | 15 | The dimensions in HL matched the matrix header at DE. |
| <a id="route466F"></a>[$466F](calls/46.md#s466F) `CREATETLIST` | PlySmlt2.8xk `14:4093` · linear · step 16 | 2 | 2 | HL supplied the count. BC echoed HL. OP1 held type $01 and DE at OP1+3. DE pointed to the two header bytes. |
| <a id="route4681"></a>[$4681](calls/46.md#s4681) `CPYTO2ES1` | PlySmlt2.8xk `14:4EDB` · complex · step 17 | 83 | 83 | ES1 to OP2. All nine bytes matched, ($9302) stayed fixed and BC returned 9 decimal. |
| <a id="route4687"></a>[$4687](calls/46.md#s4687) `CPYTO1ES1` | PlySmlt2.8xk `14:504A` · poly · step 16 | 83 | 83 | ES1 to OP1. All nine bytes matched, ($9302) stayed fixed and BC returned 9 decimal. |
| <a id="route4690"></a>[$4690](calls/46.md#s4690) `CPYTO2ES2` | PlySmlt2.8xk `14:4CCF` · triple · step 20 | 40 | 40 | ES2 to OP2. All nine bytes matched, ($9302) stayed fixed and BC returned 18 decimal. |
| <a id="route4693"></a>[$4693](calls/46.md#s4693) `CPYTO1ES2` | PlySmlt2.8xk `14:4CFB` · triple · step 20 | 74 | 74 | ES2 to OP1. All nine bytes matched, ($9302) stayed fixed and BC returned 18 decimal. |
| <a id="route4696"></a>[$4696](calls/46.md#s4696) `CPYTO2ES3` | PlySmlt2.8xk `14:504D` · poly · step 16 | 92 | 98 | ES3 to OP2. All nine bytes matched, ($9302) stayed fixed and BC returned 27 decimal. |
| <a id="route4699"></a>[$4699](calls/46.md#s4699) `CPYTO1ES3` | PlySmlt2.8xk `14:4ED1` · triple · step 20 | 20 | 20 | ES3 to OP1. All nine bytes matched, ($9302) stayed fixed and BC returned 27 decimal. |
| <a id="route46A2"></a>[$46A2](calls/46.md#s46A2) `CPYTO2ES4` | PlySmlt2.8xk `14:4C08` · triple · step 20 | 40 | 40 | ES4 to OP2. All nine bytes matched, ($9302) stayed fixed and BC returned 36 decimal. |
| <a id="route46A8"></a>[$46A8](calls/46.md#s46A8) `CPYTO2ES5` | PlySmlt2.8xk `14:500E` · poly · step 16 | 49 | 57 | ES5 to OP2. All nine bytes matched, ($9302) stayed fixed and BC returned 45 decimal. |
| <a id="route46AB"></a>[$46AB](calls/46.md#s46AB) `CPYTO1ES5` | PlySmlt2.8xk `14:4EEA` · poly · step 16 | 92 | 102 | ES5 to OP1. All nine bytes matched, ($9302) stayed fixed and BC returned 45 decimal. |
| <a id="route46B1"></a>[$46B1](calls/46.md#s46B1) `CPYTO2EST` | PlySmlt2.8xk `14:4C26` · triple · step 20 | 74 | 74 | ES0 to OP2. All nine bytes matched, ($9302) stayed fixed and BC returned 0 decimal. |
| <a id="route46B4"></a>[$46B4](calls/46.md#s46B4) `CPYTO1EST` | PlySmlt2.8xk `14:4CF2` · triple · step 20 | 60 | 60 | ES0 to OP1. All nine bytes matched, ($9302) stayed fixed and BC returned 0 decimal. |
| <a id="route46B7"></a>[$46B7](calls/46.md#s46B7) `CPYTO2ES6` | PlySmlt2.8xk `14:501D` · poly · step 16 | 35 | 41 | ES6 to OP2. All nine bytes matched, ($9302) stayed fixed and BC returned 54 decimal. |
| <a id="route46BA"></a>[$46BA](calls/46.md#s46BA) `CPYTO1ES6` | PlySmlt2.8xk `14:506D` · poly · step 16 | 3 | 3 | ES6 to OP1. All nine bytes matched, ($9302) stayed fixed and BC returned 54 decimal. |
| <a id="route46BD"></a>[$46BD](calls/46.md#s46BD) `CPYTO2ES7` | PlySmlt2.8xk `14:4EED` · poly · step 16 | 20 | 24 | ES7 to OP2. All nine bytes matched, ($9302) stayed fixed and BC returned 63 decimal. |
| <a id="route46C6"></a>[$46C6](calls/46.md#s46C6) `CPYTO1ES8` | PlySmlt2.8xk `14:4B4A` · complex · step 17 | 21 | 21 | ES8 to OP1. All nine bytes matched, ($9302) stayed fixed and BC returned 72 decimal. |
| <a id="route46F9"></a>[$46F9](calls/46.md#s46F9) `CPYO1TOEST` | PlySmlt2.8xk `14:4C1A` · triple · step 20 | 80 | 80 | OP1 to ES0. All nine bytes matched, ($9302) stayed fixed and BC returned 0 decimal. |
| <a id="route46FC"></a>[$46FC](calls/46.md#s46FC) `CPYO1TOES1` | PlySmlt2.8xk `14:5017` · poly · step 16 | 155 | 161 | OP1 to ES1. All nine bytes matched, ($9302) stayed fixed and BC returned 9 decimal. |
| <a id="route4705"></a>[$4705](calls/47.md#s4705) `CPYO1TOES2` | PlySmlt2.8xk `14:4C32` · triple · step 20 | 60 | 60 | OP1 to ES2. All nine bytes matched, ($9302) stayed fixed and BC returned 18 decimal. |
| <a id="route470B"></a>[$470B](calls/47.md#s470B) `CPYO1TOES3` | PlySmlt2.8xk `14:502B` · poly · step 16 | 58 | 64 | OP1 to ES3. All nine bytes matched, ($9302) stayed fixed and BC returned 27 decimal. |
| <a id="route470E"></a>[$470E](calls/47.md#s470E) `CopyOP1ToES4` | PlySmlt2.8xk `14:500B` · poly · step 16 | 55 | 61 | OP1 to ES4. All nine bytes matched, ($9302) stayed fixed and BC returned 36 decimal. |
| <a id="route4711"></a>[$4711](calls/47.md#s4711) `CPYO1TOES5` | PlySmlt2.8xk `14:5031` · poly · step 16 | 59 | 66 | OP1 to ES5. All nine bytes matched, ($9302) stayed fixed and BC returned 45 decimal. |
| <a id="route4714"></a>[$4714](calls/47.md#s4714) `CPYO1TOES6` | PlySmlt2.8xk `14:4B88` · poly · step 16 | 28 | 30 | OP1 to ES6. All nine bytes matched, ($9302) stayed fixed and BC returned 54 decimal. |
| <a id="route4717"></a>[$4717](calls/47.md#s4717) `CPYO1TOES7` | PlySmlt2.8xk `14:4BAA` · unity · step 21 | 4 | 5 | OP1 to ES7. All nine bytes matched, ($9302) stayed fixed and BC returned 63 decimal. |
| <a id="route4816"></a>[$4816](calls/48.md#s4816) `COORDISP` | graph3.8xk `15:67C6` · rotate · step 20 | 2 | 2 | Graph3 supplied A = $51 for coordinate display. |
| <a id="route489A"></a>[$489A](calls/48.md#s489A) `Ceiling` | graph3.8xk `15:605D` · rotate · step 21 | 2 | 2 | OP1 held the integer 5 or 6 before and after rounding. |
| <a id="route4906"></a>[$4906](calls/49.md#s4906) `BufRight` | PlySmlt2.8xk `15:54B7` · linear · step 13 | 44 | 48 | Moving right at the end left all four buffer pointers unchanged. |
| <a id="route4909"></a>[$4909](calls/49.md#s4909) `bufInsert` | PlySmlt2.8xk `15:54DC` · linear · step 15 | 20 | 21 | The edit cursor advanced one byte. BC returned the input digit token. |
| <a id="route490F"></a>[$490F](calls/49.md#s490F) `BufReplace` | PlySmlt2.8xk `15:54E8` · linear · step 12 | 44 | 48 | Replacing the token advanced the cursor by one byte. |
| <a id="route4912"></a>[$4912](calls/49.md#s4912) `BufDelete` | molweight.8xk `15:4E3C` · edit · step 19 | 1 | 1 | Delete advanced the far side of the gap by one byte. |
| <a id="route4936"></a>[$4936](calls/49.md#s4936) `BufClear` | graph3.8xk `15:4C94` · diff · step 13 | 1 | 1 | The gap spanned the empty field. |
| <a id="route4939"></a>[$4939](calls/49.md#s4939) `JcursorFirst` | graph3.8xk `15:4C78` · diff · step 13 | 1 | 1 | HL and DE pointed at editTop with the cursor at the start. |
| <a id="route493F"></a>[$493F](calls/49.md#s493F) `CursorLeft` | molweight.8xk `15:4DCE` · edit · step 12 | 3 | 3 | Both sides of the edit gap moved one byte left. |
| <a id="route4942"></a>[$4942](calls/49.md#s4942) `cursorRight` | molweight.8xk `15:4E11` · field · step 17 | 3 | 2 | Both sides of the edit gap moved one byte right. |
| <a id="route4945"></a>[$4945](calls/49.md#s4945) `cursorUp` | molweight.8xk `15:4E6F` · edit · step 21 | 2 | 2 | Up moved the gap back 16 positions or stopped at editTop. HL returned the new cursor. |
| <a id="route496F"></a>[$496F](calls/49.md#s496F) `GetPrevTok` | PlySmlt2.8xk `15:5593` · linear · step 12 | 44 | 48 | HL moved back one byte and DE returned the token there. |
| <a id="route4993"></a>[$4993](calls/49.md#s4993) `formERealTOK` | scitools.8xk `15:6202` · unit · step 12 | 7 | 7 | The token output ended at OP3 + BC. |
| <a id="route49A5"></a>[$49A5](calls/49.md#s49A5) `OP1toEdit` | graph3.8xk `15:4C9A` · diff · step 13 | 1 | 1 | Graph3 received HL pointing at editTop. |
| <a id="route49C3"></a>[$49C3](calls/49.md#s49C3) `EditEqu` | graph3.8xk `15:4C91` · diff · step 13 | 2 | 2 | DE pointed at editTop on return to Graph3. |
| <a id="route49C9"></a>[$49C9](calls/49.md#s49C9) `AutoSelect` | ctlghelp.8xk `15:5C44` · catalogvar · step 30 | 2 | 0 | Catalog Help supplied A = $49 and C = 1. A survived and BC became $007F. |
| <a id="route49CC"></a>[$49CC](calls/49.md#s49CC) `DISPYEOS` | graph3.8xk `15:4CA3` · diff · step 13 | 1 | 1 | Graph3 received HL = $0502 after clearing. |
| <a id="route4C1B"></a>[$4C1B](calls/4C.md#s4C1B) `ForceDialogKeypress` | a_cbl.8xk `15:54E4` · logger · step 9 | 2 | 2 | The logger passed kDown or kEnter in A by B_JUMP. |
| <a id="route4C21"></a>[$4C21](calls/4C.md#s4C21) `StartDialog_Override` | a_cbl.8xk `15:51E2` · logger · step 8 | 2 | 2 | A supplied the app page. Completed dialogs returned DE = $859B and HL = $8033. Some dialogs were still active at the cutoff. |
| <a id="route4C3C"></a>[$4C3C](calls/4C.md#s4C3C) `ExecuteNewPrgm` | a_cbl.8xk `15:50A2` · range · step 8 | 1 | 1 | The CBL app passed HL pointing at RANGER followed by zero and transferred by B_JUMP. |
| <a id="route4C45"></a>[$4C45](calls/4C.md#s4C45) `GetCurrentPageSub` | chihelp.8xk `14:4015` · menuhelp · step 11 | 10 | 10 | A returned the executing page of Chinese Help ($14 or $28), one below the app header. BC, DE and HL survived. |
| <a id="route4C5D"></a>[$4C5D](calls/4C.md#s4C5D) `MatchDialogByte` | a_cbl.8xk `15:54CB` · logger · step 11 | 2 | 2 | The logger tested key codes 4 and 5. A survived with Z clear. |
| <a id="route4CA2"></a>[$4CA2](calls/4C.md#s4CA2) `ReleaseSedit` | easydata_swedish.8xk `15:4389` · field · step 19 | 42 | 44 | EasyData restored the callback address and page from $8195–97 to $9870 and $843E. Bit 1 at $8A1A was clear. |
| <a id="route4E07"></a>[$4E07](calls/4E.md#s4E07) `BlinkCellToOn` | nor83f.8xk `15:5F88` · select · step 11 | 4 | 2 | The blink call took the active cell number in A. |
| <a id="route4E25"></a>[$4E25](calls/4E.md#s4E25) `ResolveCellNeighbor` | nor83f.8xk `15:5FF9` · select · step 12 | 4 | 2 | Right and Down returned $28 and staged cells 2 and 10 at $816C. The active cell stayed unchanged. |
| <a id="route4E28"></a>[$4E28](calls/4E.md#s4E28) `CellkHandle` | nor83f.8xk `15:600C` · select · step 12 | 4 | 2 | The pending cell at $816C became the active cell at $8162. |
| <a id="route4E31"></a>[$4E31](calls/4E.md#s4E31) `ReadTableHeaderOrRecord` | nor83f.8xk `15:5EEB` · select · step 11 | 2 | 1 | A = 1 read the cell count 23 into A and $812B. |
| <a id="route4E34"></a>[$4E34](calls/4E.md#s4E34) `DrawCellsDescending` | nor83f.8xk `15:5EF2` · select · step 11 | 2 | 1 | A = B = 23. The OS stored 23 at $8170 and cleared the selection at $8162. |
| <a id="route4E67"></a>[$4E67](calls/4E.md#s4E67) `HorizontalLine` | a_cbl.8xk `15:4F52` · gauge · step 19 | 1 | 1 | The gauge passed row 32 in A. BC returned 32. |
| <a id="route4F3C"></a>[$4F3C](calls/4F.md#s4F3C) `FlashWriteDisable` | Axe.8xk `29:7178` · menu · step 26 | 0 | 1 | Axe retained all six recorded register pairs. Flash state was not sampled. |
| <a id="route4F9F"></a>[$4F9F](calls/4F.md#s4F9F) `CompareMasked92C5` | Norsk_v240.8xk `29:461A` · stat · step 17 | 2 | 10 | In the translated plot editor, A = ($92C5) with bit 2 cleared. Z and carry matched comparison with ($92C6). |
| <a id="route4FA2"></a>[$4FA2](calls/4F.md#s4FA2) `ComparePlotType2` | Norsk_v240.8xk `29:4626` · stat · step 18 | 2 | 10 | The first plot returned the low nibble of ($92C9) in A. Z tracked type 2. |
| <a id="route4FEA"></a>[$4FEA](calls/4F.md#s4FEA) `EnableRegraphHook` | graph3.8xk `15:501A` · diff · step 10 | 1 | 1 | A and HL became the page and address at $9BA0. Bit 6 of $8A25 was set. |
| <a id="route504D"></a>[$504D](calls/50.md#s504D) `ClearHelpHook` | zstart 1.3.013_83.8xk `15:40D7` · toggle · step 7 | 3 | 3 | Bit 4 of $8A26 was clear afterward. The saved hook table was unchanged. |
| <a id="route5050"></a>[$5050](calls/50.md#s5050) `DisplayCatalogEnd` | chihelp.8xk `15:40E1` · mathhelp · step 28 | 3 | 3 | Chinese Help resumed with A = 0. |
| <a id="route5053"></a>[$5053](calls/50.md#s5053) `CheckIndexedEntry` | chihelp.8xk `15:4105` · menuhelp · step 24 | 2 | 2 | Chinese Help tested menu indices 0 and 1. A matched B, DE was 8 and Z was set only for index 1. |
| <a id="route505F"></a>[$505F](calls/50.md#s505F) `RedrawMenuAtCursor` | chihelp.8xk `15:4123` · menuhelp · step 25 | 2 | 2 | Chinese Help resumed with A = 1, BC = $3107 and DE = $00F2. |
| <a id="route5065"></a>[$5065](calls/50.md#s5065) `DispMenuTitle` | chihelp.8xk `15:413B` · menuhelp · step 25 | 2 | 2 | Chinese Help passed HL = 0 and received BC = 4 and DE = $0043. |
| <a id="route5077"></a>[$5077](calls/50.md#s5077) `UnaryOperandDispatch` | PlySmlt2.8xk `14:42C0` · linear · step 16 | 1 | 1 | PlySmlt2 passed opcode $B0. The sign bit of OP1 flipped and the other eight bytes stayed intact. |
| <a id="route5083"></a>[$5083](calls/50.md#s5083) `EnableMenuHook` | graph3.8xk `15:5026` · diff · step 10 | 3 | 3 | A and HL became the page and address at $9BC0. Bit 6 of $8A26 was set. |
| <a id="route528D"></a>[$528D](ti84plus/added.md#os528D) `DisableUSBHook` | Nspire8x.8xk `29:59CD` · dummy · step 16 | 0 | 1 | Nspire8x cleared the USB hook flag at $8A2A and retained the hook table. |
| <a id="route8051"></a>[$8051](calls/80.md#s8051) `LoadAIndPaged` | zstart 1.3.013_83.8xk `15:4F38` · options · step 7 | 4 | 0 | zStart read $FF from $19:7FE8 on 1.16. |

## Remaining matches

Each row shows the strongest evidence for one selector. Other sites for that selector can have different explanations. Page zero here is the first page of the package. The [full index](app-routes.json) records the path for every candidate.

| Best evidence | Selectors |
|---|---:|
| Branch path | 103 |
| Pointer table | 4 |
| Stub sequence | 1 |
| Operand | 3 |
| Branch byte | 2 |
| Data likely | 3 |
| Unresolved | 52 |

The [Z80 decoder](ti84plus/appflow.py) starts at observed app instruction addresses, follows direct calls and branches, and reads the three-byte page descriptors for app-local calls. It consumes inline operands of RST $28 and CALL $0050. A path can include untaken branches or a presumed return from a call. The first edge identifies where to inspect the condition or callee. It does not guarantee that the state is feasible. Indirect jumps, RAM copies and callbacks can hide valid callers.

In PlySmlt2, the call at app page 1, $49C2 tests bit 3 of (IY+$2E) at $474F before JP NZ at $49C5. The path toward $46CC needs that bit set. A second group, including $46D5, needs a different test at $511A to return Z. The callee at $5D0E checks bit 0 of the same byte. These conditions identify where the sampled solver paths diverge. They do not establish which coefficients will take the later branches.

EasyData has a run of B_JUMP stubs at $4850–$4869. Its pointer list skips $4855, so the apparent $4CC0 call has weaker support than its neighbors. In DataMate, the apparent $474A begins one byte into ConvOP1 ($4AEF). In Swords2, $48CD starts inside a load instruction. The apparent $802A in the math trainers uses the displacement byte of DJNZ. Such interpretations apply to the specific path and do not rule out a separate overlapping entry.

| Selector | Evidence | Example page and PC | Control flow or data |
|---|---|---|---|
| <a id="route4021"></a>[$4021](calls/40.md#s4021) `MonForceKey` · [Branch trial](app-branches.md#gate4021) | Unresolved | BatLib.8xk `0:642B` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4036"></a>[$4036](calls/40.md#s4036) `PPutAwayPrompt` · [Branch trial](app-branches.md#gate4036) | Branch path | zstart 1.3.013_83.8xk `0:5E42` | Fall through JP NZ at `0:5B7C` to reach `0:5B7F`. Path length 38. |
| <a id="route4039"></a>[$4039](calls/40.md#s4039) `PPutAway` · [Branch trial](app-branches.md#gate4039) | Branch path | dawg.8xk `0:43A6` | Take JR NZ at `0:4395` to reach `0:43A6`. Path length 1. |
| <a id="route403F"></a>[$403F](calls/40.md#s403F) `SizeWind` · [Branch trial](app-branches.md#gate403F) | Unresolved | ab5.8xk `4:49FD` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4045"></a>[$4045](calls/40.md#s4045) `callMain` · [Branch trial](app-branches.md#gate4045) | Branch path | CalcUtil.8xk `0:6AE6` | Fall through JP C at `0:6A35` to reach `0:6A38`. Path length 83. |
| <a id="route4051"></a>[$4051](calls/40.md#s4051) `LCD_BUSY` · [Branch trial](app-branches.md#gate4051) | Branch path | a_cbl.8xk `0:445E` | Resume after CALL at `0:50E8` to reach `0:50EB`. Path length 50. |
| <a id="route41E0"></a>[$41E0](calls/41.md#s41E0) `SHR16` · [Branch trial](app-branches.md#gate41E0) | Branch path | timespan.8xk `0:5CAD` | Fall through JR Z at `0:46B6` to reach `0:46B8`. Path length 97. |
| <a id="route41F5"></a>[$41F5](calls/41.md#s41F5) `ADDPROP` · [Branch trial](app-branches.md#gate41F5) | Branch path | a_cbl.8xk `0:451F` | Resume after CALL at `0:50E8` to reach `0:50EB`. Path length 26. |
| <a id="route4261"></a>[$4261](calls/42.md#s4261) `FDiv100` · [Branch trial](app-branches.md#gate4261) | Branch path | PlySmlt2.8xk `1:5C00` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 69. |
| <a id="route426A"></a>[$426A](calls/42.md#s426A) `IncO1Exp` · [Branch trial](app-branches.md#gate426A) | Branch path | easydata.8xk `2:42F4` | Fall through JR Z at `2:42DE` to reach `2:42E0`. Path length 10. |
| <a id="route4282"></a>[$4282](calls/42.md#s4282) `RegEqName` · [Branch trial](app-branches.md#gate4282) | Unresolved | MtSQTrue.8xk `4:67E3` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4297"></a>[$4297](calls/42.md#s4297) `MarkTempDirty` · [Branch trial](app-branches.md#gate4297) | Branch path | PlySmlt2.8xk `1:41C6` | Take JR Z at `1:4172` to reach `1:418E`. Path length 21. |
| <a id="route42B2"></a>[$42B2](calls/42.md#s42B2) `LCDSetYAutoInc` · [Branch trial](app-branches.md#gate42B2) | Branch path | a_cbl.8xk `0:445B` | Resume after CALL at `0:50E8` to reach `0:50EB`. Path length 49. |
| <a id="route42B5"></a>[$42B5](calls/42.md#s42B5) `LCDSetXAutoInc` · [Branch trial](app-branches.md#gate42B5) | Branch path | a_cbl.8xk `0:4463` | Resume after CALL at `0:50E8` to reach `0:50EB`. Path length 52. |
| <a id="route42D6"></a>[$42D6](calls/42.md#s42D6) `FINDSYM_GET_SIZE` · [Branch trial](app-branches.md#gate42D6) | Unresolved | learnchk.8xk `1:412E` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route42EE"></a>[$42EE](calls/42.md#s42EE) `FINDPROGSYM` · [Branch trial](app-branches.md#gate42EE) | Branch path | startup.8xk `0:5583` | Fall through JP Z at `0:545B` to reach `0:545E`. Path length 13. |
| <a id="route434E"></a>[$434E](calls/43.md#s434E) `GET_FORM_NUM` · [Branch trial](app-branches.md#gate434E) | Data likely | datamin2.8xk `2:4EBC` | Word $4EEF ends a pointer table. CH3 starts the following text. |
| <a id="route435D"></a>[$435D](calls/43.md#s435D) `DELVAR3C` · [Branch trial](app-branches.md#gate435D) | Data likely | Axio    .8Xk `0:7E9C` | Isolated between runs of at least eight erased bytes. |
| <a id="route4363"></a>[$4363](calls/43.md#s4363) `IsFixedName` · [Branch trial](app-branches.md#gate4363) | Branch path | StkNinja.8xk `0:6477` | Fall through JR C at `0:6475` to reach `0:6477`. Path length 1. |
| <a id="route4399"></a>[$4399](calls/43.md#s4399) `FPOPREAL` · [Branch trial](app-branches.md#gate4399) | Branch path | learnchk.8xk `0:6F54` | Take JP NZ at `0:4478` to reach `0:4841`. Path length 22. |
| <a id="route4405"></a>[$4405](calls/44.md#s4405) `CPYCTO1FPS3` · [Branch trial](app-branches.md#gate4405) | Branch path | PlySmlt2.8xk `1:5962` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 67. |
| <a id="route44E9"></a>[$44E9](calls/44.md#s44E9) `isInSet` · [Branch trial](app-branches.md#gate44E9) | Unresolved | ourworld.8xk `3:663C` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route44F2"></a>[$44F2](calls/44.md#s44F2) `OffPageJump` · [Branch trial](app-branches.md#gate44F2) | Branch path | learnchk.8xk `1:6516` | Fall through JR Z at `0:724D` to reach `0:724F`. Path length 24. |
| <a id="route44F8"></a>[$44F8](calls/44.md#s44F8) `sFAIL` · [Branch trial](app-branches.md#gate44F8) | Unresolved | learnchk.8xk `1:4630` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route44FE"></a>[$44FE](calls/44.md#s44FE) `sOK` · [Branch trial](app-branches.md#gate44FE) | Branch path | a_cbl.8xk `0:446E` | Resume after CALL at `0:50E8` to reach `0:50EB`. Path length 56. |
| <a id="route4534"></a>[$4534](calls/45.md#s4534) `scrollUp` · [Branch trial](app-branches.md#gate4534) | Branch path | DoorsCS7.8xk `0:6FD7` | Take JP NZ at `0:4898` to reach `0:4962`. Path length 129. |
| <a id="route457F"></a>[$457F](calls/45.md#s457F) `rstrCurRow` · [Branch trial](app-branches.md#gate457F) | Unresolved | a_cbl.8xk `0:437B` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route459D"></a>[$459D](calls/45.md#s459D) `PUTBPATBUF` · [Branch trial](app-branches.md#gate459D) | Branch path | zstart 1.3.013_83.8xk `0:7328` | Fall through JP NZ at `0:5F4B` to reach `0:5F4E`. Path length 86. |
| <a id="route45A9"></a>[$45A9](calls/45.md#s45A9) `fdispEOL` · [Branch trial](app-branches.md#gate45A9) | Branch path | molweight.8xk `0:4C7B` | Fall through JR NZ at `0:4C79` to reach `0:4C7B`. Path length 1. |
| <a id="route45CD"></a>[$45CD](calls/45.md#s45CD) `PullDownChk` · [Branch trial](app-branches.md#gate45CD) | Branch path | PlySmlt2.8xk `0:5BD2` | Take JR Z at `0:5BB3` to reach `0:5BD2`. Path length 1. |
| <a id="route45DF"></a>[$45DF](calls/45.md#s45DF) `MenCatRet` · [Branch trial](app-branches.md#gate45DF) | Branch path | Omnicalc.8xk `0:64BB` | Take CALL Z at `0:6279` to reach `0:629C`. Path length 121. |
| <a id="route45E2"></a>[$45E2](calls/45.md#s45E2) `ClassifyMenuKey` · [Branch trial](app-branches.md#gate45E2) | Branch path | Weather.8xk `0:737D` | Fall through JP NZ at `0:727B` to reach `0:727E`. Path length 9. |
| <a id="route4639"></a>[$4639](calls/46.md#s4639) `GETL1TOOP2` · [Branch trial](app-branches.md#gate4639) | Unresolved | PlySmlt2.8xk `1:41DF` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route463F"></a>[$463F](calls/46.md#s463F) `GETL2TOP1A` · [Branch trial](app-branches.md#gate463F) | Branch path | PlySmlt2.8xk `1:41AE` | Take JR Z at `1:4172` to reach `1:418E`. Path length 15. |
| <a id="route468D"></a>[$468D](calls/46.md#s468D) `CPYTO3ES2` · [Branch trial](app-branches.md#gate468D) | Branch path | PlySmlt2.8xk `1:572D` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 97. |
| <a id="route469C"></a>[$469C](calls/46.md#s469C) `CPYTO3ES4` · [Branch trial](app-branches.md#gate469C) | Branch path | PlySmlt2.8xk `1:5632` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 16. |
| <a id="route46A5"></a>[$46A5](calls/46.md#s46A5) `CPYTO1ES4` · [Branch trial](app-branches.md#gate46A5) | Branch path | PlySmlt2.8xk `1:503C` | Fall through JR NZ at `1:5037` to reach `1:5039`. Path length 2. |
| <a id="route46C0"></a>[$46C0](calls/46.md#s46C0) `CPYTO1ES7` · [Branch trial](app-branches.md#gate46C0) | Branch path | PlySmlt2.8xk `1:53CA` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 50. |
| <a id="route46C3"></a>[$46C3](calls/46.md#s46C3) `CPYTO2ES8` · [Branch trial](app-branches.md#gate46C3) | Branch path | PlySmlt2.8xk `1:53D3` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 53. |
| <a id="route46CC"></a>[$46CC](calls/46.md#s46CC) `CPYTO2ES9` · [Branch trial](app-branches.md#gate46CC) | Branch path | PlySmlt2.8xk `1:597A` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 75. |
| <a id="route46CF"></a>[$46CF](calls/46.md#s46CF) `CPYTO2ES10` · [Branch trial](app-branches.md#gate46CF) | Branch path | PlySmlt2.8xk `1:5A30` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 92. |
| <a id="route46D2"></a>[$46D2](calls/46.md#s46D2) `CPYTO1ES10` · [Branch trial](app-branches.md#gate46D2) | Branch path | PlySmlt2.8xk `1:5A24` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 88. |
| <a id="route46D5"></a>[$46D5](calls/46.md#s46D5) `CPYTO2ES11` · [Branch trial](app-branches.md#gate46D5) | Branch path | PlySmlt2.8xk `1:51D6` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 57. |
| <a id="route46D8"></a>[$46D8](calls/46.md#s46D8) `CPYTO1ES11` · [Branch trial](app-branches.md#gate46D8) | Branch path | PlySmlt2.8xk `1:51F3` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 60. |
| <a id="route46DB"></a>[$46DB](calls/46.md#s46DB) `CPYTO2ES12` · [Branch trial](app-branches.md#gate46DB) | Branch path | PlySmlt2.8xk `1:51F0` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 59. |
| <a id="route46DE"></a>[$46DE](calls/46.md#s46DE) `CPYTO1ES12` · [Branch trial](app-branches.md#gate46DE) | Branch path | PlySmlt2.8xk `1:5298` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 89. |
| <a id="route46E1"></a>[$46E1](calls/46.md#s46E1) `CPYTO2ES13` · [Branch trial](app-branches.md#gate46E1) | Branch path | PlySmlt2.8xk `1:4F6D` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 48. |
| <a id="route4708"></a>[$4708](calls/47.md#s4708) `CPYO2TOES2` · [Branch trial](app-branches.md#gate4708) | Branch path | PlySmlt2.8xk `1:5142` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 15. |
| <a id="route472C"></a>[$472C](calls/47.md#s472C) `CPYO1TOES8` · [Branch trial](app-branches.md#gate472C) | Branch path | PlySmlt2.8xk `1:5816` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 31. |
| <a id="route472F"></a>[$472F](calls/47.md#s472F) `CPYO1TOES9` · [Branch trial](app-branches.md#gate472F) | Branch path | PlySmlt2.8xk `1:5232` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 70. |
| <a id="route4732"></a>[$4732](calls/47.md#s4732) `CPYO1TOES10` · [Branch trial](app-branches.md#gate4732) | Branch path | PlySmlt2.8xk `1:5788` | Take JP NZ at `1:49C5` to reach `1:5608`. Path length 34. |
| <a id="route4735"></a>[$4735](calls/47.md#s4735) `CPYO1TOES11` · [Branch trial](app-branches.md#gate4735) | Branch path | PlySmlt2.8xk `1:51BE` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 48. |
| <a id="route4738"></a>[$4738](calls/47.md#s4738) `CPYO1TOES12` · [Branch trial](app-branches.md#gate4738) | Branch path | PlySmlt2.8xk `1:51C8` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 52. |
| <a id="route473B"></a>[$473B](calls/47.md#s473B) `CPYO1TOES13` · [Branch trial](app-branches.md#gate473B) | Branch path | PlySmlt2.8xk `1:53A5` | Fall through JP NZ at `1:511D` to reach `1:5120`. Path length 43. |
| <a id="route474A"></a>[$474A](calls/47.md#s474A) `setTitlE` · [Branch trial](app-branches.md#gate474A) | Operand | datamin1.8xk `1:6F41` | Inside the instruction at `1:6F40`. The inline operand of ConvOP1 ($4AEF) starts with $EF. The next byte after that call is LD B,A. |
| <a id="route4750"></a>[$4750](calls/47.md#s4750) `RecallEd` · [Branch trial](app-branches.md#gate4750) | Branch path | datamin1.8xk `2:63AD` | Take JP NZ at `0:7643` to reach `0:768C`. Path length 22. |
| <a id="route4753"></a>[$4753](calls/47.md#s4753) `createNumEditBuf` · [Branch trial](app-branches.md#gate4753) | Branch path | a_cbl.8xk `0:42D4` | Resume after CALL at `0:50E8` to reach `0:50EB`. Path length 63. |
| <a id="route4759"></a>[$4759](calls/47.md#s4759) `CallCommon` · [Branch trial](app-branches.md#gate4759) | Unresolved | a_cbl.8xk `0:4306` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4762"></a>[$4762](calls/47.md#s4762) `fDel` · [Branch trial](app-branches.md#gate4762) | Unresolved | a_cbl.8xk `0:4338` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4765"></a>[$4765](calls/47.md#s4765) `fClear` · [Branch trial](app-branches.md#gate4765) | Branch path | ctlghelp.8xk `0:5C2D` | Fall through JR NZ at `0:5C2A` to reach `0:5C2C`. Path length 2. |
| <a id="route4780"></a>[$4780](calls/47.md#s4780) `numError02` · [Branch trial](app-branches.md#gate4780) | Branch path | datamin1.8xk `2:65BC` | Take JP NZ at `0:7643` to reach `0:768C`. Path length 76. |
| <a id="route4807"></a>[$4807](calls/48.md#s4807) `TraceOff` · [Branch trial](app-branches.md#gate4807) | Branch path | a_cbl.8xk `0:539C` | Take JR Z at `0:51EA` to reach `0:5221`. Path length 106. |
| <a id="route4810"></a>[$4810](calls/48.md#s4810) `GRDECODA` · [Branch trial](app-branches.md#gate4810) | Branch path | a_cbl.8xk `0:533D` | Take JR Z at `0:51EA` to reach `0:5221`. Path length 96. |
| <a id="route4831"></a>[$4831](calls/48.md#s4831) `GRReset` · [Branch trial](app-branches.md#gate4831) | Unresolved | Reuben3.8xk `0:75D5` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route48CD"></a>[$48CD](calls/48.md#s48CD) `dspmattable` · [Branch trial](app-branches.md#gate48CD) | Operand | Swords2.8Xk `0:489A` | Inside the instruction at `0:4898`. The observed LD HL,$EF40 uses $EF as the high byte. |
| <a id="route48D6"></a>[$48D6](calls/48.md#s48D6) `parseEditBuf` · [Branch trial](app-branches.md#gate48D6) | Unresolved | a_cbl.8xk `0:4340` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route491E"></a>[$491E](calls/49.md#s491E) `BUFPEEK3` · [Branch trial](app-branches.md#gate491E) | Branch path | learnchk.8xk `0:4CD4` | Take JR NC at `0:4391` to reach `0:43B7`. Path length 52. |
| <a id="route4933"></a>[$4933](calls/49.md#s4933) `IsAtBtm` · [Branch trial](app-branches.md#gate4933) | Branch path | molweight.8xk `0:4E66` | Take JP Z at `0:4DEB` to reach `0:4E62`. Path length 2. |
| <a id="route494B"></a>[$494B](calls/49.md#s494B) `cursorToOffset` · [Branch trial](app-branches.md#gate494B) | Branch path | datamin1.8xk `2:65C4` | Take JP NZ at `0:7643` to reach `0:768C`. Path length 79. |
| <a id="route495A"></a>[$495A](calls/49.md#s495A) `DispHead` · [Branch trial](app-branches.md#gate495A) | Branch path | molweight.8xk `0:4E27` | Take JP Z at `0:4DFA` to reach `0:4E15`. Path length 3. |
| <a id="route4963"></a>[$4963](calls/49.md#s4963) `setupEditCmd` · [Branch trial](app-branches.md#gate4963) | Branch path | zstart 1.3.013_83.8xk `0:611B` | Fall through JP NZ at `0:5F4B` to reach `0:5F4E`. Path length 18. |
| <a id="route497E"></a>[$497E](calls/49.md#s497E) `FormDisp` · [Branch trial](app-branches.md#gate497E) | Unresolved | units.8xk `0:56AA` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route49BD"></a>[$49BD](calls/49.md#s49BD) `DisplstName` · [Branch trial](app-branches.md#gate49BD) | Unresolved | ab5.8xk `2:54EC` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route49DE"></a>[$49DE](calls/49.md#s49DE) `DispErrorScreen` · [Branch trial](app-branches.md#gate49DE) | Branch path | chihelp.8xk `0:4136` | Fall through JR NZ at `0:4134` to reach `0:4136`. Path length 1. |
| <a id="route49E1"></a>[$49E1](calls/49.md#s49E1) `POPCX` · [Branch trial](app-branches.md#gate49E1) | Unresolved | graph3.8xk `0:46F4` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4A02"></a>[$4A02](calls/4A.md#s4A02) `ConvKeyToTok` · [Branch trial](app-branches.md#gate4A02) | Unresolved | Grammer.8xk `0:4741` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4A0E"></a>[$4A0E](calls/4A.md#s4A0E) `SendSkipExitPacket` · [Branch trial](app-branches.md#gate4A0E) | Branch path | datamin1.8xk `0:5CAF` | Fall through JP NZ at `0:577C` to reach `0:577F`. Path length 140. |
| <a id="route4A1A"></a>[$4A1A](calls/4A.md#s4A1A) `keyscnlnk` · [Branch trial](app-branches.md#gate4A1A) | Branch path | worldgeo.8xk `0:5219` | Fall through JR Z at `0:5217` to reach `0:5219`. Path length 1. |
| <a id="route4A65"></a>[$4A65](calls/4A.md#s4A65) `ZIfRclHandler` · [Branch trial](app-branches.md#gate4A65) | Branch path | Omnicalc.8xk `0:62A2` | Take CALL Z at `0:6279` to reach `0:629C`. Path length 4. |
| <a id="route4A7D"></a>[$4A7D](calls/4A.md#s4A7D) `CatalogChk` · [Branch trial](app-branches.md#gate4A7D) | Branch path | zstart 1.3.013_83.8xk `0:62FA` | Fall through JP NZ at `0:5F4B` to reach `0:5F4E`. Path length 35. |
| <a id="route4A80"></a>[$4A80](calls/4A.md#s4A80) `QUAD` · [Branch trial](app-branches.md#gate4A80) | Unresolved | rage.8xk `1:7F8B` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4B5B"></a>[$4B5B](calls/4B.md#s4B5B) `PUSH2BOPER` · [Branch trial](app-branches.md#gate4B5B) | Unresolved | mimas.8xk `0:5E78` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4B82"></a>[$4B82](calls/4B.md#s4B82) `ResetStacks` · [Branch trial](app-branches.md#gate4B82) | Branch path | zstart 1.3.013_83.8xk `0:6574` | Fall through JP NZ at `0:5B7C` to reach `0:5B7F`. Path length 29. |
| <a id="route4BA0"></a>[$4BA0](calls/4B.md#s4BA0) `LogGamma` · [Branch trial](app-branches.md#gate4BA0) | Unresolved | omnicalc.8xk `0:54E3` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4C51"></a>[$4C51](calls/4C.md#s4C51) `ExecuteApp` · [Branch trial](app-branches.md#gate4C51) | Branch path | omnicalc.8xk `0:78E4` | Fall through JR NZ at `0:78C5` to reach `0:78C7`. Path length 13. |
| <a id="route4C6C"></a>[$4C6C](calls/4C.md#s4C6C) `cxRedisp` · [Branch trial](app-branches.md#gate4C6C) | Branch path | learnchk.8xk `1:4710` | Take JP NZ at `0:4478` to reach `0:4841`. Path length 94. |
| <a id="route4C9C"></a>[$4C9C](calls/4C.md#s4C9C) `HandleLinkActivity` · [Branch trial](app-branches.md#gate4C9C) | Branch path | SmartPad_v21.8xk `0:4117` | Fall through JP Z at `0:4092` to reach `0:4095`. Path length 45. |
| <a id="route4CA5"></a>[$4CA5](calls/4C.md#s4CA5) `initsmalleditline` · [Branch trial](app-branches.md#gate4CA5) | Branch path | easydata.8xk `0:47E8` | Take JR NZ at `0:47D2` to reach `0:47E8`. Path length 1. |
| <a id="route4CAE"></a>[$4CAE](calls/4C.md#s4CAE) `SGetTokString` · [Branch trial](app-branches.md#gate4CAE) | Branch path | learnchk.8xk `0:4CDA` | Take JR NC at `0:4391` to reach `0:43B7`. Path length 56. |
| <a id="route4CBA"></a>[$4CBA](calls/4C.md#s4CBA) `RestoreEditorDisplay` · [Branch trial](app-branches.md#gate4CBA) | Pointer table | easydata_swedish.8xk `0:485F` | Pointer at $4849 and an adjacent pointer address consecutive B_JUMP stubs. |
| <a id="route4CC0"></a>[$4CC0](calls/4C.md#s4CC0) `RestoreEditorFrame` · [Branch trial](app-branches.md#gate4CC0) | Stub sequence | easydata_swedish.8xk `0:4855` | Between two other B_JUMP instructions spaced five bytes apart. Entry through a pointer is unconfirmed. |
| <a id="route4CC3"></a>[$4CC3](calls/4C.md#s4CC3) `SaveEditorDisplay` · [Branch trial](app-branches.md#gate4CC3) | Pointer table | sctoolpt.8xk `0:555D` | Pointer at $554D and an adjacent pointer address consecutive B_JUMP stubs. |
| <a id="route4CC6"></a>[$4CC6](calls/4C.md#s4CC6) `EnterSmallEditor` · [Branch trial](app-branches.md#gate4CC6) | Pointer table | easydata_swedish.8xk `0:4864` | Pointer at $484B and an adjacent pointer address consecutive B_JUMP stubs. |
| <a id="route4CCC"></a>[$4CCC](calls/4C.md#s4CCC) `RenderEditorTail` · [Branch trial](app-branches.md#gate4CCC) | Branch path | learnchk.8xk `1:424F` | Take JP NZ at `0:4478` to reach `0:4841`. Path length 57. |
| <a id="route4CDB"></a>[$4CDB](calls/4C.md#s4CDB) `initsmalleditBox` · [Branch trial](app-branches.md#gate4CDB) | Branch path | learnchk.8xk `1:418B` | Take JR NC at `0:4A17` to reach `0:49A7`. Path length 67. |
| <a id="route4CEA"></a>[$4CEA](calls/4C.md#s4CEA) `InitializeEquationEditor` · [Branch trial](app-branches.md#gate4CEA) | Unresolved | learnchk.8xk `1:475C` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4D05"></a>[$4D05](calls/4D.md#s4D05) `RedrawFollowingText` · [Branch trial](app-branches.md#gate4D05) | Branch path | learnchk.8xk `1:424A` | Take JP NZ at `0:4478` to reach `0:4841`. Path length 57. |
| <a id="route4D0E"></a>[$4D0E](calls/4D.md#s4D0E) `WalkCountedField` · [Branch trial](app-branches.md#gate4D0E) | Unresolved | Elimination.8xk `8:66A7` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4D26"></a>[$4D26](calls/4D.md#s4D26) `AppScreenUpDown` · [Branch trial](app-branches.md#gate4D26) | Branch path | learnchk.8xk `0:5882` | Take JR NC at `0:452B` to reach `0:45AB`. Path length 11. |
| <a id="route4D29"></a>[$4D29](calls/4D.md#s4D29) `AppScreenUpDown1` · [Branch trial](app-branches.md#gate4D29) | Branch path | sctoolpt.8xk `0:5097` | Fall through JR NZ at `0:4A72` to reach `0:4A74`. Path length 7. |
| <a id="route4D2C"></a>[$4D2C](calls/4D.md#s4D2C) `CheckEditorRestore` · [Branch trial](app-branches.md#gate4D2C) | Pointer table | easydata_swedish.8xk `0:4869` | Pointer at $484D and an adjacent pointer address consecutive B_JUMP stubs. |
| <a id="route4D32"></a>[$4D32](calls/4D.md#s4D32) `initsmalleditlineop1` · [Branch trial](app-branches.md#gate4D32) | Branch path | easydata.8xk `0:47DA` | Fall through JR NZ at `0:47D8` to reach `0:47DA`. Path length 1. |
| <a id="route4D3B"></a>[$4D3B](calls/4D.md#s4D3B) `ResetAndQueueEditorText` · [Branch trial](app-branches.md#gate4D3B) | Unresolved | learnchk.8xk `1:40DF` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4D3E"></a>[$4D3E](calls/4D.md#s4D3E) `StartDialogWithIndex` · [Branch trial](app-branches.md#gate4D3E) | Unresolved | 3DEngine.8xk `0:526B` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4D47"></a>[$4D47](calls/4D.md#s4D47) `AppStartMouse` · [Branch trial](app-branches.md#gate4D47) | Unresolved | calcsys.8xk `0:490C` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4D4A"></a>[$4D4A](calls/4D.md#s4D4A) `PrepareThenWaitForKey` · [Branch trial](app-branches.md#gate4D4A) | Unresolved | Reuben3.8xk `2:4C8F` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4D65"></a>[$4D65](calls/4D.md#s4D65) `AppUpdateMouse` · [Branch trial](app-branches.md#gate4D65) | Unresolved | calcsys.8xk `0:490F` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4D6B"></a>[$4D6B](calls/4D.md#s4D6B) `RestoreTextState` · [Branch trial](app-branches.md#gate4D6B) | Branch path | learnchk.8xk `1:470D` | Take JP NZ at `0:4478` to reach `0:4841`. Path length 93. |
| <a id="route4DCB"></a>[$4DCB](calls/4D.md#s4DCB) `DeleteApp` · [Branch trial](app-branches.md#gate4DCB) | Branch path | Axe.8xk `0:747B` | Fall through JP C at `0:43E6` to reach `0:43E9`. Path length 52. |
| <a id="route4DEF"></a>[$4DEF](calls/4D.md#s4DEF) `InvokeCellOverride` · [Branch trial](app-branches.md#gate4DEF) | Unresolved | ourworld.8xk `3:4694` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4DFE"></a>[$4DFE](calls/4D.md#s4DFE) `BlinkCell` · [Branch trial](app-branches.md#gate4DFE) | Unresolved | theone.8xk `6:599F` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4E13"></a>[$4E13](calls/4E.md#s4E13) `BlinkCellToOffNoLookUp` · [Branch trial](app-branches.md#gate4E13) | Unresolved | ab5.8xk `5:76A8` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4E5E"></a>[$4E5E](calls/4E.md#s4E5E) `ReadProgramString` · [Branch trial](app-branches.md#gate4E5E) | Unresolved | Axe.8xk `1:661F` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route4E82"></a>[$4E82](calls/4E.md#s4E82) `ParsePrgmName` · [Branch trial](app-branches.md#gate4E82) | Branch path | CalcUtil.8xk `0:6ACA` | Fall through JP C at `0:6A35` to reach `0:6A38`. Path length 73. |
| <a id="route4EF1"></a>[$4EF1](calls/4E.md#s4EF1) `SendAck` · [Branch trial](app-branches.md#gate4EF1) | Branch path | PlySmlt2.8xk `0:4E53` | Fall through JR Z at `0:4E42` to reach `0:4E44`. Path length 6. |
| <a id="route4F51"></a>[$4F51](calls/4F.md#s4F51) `GetHookByte` · [Branch trial](app-branches.md#gate4F51) | Branch path | learnchk.8xk `1:64F7` | Fall through JR Z at `0:724D` to reach `0:724F`. Path length 16. |
| <a id="route4F54"></a>[$4F54](calls/4F.md#s4F54) `GetBytePaged` · [Branch trial](app-branches.md#gate4F54) | Branch path | noshell.8xk `0:4B40` | Take CALL NZ at `0:4B23` to reach `0:4B3D`. Path length 4. |
| <a id="route4FA5"></a>[$4FA5](calls/4F.md#s4FA5) `EmitDecimalByte` · [Branch trial](app-branches.md#gate4FA5) | Branch path | Norsk_v240.8xk `0:47A8` | Take JP Z at `0:43C4` to reach `0:47A0`. Path length 4. |
| <a id="route4FC3"></a>[$4FC3](calls/4F.md#s4FC3) `InitializeWindowContext` · [Branch trial](app-branches.md#gate4FC3) | Branch byte | fin83f.8xk `0:61A5` | The $EF fits the preceding relative branch as a displacement of −17. |
| <a id="route4FDE"></a>[$4FDE](calls/4F.md#s4FDE) `UnarchiveVar` · [Branch trial](app-branches.md#gate4FDE) | Branch path | mimas.8xk `1:436B` | Take JR NZ at `1:437F` to reach `1:434F`. Path length 15. |
| <a id="route4FF0"></a>[$4FF0](calls/4F.md#s4FF0) `RunGraphingHook` · [Branch trial](app-branches.md#gate4FF0) | Unresolved | Elimination.8xk `4:5177` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5014"></a>[$5014](calls/50.md#s5014) `ArcChk` · [Branch trial](app-branches.md#gate5014) | Branch path | MIRAGEOS.8xk `0:701A` | Take JP Z at `0:5AC4` to reach `0:60F6`. Path length 13. |
| <a id="route5044"></a>[$5044](calls/50.md#s5044) `EnableCatalog1Hook` · [Branch trial](app-branches.md#gate5044) | Unresolved | Reuben3.8xk `2:6E5B` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5095"></a>[$5095](calls/50.md#s5095) `FindSwapSector` · [Branch trial](app-branches.md#gate5095) | Branch path | Adjstris.8xk `0:4281` | Resume after CALL at `0:4265` to reach `0:4268`. Path length 10. |
| <a id="route50A4"></a>[$50A4](calls/50.md#s50A4) `ForceGraphKeypress` · [Branch trial](app-branches.md#gate50A4) | Branch path | easydata.8xk `0:6032` | Fall through JP NZ at `0:51D5` to reach `0:51D8`. Path length 35. |
| <a id="route50BC"></a>[$50BC](calls/50.md#s50BC) `GetAppBasePage` · [Branch trial](app-branches.md#gate50BC) | Branch path | graph3.8xk `0:41D8` | Fall through JR Z at `0:40D6` to reach `0:40D8`. Path length 12. |
| <a id="route50CB"></a>[$50CB](calls/50.md#s50CB) `PrepareFlashOperation` · [Branch trial](app-branches.md#gate50CB) | Unresolved | Nspire8x.8xk `0:6131` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route50CE"></a>[$50CE](calls/50.md#s50CE) `EnableSilentLinkHook` · [Branch trial](app-branches.md#gate50CE) | Branch path | learnchk.8xk `0:7287` | Take JR NZ at `0:726F` to reach `0:7276`. Path length 7. |
| <a id="route50EF"></a>[$50EF](ti84plus/added.md#os50EF) `FindAppLibraryEntry` · [Branch trial](app-branches.md#gate50EF) | Data likely | CookClik.8xk `0:5949` | The apparent selector consumes the P of Portal in a list of titles. |
| <a id="route50F2"></a>[$50F2](ti84plus/added.md#os50F2) `SendUSBBuffer` · [Branch trial](app-branches.md#gate50F2) | Unresolved | DoorsCS7.8xk `0:63DB` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5125"></a>[$5125](ti84plus/added.md#os5125) `InitializeHomePrograms` · [Branch trial](app-branches.md#gate5125) | Branch path | zstart 1.3.013_83.8xk `0:610B` | Fall through JP NZ at `0:5F4B` to reach `0:5F4E`. Path length 28. |
| <a id="route514F"></a>[$514F](ti84plus/added.md#os514F) `getDate` · [Branch trial](app-branches.md#gate514F) | Unresolved | usb8x.8xk `0:5B69` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route515B"></a>[$515B](ti84plus/added.md#os515B) `getTime` · [Branch trial](app-branches.md#gate515B) | Unresolved | usb8x.8xk `0:5BAC` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route516A"></a>[$516A](ti84plus/added.md#os516A) `SetCalendarDate` · [Branch trial](app-branches.md#gate516A) | Unresolved | BBC BASIC.8xk `2:703F` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5170"></a>[$5170](ti84plus/added.md#os5170) `SetClockTime` · [Branch trial](app-branches.md#gate5170) | Unresolved | BBC BASIC.8xk `2:706C` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route520C"></a>[$520C](ti84plus/added.md#os520C) `CheckYEditorDown` · [Branch trial](app-branches.md#gate520C) | Unresolved | ourworld.8xk `4:6648` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5221"></a>[$5221](ti84plus/added.md#os5221) `Chk_Batt_Level` · [Branch trial](app-branches.md#gate5221) | Branch path | CMDv2.8xk `0:52F9` | Fall through JP NZ at `0:52ED` to reach `0:52F0`. Path length 6. |
| <a id="route5272"></a>[$5272](ti84plus/added.md#os5272) `StartTimer` · [Branch trial](app-branches.md#gate5272) | Unresolved | Nspire8x.8xk `0:55CA` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5293"></a>[$5293](ti84plus/added.md#os5293) `StartUSBTransfer` · [Branch trial](app-branches.md#gate5293) | Branch path | usb8x.8xk `0:4446` | Fall through RET C at `0:525D` to reach `0:525E`. Path length 27. |
| <a id="route52ED"></a>[$52ED](ti84plus/added.md#os52ED) `DeleteInvalidApps` · [Branch trial](app-branches.md#gate52ED) | Branch byte | mimas.8xk `0:6FAA` | The $EF fits the preceding relative branch as a displacement of −17. |
| <a id="route5302"></a>[$5302](ti84plus/added.md#os5302) `SetupHome` · [Branch trial](app-branches.md#gate5302) | Unresolved | Passutil.8Xk `1:48B1` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5308"></a>[$5308](ti84plus/added.md#os5308) `QueueEightByteReport` · [Branch trial](app-branches.md#gate5308) | Branch path | SmartPad_v21.8xk `0:4432` | Fall through JP Z at `0:4092` to reach `0:4095`. Path length 54. |
| <a id="route530B"></a>[$530B](ti84plus/added.md#os530B) `Set9C75Bit3` · [Branch trial](app-branches.md#gate530B) | Branch path | SmartPad_v21.8xk `0:40A5` | Fall through JP Z at `0:4092` to reach `0:4095`. Path length 7. |
| <a id="route5311"></a>[$5311](ti84plus/added.md#os5311) `ResetDeviceRequest` · [Branch trial](app-branches.md#gate5311) | Branch path | SmartPad_v21.8xk `0:40A8` | Fall through JP Z at `0:4092` to reach `0:4095`. Path length 8. |
| <a id="route531D"></a>[$531D](ti84plus/added.md#os531D) `GetRestrictionsOptions` · [Branch trial](app-branches.md#gate531D) | Unresolved | Passutil.8Xk `1:46F7` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5326"></a>[$5326](ti84plus/added.md#os5326) `FindAppCustom` · [Branch trial](app-branches.md#gate5326) | Unresolved | Elimination.8xk `8:46E8` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route540D"></a>[$540D](ti84plus/added.md#os540D) `PutAwayFirst` · [Branch trial](app-branches.md#gate540D) | Unresolved | ab5.8xk `2:5BBA` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route5410"></a>[$5410](ti84plus/added.md#os5410) `ShowShortcutTip` · [Branch trial](app-branches.md#gate5410) | Unresolved | Passutil.8Xk `1:4716` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route8021"></a>[$8021](calls/80.md#s8021) `WriteAByte` · [Branch trial](app-branches.md#gate8021) | Unresolved | zstart 1.3.013_83.8xk `0:4A0C` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route802A"></a>[$802A](calls/80.md#s802A) `ZeroToCertificate` · [Branch trial](app-branches.md#gate802A) | Operand | MtSTrain.8xk `1:4C8A` | Inside the instruction at `1:4C89`. The $EF fits the preceding relative branch as a displacement of −17. |
| <a id="route8039"></a>[$8039](calls/80.md#s8039) `ImmediateReturn` · [Branch trial](app-branches.md#gate8039) | Unresolved | DsrtBus2.8xk `0:5B97` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route8042"></a>[$8042](calls/80.md#s8042) `Mult8By8` · [Branch trial](app-branches.md#gate8042) | Branch path | zstart 1.3.013_83.8xk `0:518D` | Take JR Z at `0:5159` to reach `0:517F`. Path length 8. |
| <a id="route804B"></a>[$804B](calls/80.md#s804B) `Divide16By16` · [Branch trial](app-branches.md#gate804B) | Branch path | zstart 1.3.013_83.8xk `0:696F` | Fall through JR NZ at `0:41BF` to reach `0:41C1`. Path length 58. |
| <a id="route8054"></a>[$8054](calls/80.md#s8054) `FlashToRAM2` · [Branch trial](app-branches.md#gate8054) | Unresolved | zstart 1.3.013_83.8xk `0:46D3` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route8057"></a>[$8057](calls/80.md#s8057) `GetCertificateStart` · [Branch trial](app-branches.md#gate8057) | Branch path | Axe.8xk `0:7545` | Fall through JP C at `0:43E6` to reach `0:43E9`. Path length 171. |
| <a id="route805A"></a>[$805A](calls/80.md#s805A) `GetFieldSize` · [Branch trial](app-branches.md#gate805A) | Branch path | noshell.8xk `0:603E` | Fall through JR Z at `0:5FFD` to reach `0:5FFF`. Path length 27. |
| <a id="route8075"></a>[$8075](calls/80.md#s8075) `FindOSHeaderSubField` · [Branch trial](app-branches.md#gate8075) | Branch path | graph3.8xk `0:4186` | Fall through JR Z at `0:40D6` to reach `0:40D8`. Path length 11. |
| <a id="route807E"></a>[$807E](calls/80.md#s807E) `GetCalcSerial` · [Branch trial](app-branches.md#gate807E) | Branch path | MtSTrain.8xk `0:5C24` | Resume after CALL at `0:4476` to reach `0:4479`. Path length 33. |
| <a id="route8084"></a>[$8084](calls/80.md#s8084) `EraseFlashPage` · [Branch trial](app-branches.md#gate8084) | Branch path | Axe.8xk `0:44EB` | Fall through JP C at `0:43E6` to reach `0:43E9`. Path length 43. |
| <a id="route808D"></a>[$808D](calls/80.md#s808D) `MD5Init` · [Branch trial](app-branches.md#gate808D) | Branch path | krolypto.8xk `0:61F3` | Fall through JR NZ at `0:44E9` to reach `0:44EB`. Path length 27. |
| <a id="route8090"></a>[$8090](calls/80.md#s8090) `MD5Update` · [Branch trial](app-branches.md#gate8090) | Branch path | krolypto.8xk `0:61FC` | Fall through JR NZ at `0:44E9` to reach `0:44EB`. Path length 30. |
| <a id="route809F"></a>[$809F](calls/80.md#s809F) `SetupAppPubKey` · [Branch trial](app-branches.md#gate809F) | Unresolved | ctlghelp.8xk `0:5DA6` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route80AB"></a>[$80AB](calls/80.md#s80AB) `FindAppHeaderSubField` · [Branch trial](app-branches.md#gate80AB) | Branch path | noshell.8xk `0:6035` | Fall through JR Z at `0:5FFD` to reach `0:5FFF`. Path length 21. |
| <a id="route80B1"></a>[$80B1](calls/80.md#s80B1) `Div32By16` · [Branch trial](app-branches.md#gate80B1) | Branch path | CMDv2.8xk `0:63E2` | Fall through JP NZ at `0:5805` to reach `0:5808`. Path length 24. |
| <a id="route80B7"></a>[$80B7](calls/80.md#s80B7) `GetBootVer` · [Branch trial](app-branches.md#gate80B7) | Unresolved | worldgeo.8xk `2:56D2` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route80BA"></a>[$80BA](calls/80.md#s80BA) `GetHWVer` · [Branch trial](app-branches.md#gate80BA) | Branch path | CMDv2.8xk `0:63C0` | Fall through JP NZ at `0:5805` to reach `0:5808`. Path length 10. |
| <a id="route80C6"></a>[$80C6](calls/80.md#s80C6) `WriteAByteSafe` · [Branch trial](app-branches.md#gate80C6) | Unresolved | Axe.8xk `1:5574` | No trace or direct branch path. Check indirect dispatch or data use. |
| <a id="route80CF"></a>[$80CF](calls/80.md#s80CF) `SetFlashLowerBound` · [Branch trial](app-branches.md#gate80CF) | Unresolved | Axe.8xk `1:55B0` | No trace or direct branch path. Check indirect dispatch or data use. |
