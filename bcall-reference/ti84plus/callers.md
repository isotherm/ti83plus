# Monochrome TI-84 Plus · Caller state and replay on 2.53MP

[2.53MP overview](README.md) · [Quick reference](quick.md) · [Added selectors](added.md) · [Shared selectors](shared.md) · [MathPrint traces](mathprint.md) · [ROM index](rom.md) · [Changed calls](comparison.md) · [Caller replays](callers.md) · [Trials](trials.md)

All **403 completed visits** to these 36 destinations matched their in-memory replays. The keypad reached 28, TI-BASIC test programs supplied six more and TI Catalog Help called the last two. All 36 have actual caller states. The totals include supplemental direct and prepared tests. The two deliberately offset clock controls are counted separately.

## Why the $5215 replay differed

The digits and zoom sessions create prgmA with graphical Input and use TRACE before entering digits or opening ZOOM. While waiting for a key, $06:49B3 executes IN A,($45). TilEm 2.0 reads host time here when the RTC is enabled. The next instruction masks the low two bits. Zero takes a path that can set bit 5 of $8A2F. A nonzero value clears it.

With only the replay clock advanced one second, both runs first diverged at recorded boundary 341,844. At $06:49B5 the clock read had produced A = $80 versus $81 at the same CPU cycle. Both returned to $068E with exactly one different RAM byte, $8A2F = $60 versus $40. This reproduces the original physical RAM offset $4A2F. The bit belongs to the clock check during the wait. It does not report a parser error.

The [harness](caller.c) fixes host time for this test and reproduces complete press, release and idle intervals, including the timer already active at entry. This also avoids the old single-step loop changing HALT timing or exhausting its step limit. At each recorded execution boundary inside $5215 it checks mapped PC, CPU clock, SP and AF. The comparison below ends with the full state checks described next. It does not test real-time clock accuracy.

| Session | Matched execution boundaries | Exit PC | RAM bytes different with +1 second |
|---|---:|---|---|
| digits | 1,415,999 | $068E | 1 ($8A2F) |
| zoom | 1,385,430 | $068E | 1 ($8A2F) |
| manual | 1,978,241 | $068E | Not run |

## Manual-Fit and numerical graph entry

Open STAT → CALC → Manual-Fit, move down and right, press ENTER, move right and up, then press ENTER. Typing 1 starts editing the slope. The next key 2 reaches [$52A5](added.md#os52A5) with A = $90 and the text shadow shows m:12. ENTER reaches it with A = $05 and the graph redraws with slope 12. The test checks the LCD and both flag transitions. The original graphical Input comparison remains a separate control. Its ordinary arrow keys left the bit clear.

## How to read the evidence

The [recorder](caller.c) stops at the physical address **before** the first instruction, including when TI-OS reaches it by a jump or by falling through. It copies the calculator and replays later key transitions at their recorded CPU times. At the same PC and stack depth it compares the Z80 register file, 128 KiB of RAM, LCD memory and bank mapping. This checks reproducibility. The separate checks on screen contents, variables and control flow test what the routine accomplished. Changed RAM bytes count locations whose values differ between entry and exit, including stack scratch space. Peripheral timing and untested inputs remain outside the comparison.

The predecessor is the last instruction observed, tracing back through recognized bank dispatchers to the issuing instruction. It need not be a CALL. A shared address such as $5206/$4780 cannot identify which spelling the caller intended. Most banked routines return first to $00:2B5A. For a parser continuation with no return word, $9D8D is the end of the entire test program. For $52A5 the endpoint is the graph loop with the original SP. Registers at these later endpoints belong to the enclosing operation.

Run [captures.py](captures.py) to regenerate the sessions. Steps are one-based, including the 16 startup events (17 for classicmenu) for keypad runs. The recorder samples up to six entries per destination per run and skips recursive entries while a copy is active. Only completed visits count. The first snapshot per session and destination is saved locally as `.cache/84/entry-SESSION-XXXX.sav` for inspection with the same installed image. Replays use live copies. The saved files and raw logs stay local.

## Keypad replay

The calculator started from reset. The key sequences opened ordinary TI-OS screens and supplied the input.

<a id="capture5134"></a>

### [$5134](added.md#os5134) · PromptGroupName

Prepare a GROUP name prompt. Clear $9652 and bit 4 at IY+$0C, copy the eight-byte block beginning with GROUP and a zero into OP3, then transfer to $00:31D2. Opening GROUP from the memory menu displayed Name= and returned through the bank dispatcher. The next step belongs to the name editor.

**1 matched** across all runs. Selected session `group` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 20 | 00:39BE | `595D 40BB 85A9 39BE 6588` | 2B5A | `0044 0000 0005 84CF 6588` | 114 |

<a id="capture513D"></a>

### [$513D](added.md#os513D) · DispatchFinanceCode

Select the routine for a Finance operation already prepared in workspace. A = $20–$2C indexes 13 little-endian addresses at $39:735B. In TI’s include the first five codes are tFinFPMT, tFinFI, tFinFPV, tFinFN and tFinFFV. All 256 inputs were checked through the selected PC or the $272A error entry. Programs 7 and 8 used N = 12, PV = 120 and zero interest. The payment result was −10 and the future value with PMT = 0 was −120, both nine-byte TI floating-point values in OP1.

**3 matched** across all runs. Selected session `finance` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 32 | 39:7344 | `2408 0000 8481 9E67 56D8` | 2B5A | `008A 0009 8483 9E5E 56D8` | 55 |

<a id="capture5140"></a>

### [$5140](added.md#os5140) · PrepareFinanceCalculation

Copy seven nine-byte TI reals, fin_N through fin_CY, from $9055 to $97B1 before dispatching through $513D. If bit 1 of $89F3 is set, mark bit 6 in each original type byte after copying. The interest calculation ($21) skips $39:76F0. The payment case ($20) enters it. In the TVM Solver, solving for FV with 12 periods, PV = 120, I% = 0 and PMT = 0 reached this entry with A = $24. Execution fell through to $513D and displayed −120.

**3 matched** across all runs. Selected session `finance` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 32 | 00:3640 | `2408 FCDF 0004 4A7C 56D8` | 2B5A | `008A 0009 8483 9E5E 56D8` | 75 |

<a id="capture51B5"></a>

### [$51B5](added.md#os51B5) · HandleTableKey

Handle a key while the table is open. A = kTable ($4A) returns immediately with Z set, avoiding a second activation of TABLE. A = 0 and kRight reach the mode check at $05:79CD. Later branches can redraw the bottom of the table. With TABLE active, down, up, left and right all returned to $08FE. Down changed X from 0 to 1 and up restored 0. Both returned AF = $0044.

**6 matched** across all runs. Selected session `table` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 18 | 00:0900 | `4A22 4A5C FE01 6E83 8469` | 08FE | `4A42 4A5C FE01 6E83 8469` | 0 |
| 19 | 00:0900 | `049B 045C 0001 6E83 8469` | 08FE | `0044 0001 FE01 0207 8469` | 76 |
| 20 | 00:0900 | `039B 0301 0001 6E83 8469` | 08FE | `0044 0001 FE01 0207 8469` | 37 |
| 21 | 00:0900 | `019B 0101 0001 6E83 8469` | 08FE | `0044 015B 0002 9E5B 8469` | 25 |
| 22 | 00:0900 | `029B 025B 0002 6E83 8469` | 08FE | `0044 025B 0002 91DC 8469` | 6 |
| 23 | 00:0900 | `049B 045B 0002 6E83 8469` | 08FE | `0044 0001 FE01 0207 8469` | 38 |

<a id="capture51BB"></a>

### [$51BB](added.md#os51BB) · HandleStatPlotKey

Handle a stat plot editor key. kEnter and kAlphaEnter (5 and 6) go through $51BE to leave ALPHA and insert mode. Other keys continue at $05:4C06. ENTER and the vertical arrows returned to the monitor at $08FE while editing the plot lists.

**4 matched** across all runs. Selected session `plot` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 37 | 00:2B83 | `059B 0513 01CA 5E46 62B3` | 08FE | `0208 0000 84CA 84C7 62B3` | 80 |
| 38 | 00:2B83 | `049B 0413 01CA 5E46 62B3` | 08FE | `6E20 0000 006E 62EC 62EC` | 75 |
| 41 | 00:2B83 | `039B 0313 01CA 5E46 62EE` | 08FE | `0208 0000 84CA 84C7 62EE` | 77 |
| 42 | 00:2B83 | `059B 0513 01CA 5E46 62EE` | 08FE | `0208 0000 84CA 84C7 62EE` | 64 |

<a id="capture5206"></a>

### [$5206](added.md#os5206) · RecoverNumericEdit

Same ROM entry as numError02 ($4780). Recover from an error during numeric entry. With the edit buffer closed the OS installed $03:49DB as its local error handler in both modes. Recovery with an existing edit buffer takes a different path. After Xmin = 1/0 raised an error, choosing Goto reopened WINDOW with the expression intact at row 1, column 9. The shared destination alone cannot distinguish the two selectors.

**2 matched** across all runs. Selected session `window` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 22 | 00:2B61 | `4842 0003 859B 89F5 6588` | 2B5A | `090C 0000 FCA2 FCA2 6588` | 152 |
| 27 | 00:2B61 | `4842 0003 859B 89F5 6588` | 2B5A | `0808 0000 FCA2 FCA2 6588` | 147 |

<a id="capture520C"></a>

### [$520C](added.md#os520C) · CheckYEditorDown

Handle kDown in the Y= editor. A = 4 enters the movement checks at $00:21CD. Other keys continue at $06:6EF8, as tested with A = 8. Moving past the last equation depends on the current graph mode and selection. Opening Y= entered from $06:6E26 with A = $49 and returned to the monitor. The down-key branch was tested separately.

**6 matched** across all runs. Selected session `table` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 29 | 06:6E26 | `49BB 495D 5F30 6C2A FFCB` | 08FE | `49BB 495D 5F30 6C2A FFCB` | 0 |

<a id="capture521B"></a>

### [$521B](added.md#os521B) · CheckPendingOperand

Use numOP1 in ParsFlag2 to decide whether to process an existing parser result. With no result, return A = $82 and Z set, leaving BC and HL alone. With a result, the first operator stack check saw D = $82 and E = $80. During list entry the digit tokens for 1, 2 and 3 all took the no-result path and returned to $38:5BA5.

**61 matched** across all runs. Selected session `forms` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 20 | 38:5BA2 | `31B3 9E1F 0001 9E1F 8469` | 5BA5 | `825D 9E1F 0001 9E1F 8469` | 2 |
| 22 | 38:5BA2 | `32B3 9E28 0001 9E28 8469` | 5BA5 | `825D 9E28 0001 9E28 8469` | 2 |
| 35 | 38:5F4E | `5DAB 9E39 0001 9E39 8469` | 5F51 | `825D 9E39 0001 9E39 8469` | 2 |
| 35 | 38:5BA2 | `31B3 9E3C 0001 9E3C 8469` | 5BA5 | `825D 9E3C 0001 9E3C 8469` | 2 |
| 40 | 38:5BA2 | `33B3 9E49 0001 9E49 8469` | 5BA5 | `825D 9E49 0001 9E49 8469` | 2 |
| 40 | 38:5F4E | `5DAB 9E4C 0001 9E4C 8469` | 5F51 | `825D 9E4C 0001 9E4C 8469` | 2 |

<a id="capture521E"></a>

### [$521E](added.md#os521E) · MarkOperandReady

Tell the parser that OP1 contains a result by setting numOP1, then advance the input via $38:69C1. The list editor took this path while parsing the quoted formula for L2. In program 9 the parser continued to the end of nDeriv(X,X,2) with 1 in OP1. Use this entry only during an active parse.

**5 matched** across all runs. Selected session `forms` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 35 | 38:5E48 | `2A42 FFF5 0000 84A4 8469` | 5ADB | `5B08 5B5B 8483 0000 8469` | 297 |

<a id="capture523C"></a>

### [$523C](added.md#os523C) · CheckListEditorFormulas

Check the lists visible in the statistics editor for attached formulas. Install error recovery at $0766, then use the first visible column at $970F to begin the list search through $5245. With L1 = {1,2} and the formula “L1+1” attached to L2, appending 3 to L1 recalculated L2 as {2,3,4}. Both lists were checked byte for byte.

**5 matched** across all runs. Selected session `forms` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 20 | 05:51DD | `0144 0003 9D95 FD2B 8469` | 51E0 | `0766 579B 0407 0407 8469` | 229 |
| 22 | 05:51DD | `0144 0003 9D95 FD2B 8469` | 51E0 | `0766 579B 0407 0407 8469` | 190 |
| 40 | 05:51DD | `0144 0003 9D95 FD22 8469` | 51E0 | `0766 579B 0400 0400 8469` | 287 |

<a id="capture524E"></a>

### [$524E](added.md#os524E) · ComparePlotName

Compare nameBuff ($84C7) with the current plot record, stopping after four bytes or a zero. The list prefix $5D has special handling. A different initial byte in “ABC” reached $35:5DC4 with DE still pointing at nameBuff. The stat plot editor called from $05:4B19 with the two-byte names for L2 ($5D $01) and L1 ($5D $00) in nameBuff.

**4 matched** across all runs. Selected session `plot` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 37 | 05:4B19 | `5542 0005 0004 847A 62B3` | 2B5A | `0208 0000 84CA 84C7 62B3` | 78 |
| 38 | 05:4B19 | `5542 0005 0004 847A 62B3` | 2B5A | `6E20 0000 006E 62EC 62EC` | 66 |
| 41 | 05:4B19 | `5542 0005 0004 847A 62EE` | 2B5A | `0208 0000 84CA 84C7 62EE` | 76 |
| 42 | 05:4B19 | `5542 0005 0004 847A 62EE` | 2B5A | `0208 0000 84CA 84C7 62EE` | 62 |

<a id="capture52A5"></a>

### [$52A5](added.md#os52A5) · HandleGraphNumberKey

Continue typing a number on the graph. In STAT → CALC → Manual-Fit, place two points and type 12 for the slope. The first digit enters the numeric editor through ForceGraphKeypress. SET 2,(IY+$17) at $04:4ECF sets smartFlags bit 2 ($8A07). The loop tests it at $38:4B7D and sends the second digit and ENTER through $38:4B83 to this routine. It handles the key under local error recovery and resumes at $38:4B68 with the same SP. ENTER commits 12 and $04:66A4 clears the bit.

**9 matched** across all runs. Selected session `manual` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 30 | 38:4B83 | `9019 E042 0033 9D8A FFBF` | 4B68 | `6F4C 6F49 9E33 0307 FFBF` | 85 |
| 31 | 38:4B83 | `0519 E049 0033 9D8A FFBF` | 4B68 | `6F4C 6F49 0739 861B FFB7` | 455 |

<a id="capture52C3"></a>

### [$52C3](added.md#os52C3) · OpenListFormula

Use $5245 to check for an attached formula before starting the equation lookup. An unlinked L1 and a missing named list returned Z set. With formula number 7 in the L1 record the OS reached $3256 under local error recovery. After a change to L1, TI-OS checked three columns. Only L2 had a formula (“L1+1”). Its lookup returned AF = $5B08 between two $0044 returns. The editor then contained the updated L2 values.

**4 matched** across all runs. Selected session `forms` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 35 | 05:5B3A | `0042 0003 9DA9 FD18 8469` | 5ADB | `5B08 5B5B 8483 0000 8469` | 206 |
| 40 | 05:5816 | `0019 0003 9D95 0001 8469` | 5819 | `0044 0003 9D95 FD19 8469` | 17 |
| 40 | 05:5834 | `0019 0003 9D95 970A 8469` | 5837 | `5B08 5B5B 8483 0000 8469` | 191 |
| 40 | 05:5852 | `0099 5B5B 8483 970A 8469` | 5855 | `0044 0003 9DCF FD05 8469` | 20 |

<a id="capture532F"></a>

### [$532F](added.md#os532F) · PrepareCurrentField

Initialize the MathPrint editor, fetch the current field or copy the edit tail through $5389 and check for a structured token at $34:4364. Both home snapshots reached those stages and returned with the edit buffer active. A selected template can take another path. On startup the current field pointer at $8DC2 was $9DCD on return.

**91 matched** across all runs. Selected session `table` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 1 | 38:7971 | `0018 000F 0001 9DDD 0000` | 2B5A | `FC1A 0000 FC45 FC45 0000` | 23 |
| 4 | 38:7971 | `0018 0000 8588 8587 FFCD` | 2B5A | `FC1A 000F FC45 FC45 FFCD` | 16 |
| 15 | 38:7971 | `005C 000F 0003 9DDD 6588` | 2B5A | `FC1A 0000 FC45 FC45 6588` | 23 |
| 16 | 38:7971 | `B818 003C B82C 9DE0 6588` | 2B5A | `FC1A 000F FC45 FC45 6588` | 16 |
| 27 | 38:7971 | `005C 000F 0005 9DDD 8469` | 2B5A | `FC1A 0000 FC45 FC45 8469` | 23 |
| 28 | 06:79AE | `1013 0003 9E25 9654 8469` | 2B5A | `FC1A 0000 FCB5 FCB5 8469` | 23 |

<a id="capture534A"></a>

### [$534A](added.md#os534A) · SelectZoomScale

Translate a zoom command byte in A into the scale for $5347. Codes $CF through $D6 passed 2, 3, 4, 5, 8, 10, 1 and 0 respectively. Code $CE took the separate path at $36:7BDC. Selecting the last ZOOM menu item by pressing up and ENTER reached this routine from $04:503F with $D4, selecting scale 10. No bounds check precedes the lookup.

**1 matched** across all runs. Selected session `scale` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 19 | 04:503F | `D412 FB5C 8599 0000 6588` | 2B5A | `1884 FFEE 915B 8481 6588` | 132 |

<a id="capture534D"></a>

### [$534D](added.md#os534D) · PrepareMathPrintEditGap

Initialize the field and reset the edit gap with $5434 before working on a structured expression. At $34:7AEC, editTop and editCursor were equal. Both home snapshots returned. Subsequent processing depends on the field type at $8DB5, including a special case for $1F. During MODE setup, editTop and editCursor were both $9DE0 and editTail was $FC45 on return.

**71 matched** across all runs. Selected session `table` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 5 | 38:7F1F | `1F42 FCE8 0000 7F1F FFCD` | 2B5A | `6220 FCE8 9DB6 FFFD FFCD` | 118 |
| 18 | 38:7F1F | `1F42 FCE8 0000 7F1F 6588` | 2B5A | `6220 FCE8 9DB6 FFFD 6588` | 118 |
| 28 | 38:7F1F | `1F42 FCE8 0000 7F1F 8469` | 2B5A | `6220 FCE8 9DB6 FFFD 8469` | 120 |
| 30 | 06:7187 | `1F42 FCE8 0000 7187 FFCB` | 2B5A | `6120 FCE8 9E26 FFFD FFCB` | 111 |
| 30 | 39:7FAC | `1018 0000 8DC4 8DDD FFCB` | 2B5A | `6120 FCDF 9E1E FFFD FFCB` | 123 |
| 32 | 06:7187 | `1F42 FCE8 0000 7187 FFCF` | 2B5A | `6120 FCE8 9E30 FFFD FFCF` | 98 |

<a id="capture536B"></a>

### [$536B](added.md#os536B) · CheckHistoryProgram

Look up program “#” and check numLastEntries before updating the stored history. With an empty history the call returned immediately. A nonzero count reached the processing path at $214F. Both tests found type $05 and name $23 in OP1. On three successive ENTER presses the counts were 0, 1 and 2, with lastEntryPTR at $577E, $5794 and $57AA. This check precedes adding the current expression.

**11 matched** across all runs. Selected session `history` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 20 | 38:7AC9 | `615D FCE8 9E20 FFFD 8462` | 2B5A | `0044 0001 9DB3 FCF8 8462` | 16 |
| 24 | 38:7AC9 | `615D FCE8 9E23 FFFD 8462` | 2B5A | `3700 0000 5794 FCF0 8462` | 40 |
| 28 | 38:7AC9 | `615D FCE8 9E23 FFFD 8462` | 2B5A | `3700 0000 5794 FCF8 8462` | 55 |

<a id="capture5374"></a>

### [$5374](added.md#os5374) · HandleHistoryArrow

Prepare the home history display for up or down. Both keys clear bits 3 and 4 of $8A1C and reach $37:7935 with the original key in A. MathPrint also calls $5386 first. The handler distinguishes kUp (3) from kDown (4) after this point. With three entries, up and down moved currLastEntry from 0 to 1 and back to 0. ENTER returned to the editor with the selected expression.

**7 matched** across all runs. Selected session `history` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 30 | 00:2B83 | `0319 0300 00DE 7A93 8463` | 08FE | `0044 0000 9DDE 0000 8462` | 159 |
| 31 | 00:2B83 | `0319 0300 00DE 7A93 8462` | 08FE | `0044 0000 9DDE 0000 8463` | 104 |
| 32 | 00:2B83 | `0419 0400 00DE 7A93 8463` | 08FE | `0044 0000 9DDE 0000 8462` | 135 |
| 33 | 00:2B83 | `0219 0200 00DE 7A93 8462` | 08FE | `02BB 0200 00DE 7A93 8462` | 20 |
| 34 | 00:2B83 | `0119 0100 00DE 7A93 8462` | 08FE | `01BB 0100 00DE 7A93 8462` | 18 |
| 35 | 00:2B83 | `0519 0500 00DE 7A93 8462` | 08FE | `0044 0000 003D 9D06 8462` | 143 |

<a id="capture5398"></a>

### [$5398](added.md#os5398) · CheckFieldPosition

Check whether the current field fits the active display context. Home compares the word at $9D10 with BC. Context $49 checks $8DFD against 7. A value of 7 entered the field calculation at $34:6DFF while 8 skipped to $34:47A1. Deleting a character in Y= returned A = 1 with carry clear. Treat that flag as specific to this field state.

**6 matched** across all runs. Selected session `window` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 38 | 34:4464 | `1F42 0002 9E62 9E62 FFCF` | 2B5A | `0100 0009 0018 001C FFCF` | 37 |

<a id="capture539B"></a>

### [$539B](added.md#os539B) · PrepareTemporaryEquation

Save HL at $9311, establish error recovery at $39:7FF8 and request an empty temporary equation through $114A. The success path can put the saved pointer in OP1+3 before $537D. Empty and one-token buffers at $A000 returned with carry clear. In Y= the pointer at $9311 and the copy in OP1+3 both held $FCAA on return.

**16 matched** across all runs. Selected session `table` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 30 | 06:7B13 | `0342 0003 FD73 9E25 FFCB` | 2B5A | `7F28 7FF6 0000 FCA2 FFCB` | 275 |

<a id="capture53A4"></a>

### [$53A4](added.md#os53A4) · SelectHomeResultDisplay

Choose the home result display according to MathPrint and the history flags. With bit 3 of $8A39 clear, Classic continued at $38:7990 while MathPrint looked up the program “!” through $1F37. Quitting MODE reached this routine from $38:791C and returned with the home edit buffer ready at $9DE0.

**32 matched** across all runs. Selected session `table` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 15 | 38:791C | `795D 790A 0000 9D8D 6588` | 2B5A | `005C 007F 0000 5D7E 6588` | 185 |
| 27 | 38:791C | `795D 790A 0000 9D8D 8469` | 2B5A | `005C 007F 0000 5D7E 8469` | 186 |

<a id="capture53AA"></a>

### [$53AA](added.md#os53AA) · RestoreFieldSelection

Search the field records for the selection at $8E1B. If the search fails, start again with $532F. Setting the record pointer at $8DBC above the limit at $8DBE took that fallback with carry set. On success the code instead reads the record starting at offset 3. After an incomplete X+ in Y1, Goto returned to Y= with field pointer $9E4F, selection word $0015 at $8DB7 and AF = $0044.

**2 matched** across all runs. Selected session `window` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 36 | 06:79A7 | `1042 0003 9E37 9654 FFCD` | 2B5A | `0044 0000 FCA2 9E62 FFCD` | 27 |
| 37 | 06:79A7 | `1042 0003 9E37 9654 FFC3` | 2B5A | `0044 0000 FCA2 9E62 FFC3` | 28 |

<a id="capture53E3"></a>

### [$53E3](added.md#os53E3) · OpenNamedExpression

Select the named-object path for opening an expression. The test checked that bit 1 of $8A34 and bit 5 of $8A35 were cleared before $34:506F. With a name in OP1 the code looks up its data before opening the edit buffer. In sequence mode, moving down in Y= reached this entry with HL = $0040. The edit gap opened at $9E48–$FCA1. A separate fixture created a type 3 equation named @ containing the digit 2. The call at $06:6ED2 opened it with carry clear and the edit gap from $9E71 to $FCA2.

**6 matched** across all runs. Selected session `sequence` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 30 | 06:6ED2 | `0044 FCDF 9E1E 0040 56E7` | 2B5A | `0044 000F 0011 9E45 56E7` | 136 |
| 32 | 06:6ED2 | `0044 FCDF 9E1E 0040 56ED` | 2B5A | `0044 000F 001F 9E45 56ED` | 139 |
| 34 | 06:6ED2 | `0044 FCDF 9E1E 0040 56F3` | 2B5A | `0044 000F 0029 9E45 56F3` | 139 |
| 35 | 06:6ED2 | `0044 FCDF 9E1E 0040 56F3` | 2B5A | `0044 000F 002B 9E45 56F3` | 135 |
| 36 | 06:6ED2 | `0044 FCDF 9E1E 0040 56F3` | 2B5A | `0044 000F 002D 9E45 56F3` | 123 |

<a id="capture53F2"></a>

### [$53F2](added.md#os53F2) · DispatchHistoryRow

Pass curRow in A to the home history display routine. Clear bit 4 of $8A1C first. With curRow = 4, bit 4 of $8A39 selected $37:7400 when clear or $37:7506 when set. Closing APPS with CLEAR while browsing two Classic history entries reached $39:559B and restored row 2, column 0. The prepared Classic caller at $39:558C used a saved history record for 1+3. With bit 3 set, changing bit 4 switched the ending column from 0 to 16.

**3 matched** across all runs. Selected session `classicmenu` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 27 | 39:559B | `0218 00F8 00F0 89F5 6588` | 2B5A | `015C 0002 0002 9DB6 6588` | 61 |

<a id="capture5410"></a>

### [$5410](added.md#os5410) · ShowShortcutTip

Show the ALPHA F1–F4 shortcut menu tip with options to stop showing it or continue. Either bit 0 of $8A24 or bit 4 of $8A35 suppresses the prompt. Otherwise the OS sets bit 1 of $89F2 and clears bit 2 of $89FC before drawing. On power-up, selecting 1 (Don’t Show Again) set bit 4 of $8A35. On the next power-up the routine returned without waiting for input.

**2 matched** across all runs. Selected session `tip` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 19 | 00:0B21 | `00BB FF00 5E01 8000 6588` | 2B5A | `3742 005C 0000 5D7E FFC7` | 100 |
| 23 | 00:0B21 | `00BB FF00 5E01 8000 FFC7` | 2B5A | `0019 FF00 5E01 8000 FFC7` | 0 |

<a id="capture5419"></a>

### [$5419](added.md#os5419) · BeginHistorySelection

Clear bit 4 in both $8A1C and $8A39 and turn off the run indicator before selecting a previous entry. With numLastEntries = 0 both modes returned with both flags clear. With three expressions stored, pressing up entered history with currLastEntry = 0 and numLastEntries = 3. Subsequent navigation went through $5374.

**2 matched** across all runs. Selected session `history` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 29 | 38:7C85 | `3F02 0007 003F 0007 8463` | 08FE | `0044 0000 9DDE 0000 8463` | 74 |

<a id="capture541F"></a>

### [$541F](added.md#os541F) · InsertExtendedKey

Choose the insertion path for an editor key. A = kExtendEcho ($FE) with keyExtend = $BD goes to $3112. Other inputs call InsDisp ($494E) through $31AE and can adjust the edit tail. While editing program A, the OS transferred from $06:422D with key codes $8F, $80 and $91. The program line displayed 1+3. The extended-key test varied each byte separately.

**5 matched** across all runs. Selected session `program` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 23 | 06:422D | `8F26 8F00 005C 4173 6588` | 08FE | `355C 0001 42B5 4952 6588` | 59 |
| 24 | 06:422D | `8036 8001 00B5 4173 6588` | 08FE | `265C 0001 4333 4A1C 6588` | 50 |
| 25 | 06:422D | `9136 9101 0033 4173 6588` | 08FE | `375C 0001 42B9 4958 6588` | 52 |

<a id="capture5425"></a>

### [$5425](added.md#os5425) · PrepareHomeDisplay

After the optional home setup, return when bit 2 of $89F2 is set. Otherwise look up the home program “!” before preparing the expression through $539B and loading field offsets with $53A1. After the first home expression, the words at $9D10 and $9D12 were $0007 and $0012. Separate tests checked the early return in both modes.

**8 matched** across all runs. Selected session `history` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 20 | 38:77B7 | `1F18 05E7 9DE0 9DE3 8462` | 7AC6 | `61BB FCE8 9E20 FFFD 8462` | 302 |
| 24 | 38:77B7 | `1F18 05E7 9DDE 9DE1 8462` | 7AC6 | `61BB FCE8 9E23 FFFD 8462` | 314 |
| 28 | 38:77B7 | `1F18 05E7 9DE3 9DE6 8462` | 7AC6 | `61BB FCE8 9E23 FFFD 8462` | 292 |

## Parser replay

The [program harness](parse_run.h) creates prgmTEST in RAM, enables statements and invokes ParseInp. TI-OS selects the handlers. Each numbered program starts independently.

<a id="capture510D"></a>

### [$510D](added.md#os510D) · DispatchZoomCommand

Use A to select a graph operation. $65, $86, $87, $8B–$8E, $90 and $92 select ZoomFit, ZoomStd, ZoomTrig, ZoomSquare, ZoomInt, ZoomPrev, ZoomDecimal, ZoomRcl and ZoomSto. $93 selects graph text. Internal codes 0 and 1 lead to $488B and $4834. All other codes returned. The dispatch test covers all 256 bytes. In programs 1 and 2, ZoomStd and ZDecimal set Xmin to −10 and −4.7. Program 6 reached $65 through ZoomFit.

**5 matched** across all runs. Selected session `basic` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 1 | 38:4989 | `8640 0000 91CE 8F86 FFFF` | 2B5A | `5018 00EC 9176 8481 FFFF` | 78 |
| 2 | 38:49B9 | `8E4C 8E02 008E 49AB FFFF` | 2B5A | `6384 FFF5 8483 84AF FFFF` | 115 |
| 3 | 03:6F1F | `0143 FCDD 913F 9148 FFFF` | 2B5A | `0054 FFF7 848C 2657 FFFF` | 22 |
| 4 | 03:6F1F | `0142 FCDD 913F 9148 FFFF` | 2B5A | `0054 FFF7 848C 2657 FFFF` | 22 |
| 6 | 38:49B9 | `6544 5801 0058 4961 FFFF` | 2B5A | `7B5D 7AAB 8481 9E9A FFFF` | 251 |

<a id="capture518E"></a>

### [$518E](added.md#os518E) · DispatchDrawCommand

Select a graph drawing handler from A. $9C goes to UnLineCmd, $9D to VertCmd, $9E to the point path, $A1 to PixelCmd, $A4 to SHADECMD, $A6 to HorizCmd, $A7 to TanLnF, $A8 to InvCmd and $A9 to DrawCmd. Zero goes to LineCmd. All 246 other inputs returned. In program 5, Line(2,3,6,3) reached this dispatcher with A = 0. Bytes 7 and 8 of graph buffer row 22 were both $FF after drawing, compared with $00 after ZoomStd.

**1 matched** across all runs. Selected session `basic` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 5 | 38:5373 | `0044 00AA 84BA 43D9 FFFF` | 2B5A | `055C 007F FD2C 9640 FED6` | 389 |

<a id="capture51A3"></a>

### [$51A3](added.md#os51A3) · DispatchGraphCommand

Select a graph handler from A. $89 and $8A select zoom in and out, $8F selects ZoomStat, $9A and $9B select StoreGDB and RecallGDB, and $A5 selects Circle. Zero goes to GrphCirc. All other inputs returned. The routing test covers all 256 bytes. From the same initial window, programs 3 and 4 changed Xmin from −10 to −2.5 and −40 respectively.

**2 matched** across all runs. Selected session `basic` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 3 | 38:4973 | `89BB FCDD 913F 9148 FFFF` | 2B5A | `0084 FFEE 8F7D 848C FFFF` | 86 |
| 4 | 38:4973 | `8ABB FCDD 913F 9148 FFFF` | 2B5A | `0084 FFEE 8F7D 848C FFFF` | 82 |

<a id="capture5215"></a>

### [$5215](added.md#os5215) · DispatchParserStatement

Prepare a statement for parser dispatch. Pass the original A in B and set C = 1. ZoomFit (program 6) entered with internal code $58 and subsequently reached $510D with $65. With $9652 ending in 5 and a zero operator byte, A = $85 gave BC = $8501 when numOP1 was clear and ErrSyntax when set. The interactive Input and Manual-Fit tests followed this statement through the return to $068E. During the wait TI-OS reads the real-time clock, so matching key times alone cannot guarantee the same flags in RAM.

**5 matched** across all runs. Selected session `basic` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 6 | 38:6FE5 | `5802 9E49 0001 9E49 FFFF` | 9D8D | `00B3 0000 8481 9E9A FEE4` | 286 |
| 10 | 38:6FE5 | `3522 9E6F 0001 9E6F FFFF` | 9D8D | `01B3 0000 8481 9F0C FFFF` | 354 |

<a id="capture5218"></a>

### [$5218](added.md#os5218) · DispatchParserCode

After checking for a pending operand through $521B, route A = $22–$28 or $A2 to $38:7176 for special argument processing. All other bytes enter the shared parser continuation at $38:69C1. With numOP1 clear, all 256 values arrived unchanged at the expected branch. Program 9 supplied $25 for nDeriv(X,X,2). The parser continued through $521E and returned the TI floating-point value 1 in OP1.

**1 matched** across all runs. Selected session `basic` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 9 | 38:5A06 | `25BB 9E48 0001 9E48 FFFF` | 9D8D | `00B3 0000 8481 9EAA FFFF` | 260 |

<a id="capture5341"></a>

### [$5341](added.md#os5341) · ReadParserArgument

Read an argument while preserving the incoming AF and temporary count pointer pTempCnt across the initial call to STEQARG2. Program 10 converted L1 to matrix [A] and back into L2. Calls from $02:7D9F and $02:7DFC returned with AF restored. The final OP1 named L2 ($01 $5D $01). This check covers the destination name only.

**2 matched** across all runs. Selected session `basic` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 10 | 02:7D9F | `0100 3501 0035 53C9 FFFF` | 2B5A | `0100 0000 8481 0000 FFFF` | 80 |
| 10 | 02:7DFC | `C384 3401 0034 53C2 FFFF` | 2B5A | `C384 0000 8481 0000 FFFF` | 72 |

## TI app replay

[The scan](appscan.py) checked 71 TI CD packages and 169 app files in [147 ticalc.org archives](app-archives.txt), covering 235 distinct files by SHA-256. Only CtlgHelp 1.1 contained either literal call form (RST $28 or CALL $0050 followed by a selector). The [zStart archive](https://www.ticalc.org/pub/83plus/flash/programs/zstart.zip) includes a byte-identical copy. Indirect calls and other app versions remain possible. The two app pages were loaded at $29 and $28 in a private emulator image. Both calls executed from the first page. The [direct fixtures](contexts.h) still check the two LCD sources independently.

<a id="capture53F8"></a>

### [$53F8](added.md#os53F8) · RestoreEditorScreen

Restore the editor display after a temporary screen such as Catalog Help. In MathPrint, home restores the saved LCD image from RAM page 3 offset $1A7E. Y= uses appBackUpScreen ($9872). Direct tests compared all 768 visible bytes for each source. Classic calls $3D1E to redraw text. TI Catalog Help 1.1 calls this entry from app address $5BAD in all three contexts before pasting the selected function.

**6 matched** across all runs. Selected session `catalog` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 35 | 29:5BAD | `3502 3500 96FC 40CE 80B7` | 2B5A | `005C 007F 96FC 5D7E 80B7` | 26 |

In CATALOG, highlight abs( and press + for help, then ENTER to paste. On MathPrint home, moving left into the template and entering 2 produced the result 2. In Y=, the same action with X put the absolute value of X in Y1. In Classic, the app pasted abs( as text.

| Other app session | Step | Caller | Entry AF BC DE HL | End AF BC DE HL |
|---|---|---|---|---|
| catalogY | 38 | 29:5BAD | `3502 3500 96FC 40CE` | `0044 007F 96FC 9B72` |
| catalogClassic | 36 | 29:5BAD | `3502 3500 96FC 40CE` | `0044 0000 96FC 89F5` |

<a id="capture53FE"></a>

### [$53FE](added.md#os53FE) · RedisplayMathPrintField

Redisplay a MathPrint expression after loading it into the editor. TI Catalog Help first loads the length-prefixed abs( token with $5395, then transfers here from $29:5C03. The code saves the result of $5398 in AF while testing cxCurApp. It restores AF before jumping to $2CEC on home or $310C in Y=. Both showed an empty absolute-value template. Classic pasted plain text without calling this entry.

**5 matched** across all runs. Selected session `catalog` follows. Register pairs are hexadecimal.

| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |
|---|---|---|---|---|---|
| 35 | 29:5C03 | `0028 0000 9DFC 4467 80B7` | 2B5A | `0100 0007 0000 0006 8462` | 143 |

In CATALOG, highlight abs( and press + for help, then ENTER to paste. On MathPrint home, moving left into the template and entering 2 produced the result 2. In Y=, the same action with X put the absolute value of X in Y1. In Classic, the app pasted abs( as text.

| Other app session | Step | Caller | Entry AF BC DE HL | End AF BC DE HL |
|---|---|---|---|---|
| catalogY | 38 | 29:5C03 | `0028 0000 9E6C 4467` | `005C 007F C006 2A08` |
| catalogClassic | — | No call | — | — |
