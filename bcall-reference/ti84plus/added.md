# Monochrome TI-84 Plus · 288 additions relative to TI-83 Plus 1.16

[2.53MP overview](README.md) · [Quick reference](quick.md) · [Added selectors](added.md) · [Shared selectors](shared.md) · [MathPrint traces](mathprint.md) · [ROM index](rom.md) · [Changed calls](comparison.md) · [Caller replays](callers.md) · [Trials](trials.md)

All entries reached the listed physical address through RST $28. **Probe** means a specific test passed. The [caller replays](callers.md) distinguish keypad sessions, TI-BASIC parser runs and TI Catalog Help calls. Device labels identify missing hardware or application fixtures. **Default state only** means only the initial configuration was checked. Even an ordinary return covers only the inputs tested. Source labels and provisional research names do not guarantee a calling convention. Counts are visits to the implementation, including internal calls, in the three [key sequences](mathprint.md).

[$50xx](added.md#os50EC) · [$51xx](added.md#os5101) · [$52xx](added.md#os5200) · [$53xx](added.md#os5302) · [$54xx](added.md#os5401)

<a id="os50EC"></a>
## $50EC · `RunAppLib`

Call a service in a compatible Flash application by name, by offset or directly.

**Physical ROM** [`37:42AD`](rom.md#p3742AD) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:50EC)

**Entry** `push hl · push af · push bc · push de · push hl · or a · jr z,$+19`

<a id="os50EF"></a>
## $50EF · `FindAppLibraryEntry`

Search Flash applications for a library entry. A = 0 clears OP1 before FindAppUp, 1 starts with the supplied name and 2 uses FindApp. The scan checks the header at $4087 and compares a two-byte identifier with DE. A = 0 through 3 on the empty image returned A = 1. The success path loads the matching word into HL. A populated application library still needs a positive test.

**Physical ROM** [`37:4386`](rom.md#p374386) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed · **No matching app**

**Entry** `push af · push de · cp 002h · jr z,$+13`

[Data likely](../app-branches.md#gate50EF)

[Eight exploratory calls](trials.md#trial50EF) · [Targeted test](fields.h)

<a id="os50F2"></a>
## $50F2 · `SendUSBBuffer`

Send DE bytes from HL to the USB controller in blocks of up to 64 bytes. Bit 2 of port $8F selects the output FIFO ($A1 when clear, $A2 when set). With simulated acknowledgements both paths wrote every byte in order for lengths 1, 63, 64, 65 and 129. This checks what the OS writes, not delivery to a peer.

**Physical ROM** [`35:4DD3`](rom.md#p354DD3) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed · **Simulated USB**

**Entry** `res 5,(iy+041h) · ld a,000h · ld (09c7dh),a · ld (09c81h),de · ld (09c7eh),hl · in a,(08fh) · bit 2,a · jp z,04ed1h`

[Unresolved](../app-branches.md#gate50F2)

[Eight exploratory calls](trials.md#trial50F2) · [Targeted test](device.h)

<a id="os50F5"></a>
## $50F5 · `RequestNamedVariableUSB`

Prepare GetVarCmdUSB ($50FB) for the name in OP1. A list token $5D at OP1+1 selects bit 1 instead of bit 2 in $8A0B. Clear bit 0 in $8A06 and set sndRecState to $15. Both name cases reached $3C:4DD2. No USB peer was attached.

**Physical ROM** [`3B:56A8`](rom.md#p3B56A8) · **Page byte** `$7B` · **Name / note source** Research · **Probe** passed · **No peer**

**Entry** `set 1,(iy+01bh) · res 2,(iy+01bh) · ld a,(08479h) · cp 05dh · jr z,$+10`

[Eight exploratory calls](trials.md#trial50F5) · [Targeted test](fields.h)

<a id="os50F8"></a>
## $50F8 · `RequestVariableWithMachineID`

Invoke SetMachineID ($5182) and enter the USB request at $50F5 after its list test. With $8A0B initially $FF, list and ordinary names both reached GetVarCmdUSB with $E1 there and sndRecState = $15. Transfer completion is untested.

**Physical ROM** [`3B:56D1`](rom.md#p3B56D1) · **Page byte** `$7B` · **Name / note source** Research · **Probe** passed · **No peer**

**Entry** `bcall $5182`

[Eight exploratory calls](trials.md#trial50F8) · [Targeted test](fields.h)

<a id="os50FB"></a>
## $50FB · `GetVarCmdUSB`

Request a variable over USB and receive it into RAM. The entry checks the calculator model first.

**Physical ROM** [`3C:4DD2`](rom.md#p3C4DD2) · **Page byte** `$7C` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:50FB)

**Entry** `call 01850h`

<a id="os50FE"></a>
## $50FE · `Log10Real`

Return the common logarithm of the TI floating-point real in OP1. Inputs 1, 2, 3, 4 and 10 gave 0, 0.30102999566398, 0.47712125471966, 0.60205999132796 and 1. Zero reached ErrDomain. Negative arguments follow the separate non-real path. See $5101 for the inverse.

**Physical ROM** [`02:6F25`](rom.md#p026F25) · **Page byte** `$02` · **Name / note source** Research · **Probe** passed

**Entry** `call 02640h`

[Eight exploratory calls](trials.md#trial50FE) · [Targeted test](numeric.h)

<a id="os5101"></a>
## $5101 · `TenToRealPower`

Compute 10 raised to the TI floating-point real in OP1, returning the result in OP1. Inputs −2, −1, 0, 1 and 2 gave 0.01, 0.1, 1, 10 and 100. For 0.5 the result began 3.1622776. The integer part determines the decimal exponent.

**Physical ROM** [`02:7073`](rom.md#p027073) · **Page byte** `$02` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(08479h) · sub 080h · jr c,$+52`

[Eight exploratory calls](trials.md#trial5101) · [Targeted test](fields.h)

<a id="os5104"></a>
## $5104 · `DrawBoxPlotReadout`

Draw the statistic at the current box plot trace position. X must exist because the routine calls RclX. With the word at $8E65 set to 2, 3 or 4, the selected labels were Q1, Med and Q3, followed by an equals sign. Without X the same home snapshot reached the undefined-variable error.

**Physical ROM** [`35:648F`](rom.md#p35648F) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `call 0337ch`

[Eight exploratory calls](trials.md#trial5104) · [Targeted test](display.h)

<a id="os5107"></a>
## $5107 · `DrawHistogramReadout`

Draw the limits and count for a histogram trace. The first label is max followed by a less-than sign. The routine also renders n= and min. With three TI reals stacked in order 1, 2, 3, the max path loaded 2 and the min path loaded 1. The count path looks up Y through $52D5.

**Physical ROM** [`35:64EC`](rom.md#p3564EC) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `call 0337ch`

[Eight exploratory calls](trials.md#trial5107) · [Targeted test](display.h)

<a id="os510A"></a>
## $510A · `GetVarVersion`

Inspect the tokens in a variable to determine the OS compatibility version it requires.

**Physical ROM** [`01:7F0D`](rom.md#p017F0D) · **Page byte** `$01` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:510A)

**Entry** `push de · push bc · call 017c5h`

<a id="os510D"></a>
## $510D · `DispatchZoomCommand`

Use A to select a graph operation. $65, $86, $87, $8B–$8E, $90 and $92 select ZoomFit, ZoomStd, ZoomTrig, ZoomSquare, ZoomInt, ZoomPrev, ZoomDecimal, ZoomRcl and ZoomSto. $93 selects graph text. Internal codes 0 and 1 lead to $488B and $4834. All other codes returned. The dispatch test covers all 256 bytes. In programs 1 and 2, ZoomStd and ZDecimal set Xmin to −10 and −4.7. Program 6 reached $65 through ZoomFit.

**Physical ROM** [`04:66EC`](rom.md#p0466EC) · **Page byte** `$04` · **Name / note source** Research · **Probe** passed · **Parser replay**

**Entry** `or a · jr z,$-32`

[Eight exploratory calls](trials.md#trial510D) · [Targeted test](graph.h) · [Caller replay](callers.md#capture510D)

<a id="os5110"></a>
## $5110 · `SaveNineBytesInOP2`

Preserve AF and DE before copying a nine-byte operand into OP2.

**Physical ROM** [`36:7CBF`](rom.md#p367CBF) · **Page byte** `$76` · **Name / note source** Research

**Entry** `push af · push de · call 01b20h`

<a id="os5113"></a>
## $5113 · `DeleteScratchEquation`

Set OP1 to equation type $03 and internal name $2D, then call FindSym. If present, delete it through DelVar ($4351). An empty lookup returned carry. After CreateEqu created a three-byte equation, the same call entered DelVar and a second lookup found nothing.

**Physical ROM** [`37:4FDD`](rom.md#p374FDD) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `call 04fd7h`

[Eight exploratory calls](trials.md#trial5113) · [Targeted test](display.h)

**Stock visits** MathPrint 1, Classic 2, wide field 1. Previous instructions at `00:2AB0`.

<a id="os5116"></a>
## $5116 · `MoveToFirstPosition`

Use the same cursor routine as $4939. Clear bit 2 of textFlags before moving left.

**Physical ROM** [`06:43F6`](rom.md#p0643F6) · **Page byte** `$06` · **Name / note source** Research

**Entry** `res 2,(iy+005h) · call 0441eh`

**Same implementation** [$4939](shared.md#os4939). Visits cannot identify a unique selector.

<a id="os5119"></a>
## $5119 · `InsertAnsForKey`

Decide whether a key should continue the previous calculation. Ordinary key codes are in A. Prefixes $FE, $FC and $FB use the second byte at $8446. The four tables at $06:48A0 contain 17, 2, 3 and 9 codes respectively. A miss returns without insertion. With bit 5 set in both $8A34 and $8A35, matches such as $FE $28 or $8A insert the Ans token via $53A7 and restore the key. The other insertion path supplies $C5 to $06:4592.

**Physical ROM** [`06:485A`](rom.md#p06485A) · **Page byte** `$06` · **Name / note source** Research · **Probe** passed

**Entry** `push af · ld hl,048a0h · ld bc,00011h · cp 0feh · jr z,$+46`

[Eight exploratory calls](trials.md#trial5119) · [Targeted test](services.h)

**Stock visits** MathPrint 3, Classic 3, wide field 1. Previous instructions at `00:2AB0`.

<a id="os511C"></a>
## $511C · `SetWindowAfterLabel`

Find the start of a numeric edit field in the current textShadow row. Scan from column 1 for =, colon, question mark or $7F, then establish the numeric window with setNumWindow. Both Xmin= and Xmin? positioned the cursor and winLeftEdge at column 6 and saved −6 at $97A8.

**Physical ROM** [`05:5739`](rom.md#p055739) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `call 03796h`

[Eight exploratory calls](trials.md#trial511C) · [Targeted test](numeric.h)

<a id="os511F"></a>
## $511F · `WriteWindowLine`

Clear bit 1 of $89FE and call WPutSEOL ($4522) on the zero-terminated string at HL. In an initialized window, ABC passed all three characters to the renderer and then reached EraseEOL. The text cursor returned to row 1, column 2.

**Physical ROM** [`05:56B1`](rom.md#p0556B1) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `res 1,(iy+00eh) · call 03c34h`

[Eight exploratory calls](trials.md#trial511F) · [Targeted test](numeric.h)

<a id="os5122"></a>
## $5122 · `InvertTextInsMode`

Toggle textInsMode between insert and overstrike. All other bits in textFlags survive.

**Physical ROM** [`06:4795`](rom.md#p064795) · **Page byte** `$06` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5122), Wilson · **Probe** passed

**Entry** `ld a,(089f5h) · xor 010h · ld (089f5h),a · ret`

<a id="os5125"></a>
## $5125 · `InitializeHomePrograms`

Prepare the home screen by replacing the temporary programs named $23 and $21. Both CreateProg calls were observed. The first requested zero bytes. Install the home callbacks through AppInit and set cxCurApp to $40. Tested from both home snapshots. Existing temporary program contents can be lost.

**Physical ROM** [`38:7E9B`](rom.md#p387E9B) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed

**Entry** `call 00e70h`

[2.53MP app trace](../app-branches.md#gate5125)

[Eight exploratory calls](trials.md#trial5125) · [Targeted test](display.h)

**Stock visits** MathPrint 1, Classic 1, wide field 1. Previous instructions at `00:2AB0`.

<a id="os5128"></a>
## $5128 · `ResetDefaults`

Restore the calculator’s default settings.

**Physical ROM** [`37:6F06`](rom.md#p376F06) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5128)

**Entry** `call 02d58h`

<a id="os512B"></a>
## $512B · `StartWithZero`

Start by putting a floating-point zero in OP1. The larger operation remains unidentified.

**Physical ROM** [`03:7482`](rom.md#p037482) · **Page byte** `$03` · **Name / note source** Research

**Entry** `call 01bbdh`

**Stock visits** MathPrint 1, Classic 1, wide field 1. Previous instructions at `00:2AB0`.

<a id="os512E"></a>
## $512E · `DispHeader`

Use the zero-terminated text in OP3 as a heading and leave the first row above the scrolling window.

**Physical ROM** [`03:4007`](rom.md#p034007) · **Page byte** `$03` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:512E)

**Entry** `ld hl,0848eh · ld a,001h · ld de,00000h · call 02079h`

<a id="os5131"></a>
## $5131 · `JForceGroup`

Enter the screen for creating a group of variables.

**Physical ROM** [`39:6DA1`](rom.md#p396DA1) · **Page byte** `$79` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5131)

**Entry** `res 0,(iy+011h) · call 01575h`

<a id="os5134"></a>
## $5134 · `PromptGroupName`

Prepare a GROUP name prompt. Clear $9652 and bit 4 at IY+$0C, copy the eight-byte block beginning with GROUP and a zero into OP3, then transfer to $00:31D2. Opening GROUP from the memory menu displayed Name= and returned through the bank dispatcher. The next step belongs to the name editor.

**Physical ROM** [`39:6D84`](rom.md#p396D84) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `xor a · ld (09652h),a · ld a,(09652h) · res 4,(iy+00ch) · ld hl,06d9bh · ld de,0848eh · call 01aadh`

[Eight exploratory calls](trials.md#trial5134) · [Targeted test](fields.h) · [Caller replay](callers.md#capture5134)

<a id="os5137"></a>
## $5137 · `SaveOP1InOP4`

Save the current operand in OP4 before further processing.

**Physical ROM** [`02:794E`](rom.md#p02794E) · **Page byte** `$02` · **Name / note source** Research

**Entry** `call 01a05h`

<a id="os513A"></a>
## $513A · `DrawPairedReadout`

Draw a labeled TI real using character A and the value at HL. Position the next field for the current split mode, then draw p= with the real at $8B5A. An input Q and real 7 reached the character renderer as Q and then p in both layouts. This entry changes the small-font pen.

**Physical ROM** [`37:4124`](rom.md#p374124) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `call 04146h`

[Eight exploratory calls](trials.md#trial513A) · [Targeted test](display.h)

<a id="os513D"></a>
## $513D · `DispatchFinanceCode`

Select the routine for a Finance operation already prepared in workspace. A = $20–$2C indexes 13 little-endian addresses at $39:735B. In TI’s include the first five codes are tFinFPMT, tFinFI, tFinFPV, tFinFN and tFinFFV. All 256 inputs were checked through the selected PC or the $272A error entry. Programs 7 and 8 used N = 12, PV = 120 and zero interest. The payment result was −10 and the future value with PMT = 0 was −120, both nine-byte TI floating-point values in OP1.

**Physical ROM** [`39:7345`](rom.md#p397345) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `sub 020h · jp c,0272ah`

[Eight exploratory calls](trials.md#trial513D) · [Targeted test](fields.h) · [Caller replay](callers.md#capture513D)

<a id="os5140"></a>
## $5140 · `PrepareFinanceCalculation`

Copy seven nine-byte TI reals, fin_N through fin_CY, from $9055 to $97B1 before dispatching through $513D. If bit 1 of $89F3 is set, mark bit 6 in each original type byte after copying. The interest calculation ($21) skips $39:76F0. The payment case ($20) enters it. In the TVM Solver, solving for FV with 12 periods, PV = 120, I% = 0 and PMT = 0 reached this entry with A = $24. Execution fell through to $513D and displayed −120.

**Physical ROM** [`39:7339`](rom.md#p397339) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `push af · call 07375h`

[Eight exploratory calls](trials.md#trial5140) · [Targeted test](fields.h) · [Caller replay](callers.md#capture5140)

<a id="os5143"></a>
## $5143 · `CheckClockArgument`

Check for a positive integer and save the operand on the Floating Point Stack before reading the clock.

**Physical ROM** [`37:5318`](rom.md#p375318) · **Page byte** `$77` · **Name / note source** Research

**Entry** `call 0213eh`

<a id="os5146"></a>
## $5146 · `ClearClockFlag6`

Clear bit 6 of the clock settings at $8A2F. The user-visible consequence is uncertain.

**Physical ROM** [`37:53F6`](rom.md#p3753F6) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `res 6,(iy+03fh) · ret`

<a id="os5149"></a>
## $5149 · `SetClockFlag6`

Set bit 6 of $8A2F without disturbing the date and time format bits.

**Physical ROM** [`37:53FB`](rom.md#p3753FB) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `set 6,(iy+03fh) · ret`

**Stock visits** MathPrint 2, Classic 2, wide field 2. Previous instructions at `00:2B59`, `37:50F0`.

<a id="os514C"></a>
## $514C · `DayOfWeek`

Compute the weekday for a calendar date. Push the year and then the month as TI reals on the Floating Point Stack. Supply the day in OP1. Both stacked arguments are consumed. OP1 returned 5 for Thursday 29 February 2024, 7 for Saturday 2 March and 1 for Sunday 3 March. The nonexistent 29 February 2023 reached ErrDomain.

**Physical ROM** [`37:5539`](rom.md#p375539) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `call 01575h`

[Eight exploratory calls](trials.md#trial514C) · [Targeted test](numeric.h)

<a id="os514F"></a>
## $514F · `getDate`

Read the calendar date. WikiTI places day, month and year on the Floating Point Stack, day on top.

**Physical ROM** [`37:5362`](rom.md#p375362) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:514F)

**Entry** `call 056f8h`

[Unresolved](../app-branches.md#gate514F)

**Stock visits** MathPrint 2, Classic 2, wide field 2. Previous instructions at `37:5440`.

<a id="os5152"></a>
## $5152 · `FormatDateAtDE`

Read the calendar fields and select the output order using the date-format bits. DE survives the initial conversion.

**Physical ROM** [`37:543F`](rom.md#p37543F) · **Page byte** `$77` · **Name / note source** Research

**Entry** `push de · call 05362h`

**Stock visits** MathPrint 2, Classic 2, wide field 2. Previous instructions at `37:5117`.

<a id="os5155"></a>
## $5155 · `getDtFmt`

Return the date format as a TI Real in OP1. Low bits 00, 01, 10 and 11 of $8A2F yielded 1, 2, 1 and 3 respectively.

**Physical ROM** [`37:53D8`](rom.md#p3753D8) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5155) · **Probe** passed

**Entry** `ld a,001h · bit 0,(iy+03fh) · jr z,$+21`

<a id="os5158"></a>
## $5158 · `BuildDateString`

Save the format flags and assemble an eight-byte date string through scratch space at $84AF.

**Physical ROM** [`37:5400`](rom.md#p375400) · **Page byte** `$77` · **Name / note source** Research

**Entry** `ld a,(iy+03fh) · push af · call 01e02h`

<a id="os515B"></a>
## $515B · `getTime`

Read the current time onto the Floating Point Stack. This shares the clock reader used by getDate.

**Physical ROM** [`37:53A8`](rom.md#p3753A8) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:515B)

**Entry** `call 056f8h`

[Unresolved](../app-branches.md#gate515B)

**Stock visits** MathPrint 2, Classic 2, wide field 2. Previous instructions at `37:54D6`.

<a id="os515E"></a>
## $515E · `GetTimeString`

Format the current time as text using the calculator’s hour display setting.

**Physical ROM** [`37:54D5`](rom.md#p3754D5) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:515E)

**Entry** `push de · call 053a8h`

**Stock visits** MathPrint 2, Classic 2, wide field 2. Previous instructions at `37:5120`.

<a id="os5161"></a>
## $5161 · `getTmFmt`

Return 12 or 24 as a TI Real in OP1 according to bit 2 of $8A2F.

**Physical ROM** [`37:53EA`](rom.md#p3753EA) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5161) · **Probe** passed

**Entry** `ld a,00ch · bit 2,(iy+03fh) · jr z,$+3`

<a id="os5164"></a>
## $5164 · `BuildTimeString`

Build a time string at $84AF and determine its length from the ending pointer.

**Physical ROM** [`37:5426`](rom.md#p375426) · **Page byte** `$77` · **Name / note source** Research

**Entry** `ld a,(iy+03fh) · push af · call 01e02h`

<a id="os5167"></a>
## $5167 · `SetZeroOne`

Construct a Boolean result as a TI Real in OP1.

**Physical ROM** [`37:51B0`](rom.md#p3751B0) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5167)

**Entry** `call 01bbdh`

<a id="os516A"></a>
## $516A · `SetCalendarDate`

Set the date while preserving time of day. Supply year and month as TI reals on the Floating Point Stack, month on top, and day in OP1. Return a temporary three-element real list in year, month, day order. The emulated clock kept 42 seconds past midnight across both valid dates. 29 February 2024 succeeded. 29 February 2023, 30 February and month 13 reached ErrDomain.

**Physical ROM** [`37:51C5`](rom.md#p3751C5) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `call 051cbh`

[Unresolved](../app-branches.md#gate516A)

[Eight exploratory calls](trials.md#trial516A) · [Targeted test](numeric.h)

<a id="os516D"></a>
## $516D · `IsOneTwoThree`

Check a date format argument for one of the three allowed choices. The historical name mentions only two.

**Physical ROM** [`37:528F`](rom.md#p37528F) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:516D)

**Entry** `ld hl,00001h · call 05284h`

<a id="os5170"></a>
## $5170 · `SetClockTime`

Set the time while preserving the calendar day. Push hours then minutes as TI reals, with seconds in OP1. Return a temporary list of those three values. Starting on day 1, midnight yielded 86,400 seconds and 23 h 59 min 58 s yielded 172,798. Hour 24, minute 60 and second 60 reached ErrDomain.

**Physical ROM** [`37:5264`](rom.md#p375264) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `call 052bbh`

[Unresolved](../app-branches.md#gate5170)

[Eight exploratory calls](trials.md#trial5170) · [Targeted test](numeric.h)

<a id="os5173"></a>
## $5173 · `IsOP112or24`

Check a 12- or 24-hour selection and update the time format bit.

**Physical ROM** [`37:526A`](rom.md#p37526A) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5173)

**Entry** `ld hl,0000ch · call 05284h`

<a id="os5176"></a>
## $5176 · `chkTimer0`

Convert a reading of the calculator’s 32-bit clock counter to a TI Real.

**Physical ROM** [`37:53D5`](rom.md#p3753D5) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5176)

**Entry** `jp 056f8h`

<a id="os5179"></a>
## $5179 · `CheckPositiveClockInput`

Reject a nonpositive or noninteger operand before working with the clock.

**Physical ROM** [`37:551B`](rom.md#p37551B) · **Page byte** `$77` · **Name / note source** Research

**Entry** `call 0213eh`

<a id="os517C"></a>
## $517C · `GetLToOP1Arc`

Read a list element into OP1 even when the list is archived.

**Physical ROM** [`05:5C8C`](rom.md#p055C8C) · **Page byte** `$05` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:517C)

**Entry** `bit 7,d · jr z,$+29`

<a id="os517F"></a>
## $517F · `ClrWindowAndFlags`

Clear the window and reset the plot display and completed-program flags.

**Physical ROM** [`37:5019`](rom.md#p375019) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:517F), Wilson

**Entry** `call 03cach`

**Stock visits** MathPrint 0, Classic 2, wide field 0. Previous instructions at `00:2AB0`, `37:5D23`.

<a id="os5182"></a>
## $5182 · `SetMachineID`

Select the TI-83 Plus family machine identifier for a link conversation.

**Physical ROM** [`3C:62AD`](rom.md#p3C62AD) · **Page byte** `$7C` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5182)

**Entry** `push af · ld a,(08a0bh) · and 0e1h · ld (08a0bh),a · pop af · ret`

<a id="os5185"></a>
## $5185 · `ResetLists`

Empty the built-in lists L₁ through L₆ that are in RAM.

**Physical ROM** [`02:4AA1`](rom.md#p024AA1) · **Page byte** `$02` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5185)

**Entry** `call 03a3ch`

<a id="os5188"></a>
## $5188 · `DisplayAndDisarmScroll`

Display the value in OP1 through FormDisp ($497E), then call disarmScroll ($49A2). With a real 7 the formatter produced the digit 7 and both scroll bits at $89F9 and $89F1 were clear on return. This entry finishes display output in a non-scrolling state.

**Physical ROM** [`37:5058`](rom.md#p375058) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `call 0505fh`

[Eight exploratory calls](trials.md#trial5188) · [Targeted test](display.h)

<a id="os518B"></a>
## $518B · `ListsToMatrix`

Convert list arguments to columns of a matrix. A counts the source lists plus the destination. Put list references on the Floating Point Stack and the matrix name in OP1. With A = 3 and [A] as destination, {3,1,2} and {5,6,4} produced rows (3,5), (1,6), (2,4). Shortening the second list to two elements filled the last cell with zero. The entry accepts 2–100 arguments and rejects lengths of 100 or more.

**Physical ROM** [`02:4AC2`](rom.md#p024AC2) · **Page byte** `$02` · **Name / note source** Research · **Probe** passed

**Entry** `cp 002h · jp c,0272ah`

[Eight exploratory calls](trials.md#trial518B) · [Targeted test](lists.h)

<a id="os518E"></a>
## $518E · `DispatchDrawCommand`

Select a graph drawing handler from A. $9C goes to UnLineCmd, $9D to VertCmd, $9E to the point path, $A1 to PixelCmd, $A4 to SHADECMD, $A6 to HorizCmd, $A7 to TanLnF, $A8 to InvCmd and $A9 to DrawCmd. Zero goes to LineCmd. All 246 other inputs returned. In program 5, Line(2,3,6,3) reached this dispatcher with A = 0. Bytes 7 and 8 of graph buffer row 22 were both $FF after drawing, compared with $00 after ZoomStd.

**Physical ROM** [`04:7DF8`](rom.md#p047DF8) · **Page byte** `$04` · **Name / note source** Research · **Probe** passed · **Parser replay**

**Entry** `or a · jp z,07961h`

[Eight exploratory calls](trials.md#trial518E) · [Targeted test](graph.h) · [Caller replay](callers.md#capture518E)

<a id="os5191"></a>
## $5191 · `ExecLib`

Check whether the library hook is active before dispatching the request.

**Physical ROM** [`3B:75AD`](rom.md#p3B75AD) · **Page byte** `$7B` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5191)

**Entry** `bit 4,(iy+03eh) · jr z,$-7`

<a id="os5194"></a>
## $5194 · `OutputAtRowColumn`

Prepare expression output at one-based row A and column B. On the full screen, row 1 and column 3 set curRow = 0 and curCol = 2. Row 0, row 9 and column 17 reached ErrDomain. The split path adds four to the row. This entry copies OP3 to OP1 before joining the coordinate checks also used by OutputExpr.

**Physical ROM** [`03:4AD1`](rom.md#p034AD1) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `push bc · or a · jp z,0270dh`

[Eight exploratory calls](trials.md#trial5194) · [Targeted test](display.h)

<a id="os5197"></a>
## $5197 · `RealGreaterOrEqual`

Compare the TI floating-point reals in OP1 and OP2 after rounding both operands. Return the Boolean result of OP1 ≥ OP2 as a real in OP1. With OP1 = 2 and OP2 = 1, 2, 3 the results were 1, 1, 0. Equality takes the true branch.

**Physical ROM** [`02:4D6B`](rom.md#p024D6B) · **Page byte** `$02` · **Name / note source** Research · **Probe** passed

**Entry** `call 01de2h`

[Eight exploratory calls](trials.md#trial5197) · [Targeted test](services.h)

<a id="os519A"></a>
## $519A · `RealLessOrEqual`

Compare the TI floating-point reals in OP1 and OP2 after rounding both operands. Return 1 in OP1 if OP1 ≤ OP2, otherwise 0. With OP1 = 2 and OP2 = 1, 2, 3 the results were 0, 1, 1.

**Physical ROM** [`02:4D52`](rom.md#p024D52) · **Page byte** `$02` · **Name / note source** Research · **Probe** passed

**Entry** `call 01de2h`

[Eight exploratory calls](trials.md#trial519A) · [Targeted test](services.h)

<a id="os519D"></a>
## $519D · `OpenLib`

Select a Flash application as the provider of library services.

**Physical ROM** [`3B:7577`](rom.md#p3B7577) · **Page byte** `$7B` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:519D)

**Entry** `res 4,(iy+03eh) · ld de,00002h · ld a,002h · bcall $50EF`

<a id="os51A0"></a>
## $51A0 · `WaitEnterKey`

Wait for ENTER or an ON interruption.

**Physical ROM** [`37:507A`](rom.md#p37507A) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:51A0)

**Entry** `ld a,0aah · ld (08477h),a · call 03f1ch`

<a id="os51A3"></a>
## $51A3 · `DispatchGraphCommand`

Select a graph handler from A. $89 and $8A select zoom in and out, $8F selects ZoomStat, $9A and $9B select StoreGDB and RecallGDB, and $A5 selects Circle. Zero goes to GrphCirc. All other inputs returned. The routing test covers all 256 bytes. From the same initial window, programs 3 and 4 changed Xmin from −10 to −2.5 and −40 respectively.

**Physical ROM** [`03:6F9F`](rom.md#p036F9F) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed · **Parser replay**

**Entry** `or a · jp z,06df8h`

[Eight exploratory calls](trials.md#trial51A3) · [Targeted test](graph.h) · [Caller replay](callers.md#capture51A3)

<a id="os51A6"></a>
## $51A6 · `SetQuestionPrompt`

Put a question mark and a zero terminator in ioPrompt at $865F.

**Physical ROM** [`37:4F91`](rom.md#p374F91) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,0003fh · ld (0865fh),hl · ret`

<a id="os51A9"></a>
## $51A9 · `ReadCountedTokens`

Read the little-endian length at DE into BC and step through the following token stream.

**Physical ROM** [`37:4F98`](rom.md#p374F98) · **Page byte** `$77` · **Name / note source** Research

**Entry** `ex de,hl · ld c,(hl) · inc hl · ld b,(hl) · xor a · ld (0865eh),a · jr $+26`

<a id="os51AC"></a>
## $51AC · `SetupListEditor`

Implement the list editor setup command. With no explicit arguments, reset the scroll and selection bytes at $970F and $9710, look up L1 through L6, create any missing lists and write their five-byte names from $9711. The test replaced a seeded table with those six names and the $71 end marker at $972F. Explicit arguments use the parser path at $07:5937.

**Physical ROM** [`07:592E`](rom.md#p07592E) · **Page byte** `$07` · **Name / note source** Research · **Probe** passed

**Entry** `call 0383eh`

[Eight exploratory calls](trials.md#trial51AC) · [Targeted test](lists.h)

<a id="os51AF"></a>
## $51AF · `SortListsAscending`

Sort in place by the first list, applying the same permutation to the others to preserve associated observations. A counts the lists. The final list name goes in OP1 and preceding names on the Floating Point Stack. With A = 2, L1 = {3,1,2} and L2 = {5,6,4} became {1,2,3} and {6,4,5}. Repeating L1 as both arguments raised $88. The successful call consumed the stacked name.

**Physical ROM** [`02:487E`](rom.md#p02487E) · **Page byte** `$02` · **Name / note source** Research · **Probe** passed

**Entry** `ld b,000h · push bc · ld (084b4h),a · rst 18h`

[Eight exploratory calls](trials.md#trial51AF) · [Targeted test](lists.h)

<a id="os51B2"></a>
## $51B2 · `SortListsDescending`

Use the same calling convention as $51AF but sort the first list from largest to smallest. L1 = {3,1,2} and L2 = {5,6,4} became {3,2,1} and {5,4,6}. The second list follows the permutation of the first. The OS checks for equal lengths before moving elements.

**Physical ROM** [`02:487A`](rom.md#p02487A) · **Page byte** `$02` · **Name / note source** Research · **Probe** passed

**Entry** `ld b,002h · jr $+4`

[Eight exploratory calls](trials.md#trial51B2) · [Targeted test](lists.h)

<a id="os51B5"></a>
## $51B5 · `HandleTableKey`

Handle a key while the table is open. A = kTable ($4A) returns immediately with Z set, avoiding a second activation of TABLE. A = 0 and kRight reach the mode check at $05:79CD. Later branches can redraw the bottom of the table. With TABLE active, down, up, left and right all returned to $08FE. Down changed X from 0 to 1 and up restored 0. Both returned AF = $0044.

**Physical ROM** [`05:6E83`](rom.md#p056E83) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `cp 04ah · ret z`

[Eight exploratory calls](trials.md#trial51B5) · [Targeted test](focused.h) · [Caller replay](callers.md#capture51B5)

<a id="os51B8"></a>
## $51B8 · `IsOP1ResID`

Test the name in OP1 for the regression residual list RESID.

**Physical ROM** [`07:6305`](rom.md#p076305) · **Page byte** `$07` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:51B8), Wilson

**Entry** `push hl · push de · push bc · ld hl,08478h · ld de,0631bh · ld b,007h · inc hl · inc de · ld a,(de) · cp (hl) · jr nz,$+4`

<a id="os51BB"></a>
## $51BB · `HandleStatPlotKey`

Handle a stat plot editor key. kEnter and kAlphaEnter (5 and 6) go through $51BE to leave ALPHA and insert mode. Other keys continue at $05:4C06. ENTER and the vertical arrows returned to the monitor at $08FE while editing the plot lists.

**Physical ROM** [`05:4A1E`](rom.md#p054A1E) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `cp 006h · jr z,$+7`

[Eight exploratory calls](trials.md#trial51BB) · [Targeted test](focused.h) · [Caller replay](callers.md#capture51BB)

<a id="os51BE"></a>
## $51BE · `CancelAlphaBeforeAction`

Leave ALPHA and insert mode before continuing the current activity.

**Physical ROM** [`05:4A27`](rom.md#p054A27) · **Page byte** `$05` · **Name / note source** Research

**Entry** `call 004c6h`

<a id="os51C1"></a>
## $51C1 · `DrawLinkStatus`

Prepare the link status display. The OS clears the LCD, sets winBtm to 7 and chooses the message using $8A36 and bit 7 of $8A01. In both snapshots the cursor ended on row 7. A live transfer is needed to check the individual messages.

**Physical ROM** [`3B:5456`](rom.md#p3B5456) · **Page byte** `$7B` · **Name / note source** Research · **Probe** passed

**Entry** `set 1,(iy+00dh) · set 0,(iy+007h) · call 03e4ah`

[Eight exploratory calls](trials.md#trial51C1) · [Targeted test](focused.h)

<a id="os51C4"></a>
## $51C4 · `MoveModeSelection`

Move between MODE settings using the key in A and the descriptor at ($97A3). From selection 2, right, left, up and down selected 3, 2, 0 and 4 respectively in $97A2. The pointer followed the 15-byte records at $656A. A = 0 stayed on 2. ENTER and the optional hook take separate paths.

**Physical ROM** [`37:5F99`](rom.md#p375F99) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `ld ix,(097a3h) · ld b,a · ld a,003h · bit 4,(iy+036h) · call nz,03afch`

[Eight exploratory calls](trials.md#trial51C4) · [Targeted test](focused.h)

**Stock visits** MathPrint 9, Classic 10, wide field 9. Previous instructions at `00:0900`.

<a id="os51C7"></a>
## $51C7 · `DispAboutScreen`

Display the MEM menu’s About screen.

**Physical ROM** [`01:6A50`](rom.md#p016A50) · **Page byte** `$01` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:51C7)

**Entry** `call 03ef8h`

<a id="os51CA"></a>
## $51CA · `ChkHelpHookVer`

Check compatibility of the installed help hook.

**Physical ROM** [`01:7BD9`](rom.md#p017BD9) · **Page byte** `$01` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:51CA), Wilson

**Entry** `push hl · ld hl,09bb8h · jr $+6`

<a id="os51CD"></a>
## $51CD · `Disp32`

Print the 32-bit value at $839F in the large font.

**Physical ROM** [`01:5B55`](rom.md#p015B55) · **Page byte** `$01` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:51CD), Wilson

**Entry** `push bc · ld bc,(0839fh) · ld (08478h),bc · ld bc,(083a1h) · ld (0847ah),bc · ld hl,0848dh · ld e,a · ld d,000h · add hl,de · push de · push hl · ld b,a · ld de,0000ah · push hl · push bc · bcall $80B1`

<a id="os51D0"></a>
## $51D0 · `RedrawWindowSettings`

Redraw the graph WINDOW fields while preserving the caller’s cursor and window state. The draw path reached $474A with a temporary seven-row window. The saved cursor, winLeftEdge, callback word at $979F and word at $8D0B survived. winBtm was 8 on return.

**Physical ROM** [`03:7D66`](rom.md#p037D66) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 07476h`

[Eight exploratory calls](trials.md#trial51D0) · [Targeted test](display.h)

<a id="os51D3"></a>
## $51D3 · `DrawEditorIndex`

Draw the index at $96FC in two small-font positions at pixel columns 87 and 91 on the top row. Values below 10 use a blank ($06) in the tens position. The digits use glyphs $80–$89. All values from 0 through 20 were checked at the character renderer, including 10 and 20.

**Physical ROM** [`05:49B6`](rom.md#p0549B6) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(096fch) · cp 00ah · jr nc,$+14`

[Eight exploratory calls](trials.md#trial51D3) · [Targeted test](fields.h)

<a id="os51D6"></a>
## $51D6 · `DrawModeSettings`

Draw the MODE choices from the current settings, including the clock option. Both modes returned with “SET CLOCK” at $9D65. The stock MODE trace also reached this routine. The test checks the final label, not every highlighted choice.

**Physical ROM** [`37:5B9B`](rom.md#p375B9B) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `res 1,(iy+015h) · res 4,(iy+012h) · call 06ae2h`

[Eight exploratory calls](trials.md#trial51D6) · [Targeted test](focused.h)

**Stock visits** MathPrint 3, Classic 3, wide field 3. Previous instructions at `37:4CEE`, `37:60D7`.

<a id="os51D9"></a>
## $51D9 · `DrawPlotNames`

Draw Plot1, Plot2 and Plot3 across the top of the Y= editor. The ordinary path used the consecutive strings at $00:2883 and returned after the labels. The split-screen position and optional callback are untested.

**Physical ROM** [`06:6D02`](rom.md#p066D02) · **Page byte** `$06` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,003h · call 07b5bh`

[Eight exploratory calls](trials.md#trial51D9) · [Targeted test](focused.h)

<a id="os51DC"></a>
## $51DC · `DrawTableEditor`

Draw the dividing lines in the table editor, accounting for vertical split mode.

**Physical ROM** [`05:5BA2`](rom.md#p055BA2) · **Page byte** `$05` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:51DC)

**Entry** `call 02176h`

<a id="os51DF"></a>
## $51DF · `DrawListPrompt`

Write the selected list name on the bottom line before the element prompt at $522D. Add the column offset at $970F and selection at $9710 to index five-byte names starting at $9711. Entries 0–5 draw L and a subscript from 1 to 6. The named-list test passed TESTX to the string renderer. $71 selects a different prompt.

**Physical ROM** [`05:55AC`](rom.md#p0555AC) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `call 05585h`

[Eight exploratory calls](trials.md#trial51DF) · [Targeted test](editor.h)

<a id="os51E2"></a>
## $51E2 · `DrawListHeadings`

Erase the heading line, starting at row 0 normally or row 4 in horizontal split mode. Draw three list headings with column indices 0, 1 and 2 at $05:5D4F. The five bytes at $84C7 are saved in OP2 and restored afterward. Both layouts preserved a test name.

**Physical ROM** [`05:52AE`](rom.md#p0552AE) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,084c7h · ld de,08483h · call 01ab3h`

[Eight exploratory calls](trials.md#trial51E2) · [Targeted test](editor.h)

<a id="os51E5"></a>
## $51E5 · `DisplayMatrixDimensions`

Print a space and look up matrix [A] through [J] using the zero-based number in A. If absent, erase the rest of the line. Both absent [A] and [J] reached EraseEOL with their respective $5C names and returned at column 1. For existing matrices the dimensions begin in column 6. Matrices created by $4321 displayed 2×3 for [A] and 12×1 for [J], using character $09 between rows and columns and spaces to the end of the line.

**Physical ROM** [`05:4619`](rom.md#p054619) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `push af · ld a,020h · call 03fdch`

[Eight exploratory calls](trials.md#trial51E5) · [Targeted test](editor.h) · [Caller and layout tests](layout.h)

<a id="os51E8"></a>
## $51E8 · `HighlightListCell`

Set textInverse and select the part of the list editor to redraw. Compare the row at $96FE with the length at $9704. Row 0 selects the column header, a populated row selects its value and a row beyond the list selects the blank cell. Checked those branches for rows 0, 1 and 2 of a one-element list.

**Physical ROM** [`05:5240`](rom.md#p055240) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `set 3,(iy+005h) · call 0553eh`

[Eight exploratory calls](trials.md#trial51E8) · [Targeted test](editor.h)

<a id="os51EB"></a>
## $51EB · `HighlightMatrixCell`

Skip the redraw when the callback at $858D is $4149 or $4253. Otherwise enable textInverse, position the pen from the matrix indices at $970A and $970B and draw the entry. Both early returns and entry to the positioning code were checked. Rendering requires a valid matrix.

**Physical ROM** [`05:42BB`](rom.md#p0542BB) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `call 042b2h`

[Eight exploratory calls](trials.md#trial51EB) · [Targeted test](editor.h)

<a id="os51EE"></a>
## $51EE · `HighlightTableEntry`

Select inverse text while displaying the current table entry. Direct entry and the full-screen path through $52B4 both set textInverse before $05:75C0 and returned with BC and HL intact. The selected value depends on the table state.

**Physical ROM** [`05:66F9`](rom.md#p0566F9) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `set 3,(iy+005h) · push bc · push hl · call 075c0h`

[Eight exploratory calls](trials.md#trial51EE) · [Targeted test](focused.h)

<a id="os51F1"></a>
## $51F1 · `MatrixName`

Build a matrix name in OP1. A = 0 and 9 selected [A] and [J] with prefix $5C and a zero terminator.

**Physical ROM** [`05:4056`](rom.md#p054056) · **Page byte** `$05` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:51F1) · **Probe** passed

**Entry** `ld (0847ah),a · ld a,05ch · ld (08479h),a · sub a · ld (0847bh),a · ret`

<a id="os51F4"></a>
## $51F4 · `DisplayPlotSummary`

Temporarily select the statistical plot numbered by D, starting at zero. Use IX for the selected 17-byte record and reserve the last text row while drawing the plot summary. D = 0, 1 and 2 selected $92C9, $92DA and $92EB. The previous selection at $92FC and winBtm were restored.

**Physical ROM** [`35:60D1`](rom.md#p3560D1) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(092fch) · push af · ld a,d · ld (092fch),a · call 05d07h`

[Eight exploratory calls](trials.md#trial51F4) · [Targeted test](display.h)

<a id="os51F7"></a>
## $51F7 · `PrintPlotLabel`

Use E as a byte offset into the word table at $35:63D2. The first twelve even offsets, 0 through 22, select a space followed by 1, L1 through L6, On, Off and Plot1 through Plot3. Copy 18 bytes to keyForStr at $9D76 and print through the first zero. Tested every label and the resulting cursor column.

**Physical ROM** [`35:6485`](rom.md#p356485) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `call 0608ah`

[Eight exploratory calls](trials.md#trial51F7) · [Targeted test](graph.h)

<a id="os51FA"></a>
## $51FA · `SaveGraphPen`

Save penCol and penRow together before calling the display routine.

**Physical ROM** [`37:5F0B`](rom.md#p375F0B) · **Page byte** `$77` · **Name / note source** Research

**Entry** `ld hl,(086d7h) · push hl · call 03ddeh`

<a id="os51FD"></a>
## $51FD · `SaveTextCursor`

Save curRow and curCol before calling the display routine.

**Physical ROM** [`35:5C47`](rom.md#p355C47) · **Page byte** `$75` · **Name / note source** Research

**Entry** `ld hl,(0844bh) · push hl · call 05c33h`

<a id="os5200"></a>
## $5200 · `IsMain5F99`

Return Z if the current main handler cxMain is $5F99. HL contains the difference.

**Physical ROM** [`37:5D82`](rom.md#p375D82) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,(0858dh) · ld de,05f99h · or a · sbc hl,de · ret`

<a id="os5203"></a>
## $5203 · `IsMain5D53`

Return Z if the current main handler cxMain is $5D53. HL contains the difference.

**Physical ROM** [`35:5D3C`](rom.md#p355D3C) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,(0858dh) · ld de,05d53h · or a · sbc hl,de · ret`

<a id="os5206"></a>
## $5206 · `RecoverNumericEdit`

Same ROM entry as numError02 ($4780). Recover from an error during numeric entry. With the edit buffer closed the OS installed $03:49DB as its local error handler in both modes. Recovery with an existing edit buffer takes a different path. After Xmin = 1/0 raised an error, choosing Goto reopened WINDOW with the expression intact at row 1, column 9. The shared destination alone cannot distinguish the two selectors.

**Physical ROM** [`03:49B3`](rom.md#p0349B3) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `bit 2,(iy+001h) · jr nz,$+17`

[Eight exploratory calls](trials.md#trial5206) · [Targeted test](focused.h) · [Caller replay](callers.md#capture5206)

**Same implementation** [$4780](shared.md#os4780). Visits cannot identify a unique selector.

<a id="os5209"></a>
## $5209 · `RedisplayNumericEntry`

Clear bit 0 of $89FE, move to the beginning of the edit buffer with BufToTop and display through the end of the line with fdispEOL. Both modes returned with the bit cleared. The fixtures used an empty input line.

**Physical ROM** [`03:4883`](rom.md#p034883) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `res 0,(iy+00eh) · call 03be6h`

[Eight exploratory calls](trials.md#trial5209) · [Targeted test](focused.h)

<a id="os520C"></a>
## $520C · `CheckYEditorDown`

Handle kDown in the Y= editor. A = 4 enters the movement checks at $00:21CD. Other keys continue at $06:6EF8, as tested with A = 8. Moving past the last equation depends on the current graph mode and selection. Opening Y= entered from $06:6E26 with A = $49 and returned to the monitor. The down-key branch was tested separately.

**Physical ROM** [`06:6E73`](rom.md#p066E73) · **Page byte** `$06` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `cp 004h · jp nz,06ef8h`

[Unresolved](../app-branches.md#gate520C)

[Eight exploratory calls](trials.md#trial520C) · [Targeted test](focused.h) · [Caller replay](callers.md#capture520C)

<a id="os520F"></a>
## $520F · `ClearFlag0EBit1`

Clear bit 1 at IY+$0E and return.

**Physical ROM** [`03:4671`](rom.md#p034671) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `res 1,(iy+00eh) · ret`

<a id="os5212"></a>
## $5212 · `OpenNumericEquation`

Create a 20-byte temporary equation for numeric entry. Save its Symbol Table pointer in editSym ($9706) and open it as the edit buffer. Tests checked the creation length, pointer on entry to $361C, bit 6 of $89F5 and the active edit flag on return.

**Physical ROM** [`03:4292`](rom.md#p034292) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 04693h`

[Eight exploratory calls](trials.md#trial5212) · [Targeted test](focused.h)

<a id="os5215"></a>
## $5215 · `DispatchParserStatement`

Prepare a statement for parser dispatch. Pass the original A in B and set C = 1. ZoomFit (program 6) entered with internal code $58 and subsequently reached $510D with $65. With $9652 ending in 5 and a zero operator byte, A = $85 gave BC = $8501 when numOP1 was clear and ErrSyntax when set. The interactive Input and Manual-Fit tests followed this statement through the return to $068E. During the wait TI-OS reads the real-time clock, so matching key times alone cannot guarantee the same flags in RAM.

**Physical ROM** [`38:6FE8`](rom.md#p386FE8) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed · **Parser replay**

**Entry** `push af · call 0724ah`

[Eight exploratory calls](trials.md#trial5215) · [Targeted test](state.h) · [Caller replay](callers.md#capture5215)

<a id="os5218"></a>
## $5218 · `DispatchParserCode`

After checking for a pending operand through $521B, route A = $22–$28 or $A2 to $38:7176 for special argument processing. All other bytes enter the shared parser continuation at $38:69C1. With numOP1 clear, all 256 values arrived unchanged at the expected branch. Program 9 supplied $25 for nDeriv(X,X,2). The parser continued through $521E and returned the TI floating-point value 1 in OP1.

**Physical ROM** [`38:695F`](rom.md#p38695F) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed · **Parser replay**

**Entry** `push af · call 06a00h`

[Eight exploratory calls](trials.md#trial5218) · [Targeted test](state.h) · [Caller replay](callers.md#capture5218)

<a id="os521B"></a>
## $521B · `CheckPendingOperand`

Use numOP1 in ParsFlag2 to decide whether to process an existing parser result. With no result, return A = $82 and Z set, leaving BC and HL alone. With a result, the first operator stack check saw D = $82 and E = $80. During list entry the digit tokens for 1, 2 and 3 all took the no-result path and returned to $38:5BA5.

**Physical ROM** [`38:6A0B`](rom.md#p386A0B) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `ld a,082h · call 0024ah`

[Eight exploratory calls](trials.md#trial521B) · [Targeted test](state.h) · [Caller replay](callers.md#capture521B)

**Stock visits** MathPrint 11, Classic 2, wide field 1. Previous instructions at `38:5BA2`, `38:69CA`, `38:6A01`.

<a id="os521E"></a>
## $521E · `MarkOperandReady`

Tell the parser that OP1 contains a result by setting numOP1, then advance the input via $38:69C1. The list editor took this path while parsing the quoted formula for L2. In program 9 the parser continued to the end of nDeriv(X,X,2) with 1 in OP1. Use this entry only during an active parse.

**Physical ROM** [`38:5CA7`](rom.md#p385CA7) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 06b59h`

[Eight exploratory calls](trials.md#trial521E) · [Targeted test](state.h) · [Caller replay](callers.md#capture521E)

<a id="os5221"></a>
## $5221 · `Chk_Batt_Level`

Sample battery status through port 2. WikiTI describes a level returned in A.

**Physical ROM** [`39:7E75`](rom.md#p397E75) · **Page byte** `$79` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5221)

**Entry** `res 5,(iy+018h) · in a,(002h) · ld c,000h · bit 0,a · ld a,c · ret z`

[Branch path](../app-branches.md#gate5221)

<a id="os5224"></a>
## $5224 · `CheckFlag14Bit1`

Return immediately when bit 1 at IY+$14 is clear. This shares its entire entry with $5299.

**Physical ROM** [`05:77CC`](rom.md#p0577CC) · **Page byte** `$05` · **Name / note source** Research

**Entry** `bit 1,(iy+014h) · ret z`

**Same implementation** [$5299](added.md#os5299). Visits cannot identify a unique selector.

<a id="os5227"></a>
## $5227 · `CheckFlag02Bit0`

Return immediately when bit 0 at IY+2 is clear.

**Physical ROM** [`05:7814`](rom.md#p057814) · **Page byte** `$05` · **Name / note source** Research

**Entry** `bit 0,(iy+002h) · ret z`

<a id="os522A"></a>
## $522A · `DrawPlotListName`

Use A = 0, 1 or 2 to choose Xlist, Ylist or Freq for the plot at $8E63. Prepare the $5D name in OP1, look it up and draw it with DisplayEquSmall in the ordinary layout. Restore the word at $8D18. A field starting with $0F skips drawing and returns Z. Both paths were checked for every field and plot.

**Physical ROM** [`03:6663`](rom.md#p036663) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 064e4h`

[Eight exploratory calls](trials.md#trial522A) · [Targeted test](plots.h)

<a id="os522D"></a>
## $522D · `DrawElementPrompt`

Finish the editor prompt with the current element number and an equals sign. If the word at $96FE is zero, omit the parentheses and number. Otherwise display the number in parentheses first. Tested the character calls for zero, 24 and 1234.

**Physical ROM** [`05:55CE`](rom.md#p0555CE) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `call 0569bh`

[Eight exploratory calls](trials.md#trial522D) · [Targeted test](fields.h)

<a id="os5230"></a>
## $5230 · `GetPlotListName`

Build a name for a Symbol Table lookup. Set $8E63 to plot 1, 2 or 3 and A to 0 for Xlist, 1 for Ylist or 2 for Freq. Use $5296 to find the field. OP1+1 receives the list token $5D, five name bytes and a terminating zero. All nine combinations were checked.

**Physical ROM** [`03:64D2`](rom.md#p0364D2) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 064e4h`

[Eight exploratory calls](trials.md#trial5230) · [Targeted test](services.h)

<a id="os5233"></a>
## $5233 · `GoToLastRow`

Position the text cursor and small-font pen on the bottom line.

**Physical ROM** [`05:5585`](rom.md#p055585) · **Page byte** `$05` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5233)

**Entry** `ld hl,00007h · ld (0844bh),hl · call 052a4h`

<a id="os5236"></a>
## $5236 · `RectBorder`

Draw, erase or invert the border of a rectangular region.

**Physical ROM** [`3B:6AD8`](rom.md#p3B6AD8) · **Page byte** `$7B` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5236)

**Entry** `bit 2,(iy+02bh) · push af · set 2,(iy+02bh) · ld a,03fh · sub h · ld h,l · ld l,a · ld a,03fh · sub d · ld d,e · ld e,a · push hl · ld h,b · pop bc · push bc · ld b,d · call 034d2h`

**Stock visits** MathPrint 3, Classic 3, wide field 2. Previous instructions at `3B:6AD6`.

<a id="os5239"></a>
## $5239 · `GetEditorListLength`

Look up the list selected by the one-based column at $96FC and store its element count at $9704. The OS reads a word before the elements. An empty L1 and an absent named list gave zero. Changing only the stored length to 12 gave 12. Table context instead obtains the name through $5230.

**Physical ROM** [`05:5575`](rom.md#p055575) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `call 0560bh`

[Eight exploratory calls](trials.md#trial5239) · [Targeted test](editor.h)

<a id="os523C"></a>
## $523C · `CheckListEditorFormulas`

Check the lists visible in the statistics editor for attached formulas. Install error recovery at $0766, then use the first visible column at $970F to begin the list search through $5245. With L1 = {1,2} and the formula “L1+1” attached to L2, appending 3 to L1 recalculated L2 as {2,3,4}. Both lists were checked byte for byte.

**Physical ROM** [`05:578C`](rom.md#p05578C) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `ld hl,00766h · call 027f3h`

[Eight exploratory calls](trials.md#trial523C) · [Targeted test](state.h) · [Caller replay](callers.md#capture523C)

<a id="os523F"></a>
## $523F · `FindPreviousActivePlot`

Search backward from the one-based plot number in A. In the tested $51 mode, return the preceding enabled plot in A or zero with Z set if none exists. All eight enable masks and three starting positions were checked. This enters PREVPLOT ($47BF) after its initial mode check. The $7F mode additionally skips plot types 2 and higher.

**Physical ROM** [`03:689F`](rom.md#p03689F) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `cp 001h · jr z,$-15`

[Eight exploratory calls](trials.md#trial523F) · [Targeted test](plots.h)

<a id="os5242"></a>
## $5242 · `LoadA6`

Return A = 6. WikiTI’s LoadA5 name and value disagree with the two instructions on this image.

**Physical ROM** [`3B:75C2`](rom.md#p3B75C2) · **Page byte** `$7B` · **Name / note source** Research, [WikiTI LoadA5](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5242), Wilson LoadA5 · **Probe** passed

**Entry** `ld a,006h · ret`

<a id="os5245"></a>
## $5245 · `GetEditorFormulaNumber`

Look up the selected list and read its formula number through GET_FORM_NUM ($434E). Return A = 0 and Z set if absent or unlinked. The stock L1 record returned zero. Changing the formula byte at $FD2B to 7 gave A = 7 and NZ. $52C3 uses this to skip lists without a formula.

**Physical ROM** [`05:5B61`](rom.md#p055B61) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `call 0560bh`

[Eight exploratory calls](trials.md#trial5245) · [Targeted test](editor.h)

<a id="os5248"></a>
## $5248 · `NamedListToOP1`

Prepare a named list reference in OP1 using the list token $5D.

**Physical ROM** [`05:5626`](rom.md#p055626) · **Page byte** `$05` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5248)

**Entry** `ex de,hl · ld a,05dh · ld (08479h),a · ld hl,0847ah · ex de,hl · call 01ab3h`

<a id="os524B"></a>
## $524B · `InitializeYEditorDisplay`

Prepare the Y= display and initialize the numeric entry area through InitNumVec. The test follows the setup call at $35E0 through return and checks curRow = 1 on the initial screen. It does not cover a populated equation list.

**Physical ROM** [`06:6DBA`](rom.md#p066DBA) · **Page byte** `$06` · **Name / note source** Research · **Probe** passed

**Entry** `call 035e0h`

[Eight exploratory calls](trials.md#trial524B) · [Targeted test](state.h)

<a id="os524E"></a>
## $524E · `ComparePlotName`

Compare nameBuff ($84C7) with the current plot record, stopping after four bytes or a zero. The list prefix $5D has special handling. A different initial byte in “ABC” reached $35:5DC4 with DE still pointing at nameBuff. The stat plot editor called from $05:4B19 with the two-byte names for L2 ($5D $01) and L1 ($5D $00) in nameBuff.

**Physical ROM** [`35:5E92`](rom.md#p355E92) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 05f97h`

[Eight exploratory calls](trials.md#trial524E) · [Targeted test](state.h) · [Caller replay](callers.md#capture524E)

<a id="os5251"></a>
## $5251 · `FetchThirdStackOperand`

Read FPS2 into OP1 without popping the two operands above it.

**Physical ROM** [`35:6557`](rom.md#p356557) · **Page byte** `$75` · **Name / note source** Research

**Entry** `call 016b5h`

<a id="os5254"></a>
## $5254 · `RegisterUSBCallback`

Supply the callback page in A and its address in HL. EasyData passed $28:6EA7. A clear bit 4 on port $4D returned $FC with carry. With simulated USB status, $FE with carry returned the saved words at $9C16, $9C18 and $9C1A in BC, HL and DE. EasyData checks BC against $08F7 on this path. The ROM success path saves A:HL at $9C13–$9C15 and returns zero with carry clear. Callback execution remains untested.

**Physical ROM** [`35:4696`](rom.md#p354696) · **Page byte** `$75` · **Name / note source** Research

**Entry** `push af · push hl · in a,(04dh) · and 010h · jr nz,$+8`

[App and prepared tests](../app-callers.md#app5254)

<a id="os5257"></a>
## $5257 · `ClearUSBCallback`

Run the device reset at $35:4C14 and clear the request byte and pointer at $9C13–$9C15. Return BC, HL and DE from the three saved words at $9C16, $9C18 and $9C1A with A = 0 and carry clear. Tested with bit 3 at $8A31 set to skip device I/O. See $5311.

**Physical ROM** [`35:46FC`](rom.md#p3546FC) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `call 04c14h`

[Prepared caller](../app-callers.md#app5257)

[Eight exploratory calls](trials.md#trial5257) · [Targeted test](fields.h)

<a id="os525A"></a>
## $525A · `StartUSBReportWrite`

Pass a USB request record in HL. With simulated device status the OS saved HL at $9C1C, set (HL+2) to 1 and wrote the setup bytes 21 09 00 02 00 00 08 00 to port $A0. EasyData received A = 0 with carry clear. Clearing bit 3 of port $4C gave $FF with carry. Transfer completion needs a peer.

**Physical ROM** [`35:470B`](rom.md#p35470B) · **Page byte** `$75` · **Name / note source** Research

**Entry** `in a,(04ch) · and 008h · jp z,046f6h`

[Prepared caller](../app-callers.md#app525A)

<a id="os525D"></a>
## $525D · `StartUSBReportRead`

Pass a receive record in HL. With simulated device status the OS saved HL at $9C1E, set (HL+2) to 1 and wrote $20 to port $94. EasyData received A = 0 with carry clear. Clearing bit 3 of port $4C gave $FF with carry. Use $5260 to clear the pointer. No incoming data was tested.

**Physical ROM** [`35:48BA`](rom.md#p3548BA) · **Page byte** `$75` · **Name / note source** Research

**Entry** `in a,(04ch) · and 008h · jp z,046f6h`

[Prepared caller](../app-callers.md#app525D)

<a id="os5260"></a>
## $5260 · `ClearUSBReceivePointer`

Clear the word at $9C1E with interrupts disabled, enable interrupts and return BC, HL and DE from $9C16, $9C18 and $9C1A. The test left the three request bytes at $9C13 intact, unlike $5257.

**Physical ROM** [`35:48D1`](rom.md#p3548D1) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `push hl · ld hl,00000h · di · ld (09c1eh),hl · pop hl · ei · jp 046e5h`

[Prepared caller](../app-callers.md#app5260)

[Eight exploratory calls](trials.md#trial5260) · [Targeted test](fields.h)

<a id="os5263"></a>
## $5263 · `FindAppLibrary`

Start an application library search at the top of application Flash. The base model starts B at $2A, one page above $29, then uses $5266. The scan looks for a library header and compares the identifier at $4087 with DE. With no installed applications it stopped with A = 1 and page $07 in $82A3. A successful lookup still needs a matching library.

**Physical ROM** [`37:454B`](rom.md#p37454B) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed · **No matching app**

**Entry** `ld a,029h · call 01848h`

[Eight exploratory calls](trials.md#trial5263) · [Targeted test](device.h)

<a id="os5266"></a>
## $5266 · `FindNextAppLibrary`

Continue the library search below page B. This lets the caller resume partway through the application area. B = $29 and $2A both reached the scan with that page in $82A3 and returned A = 1 at the lower boundary on an empty calculator. See $5263 for the initial search.

**Physical ROM** [`37:4556`](rom.md#p374556) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed · **No matching app**

**Entry** `ld a,b · ld (082a3h),a · push de · call 02d3ah`

[Eight exploratory calls](trials.md#trial5266) · [Targeted test](device.h)

<a id="os5269"></a>
## $5269 · `MatchLibraryRecord`

Read a counted table at B:HL. Each record supplies a result byte, a word mask and the comparison values selected by the mask. With mask 3 the words must match $9C16 and $9C18. A match returned the record byte ($42) with Z set. Either mismatch returned A = 1 with Z clear. An empty table returned zero with Z set. BC and HL survived. Other masks remain untested.

**Physical ROM** [`37:4575`](rom.md#p374575) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `push bc · push hl · call 04416h`

[Eight exploratory calls](trials.md#trial5269) · [Targeted test](device.h)

<a id="os526C"></a>
## $526C · `ReserveTimer`

Claim the OS timer. Success returns A = 0, carry clear and B = $70. Save B and pass it in A to the other timer calls. A second reservation returns carry with A = 1. State at $9C0C starts at 1.

**Physical ROM** [`03:7EA9`](rom.md#p037EA9) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(09c0ch) · bit 0,a · ld a,001h · jr nz,$+13`

[Prepared caller](../app-callers.md#app526C)

[Eight exploratory calls](trials.md#trial526C) · [Targeted test](services.h)

<a id="os526F"></a>
## $526F · `ReleaseTimer`

Give back the timer identified by A = $70. Stop the timer and clear the seven bytes at $9C0C–$9C12, including any unread expirations. Return A = 0 with carry clear. A bad handle returns carry and A = 2.

**Physical ROM** [`03:7EBF`](rom.md#p037EBF) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 07fc5h`

[Prepared caller](../app-callers.md#app526F)

[Eight exploratory calls](trials.md#trial526F) · [Targeted test](services.h)

<a id="os5272"></a>
## $5272 · `StartTimer`

Start the reserved timer with A = $70 and DE = count. Set C = 0 for one expiration or C nonzero to repeat. Carry clear and A = 0 mean success. Carry with A = 2 means invalid or unreserved, A = 3 means already running. The OS breaks a long count into hardware intervals. DE = $0103 left three units for the second interval.

**Physical ROM** [`03:7EC9`](rom.md#p037EC9) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 07fc5h`

[Unresolved](../app-branches.md#gate5272)

[Eight exploratory calls](trials.md#trial5272) · [Targeted test](services.h)

<a id="os5275"></a>
## $5275 · `RestartTimer`

Replace the current countdown even if it is running. Supply A = $70, DE = count and C as for $5272. A repeating four-unit test saved 4 at $9C0D and stayed active after expiration. Carry with A = 2 rejects a bad handle.

**Physical ROM** [`03:7F0E`](rom.md#p037F0E) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 07fc5h`

[Eight exploratory calls](trials.md#trial5275) · [Targeted test](services.h)

<a id="os5278"></a>
## $5278 · `StopTimer`

Stop counting without giving up the reservation. A = $70 clears the running bit in $9C0C while preserving unread expirations at $9C11. Use $5281 to collect them or $526F to discard the timer. A bad handle returns carry and A = 2.

**Physical ROM** [`03:7FB3`](rom.md#p037FB3) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 07fc5h`

[Eight exploratory calls](trials.md#trial5278) · [Targeted test](services.h)

<a id="os527B"></a>
## $527B · `WaitForTimer`

Request a one-shot interval in DE with handle $70 in A. This path forces C to zero and waits for bit 2 at $9C0C. A zero count completed immediately with one pending expiration even when C entered as 1. A bad handle returned carry and A = 2. SmartPad passed DE = 100. One emulated timer interrupt reached $03:7F25 and the wait returned A = 0 with carry clear. B still held $70 for $526F.

**Physical ROM** [`03:7F15`](rom.md#p037F15) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `ld c,000h · call 07ec9h`

[Prepared caller](../app-callers.md#app527B)

[Eight exploratory calls](trials.md#trial527B) · [Targeted test](services.h)

<a id="os527E"></a>
## $527E · `ReadTimerCount`

Check for elapsed intervals without consuming them. For handle $70 in A, HL was 0 with Z set before an event and 1 with Z clear after one event. The pending count at $9C11 remained intact. Carry and A = 2 indicate a bad handle.

**Physical ROM** [`03:7F87`](rom.md#p037F87) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 07fc5h`

[Eight exploratory calls](trials.md#trial527E) · [Targeted test](services.h)

<a id="os5281"></a>
## $5281 · `TakeTimerCount`

Collect pending expirations for handle $70 in A. Read the word at $9C11 into HL and clear both the word and the expired bit while interrupts are disabled. After taking one expiration, $527E returned zero. A bad handle returns carry and A = 2.

**Physical ROM** [`03:7F98`](rom.md#p037F98) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 07fc5h`

[Eight exploratory calls](trials.md#trial5281) · [Targeted test](services.h)

<a id="os5284"></a>
## $5284 · `SetVertGraphActive`

Show the indicator for the active graph pane in vertical split mode.

**Physical ROM** [`05:764A`](rom.md#p05764A) · **Page byte** `$05` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5284)

**Entry** `ld d,001h · call 02176h`

<a id="os5287"></a>
## $5287 · `ClearVertGraphActive`

Remove the indicator for the active graph pane in vertical split mode.

**Physical ROM** [`05:7646`](rom.md#p057646) · **Page byte** `$05` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5287)

**Entry** `ld d,000h · jr $+4`

<a id="os528A"></a>
## $528A · `EnableUSBActivityHook`

Install the USB activity callback. HL goes to $9BD4, A to $9BD6 and bit 0 of $8A2A becomes set. The usb8x app registered $29:4B18.

**Physical ROM** [`3B:7F9E`](rom.md#p3B7F9E) · **Page byte** `$7B` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:528A), Wilson EnableUSBHook · **Probe** passed

**Entry** `ld (09bd4h),hl · ld (09bd6h),a · set 0,(iy+03ah) · ret`

[App traces](../app-callers.md#app528A)

<a id="os528D"></a>
## $528D · `DisableUSBHook`

Disable USB activity callbacks by clearing bit 0 of $8A2A. The saved page remains intact. Nspire8x cleared the flag after its Dummy Test with usb8x installed.

**Physical ROM** [`3B:7FA9`](rom.md#p3B7FA9) · **Page byte** `$7B` · **Name / note source** Wilson · **Probe** passed

**Entry** `res 0,(iy+03ah) · ret`

[2.53MP app trace](../app-routes.md#route528D)

<a id="os5290"></a>
## $5290 · `CheckUSBSetup`

Test whether the USB controller needs setup. Bit 3 of $8A31 gives an immediate carry return. Simulated port $4C values $1A and $5A both returned Z set without changing $9C28. The fallback sets $9C28 to 1 and waits for hardware. That transition needs a device test.

**Physical ROM** [`35:42B0`](rom.md#p3542B0) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed · **Simulated USB**

**Entry** `bit 3,(iy+041h) · jp nz,04648h`

[Eight exploratory calls](trials.md#trial5290) · [Targeted test](device.h)

<a id="os5293"></a>
## $5293 · `StartUSBTransfer`

Begin the next USB operation. With bit 6 of $8A31 clear, set bit 0 of port $54 and write state 5 to $9C28. Bit 2 of port $8F selects which bit to set in port $81. The simulated controller saw $40 become $41 on return or $42 before the wait at $4CB9. Completion of the wait is unverified.

**Physical ROM** [`35:59CF`](rom.md#p3559CF) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed · **Simulated USB**

**Entry** `bit 6,(iy+041h) · jp nz,04c14h`

[Branch path](../app-branches.md#gate5293)

[Eight exploratory calls](trials.md#trial5293) · [Targeted test](device.h)

<a id="os5296"></a>
## $5296 · `FindPlotListField`

Locate the Xlist, Ylist or Freq name for the plot selected by $8E63. HL points to the last byte of the 17-byte plot record. Add signed DE to it to find the five-byte field. A = 0 gives −15, A = 1 gives −10, and A = 2 gives −5. See $5230 to copy the name into OP1.

**Physical ROM** [`03:64E4`](rom.md#p0364E4) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `push af · call 06645h`

[Eight exploratory calls](trials.md#trial5296) · [Targeted test](services.h)

<a id="os5299"></a>
## $5299 · `CheckFlag14Bit1`

Share the entry at $5224, including its early return when bit 1 at IY+$14 is clear.

**Physical ROM** [`05:77CC`](rom.md#p0577CC) · **Page byte** `$05` · **Name / note source** Research

**Entry** `bit 1,(iy+014h) · ret z`

**Same implementation** [$5224](added.md#os5224). Visits cannot identify a unique selector.

<a id="os529C"></a>
## $529C · `GraphLine`

Plot a line from its slope and intercept in the current graph window. A nonzero byte at $8634 causes an early return.

**Physical ROM** [`35:6764`](rom.md#p356764) · **Page byte** `$75` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:529C)

**Entry** `ld a,(08634h) · or a · ret nz`

<a id="os529F"></a>
## $529F · `ShowLineEquation`

Format the slope at $8635 and intercept at $863E as a line equation for display. For slope 2 the text buffer at $860F contained Y=2X+3 or Y=2X-3 according to the intercept sign. The split layout has less room for text. $52A8 uses the same coefficients to build equation tokens.

**Physical ROM** [`35:6819`](rom.md#p356819) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `res 7,(iy+01bh) · set 1,(iy+005h) · ld de,0860fh · push de · call 067ach`

[Eight exploratory calls](trials.md#trial529F) · [Targeted test](plots.h)

<a id="os52A2"></a>
## $52A2 · `LineThroughGraphPoints`

Compute the slope and intercept from two screen coordinates at $8D18 and $8D1A. Each word has the horizontal coordinate in the high byte. Convert to graph coordinates and store TI reals at $8635 and $863E. With unit scales and zero origins, screen points (1,1) and (3,5) gave slope 2 and intercept −2. Equal horizontal coordinates reached $2742.

**Physical ROM** [`35:6897`](rom.md#p356897) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,08634h · xor a · ld (hl),a · ld bc,(08d1ah) · ld a,(08d19h) · cp b · jr nz,$+5`

[Eight exploratory calls](trials.md#trial52A2) · [Targeted test](plots.h)

<a id="os52A5"></a>
## $52A5 · `HandleGraphNumberKey`

Continue typing a number on the graph. In STAT → CALC → Manual-Fit, place two points and type 12 for the slope. The first digit enters the numeric editor through ForceGraphKeypress. SET 2,(IY+$17) at $04:4ECF sets smartFlags bit 2 ($8A07). The loop tests it at $38:4B7D and sends the second digit and ENTER through $38:4B83 to this routine. It handles the key under local error recovery and resumes at $38:4B68 with the same SP. ENTER commits 12 and $04:66A4 clears the bit.

**Physical ROM** [`35:6F3D`](rom.md#p356F3D) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `ld hl,06f4ch · call 027f3h`

[Eight exploratory calls](trials.md#trial52A5) · [Targeted test](state.h) · [Caller replay](callers.md#capture52A5)

<a id="os52A8"></a>
## $52A8 · `StoreLineEquation`

Store the line defined by $8635 and $863E as a graph equation. A nonzero $8634 goes to $2742. In the default path, the OS selects Y1, replaces an existing equation if needed, allocates a new one and sets bit 5 of the VAT type. Slope 2 and intercept 3 produced four tokens $32 $58 $70 $33 before the graph refresh. The test stopped after writing the equation.

**Physical ROM** [`35:6FB8`](rom.md#p356FB8) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(08634h) · or a · jr z,$+5`

[Eight exploratory calls](trials.md#trial52A8) · [Targeted test](plots.h)

<a id="os52AB"></a>
## $52AB · `EditLineCoefficient`

Prepare the slope for editing when $85FD = $1E, otherwise the intercept. Format the selected real as tokens in the edit buffer and restore the cursor. With slope 2 and intercept 3 the two cases began with $32 and $33 respectively.

**Physical ROM** [`35:702A`](rom.md#p35702A) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,08635h · ld a,(085fdh) · cp 01eh · jr z,$+5`

[Eight exploratory calls](trials.md#trial52AB) · [Targeted test](plots.h)

<a id="os52AE"></a>
## $52AE · `DrawPlotListFields`

Draw the X list at pixel column 50 of row zero. For plot types 0 and 1 the second field at column 74 is the Y list. For types 2–4 the second field is frequency, omitted when the saved value is 1. Type 5 stops after the first field. Tested types 0, 2 and 5 with both frequency choices for type 2.

**Physical ROM** [`03:6746`](rom.md#p036746) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `set 1,(iy+005h) · ld hl,00032h · ld (086d7h),hl · call 06648h`

[Eight exploratory calls](trials.md#trial52AE) · [Targeted test](plots.h)

<a id="os52B1"></a>
## $52B1 · `ZifTableEditor`

Test for the table editor. Context $4A returns Z immediately. Context $40 requires an additional flag check.

**Physical ROM** [`05:79D6`](rom.md#p0579D6) · **Page byte** `$05` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52B1)

**Entry** `ld a,(0859ah) · cp 04ah · ret z`

<a id="os52B4"></a>
## $52B4 · `RedisplayTableSelection`

Check the vertical split setting before drawing the current table selection. The full-screen fixture reached $51EE and returned with BC and HL preserved. The split path also checks for the table editor ($4A) and can refresh the surrounding display.

**Physical ROM** [`05:665F`](rom.md#p05665F) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `call 02176h`

[Eight exploratory calls](trials.md#trial52B4) · [Targeted test](focused.h)

<a id="os52B7"></a>
## $52B7 · `GetPlotTypeAndEnd`

Read the plot number at $8E63. For plots 1, 2 and 3 return HL = $92D9, $92EA and $92FB respectively. A contains the low nibble of the plot type at HL−16. This lets $5296 address all three records with the same offsets.

**Physical ROM** [`03:6645`](rom.md#p036645) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(08e63h) · add a,a · ld e,a · ld d,000h · ld hl,0665bh · add hl,de · call 00033h`

[Eight exploratory calls](trials.md#trial52B7) · [Targeted test](services.h)

<a id="os52BA"></a>
## $52BA · `ResolvePlotLists`

Prepare a statistical plot’s data pointers. Pass the plot type in A and the record end in HL as returned by $52B7. For type 0, L1 and L2 populated $918E and $9192 with their data addresses. An empty first list reached $2732 and unequal lengths reached $272E. Other plot types can use a frequency list or a constant frequency of 1.

**Physical ROM** [`03:6435`](rom.md#p036435) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `ld de,0fff0h · add hl,de · ld b,a · ld a,(hl) · or a · sbc hl,de · call 01be4h`

[Eight exploratory calls](trials.md#trial52BA) · [Targeted test](plots.h)

<a id="os52BD"></a>
## $52BD · `FindAppName`

Find the name of a Flash application from its base page.

**Physical ROM** [`3D:7412`](rom.md#p3D7412) · **Page byte** `$7D` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52BD)

**Entry** `push af · inc a · ld (082a3h),a · call 0601bh`

<a id="os52C0"></a>
## $52C0 · `RestoreSplitTable`

Restore table settings for a vertical split. With vertSplit clear this returns immediately. With it set, copy TblMin and TblStep from RAM page 3 offset $03D9, restore 210 bytes from offset $03EB to $91DA and recover bit 6 of $8A03 from offset $04BD. Tested in table context $4A with bit 1 at $8A0C set. See $52CC for the save operation.

**Physical ROM** [`05:7819`](rom.md#p057819) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `call 02176h`

[Eight exploratory calls](trials.md#trial52C0) · [Targeted test](services.h)

<a id="os52C3"></a>
## $52C3 · `OpenListFormula`

Use $5245 to check for an attached formula before starting the equation lookup. An unlinked L1 and a missing named list returned Z set. With formula number 7 in the L1 record the OS reached $3256 under local error recovery. After a change to L1, TI-OS checked three columns. Only L2 had a formula (“L1+1”). Its lookup returned AF = $5B08 between two $0044 returns. The editor then contained the updated L2 values.

**Physical ROM** [`05:5B40`](rom.md#p055B40) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 05b61h`

[Eight exploratory calls](trials.md#trial52C3) · [Targeted test](focused.h) · [Caller replay](callers.md#capture52C3)

<a id="os52C6"></a>
## $52C6 · `UpdatePlotListFormulas`

Look up the internal equation name $26 plus the selected plot number at $8E63 and delete it if present. Clear bit 3 of $8A03. An enabled plot continues to Find_Parse_Formula for its input lists according to its type. Checked the names $27, $28 and $29 and the disabled-plot return. The enabled formula evaluation still needs a fixture.

**Physical ROM** [`03:6FF0`](rom.md#p036FF0) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(hl) · push af · call 068f2h`

[Eight exploratory calls](trials.md#trial52C6) · [Targeted test](plots.h)

<a id="os52C9"></a>
## $52C9 · `GrBufCpyCustom`

Copy B rows of a bitmap at HL to the LCD starting at the top.

**Physical ROM** [`04:60B0`](rom.md#p0460B0) · **Page byte** `$04` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52C9)

**Entry** `bit 0,(iy+002h) · jr z,$+20`

<a id="os52CC"></a>
## $52CC · `SaveSplitTable`

Save table settings in RAM page 3. Copy TblMin and TblStep to offset $03D9 and $91DA–$92AB to $03EB. A nonzero $8E63 leaves the first eight bytes of the latter destination untouched. Save $8A03 at offset $04BD. Both paths preserved AF and BC.

**Physical ROM** [`05:77D1`](rom.md#p0577D1) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `push af · push bc · ld hl,091e2h · ld de,043f3h · ld bc,000cah · ld a,(08e63h) · or a · jr nz,$+11`

[Eight exploratory calls](trials.md#trial52CC) · [Targeted test](services.h)

**Stock visits** MathPrint 1, Classic 1, wide field 1. Previous instructions at `00:2AB0`.

<a id="os52CF"></a>
## $52CF · `ReadSixthStackOperand`

Copy FPS5 into OP2 before continuing the calculation.

**Physical ROM** [`03:6826`](rom.md#p036826) · **Page byte** `$03` · **Name / note source** Research

**Entry** `push hl · call 015f3h`

<a id="os52D2"></a>
## $52D2 · `BackUpThenReadFPS5`

Decrement and save HL before reading FPS5 into OP2.

**Physical ROM** [`03:6815`](rom.md#p036815) · **Page byte** `$03` · **Name / note source** Research

**Entry** `dec hl · push hl · call 015f3h`

<a id="os52D5"></a>
## $52D5 · `FindSymbolEntry`

Begin with the system symbol lookup at RST $10. The caller’s next use of the result is still under review.

**Physical ROM** [`04:766F`](rom.md#p04766F) · **Page byte** `$04` · **Name / note source** Research

**Entry** `rst 10h`

<a id="os52D8"></a>
## $52D8 · `DrawTraceX`

Position the small-font pen for the graph X readout, print X= and look up and format X when bit 6 at $89F3 is clear. With the bit set, the code skips the value. Both paths drew the label and returned. The clear-bit path reached $04:7838.

**Physical ROM** [`04:760A`](rom.md#p04760A) · **Page byte** `$04` · **Name / note source** Research · **Probe** passed

**Entry** `call 0337ch`

[Eight exploratory calls](trials.md#trial52D8) · [Targeted test](display.h)

<a id="os52DB"></a>
## $52DB · `ResetGraphAndSplitState`

Leave split mode, clear the upper three bits at $8A14 and reset $9C87. The routine also calls AllEq ($4876) for the graph modes and walks the Symbol Table. With both split bits and all three high bits initially set the tested bits were clear on return.

**Physical ROM** [`35:72B6`](rom.md#p3572B6) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `call 00de6h`

[Eight exploratory calls](trials.md#trial52DB) · [Targeted test](display.h)

<a id="os52DE"></a>
## $52DE · `InitializeCalculatorDefaults`

Initialize calculator settings, including the three statistical plots, table values and home entry history. Both home snapshots reset each plot to L1, L2 and frequency 1, set TblMin to 0 and TblStep to 1, selected MathPrint and reset lastEntryPTR to $577E with no entries. The stock startup sequence enters here from $37:6B69. This changes more than the plot settings.

**Physical ROM** [`37:6B90`](rom.md#p376B90) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `call 06eb6h`

[Eight exploratory calls](trials.md#trial52DE) · [Targeted test](walk.c)

**Stock visits** MathPrint 1, Classic 1, wide field 1. Previous instructions at `37:6B69`.

<a id="os52E1"></a>
## $52E1 · `Test9C75Bit4`

Return the byte at $9C75 in A with Z set if bit 4 is clear.

**Physical ROM** [`35:5B9F`](rom.md#p355B9F) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(09c75h) · bit 4,a · ret`

<a id="os52E4"></a>
## $52E4 · `DelVarSym`

Remove the variable’s Symbol Table entry. This operation concerns the name record.

**Physical ROM** [`00:12FE`](rom.md#p0012FE) · **Page byte** `$00` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52E4)

**Entry** `push af · push bc · push de · ld bc,00009h · call 0140fh`

<a id="os52E7"></a>
## $52E7 · `FindAppUpNoCase`

Search upward through application names without distinguishing upper and lower case.

**Physical ROM** [`3D:5E48`](rom.md#p3D5E48) · **Page byte** `$7D` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52E7)

**Entry** `ld a,005h · jr $+7`

<a id="os52EA"></a>
## $52EA · `FindAppDnNoCase`

Search downward through application names without distinguishing upper and lower case.

**Physical ROM** [`3D:5E4C`](rom.md#p3D5E4C) · **Page byte** `$7D` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52EA)

**Entry** `ld a,004h · jr $+3`

<a id="os52ED"></a>
## $52ED · `DeleteInvalidApps`

Scan installed applications for invalid headers and remove affected entries. Destructive behavior was not exercised.

**Physical ROM** [`3C:58AC`](rom.md#p3C58AC) · **Page byte** `$7C` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52ED)

**Entry** `di · push af · ld a,001h · nop · di · nop · nop · im 1 · di · out (014h),a · di · call 002bfh`

[Branch byte](../app-branches.md#gate52ED)

<a id="os52F0"></a>
## $52F0 · `DeleteApp_Link`

Delete an application during a link exchange and notify the other device. Destructive behavior was not exercised.

**Physical ROM** [`3C:560C`](rom.md#p3C560C) · **Page byte** `$7C` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52F0)

**Entry** `push af · push af · ld a,001h · nop · di · nop · nop · im 1 · di · out (014h),a · di · call 002bfh`

<a id="os52F3"></a>
## $52F3 · `CompareNamesBackward`

Compare B bytes from the ends of two strings at HL and DE, folding ASCII letter case. Both pointers move backward by B. For B = 3, ABC and abc returned BC = 3. A mismatch in the middle or last position gave a smaller C. Test C against the original length for equality. Subtraction uses carry, so C is unreliable as a count of individually matching positions.

**Physical ROM** [`37:4D7E`](rom.md#p374D7E) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `xor a · ld c,000h · ld a,(de) · push bc · push af · cp 041h · jr c,$+18`

[Eight exploratory calls](trials.md#trial52F3) · [Targeted test](services.h)

<a id="os52F6"></a>
## $52F6 · `SetAppRestrictions`

Apply the selected application or program restrictions. A ≥ 5 returns immediately.

**Physical ROM** [`3D:7C19`](rom.md#p3D7C19) · **Page byte** `$7D` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52F6)

**Entry** `cp 005h · ret nc`

<a id="os52F9"></a>
## $52F9 · `RemoveAppRestrictions`

Process removal of application restrictions. A zero argument returns immediately.

**Physical ROM** [`3D:7C85`](rom.md#p3D7C85) · **Page byte** `$7D` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52F9)

**Entry** `or a · ret z`

<a id="os52FC"></a>
## $52FC · `CheckProgramRestrictions`

The menu at $39:6374 uses this status query before displaying a program. For ProgObj, ProtProgObj and TempProgObj it passes A = 2 and tests Z. On the installed test image all three followed the Z branch to $39:63A3. Direct queries with A = 0–3 returned A = 0, Z set with HL and BC preserved. The OS-only fixture stopped at $FFFF for 1–3. The exact meaning of each selector and the nonzero status still need confirmation.

**Physical ROM** [`3D:7CCE`](rom.md#p3D7CCE) · **Page byte** `$7D` · **Name / note source** Research · **Probe** passed · **Default state only**

**Entry** `push hl · push bc · cp a · jp 07c1ch`

[Eight exploratory calls](trials.md#trial52FC) · [Targeted test](state.h) · [Menu caller and boot fixture](menu_query.h)

<a id="os52FF"></a>
## $52FF · `DispAppRestrictions`

Show the Press-to-Test restrictions screen.

**Physical ROM** [`37:4611`](rom.md#p374611) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:52FF)

**Entry** `cp 006h · jr z,$+30`

<a id="os5302"></a>
## $5302 · `SetupHome`

Prepare TI-OS workspace for returning to the home screen.

**Physical ROM** [`37:6C78`](rom.md#p376C78) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5302)

**Entry** `call 00db7h`

[Unresolved](../app-branches.md#gate5302)

<a id="os5305"></a>
## $5305 · `CloseEditForDisplay`

Close the current edit buffer and prepare the display. Clear $85FD, bit 4 at $89F1 and $8A04 and bit 2 at $8A07, and set bit 7 at $8A0D. This entry skips the RestoreSplitTable call at the adjacent entry. Both closed home snapshots returned with the expected flags.

**Physical ROM** [`04:5E5D`](rom.md#p045E5D) · **Page byte** `$04` · **Name / note source** Research · **Probe** passed

**Entry** `call 05e40h`

[Eight exploratory calls](trials.md#trial5305) · [Targeted test](display.h)

<a id="os5308"></a>
## $5308 · `QueueEightByteReport`

Submit an eight-byte report with B in byte 0, A in byte 2 and zero elsewhere. The two slots begin at $82AA and $82B2. Carry indicates A = 1 for device state other than 2, 2 if bit 3 at $9C75 is clear, or 5 for a full queue. Both slots and wraparound were checked before the hardware send at $35:5AA7. The three errors preserved BC, DE and HL.

**Physical ROM** [`35:5A41`](rom.md#p355A41) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed · **No peer**

**Entry** `di · call 05a47h`

[Branch path](../app-branches.md#gate5308)

[Eight exploratory calls](trials.md#trial5308) · [Targeted test](fields.h)

<a id="os530B"></a>
## $530B · `Set9C75Bit3`

Set bit 3 of $9C75 exactly when A = 1. Clear it for other arguments.

**Physical ROM** [`35:5B84`](rom.md#p355B84) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `push hl · ld hl,09c75h · res 3,(hl) · cp 001h · jr nz,$+4`

[Branch path](../app-branches.md#gate530B)

<a id="os530E"></a>
## $530E · `TestUSBStatus6`

Test bit 6 of USB port $81 without losing A or BC. Simulated reads of $00 and $40 returned Z set and clear respectively. SmartPad took its exit branch with Z set. The physical event that raises the bit remains unknown.

**Physical ROM** [`35:5B92`](rom.md#p355B92) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed · **Simulated USB**

**Entry** `push bc · ld b,a · in a,(081h) · and 040h · ld a,b · pop bc · ret`

[App traces](../app-callers.md#app530E)

[Eight exploratory calls](trials.md#trial530E) · [Targeted test](device.h)

<a id="os5311"></a>
## $5311 · `ResetDeviceRequest`

Call $5257 and return directly. With the device I/O path suppressed, the wrapper cleared $9C13–$9C15, kept $9C1E intact and returned the three saved words in BC, HL and DE with A = 0 and carry clear.

**Physical ROM** [`35:5B9B`](rom.md#p355B9B) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `call 046fch`

[Branch path](../app-branches.md#gate5311)

[Eight exploratory calls](trials.md#trial5311) · [Targeted test](fields.h)

<a id="os5314"></a>
## $5314 · `PolarEquToOP1`

Build a polar equation name in OP1. Inputs 1 and 2 produced the r₁ and r₂ codes $5E40 and $5E41.

**Physical ROM** [`36:7FBE`](rom.md#p367FBE) · **Page byte** `$76` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5314) · **Probe** passed

**Entry** `ld hl,05e40h · jr $-23`

**Stock visits** MathPrint 6, Classic 6, wide field 6. Previous instructions at `00:2AB0`.

<a id="os5317"></a>
## $5317 · `ParametricXToOP1`

Build the X equation name for a one-based parametric pair. Arguments 1 and 2 selected $5E20 and $5E22.

**Physical ROM** [`36:7FA3`](rom.md#p367FA3) · **Page byte** `$76` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,05e20h · dec a · add a,a · jr $+3`

**Stock visits** MathPrint 12, Classic 12, wide field 12. Previous instructions at `00:2AB0`, `36:7F9A`.

<a id="os531A"></a>
## $531A · `ParametricYToOP1`

Build the X name through $5317 and set the low bit of its index to select the corresponding Y equation.

**Physical ROM** [`36:7F9A`](rom.md#p367F9A) · **Page byte** `$76` · **Name / note source** Research · **Probe** passed

**Entry** `call 07fa3h`

**Stock visits** MathPrint 6, Classic 6, wide field 6. Previous instructions at `00:2AB0`.

<a id="os531D"></a>
## $531D · `GetRestrictionsOptions`

Collect the user’s choices on the Press-to-Test configuration screen.

**Physical ROM** [`37:4776`](rom.md#p374776) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:531D)

**Entry** `jp c,0482ah`

[Unresolved](../app-branches.md#gate531D)

<a id="os5320"></a>
## $5320 · `DispResetComplete`

Show the Reset Complete message and wait for a key.

**Physical ROM** [`37:4C7D`](rom.md#p374C7D) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5320)

**Entry** `res 2,(iy+00ch) · call 04e2dh`

<a id="os5323"></a>
## $5323 · `InitializeOnStack`

Close the editor, run $52DB, process the Symbol Table and initialize onSP at $85BC. The eight bytes at $FFED become zero and the word at $FFF5 becomes $090C. All four low-bit combinations of B were tested. Bit 1 requests bit 0 at $8A0A and bit 0 requests bit 2 at $89F0.

**Physical ROM** [`37:46BE`](rom.md#p3746BE) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `push bc · call 03346h`

[Eight exploratory calls](trials.md#trial5323) · [Targeted test](display.h)

<a id="os5326"></a>
## $5326 · `FindAppCustom`

Search installed applications by name using the supplied selection criteria.

**Physical ROM** [`3D:5E51`](rom.md#p3D5E51) · **Page byte** `$7D` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5326)

**Entry** `ld bc,00000h · push bc · call 01a28h`

[Unresolved](../app-branches.md#gate5326)

<a id="os5329"></a>
## $5329 · `ClearGraphStyles`

Reset graph styles. The first 22 bytes at $9776 become zero and the next three become 6. Both neighboring bytes survived.

**Physical ROM** [`37:6AFA`](rom.md#p376AFA) · **Page byte** `$77` · **Name / note source** [WikiTI](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:5329) · **Probe** passed

**Entry** `ld a,000h · ld b,016h · ld hl,09776h · call 06b08h`

**Stock visits** MathPrint 1, Classic 1, wide field 1. Previous instructions at `37:6BB2`.

<a id="os532C"></a>
## $532C · `AdvanceParserInput`

Advance the input cursor and fetch the next byte before interpreting it.

**Physical ROM** [`38:544D`](rom.md#p38544D) · **Page byte** `$78` · **Name / note source** Research

**Entry** `call 0721fh`

<a id="os532F"></a>
## $532F · `PrepareCurrentField`

Initialize the MathPrint editor, fetch the current field or copy the edit tail through $5389 and check for a structured token at $34:4364. Both home snapshots reached those stages and returned with the edit buffer active. A selected template can take another path. On startup the current field pointer at $8DC2 was $9DCD on return.

**Physical ROM** [`34:4152`](rom.md#p344152) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 0400dh`

[Eight exploratory calls](trials.md#trial532F) · [Targeted test](state.h) · [Caller replay](callers.md#capture532F)

**Stock visits** MathPrint 9, Classic 2, wide field 4. Previous instructions at `00:2AB0`.

<a id="os5332"></a>
## $5332 · `SubtractFieldWords`

Read two words from a field record and subtract the second from the first. The result is in HL.

**Physical ROM** [`34:4022`](rom.md#p344022) · **Page byte** `$74` · **Name / note source** Research

**Entry** `call 0763bh`

**Stock visits** MathPrint 5, Classic 0, wide field 1. Previous instructions at `34:4754`.

<a id="os5335"></a>
## $5335 · `ResetGraphWindow`

Prepare the graph window variables and call ZooDefault ($4867). The preliminary loops visit four nine-byte values at $9152 and 23 at $8F50. In both home modes Xmin and Xmax changed from 2 and 3 to −10 and 10.

**Physical ROM** [`04:66D1`](rom.md#p0466D1) · **Page byte** `$04` · **Name / note source** Research · **Probe** passed

**Entry** `call 05dcah`

[Eight exploratory calls](trials.md#trial5335) · [Targeted test](display.h)

<a id="os5338"></a>
## $5338 · `Call5341WithBit0`

Set bit 0 of A and invoke $5341.

**Physical ROM** [`02:7DFA`](rom.md#p027DFA) · **Page byte** `$02` · **Name / note source** Research

**Entry** `or 001h · bcall $5341`

<a id="os533B"></a>
## $533B · `Clear8E67ThenCall5341`

Clear $8E67 and call $5341 with A = 1.

**Physical ROM** [`02:7D99`](rom.md#p027D99) · **Page byte** `$02` · **Name / note source** Research

**Entry** `xor a · ld (08e67h),a · or 001h · bcall $5341`

<a id="os533E"></a>
## $533E · `CheckLineEndFirst`

Check for a statement terminator before continuing the parser operation.

**Physical ROM** [`38:4252`](rom.md#p384252) · **Page byte** `$78` · **Name / note source** Research

**Entry** `call 072b1h`

<a id="os5341"></a>
## $5341 · `ReadParserArgument`

Read an argument while preserving the incoming AF and temporary count pointer pTempCnt across the initial call to STEQARG2. Program 10 converted L1 to matrix [A] and back into L2. Calls from $02:7D9F and $02:7DFC returned with AF restored. The final OP1 named L2 ($01 $5D $01). This check covers the destination name only.

**Physical ROM** [`38:557D`](rom.md#p38557D) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed · **Parser replay**

**Entry** `ld hl,(0982ah) · push hl · push af · call 045cdh`

[Eight exploratory calls](trials.md#trial5341) · [Targeted test](state.h) · [Caller replay](callers.md#capture5341)

<a id="os5344"></a>
## $5344 · `CheckLineEndAlternate`

Begin with the same statement-end test as $533E.

**Physical ROM** [`38:4B19`](rom.md#p384B19) · **Page byte** `$78` · **Name / note source** Research

**Entry** `call 072b1h`

<a id="os5347"></a>
## $5347 · `SetZoomScale`

Set a graph window centered on zero with A pixels per unit. In the full-size window deltaX and deltaY start with the digits of 1/A for A = 1 through 5. A = 2 gave Xmin = −23.5, Xmax = 23.5, Ymin = −15.5 and Ymax = 15.5. A = 0 raised error $82. Xscl and Yscl are separate from pixel spacing.

**Physical ROM** [`36:7D3C`](rom.md#p367D3C) · **Page byte** `$76` · **Name / note source** Research · **Probe** passed

**Entry** `push af · call 07bc1h`

[Eight exploratory calls](trials.md#trial5347) · [Targeted test](focused.h)

<a id="os534A"></a>
## $534A · `SelectZoomScale`

Translate a zoom command byte in A into the scale for $5347. Codes $CF through $D6 passed 2, 3, 4, 5, 8, 10, 1 and 0 respectively. Code $CE took the separate path at $36:7BDC. Selecting the last ZOOM menu item by pressing up and ENTER reached this routine from $04:503F with $D4, selecting scale 10. No bounds check precedes the lookup.

**Physical ROM** [`36:7D88`](rom.md#p367D88) · **Page byte** `$76` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `cp 0ceh · jp z,07bdch`

[Eight exploratory calls](trials.md#trial534A) · [Targeted test](focused.h) · [Caller replay](callers.md#capture534A)

<a id="os534D"></a>
## $534D · `PrepareMathPrintEditGap`

Initialize the field and reset the edit gap with $5434 before working on a structured expression. At $34:7AEC, editTop and editCursor were equal. Both home snapshots returned. Subsequent processing depends on the field type at $8DB5, including a special case for $1F. During MODE setup, editTop and editCursor were both $9DE0 and editTail was $FC45 on return.

**Physical ROM** [`34:7ACF`](rom.md#p347ACF) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 0400dh`

[Eight exploratory calls](trials.md#trial534D) · [Targeted test](state.h) · [Caller replay](callers.md#capture534D)

**Stock visits** MathPrint 10, Classic 1, wide field 3. Previous instructions at `00:2AB0`.

<a id="os5350"></a>
## $5350 · `MathPrintEditorKey`

Handle one processed key in the structured editor. Save the current field pointer before dispatching navigation, digits or operators.

**Physical ROM** [`34:43C4`](rom.md#p3443C4) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,(08dc2h) · ld (08529h),hl · cp 0c6h · jr z,$+6`

**Stock visits** MathPrint 19, Classic 0, wide field 30. Previous instructions at `00:2AB0`.

[Registers, example and caller context](mathprint.md)

<a id="os5353"></a>
## $5353 · `RefreshMathPrintEditor`

Run the editor update sequence, clear bit 2 at IY−1 and enter the redraw code at $60BD.

**Physical ROM** [`34:434F`](rom.md#p34434F) · **Page byte** `$74` · **Name / note source** Research

**Entry** `call 06dffh`

**Stock visits** MathPrint 15, Classic 0, wide field 26. Previous instructions at `00:2AB0`, `34:47A1`.

<a id="os5356"></a>
## $5356 · `CheckEditorState1F`

Compare $8DB5 with $1F and return immediately for other values.

**Physical ROM** [`34:47FA`](rom.md#p3447FA) · **Page byte** `$74` · **Name / note source** Research

**Entry** `call 040e1h`

**Stock visits** MathPrint 7, Classic 1, wide field 3. Previous instructions at `00:2AB0`.

<a id="os5359"></a>
## $5359 · `OpenMenuWindow`

Set bit 7 of $8A0E and enter the window sizing and menu drawing code. In MathPrint, $5362 was called with HL pointing at textShadow ($8508) to save the bottom eight LCD rows. Classic returned without that save in the trace. The tests cover A = 0 and 1.

**Physical ROM** [`07:5C42`](rom.md#p075C42) · **Page byte** `$07` · **Name / note source** Research · **Probe** passed

**Entry** `set 7,(iy+01eh) · call 05c52h`

[Eight exploratory calls](trials.md#trial5359) · [Targeted test](state.h)

<a id="os535C"></a>
## $535C · `WaitForDisplayCommand`

Disable interrupts and wait for the LCD controller before issuing a display command.

**Physical ROM** [`39:5BEA`](rom.md#p395BEA) · **Page byte** `$79` · **Name / note source** Research

**Entry** `di · ld a,007h · call 00cceh`

**Stock visits** MathPrint 11, Classic 1, wide field 5. Previous instructions at `39:5BE7`.

<a id="os535F"></a>
## $535F · `PutBottomRows`

Write the bottom eight LCD rows from HL. In the RAM tests each row took 12 bytes, left to right, for a total of 96 bytes. HL advanced from $A000 to $A060. Both settings of vertSplit wrote the full 96-pixel width. Use $5362 to save this strip before drawing over it.

**Physical ROM** [`04:6138`](rom.md#p046138) · **Page byte** `$04` · **Name / note source** Research · **Probe** passed

**Entry** `ld c,0b7h · ld b,008h · jr $+31`

[Eight exploratory calls](trials.md#trial535F) · [Targeted test](services.h)

<a id="os5362"></a>
## $5362 · `GetBottomRows`

Save LCD rows 56 through 63 to the buffer at HL. The routine reads the LCD data port after an initial dummy read per row. Both settings of vertSplit copied all 96 distinct test bytes to RAM and advanced HL by 96. $535F writes the strip back.

**Physical ROM** [`39:5BE2`](rom.md#p395BE2) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed

**Entry** `ld bc,008b7h · jr $+5`

[Eight exploratory calls](trials.md#trial5362) · [Targeted test](services.h)

<a id="os5365"></a>
## $5365 · `PutLCDRows`

Write B rows from HL to the LCD, starting at command C + 1. Each source row occupies 12 bytes. With vertSplit set only the left six bytes are written, with special handling of the separator bit. For B = 2 and C = $80 the test wrote rows 1 and 2 and advanced HL by 24 in both layouts.

**Physical ROM** [`04:616F`](rom.md#p04616F) · **Page byte** `$04` · **Name / note source** Research · **Probe** passed

**Entry** `call 061e2h`

[Eight exploratory calls](trials.md#trial5365) · [Targeted test](fields.h)

**Stock visits** MathPrint 3, Classic 0, wide field 2. Previous instructions at `04:6163`.

<a id="os5368"></a>
## $5368 · `PushLastEntry`

Add the length-prefixed record at $86EC to the front of the home screen entry history. The newest record begins at $577E on RAM page 3. Increment numLastEntries and advance lastEntryPTR by two length bytes plus the payload. Inserting abc then XY left XY first and moved abc to $5782. Use $42A9 to find an older record.

**Physical ROM** [`37:720E`](rom.md#p37720E) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,001h · call 07260h`

[Eight exploratory calls](trials.md#trial5368) · [Targeted test](services.h)

**Stock visits** MathPrint 3, Classic 2, wide field 0. Previous instructions at `37:7101`.

<a id="os536B"></a>
## $536B · `CheckHistoryProgram`

Look up program “#” and check numLastEntries before updating the stored history. With an empty history the call returned immediately. A nonzero count reached the processing path at $214F. Both tests found type $05 and name $23 in OP1. On three successive ENTER presses the counts were 0, 1 and 2, with lastEntryPTR at $577E, $5794 and $57AA. This check precedes adding the current expression.

**Physical ROM** [`37:7214`](rom.md#p377214) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 00e70h`

[Eight exploratory calls](trials.md#trial536B) · [Targeted test](state.h) · [Caller replay](callers.md#capture536B)

**Stock visits** MathPrint 3, Classic 3, wide field 1. Previous instructions at `00:2AB0`.

<a id="os536E"></a>
## $536E · `FormatHomeValue`

Enter FormDisp after its initial flag clearing. Clear bit 0 at $8A0F, reset $82B0 and winLeftEdge, then choose a formatter by the object type in OP1. A TI real 7 produced the digit 7 at OP3 before the home screen output path. Other branches include complex values and longer results.

**Physical ROM** [`06:4DF0`](rom.md#p064DF0) · **Page byte** `$06` · **Name / note source** Research · **Probe** passed

**Entry** `res 0,(iy+01fh) · call 05706h`

[Eight exploratory calls](trials.md#trial536E) · [Targeted test](display.h)

**Stock visits** MathPrint 3, Classic 1, wide field 0. Previous instructions at `00:2AB0`.

<a id="os5371"></a>
## $5371 · `CopyTailToEditTop`

Copy BC bytes from editTail to editTop, then update editCursor and editTail to the two ending addresses. A zero count does nothing.

**Physical ROM** [`34:4AB6`](rom.md#p344AB6) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,c · or b · ret z`

**Stock visits** MathPrint 50, Classic 2, wide field 9. Previous instructions at `00:2B61`.

<a id="os5374"></a>
## $5374 · `HandleHistoryArrow`

Prepare the home history display for up or down. Both keys clear bits 3 and 4 of $8A1C and reach $37:7935 with the original key in A. MathPrint also calls $5386 first. The handler distinguishes kUp (3) from kDown (4) after this point. With three entries, up and down moved currLastEntry from 0 to 1 and back to 0. ENTER returned to the editor with the selected expression.

**Physical ROM** [`37:790C`](rom.md#p37790C) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `push af · call 03f04h`

[Eight exploratory calls](trials.md#trial5374) · [Targeted test](state.h) · [Caller replay](callers.md#capture5374)

<a id="os5377"></a>
## $5377 · `DispatchKeyAtTableEnd`

Handle A = 3 and A = 4 separately, matching up and down. This code starts at the first byte after the BCALL table.

**Physical ROM** [`3B:544C`](rom.md#p3B544C) · **Page byte** `$7B` · **Name / note source** Research

**Entry** `cp 003h · jp z,05535h`

<a id="os537A"></a>
## $537A · `OpenEquationStream`

Prepare the current field and set OP1 to equation type $03 with HL as the address of a length-prefixed token stream. An equation at $A000 containing the digit 2 returned with carry clear, OP1+3 pointing to $A000 and the token range bounded by $A002 and $A003.

**Physical ROM** [`34:4E0B`](rom.md#p344E0B) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed

**Entry** `res 5,(iy+00ch) · push hl · call 04e44h`

[Eight exploratory calls](trials.md#trial537A) · [Targeted test](state.h)

<a id="os537D"></a>
## $537D · `OpenMathPrintExpression`

Build the structured expression from an OP1 reference. The Home result path uses $FFFF and a pointer to a counted token stream. Carry signals an early exit after cleanup.

**Physical ROM** [`34:4DD7`](rom.md#p344DD7) · **Page byte** `$74` · **Name / note source** Research

**Entry** `set 0,(iy+02dh) · call 0491eh`

**Stock visits** MathPrint 7, Classic 0, wide field 1. Previous instructions at `00:2AB0`.

[Registers, example and caller context](mathprint.md)

<a id="os5380"></a>
## $5380 · `CloseMathPrintExpression`

Restore editor state from $8DC4 and $8DC8 and clear bit 0 at IY+$2D after the structured expression is used.

**Physical ROM** [`34:4E03`](rom.md#p344E03) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed

**Entry** `call 04935h`

**Stock visits** MathPrint 7, Classic 0, wide field 1. Previous instructions at `00:2AB0`.

[Registers, example and caller context](mathprint.md)

<a id="os5383"></a>
## $5383 · `OpenHomeEditBuffer`

Prepare the home entry for editing. The OS looks up the equation named “.” and creates a 100-byte equation if missing, then opens the program named “!” in the editor. Both home snapshots returned with bit 6 of $89FC and bit 0 of $89F9 cleared. Creation from an empty VAT remains untested.

**Physical ROM** [`38:7ECC`](rom.md#p387ECC) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed

**Entry** `call 07f25h`

[Eight exploratory calls](trials.md#trial5383) · [Targeted test](scroll.h)

**Stock visits** MathPrint 7, Classic 2, wide field 1. Previous instructions at `00:2AB0`, `38:7EB6`.

<a id="os5386"></a>
## $5386 · `UpdateActiveEditor`

Skip the update when bit 2 at IY+1 is clear. Otherwise obtain the active edit pointers before moving data.

**Physical ROM** [`34:4B40`](rom.md#p344B40) · **Page byte** `$74` · **Name / note source** Research

**Entry** `bit 2,(iy+001h) · ret z`

**Stock visits** MathPrint 51, Classic 2, wide field 9. Previous instructions at `34:4062`, `34:40D2`, `34:40DB`, `34:423C`, `34:5573`, `34:56DE`.

<a id="os5389"></a>
## $5389 · `GetFieldOrCopyTail`

Load the current field from $8DC2. Return it immediately if bit 2 at IY+1 is set. The other path can reach $5371.

**Physical ROM** [`34:4AA8`](rom.md#p344AA8) · **Page byte** `$74` · **Name / note source** Research

**Entry** `ld hl,(08dc2h) · bit 2,(iy+001h) · ret nz`

**Stock visits** MathPrint 54, Classic 3, wide field 11. Previous instructions at `34:4155`, `34:4245`, `34:4A87`, `34:5226`, `34:55FF`.

<a id="os538C"></a>
## $538C · `CheckVerticalExtent`

Compare the word at $9D15 plus BC with 63, the last LCD row. Return for a sum at or below this limit.

**Physical ROM** [`36:7F3E`](rom.md#p367F3E) · **Page byte** `$76` · **Name / note source** Research

**Entry** `ld hl,(09d15h) · add hl,bc · ld de,0003fh · or a · sbc hl,de · ret c`

**Stock visits** MathPrint 14, Classic 0, wide field 3. Previous instructions at `36:7F14`, `36:7F3B`.

<a id="os538F"></a>
## $538F · `SetMathPrintViewport`

Set the left edge to zero and the horizontal extent to 95. Top row 8 produced a vertical extent of 54. Clear the vertical offset at $8E04.

**Physical ROM** [`38:79AC`](rom.md#p3879AC) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,00000h · ld (08e04h),hl · ld hl,(09d14h) · ld l,000h · ld (08dfah),hl · ld a,03fh · dec a · sub h · ld h,a · ld l,05fh · ld (08dfch),hl · ret`

**Stock visits** MathPrint 17, Classic 2, wide field 6. Previous instructions at `38:77EB`, `38:797A`, `38:7D91`.

[Registers, example and caller context](mathprint.md)

<a id="os5392"></a>
## $5392 · `ScrollHomeAndClear`

Move a strip of the display with AppScreenUpDown, then blank the exposed bottom rows. With A = 8, B = 3 and C = 2, LCD rows 10–12 moved to 8–10 and rows 62–63 went blank. All other pixels and the first four bytes of OP1 survived. Use $53E6 when the bottom rows must remain visible.

**Physical ROM** [`37:7A54`](rom.md#p377A54) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `scf · push af · push bc · add a,080h · ld h,001h · ld de,(08478h) · push de · ld de,(0847ah) · push de · ld de,02ba0h · ld (08478h),de · ld de,0ffffh · ld (0847ah),de · cp 0bfh · jr nz,$+6`

[Eight exploratory calls](trials.md#trial5392) · [Targeted test](scroll.h)

<a id="os5395"></a>
## $5395 · `LoadExpressionFromHL`

Build the editor’s expression from the two-byte length and tokens at HL. Clear bit 1 of $8A10 and set bits 0 and 2 of $8A1D before setup. A single digit at $A002 produced the range $A002–$A003 (end exclusive) with carry clear. Unlike $537A this path need not replace OP1+3.

**Physical ROM** [`34:4E61`](rom.md#p344E61) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed

**Entry** `res 1,(iy+020h) · set 0,(iy+02dh) · set 2,(iy+02dh) · call 0507fh`

[App traces](../app-callers.md#app5395)

[Eight exploratory calls](trials.md#trial5395) · [Targeted test](state.h)

<a id="os5398"></a>
## $5398 · `CheckFieldPosition`

Check whether the current field fits the active display context. Home compares the word at $9D10 with BC. Context $49 checks $8DFD against 7. A value of 7 entered the field calculation at $34:6DFF while 8 skipped to $34:47A1. Deleting a character in Y= returned A = 1 with carry clear. Treat that flag as specific to this field state.

**Physical ROM** [`34:474A`](rom.md#p34474A) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `ld a,(0859ah) · cp 040h · jr nz,$+17`

[Eight exploratory calls](trials.md#trial5398) · [Targeted test](state.h) · [Caller replay](callers.md#capture5398)

**Stock visits** MathPrint 5, Classic 0, wide field 1. Previous instructions at `34:417A`.

<a id="os539B"></a>
## $539B · `PrepareTemporaryEquation`

Save HL at $9311, establish error recovery at $39:7FF8 and request an empty temporary equation through $114A. The success path can put the saved pointer in OP1+3 before $537D. Empty and one-token buffers at $A000 returned with carry clear. In Y= the pointer at $9311 and the copy in OP1+3 both held $FCAA on return.

**Physical ROM** [`39:7FC6`](rom.md#p397FC6) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `ld (09311h),hl · call 037b4h`

[Eight exploratory calls](trials.md#trial539B) · [Targeted test](state.h) · [Caller replay](callers.md#capture539B)

**Stock visits** MathPrint 3, Classic 0, wide field 1. Previous instructions at `00:2AB0`.

<a id="os539E"></a>
## $539E · `CloseExpressionFirst`

Release the structured expression through $5380 before continuing.

**Physical ROM** [`39:7FA3`](rom.md#p397FA3) · **Page byte** `$79` · **Name / note source** Research

**Entry** `bcall $5380`

**Stock visits** MathPrint 3, Classic 0, wide field 1. Previous instructions at `00:2AB0`.

<a id="os53A1"></a>
## $53A1 · `LoadHomeFieldOffsets`

In MathPrint, load the words at offsets 7 and 9 of the field pointed to by ($8DAF) into $9D10 and $9D12. Limit the first to one less than the height at $8DA3. With height 64, 24 stayed 24 and 88 became 63. Classic left both destinations alone.

**Physical ROM** [`04:7EC8`](rom.md#p047EC8) · **Page byte** `$04` · **Name / note source** Research · **Probe** passed

**Entry** `call 02090h`

[Eight exploratory calls](trials.md#trial53A1) · [Targeted test](scroll.h)

**Stock visits** MathPrint 17, Classic 2, wide field 6. Previous instructions at `00:2AB0`.

<a id="os53A4"></a>
## $53A4 · `SelectHomeResultDisplay`

Choose the home result display according to MathPrint and the history flags. With bit 3 of $8A39 clear, Classic continued at $38:7990 while MathPrint looked up the program “!” through $1F37. Quitting MODE reached this routine from $38:791C and returned with the home edit buffer ready at $9DE0.

**Physical ROM** [`38:7933`](rom.md#p387933) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 02090h`

[Eight exploratory calls](trials.md#trial53A4) · [Targeted test](state.h) · [Caller replay](callers.md#capture53A4)

**Stock visits** MathPrint 1, Classic 2, wide field 1. Previous instructions at `00:2B61`, `38:791C`.

<a id="os53A7"></a>
## $53A7 · `InsertAnsToken`

Insert tAns ($72) at the current edit cursor and preserve AF. In an open edit buffer with space available the byte at $A000 became $72 and the cursor moved to $A001. The key handler at $5119 uses this to continue a calculation with Ans.

**Physical ROM** [`34:4D16`](rom.md#p344D16) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed

**Entry** `push af · ld de,00072h · call 04d0ah`

[Eight exploratory calls](trials.md#trial53A7) · [Targeted test](services.h)

<a id="os53AA"></a>
## $53AA · `RestoreFieldSelection`

Search the field records for the selection at $8E1B. If the search fails, start again with $532F. Setting the record pointer at $8DBC above the limit at $8DBE took that fallback with carry set. On success the code instead reads the record starting at offset 3. After an incomplete X+ in Y1, Goto returned to Y= with field pointer $9E4F, selection word $0015 at $8DB7 and AF = $0044.

**Physical ROM** [`34:4825`](rom.md#p344825) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 04b40h`

[Eight exploratory calls](trials.md#trial53AA) · [Targeted test](state.h) · [Caller replay](callers.md#capture53AA)

<a id="os53AD"></a>
## $53AD · `RelocateEditorPointers`

Adjust the saved editor addresses at $8DBC, $8DBE and $8DC2 through the same relocation routine.

**Physical ROM** [`04:7EEE`](rom.md#p047EEE) · **Page byte** `$04` · **Name / note source** Research

**Entry** `call 07f3ah`

**Stock visits** MathPrint 38, Classic 1, wide field 7. Previous instructions at `00:2AB0`.

<a id="os53B0"></a>
## $53B0 · `MoveEditorBlock`

Move the block ending at $8DBE from HL+BC toward HL and then adjust editor pointers.

**Physical ROM** [`04:7F16`](rom.md#p047F16) · **Page byte** `$04` · **Name / note source** Research

**Entry** `ld d,h · ld e,l · add hl,bc · push bc · ex de,hl · push hl · ld hl,(08dbeh) · or a · sbc hl,de · ld b,h · ld c,l · pop hl · push de · ex de,hl · jr z,$+4`

**Stock visits** MathPrint 12, Classic 0, wide field 2. Previous instructions at `00:2AB0`.

<a id="os53B3"></a>
## $53B3 · `FindEditorTerminator`

Look for a zero byte within 512 bytes starting at HL+1 and record the resulting scan pointer at $8E08.

**Physical ROM** [`3A:7F19`](rom.md#p3A7F19) · **Page byte** `$7A` · **Name / note source** Research

**Entry** `push de · inc hl · push hl · ld bc,00200h · xor a · cpir · ld (08e08h),hl · pop hl · push hl · ld b,(hl) · inc hl · ld c,(hl) · ld d,h · ld e,l · dec hl · dec hl · inc de · ld a,b · ld b,c · ex de,hl · ld c,(hl) · ex de,hl · inc hl · ld (hl),000h · or a · jr nz,$+11`

**Stock visits** MathPrint 3, Classic 1, wide field 0. Previous instructions at `3A:7F16`.

<a id="os53B6"></a>
## $53B6 · `SetEditorTopRow`

Derive the row used for both the text cursor and the top of the editor at $9D15.

**Physical ROM** [`37:7149`](rom.md#p377149) · **Page byte** `$77` · **Name / note source** Research

**Entry** `call 078bah`

**Stock visits** MathPrint 3, Classic 0, wide field 0. Previous instructions at `37:70CF`.

<a id="os53B9"></a>
## $53B9 · `DrawRightScrollArrow`

Mark hidden content to the right of the MathPrint viewport. The pen column is left + horizontal extent − 4.

**Physical ROM** [`34:618B`](rom.md#p34618B) · **Page byte** `$74` · **Name / note source** Research

**Entry** `ld a,(08dfah) · ld hl,08dfch · add a,(hl) · sub 004h · ld (086d7h),a · ld hl,061bch · jr $-100`

**Stock visits** MathPrint 0, Classic 0, wide field 1. Previous instructions at `00:2AB0`.

[Registers, example and caller context](mathprint.md)

<a id="os53BC"></a>
## $53BC · `DrawLeftScrollArrow`

Mark hidden content to the left. Start at the viewport’s left column and use the shared arrow drawing code.

**Physical ROM** [`34:612D`](rom.md#p34612D) · **Page byte** `$74` · **Name / note source** Research

**Entry** `ld a,(08dfah) · ld (086d7h),a · ld hl,061b4h · push hl · call 0799fh`

**Stock visits** MathPrint 0, Classic 0, wide field 5. Previous instructions at `34:60F3`.

[Registers, example and caller context](mathprint.md)

<a id="os53BF"></a>
## $53BF · `MeasureMatrixDisplay`

Calculate column widths and total display width for the matrix at chkDelPtr1. The first two bytes give columns and rows, followed by nine-byte TI reals in row order. The word at $980A points to the maximum width of each column. chkDelPtr3 points to the row heights. Return the total including spacing in HL and BC and restore IX. A 2-row, 3-column matrix with 123 and five single digits took 11 character positions. With both flags tested by $5413 set, it took 60 pixels. Moving 123 to each of the six cells widened only its column, from 1 to 3 characters or 6 to 18 pixels. Both row heights stayed at 7.

**Physical ROM** [`05:4811`](rom.md#p054811) · **Page byte** `$05` · **Name / note source** Research · **Probe** passed

**Entry** `push ix · ld ix,00000h · add ix,sp · push hl · dec sp · call 047d8h`

[Eight exploratory calls](trials.md#trial53BF) · [Targeted test](state.h) · [Caller and layout tests](layout.h)

<a id="os53C2"></a>
## $53C2 · `FindRequiredVariable`

Clear the word at $9804 and look up the variable, raising an error for an undefined name.

**Physical ROM** [`03:4C50`](rom.md#p034C50) · **Page byte** `$03` · **Name / note source** Research

**Entry** `ld hl,00000h · ld (09804h),hl · call 017bfh`

<a id="os53C5"></a>
## $53C5 · `ShiftHorizontalView`

Subtract BC from one horizontal offset, add it to the other and copy the new left offset to $8E02.

**Physical ROM** [`02:53C5`](rom.md#p0253C5) · **Page byte** `$02` · **Name / note source** Research

**Entry** `ld hl,(0987fh) · or a · sbc hl,bc · ld (0987fh),hl · ld hl,(0987dh) · add hl,bc · ld (0987dh),hl · ld (08e02h),hl · res 2,(iy-001h) · call 039eeh`

<a id="os53C8"></a>
## $53C8 · `WriteHomeResult`

Write a result to the native Home display and history. In the tested fraction path A = $18, HL points at OP3 and BC counts source bytes before the zero terminator.

**Physical ROM** [`37:6F36`](rom.md#p376F36) · **Page byte** `$77` · **Name / note source** Research

**Entry** `res 1,(iy+045h) · cp 015h · jr nz,$+24`

**Stock visits** MathPrint 3, Classic 2, wide field 0. Previous instructions at `00:2AB0`.

[Registers, example and caller context](mathprint.md)

<a id="os53CB"></a>
## $53CB · `DrawCountedCharacters`

Draw B characters starting at HL+1, with the field width at $9B72 set to 8. The loop stops early if the character renderer sets carry. Tests with one to three characters passed A, B, C in order from the string ABC, left HL on the last character and cleared the temporary drawing flags.

**Physical ROM** [`03:7DB1`](rom.md#p037DB1) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `call 07ddbh`

[Eight exploratory calls](trials.md#trial53CB) · [Targeted test](fields.h)

**Stock visits** MathPrint 1, Classic 0, wide field 0. Previous instructions at `03:7DB0`.

<a id="os53CE"></a>
## $53CE · `DrawTokenRecord`

Display a token string at HL, prefixed by its little-endian byte length. Use curCol and curRow as the initial pen coordinates and restore the text cursor on return. Classic mode expanded the digit token $31 to a one-character string at $865F. A zero length skipped token output. The MathPrint path uses the renderer at $53CB and can add an overflow indicator.

**Physical ROM** [`03:7DEC`](rom.md#p037DEC) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `res 2,(iy+00dh) · ld de,(0844bh) · push de · ld a,e · ld e,d · ld d,a · ld (086d7h),de · ld e,(hl) · inc hl · ld d,(hl) · ld a,e · or d · jp z,07e68h`

[Eight exploratory calls](trials.md#trial53CE) · [Targeted test](fields.h)

**Stock visits** MathPrint 1, Classic 1, wide field 0. Previous instructions at `00:2AB0`.

<a id="os53D1"></a>
## $53D1 · `FetchNineByteRecord`

Use nine times HL as an offset into the table at $79DD. After reading the record, advance the original index by one.

**Physical ROM** [`35:79D1`](rom.md#p3579D1) · **Page byte** `$75` · **Name / note source** Research

**Entry** `push hl · call 01949h`

<a id="os53D4"></a>
## $53D4 · `FormatBaseForEdit`

Format with a field width of 20 and convert formatted punctuation to editor tokens through $49B7.

**Physical ROM** [`06:602C`](rom.md#p06602C) · **Page byte** `$06` · **Name / note source** Research

**Entry** `ld a,014h · call 057ddh`

<a id="os53D7"></a>
## $53D7 · `PrepareBottomMarker`

Place the pen four pixels before the bottom of the viewport and select a bitmap at $7182. Likely the lower scroll indicator.

**Physical ROM** [`35:715B`](rom.md#p35715B) · **Page byte** `$75` · **Name / note source** Research

**Entry** `ld a,(08dfbh) · ld hl,08dfdh · add a,(hl) · sub 004h · ld (086d8h),a · res 7,(iy+032h) · ld a,002h · ld (09d01h),a · set 0,(iy-001h) · set 1,(iy+005h) · ld hl,07182h · jr $-79`

<a id="os53DA"></a>
## $53DA · `PrepareTopMarker`

Place the pen at the top of the viewport and select a bitmap at $717D. Likely the upper scroll indicator.

**Physical ROM** [`35:7116`](rom.md#p357116) · **Page byte** `$75` · **Name / note source** Research

**Entry** `ld a,(08dfbh) · ld (086d8h),a · ld a,004h · ld (09b72h),a · set 7,(iy+032h) · res 0,(iy-001h) · ld hl,0717dh · push hl · ld a,(0859ah) · ld hl,08dfah · cp 049h · jr nz,$+7`

<a id="os53DD"></a>
## $53DD · `ResetDisplayFlagsFirst`

Begin by clearing the low six bits at $89FE through $541C.

**Physical ROM** [`35:7A5B`](rom.md#p357A5B) · **Page byte** `$75` · **Name / note source** Research

**Entry** `bcall $541C`

<a id="os53E0"></a>
## $53E0 · `AbsoluteIntegerQuotient`

Divide the magnitudes of OP1 and OP2 and return the integer quotient in OP1 as a TI real. For numerators 1, 3, 5, 7 and 9 over 3, OP1 returned 0, 1, 1, 2 and 3. All four sign combinations of 7 and 3 gave positive 2. Zero in OP2 reached $2705, the divide-by-zero error.

**Physical ROM** [`35:772E`](rom.md#p35772E) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `call 07722h`

[Eight exploratory calls](trials.md#trial53E0) · [Targeted test](numeric.h)

<a id="os53E3"></a>
## $53E3 · `OpenNamedExpression`

Select the named-object path for opening an expression. The test checked that bit 1 of $8A34 and bit 5 of $8A35 were cleared before $34:506F. With a name in OP1 the code looks up its data before opening the edit buffer. In sequence mode, moving down in Y= reached this entry with HL = $0040. The edit gap opened at $9E48–$FCA1. A separate fixture created a type 3 equation named @ containing the digit 2. The call at $06:6ED2 opened it with carry clear and the edit gap from $9E71 to $FCA2.

**Physical ROM** [`34:4FFE`](rom.md#p344FFE) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 04e5ch`

[Eight exploratory calls](trials.md#trial53E3) · [Targeted test](state.h) · [Caller replay](callers.md#capture53E3)

<a id="os53E6"></a>
## $53E6 · `ScrollHomeStrip`

Move B full LCD rows starting at row A + C to row A. With A = 8, BC = $0302 only rows 8–10 changed. The bottom rows stayed visible and BC and the four OP1 mask bytes were restored. The upward scroll is tested.

**Physical ROM** [`37:7A8C`](rom.md#p377A8C) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `or a · jr $-56`

[Eight exploratory calls](trials.md#trial53E6) · [Targeted test](scroll.h)

<a id="os53E9"></a>
## $53E9 · `SetExpressionStream`

Install HL in OP1+3 as a length-prefixed expression stream. Set bit 1 of $8A34 and use local recovery at $34:4E3D while loading it. With one digit at $A002 and length 1 at $A000 the editor returned with carry clear and bounds $A002 and $A003. See $537A for the entry that also sets the type.

**Physical ROM** [`34:4E1F`](rom.md#p344E1F) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed

**Entry** `call 0506ah`

[Eight exploratory calls](trials.md#trial53E9) · [Targeted test](state.h)

<a id="os53EC"></a>
## $53EC · `EnterYEditor`

Use the same entry as $4FD5 to open the Y= editor. This path clears bit 7 at $89FC and skips the initial screen clearing calls. Starting with either home snapshot it opened the edit gap, returned with curRow = 1 and curCol = 4, and left the gap end at $FCB5.

**Physical ROM** [`06:6AFD`](rom.md#p066AFD) · **Page byte** `$06` · **Name / note source** Research · **Probe** passed

**Entry** `res 7,(iy+00ch) · jr $+14`

[Eight exploratory calls](trials.md#trial53EC) · [Targeted test](walk.c)

**Same implementation** [$4FD5](shared.md#os4FD5). Visits cannot identify a unique selector.

<a id="os53EF"></a>
## $53EF · `CopyModeFlag`

Copy bit 2 at IY+$20 to bit 1 at IY+$44. The final zero flag reflects the source bit.

**Physical ROM** [`38:7F53`](rom.md#p387F53) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed

**Entry** `set 1,(iy+044h) · bit 2,(iy+020h) · ret nz`

<a id="os53F2"></a>
## $53F2 · `DispatchHistoryRow`

Pass curRow in A to the home history display routine. Clear bit 4 of $8A1C first. With curRow = 4, bit 4 of $8A39 selected $37:7400 when clear or $37:7506 when set. Closing APPS with CLEAR while browsing two Classic history entries reached $39:559B and restored row 2, column 0. The prepared Classic caller at $39:558C used a saved history record for 1+3. With bit 3 set, changing bit 4 switched the ending column from 0 to 16.

**Physical ROM** [`37:787F`](rom.md#p37787F) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 07902h`

[Eight exploratory calls](trials.md#trial53F2) · [Targeted test](scroll.h) · [Caller replay](callers.md#capture53F2)

<a id="os53F5"></a>
## $53F5 · `SaveWindowInPrevData`

Copy 54 bytes starting at Xmin into prevData. This preserves six nine-byte window settings.

**Physical ROM** [`04:5DE9`](rom.md#p045DE9) · **Page byte** `$04` · **Name / note source** Research

**Entry** `call 05dcah`

<a id="os53F8"></a>
## $53F8 · `RestoreEditorScreen`

Restore the editor display after a temporary screen such as Catalog Help. In MathPrint, home restores the saved LCD image from RAM page 3 offset $1A7E. Y= uses appBackUpScreen ($9872). Direct tests compared all 768 visible bytes for each source. Classic calls $3D1E to redraw text. TI Catalog Help 1.1 calls this entry from app address $5BAD in all three contexts before pasting the selected function.

**Physical ROM** [`39:69AB`](rom.md#p3969AB) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed · **TI app replay**

**Entry** `call 02090h`

[App traces](../app-callers.md#app53F8)

[Eight exploratory calls](trials.md#trial53F8) · [Targeted test](focused.h) · [Caller replay](callers.md#capture53F8)

<a id="os53FB"></a>
## $53FB · `LoadA46`

Return $46 in A. Catalog Help calls this at $29:443D and compares the result with C. Its alternate path loads $45 directly.

**Physical ROM** [`39:69C8`](rom.md#p3969C8) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,046h · ret`

[App traces](../app-callers.md#app53FB)

<a id="os53FE"></a>
## $53FE · `RedisplayMathPrintField`

Redisplay a MathPrint expression after loading it into the editor. TI Catalog Help first loads the length-prefixed abs( token with $5395, then transfers here from $29:5C03. The code saves the result of $5398 in AF while testing cxCurApp. It restores AF before jumping to $2CEC on home or $310C in Y=. Both showed an empty absolute-value template. Classic pasted plain text without calling this entry.

**Physical ROM** [`39:69CB`](rom.md#p3969CB) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed · **TI app replay**

**Entry** `call 02e96h`

[App traces](../app-callers.md#app53FE)

[Eight exploratory calls](trials.md#trial53FE) · [Targeted test](focused.h) · [Caller replay](callers.md#capture53FE)

<a id="os5401"></a>
## $5401 · `CheckRealBounds`

Check that the TI floating-point real addressed by HL lies between lower ($9176) and upper ($917F), inclusive. With bounds 2 and 4, inputs 2, 3 and 4 returned normally. Inputs 1 and 5 transferred to $00:276A, which loads error code $9A. HL is scratch.

**Physical ROM** [`35:7B2E`](rom.md#p357B2E) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed

**Entry** `push hl · rst 20h`

[Eight exploratory calls](trials.md#trial5401) · [Targeted test](services.h)

<a id="os5404"></a>
## $5404 · `ScrollHomeFromOrigin`

Convert the row limit in B to a row count by subtracting the origin at $9D14. Adjust the word at $9D15 by subtracting signed C and scroll as in $5392. B = 13, origin 10 and C = 2 moved three rows, cleared the last two and changed the offset from 12 to 10.

**Physical ROM** [`37:7A39`](rom.md#p377A39) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `push af · ld hl,(09d15h) · ld a,(09d14h) · neg · add a,b · ld b,a · push bc · ld b,000h · bit 7,c · jr z,$+3`

[Eight exploratory calls](trials.md#trial5404) · [Targeted test](scroll.h)

<a id="os5407"></a>
## $5407 · `CheckCursorRow`

Read curRow and branch separately when the text cursor is on the first row.

**Physical ROM** [`03:463E`](rom.md#p03463E) · **Page byte** `$03` · **Name / note source** Research

**Entry** `ld a,(0844bh) · or a · jr z,$+20`

<a id="os540A"></a>
## $540A · `AdjustEditErrorOffset`

Keep errOffset ($86E0) aligned with an edit at HL. When the field matches and the edit is at or before editTop + errOffset, carry set increments the offset and carry clear decrements it. Editing at editTop changed 4 to 5 or 3 respectively. AF and HL survived both calls.

**Physical ROM** [`02:47C1`](rom.md#p0247C1) · **Page byte** `$02` · **Name / note source** Research · **Probe** passed

**Entry** `push af · push hl · ld hl,(08db7h) · call 03a84h`

[Eight exploratory calls](trials.md#trial540A) · [Targeted test](state.h)

<a id="os540D"></a>
## $540D · `PutAwayFirst`

Invoke the current activity’s put-away handler before continuing.

**Physical ROM** [`03:4723`](rom.md#p034723) · **Page byte** `$03` · **Name / note source** Research

**Entry** `call 008a4h`

[Unresolved](../app-branches.md#gate540D)

<a id="os5410"></a>
## $5410 · `ShowShortcutTip`

Show the ALPHA F1–F4 shortcut menu tip with options to stop showing it or continue. Either bit 0 of $8A24 or bit 4 of $8A35 suppresses the prompt. Otherwise the OS sets bit 1 of $89F2 and clears bit 2 of $89FC before drawing. On power-up, selecting 1 (Don’t Show Again) set bit 4 of $8A35. On the next power-up the routine returned without waiting for input.

**Physical ROM** [`37:4BCF`](rom.md#p374BCF) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `bit 0,(iy+034h) · ret nz`

[Unresolved](../app-branches.md#gate5410)

[Eight exploratory calls](trials.md#trial5410) · [Targeted test](focused.h) · [Caller replay](callers.md#capture5410)

<a id="os5413"></a>
## $5413 · `TestBothModeFlags`

Return NZ only when bit 5 at $8A34 and bit 2 at $8A39 are both set, with IY = $89F0. Return Z otherwise. This lets callers test a secondary option only while its parent mode is active. All four combinations were checked.

**Physical ROM** [`06:4DD1`](rom.md#p064DD1) · **Page byte** `$06` · **Name / note source** Research · **Probe** passed

**Entry** `or a · call 02090h`

[Eight exploratory calls](trials.md#trial5413) · [Targeted test](services.h)

<a id="os5416"></a>
## $5416 · `OpenStackGap`

Use the Floating Point Stack pointer and the word at $9828 as the two boundaries of an empty edit buffer.

**Physical ROM** [`03:4B7C`](rom.md#p034B7C) · **Page byte** `$03` · **Name / note source** Research

**Entry** `push de · push hl · ld hl,(09824h) · ld (096f4h),hl · ld (096f6h),hl · ex de,hl · ld hl,(09828h) · ld (096f8h),hl · ld (096fah),hl · call 021d4h`

<a id="os5419"></a>
## $5419 · `BeginHistorySelection`

Clear bit 4 in both $8A1C and $8A39 and turn off the run indicator before selecting a previous entry. With numLastEntries = 0 both modes returned with both flags clear. With three expressions stored, pressing up entered history with currLastEntry = 0 and numLastEntries = 3. Subsequent navigation went through $5374.

**Physical ROM** [`37:72DA`](rom.md#p3772DA) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 07902h`

[Eight exploratory calls](trials.md#trial5419) · [Targeted test](scroll.h) · [Caller replay](callers.md#capture5419)

<a id="os541C"></a>
## $541C · `ClearLowDisplayFlags`

Clear the low six bits at $89FE and preserve the two high bits.

**Physical ROM** [`38:7F61`](rom.md#p387F61) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed

**Entry** `ld a,(089feh) · and 0c0h · ld (089feh),a · ret`

**Stock visits** MathPrint 1, Classic 2, wide field 1. Previous instructions at `38:7898`.

<a id="os541F"></a>
## $541F · `InsertExtendedKey`

Choose the insertion path for an editor key. A = kExtendEcho ($FE) with keyExtend = $BD goes to $3112. Other inputs call InsDisp ($494E) through $31AE and can adjust the edit tail. While editing program A, the OS transferred from $06:422D with key codes $8F, $80 and $91. The program line displayed 1+3. The extended-key test varied each byte separately.

**Physical ROM** [`35:7B47`](rom.md#p357B47) · **Page byte** `$75` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 020cdh`

[Eight exploratory calls](trials.md#trial541F) · [Targeted test](focused.h) · [Caller replay](callers.md#capture541F)

<a id="os5422"></a>
## $5422 · `SaveEditBounds`

Save editTop and read editBtm before working with the current input.

**Physical ROM** [`03:5784`](rom.md#p035784) · **Page byte** `$03` · **Name / note source** Research

**Entry** `ld hl,(096f4h) · push hl · ld hl,(096fah) · push hl · ld hl,(096f6h) · push hl · ld (096f4h),hl · ld hl,(096f8h) · push hl · ld (096fah),hl · ld hl,(084ddh) · ld c,(hl) · inc hl · ld b,(hl) · inc hl · ld a,c · or b · jr z,$+23`

<a id="os5425"></a>
## $5425 · `PrepareHomeDisplay`

After the optional home setup, return when bit 2 of $89F2 is set. Otherwise look up the home program “!” before preparing the expression through $539B and loading field offsets with $53A1. After the first home expression, the words at $9D10 and $9D12 were $0007 and $0012. Separate tests checked the early return in both modes.

**Physical ROM** [`38:77BD`](rom.md#p3877BD) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed · **Keypad replay**

**Entry** `call 07f09h`

[Eight exploratory calls](trials.md#trial5425) · [Targeted test](focused.h) · [Caller replay](callers.md#capture5425)

**Stock visits** MathPrint 3, Classic 0, wide field 1. Previous instructions at `38:77B7`.

<a id="os5428"></a>
## $5428 · `PrependEditTail`

Make room before editTail by subtracting BC and copy the source bytes into that space.

**Physical ROM** [`35:7C3E`](rom.md#p357C3E) · **Page byte** `$75` · **Name / note source** Research

**Entry** `ld de,(096f8h) · push hl · push bc · ex de,hl · or a · sbc hl,bc · ld (096f8h),hl · ex de,hl · ldir · pop bc · pop hl · ld (hl),031h · dec bc · inc hl · ld a,b · or c · jr nz,$-6`

<a id="os542B"></a>
## $542B · `DeleteHistoryEntry`

Remove the one-based history entry in A. Look up the start of this entry and the next one with GetLastEntryPtr. Move later entries down over the gap if necessary, shorten the buffer at $8DA7 and decrement numLastEntries. See $542E for selection and program maintenance.

**Physical ROM** [`37:72AD`](rom.md#p3772AD) · **Page byte** `$77` · **Name / note source** Research

**Entry** `push af · call 07b0ah`

**Stock visits** MathPrint 2, Classic 2, wide field 0. Previous instructions at `37:7258`.

<a id="os542E"></a>
## $542E · `DeleteSelectedHistoryEntry`

Delete the history item selected by the zero-based index at $8E2A using $542B. Removing the second of two one-digit entries preserved the first and shortened the buffer by three bytes. Removing the only entry reset the end pointer to $577E and returned carry set after recreating the empty “#” program.

**Physical ROM** [`37:773C`](rom.md#p37773C) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `call 0771fh`

[Eight exploratory calls](trials.md#trial542E) · [Targeted test](state.h)

<a id="os5431"></a>
## $5431 · `ResetHomeProgram`

Recreate the zero-length home program “!” and install the home context. Starting from application $49, the creation routine received type $05 and name byte $21 in OP1. Both modes returned with cxCurApp = $40. Depending on editor state this can also reopen the buffer through $5383.

**Physical ROM** [`38:7EA7`](rom.md#p387EA7) · **Page byte** `$78` · **Name / note source** Research · **Probe** passed

**Entry** `call 07f9eh`

[Eight exploratory calls](trials.md#trial5431) · [Targeted test](scroll.h)

**Stock visits** MathPrint 1, Classic 1, wide field 1. Previous instructions at `00:1149`.

<a id="os5434"></a>
## $5434 · `ResetMathPrintGap`

Set editTop and editCursor from $8DBE, then editTail and editBtm from $8DB1. This makes the entire field an empty gap.

**Physical ROM** [`39:7FB3`](rom.md#p397FB3) · **Page byte** `$79` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,(08dbeh) · ld (096f4h),hl · ld (096f6h),hl · ld hl,(08db1h) · ld (096f8h),hl · ld (096fah),hl · ret`

**Stock visits** MathPrint 10, Classic 1, wide field 3. Previous instructions at `00:2AB0`.

<a id="os5437"></a>
## $5437 · `GetTemplateChildIndex`

Return a one-based child index in HL for the MathPrint template code in A. Codes $23, $24 and $28 select child 2, $22 selects 3 and $29 selects 4. All 251 other byte values return 1. The editor at $34:4496 and $34:46B7 uses this index to read a word at record + 20 + 2 × (HL − 1). Tests at the second call site selected the expected child from four distinct words for every code $1F–$2A.

**Physical ROM** [`03:7E75`](rom.md#p037E75) · **Page byte** `$03` · **Name / note source** Research · **Probe** passed

**Entry** `ld hl,00001h · cp 023h · jr z,$+19`

[Eight exploratory calls](trials.md#trial5437) · [Targeted test](services.h) · [Caller and layout tests](layout.h)

<a id="os543A"></a>
## $543A · `StoreCountedBlock`

Store HL as a little-endian length at the pointer in $84D3, copy that many bytes from DE and save the ending address at $84D5.

**Physical ROM** [`38:7FAD`](rom.md#p387FAD) · **Page byte** `$78` · **Name / note source** Research

**Entry** `push de · ex de,hl · ld hl,(084d3h) · ld (hl),e · inc hl · ld (hl),d · inc hl · ld b,d · ld c,e · pop de · ex de,hl · ld a,b · or c · jr z,$+4`

**Stock visits** MathPrint 10, Classic 1, wide field 3. Previous instructions at `00:2AF2`.

<a id="os543D"></a>
## $543D · `DrawEightByteGlyph`

Copy eight bytes from HL into ioPrompt and invoke the paged drawing routine. Both horizontal scroll arrows use this tail with A = 8.

**Physical ROM** [`34:616A`](rom.md#p34616A) · **Page byte** `$74` · **Name / note source** Research · **Probe** passed

**Entry** `call 062aeh`

**Stock visits** MathPrint 0, Classic 0, wide field 6. Previous instructions at `34:6168`.

[Registers, example and caller context](mathprint.md)

<a id="os5440"></a>
## $5440 · `CheckVerticalSplitFirst`

Check for vertical split mode before selecting a display path.

**Physical ROM** [`04:615B`](rom.md#p04615B) · **Page byte** `$04` · **Name / note source** Research

**Entry** `call 02176h`

**Stock visits** MathPrint 3, Classic 0, wide field 2. Previous instructions at `04:6153`.

<a id="os5443"></a>
## $5443 · `ReturnZero`

Clear A and carry, set Z and return.

**Physical ROM** [`37:4E38`](rom.md#p374E38) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `xor a · ret`

<a id="os5446"></a>
## $5446 · `ReturnCarry`

Set carry and return without changing A.

**Physical ROM** [`37:4E3A`](rom.md#p374E3A) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `scf · ret`

<a id="os5449"></a>
## $5449 · `ImmediateReturn`

Return to the caller immediately. This is the last complete OS descriptor.

**Physical ROM** [`37:4E3B`](rom.md#p374E3B) · **Page byte** `$77` · **Name / note source** Research · **Probe** passed

**Entry** `ret`
