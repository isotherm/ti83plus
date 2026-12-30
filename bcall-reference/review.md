# Open behavior checks

[Reference](README.md) · [ROM index](rom.md) · [RAM index](ram.md)

8 selectors have only intermediate checks. Two more selectors, [$50CB and $8072](live.md#disconnected), have complete error paths but no successful transfer test. [Nested handlers](live.md#frames), [directory transfer](calls/4F.md#s4F21) and [shutdown](live.md#battery) were checked through their intended outcomes. See the [archive calls](live.md#archive), [TI-BASIC results](live.md#programs), [parser replays](live.md#parser) and [interactive tests](live.md#monitor) for additional outcomes. The [full transfer tests](applications.md#sends) now check normal returns from $4F30, $4F36 and $4F39. The stock image has no app. [Separate launch tests](applications.md) cover the successful path of $4C51. Another 27 explicitly enter the error dispatcher, where an unwind is expected. This index prioritizes test design. Passing one case does not close a contract. Each group lists inferred names first, then physical addresses. Related entries can be callers, callees, enclosing tests or aliases. RAM operands can be pointers.

## Disconnected link only · 2

| Selector | ROM | Lead | Related tested entries | RAM leads |
|---|---|---|---|---|
| [`$50CB PrepareFlashOperation`](calls/50.md#s50CB) | [`1D:76C6`](rom.md#p1D76C6) | Inferred | [`$44DD pushErrorHandleR`](calls/44.md#s44DD), [`$44E0 popErrorHandleR`](calls/44.md#s44E0), [`$8018 MD5Final`](calls/80.md#s8018) | [ramStart](ram.md#m8000), [ioFlag](ram.md#m8670), [errNo](ram.md#m86DD) |
| [`$8072 ReceiveOS`](calls/80.md#s8072) | [`1F:5B48`](rom.md#p1F5B48) | WikiTI | [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$8081 ReceiveOSContinuation`](calls/80.md#s8081), [`$8018 MD5Final`](calls/80.md#s8018) | [ramStart](ram.md#m8000), [ramCodeEnd](ram.md#m822F), [appSearchPage](ram.md#m82A3), [tempSwapArea](ram.md#m82A5) |

## Application launch verified separately · 1

| Selector | ROM | Lead | Related tested entries | RAM leads |
|---|---|---|---|---|
| [`$4C51 ExecuteApp`](calls/4C.md#s4C51) | [`1B:763C`](rom.md#p1B763C) | WikiTI | [`$44F8 sFAIL`](calls/44.md#s44F8), [`$4C99 AppSetup`](calls/4C.md#s4C99) | [appBank_jump](ram.md#m843C) |

## Link protocol prefixes · 1

The directory test includes all packets and reaches the monitor after the final ACK. The field transfer test checks setup only.

| Selector | ROM | Lead | Related tested entries | RAM leads |
|---|---|---|---|---|
| [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D) | [`1C:66D6`](rom.md#p1C66D6) | Inferred | [`$4000 JErrorNo`](calls/40.md#s4000), [`$44B9 ErrMemory`](calls/44.md#s44B9), [`$44D7 JError`](calls/44.md#s44D7) | [ramStart](ram.md#m8000), [appSearchPage](ram.md#m82A3), [appInfo](ram.md#m8432), [varClass](ram.md#m85D9) |

## Flash and boot checkpoints · 7

The tests stop at a worker, field query, prompt or intermediate state. Protected reads can differ on physical hardware.

| Selector | ROM | Lead | Related tested entries | RAM leads |
|---|---|---|---|---|
| [`$804E InspectBootFields`](calls/80.md#s804E) | [`1F:486C`](rom.md#p1F486C) | Inferred | [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$801B RSAValidate`](calls/80.md#s801B), [`$8021 WriteAByte`](calls/80.md#s8021) | [ramStart](ram.md#m8000), [tempSwapArea](ram.md#m82A5), [OP2](ram.md#m8483) |
| [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE) | [`1F:531B`](rom.md#p1F531B) | Inferred | [`$804E InspectBootFields`](calls/80.md#s804E), [`$8018 MD5Final`](calls/80.md#s8018), [`$801B RSAValidate`](calls/80.md#s801B) | [ramStart](ram.md#m8000), [tempSwapArea](ram.md#m82A5), [OP1](ram.md#m8478) |
| [`$8081 ReceiveOSContinuation`](calls/80.md#s8081) | [`1F:5D05`](rom.md#p1F5D05) | Inferred | [`$8072 ReceiveOS`](calls/80.md#s8072), [`$8021 WriteAByte`](calls/80.md#s8021), [`$8024 EraseFlash`](calls/80.md#s8024) | [ramStart](ram.md#m8000), [ramCodeEnd](ram.md#m822F), [appSearchPage](ram.md#m82A3), [header](ram.md#m8674) |
| [`$802A ZeroToCertificate`](calls/80.md#s802A) | [`1F:4CDE`](rom.md#p1F4CDE) | WikiTI | [`$804E InspectBootFields`](calls/80.md#s804E), [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE), [`$8021 WriteAByte`](calls/80.md#s8021) |  |
| [`$8099 MarkOSValid`](calls/80.md#s8099) | [`1F:516B`](rom.md#p1F516B) | WikiTI | [`$8072 ReceiveOS`](calls/80.md#s8072), [`$8021 WriteAByte`](calls/80.md#s8021), [`$8051 LoadAIndPaged`](calls/80.md#s8051) |  |
| [`$8093 MarkOSInvalid`](calls/80.md#s8093) | [`1F:5183`](rom.md#p1F5183) | WikiTI | [`$8021 WriteAByte`](calls/80.md#s8021), [`$8024 EraseFlash`](calls/80.md#s8024), [`$8051 LoadAIndPaged`](calls/80.md#s8051) | [tempSwapArea](ram.md#m82A5) |
| [`$80A5 TransformHash`](calls/80.md#s80A5) | [`1F:6A8F`](rom.md#p1F6A8F) | WikiTI |  | [ramCode](ram.md#m8100) |

## Explicit error transfers · 27

| Selector | ROM | Lead | Related tested entries | RAM leads |
|---|---|---|---|---|
| [`$4495 ErrOverflow`](calls/44.md#s4495) | [`00:2527`](rom.md#p002527) | TI | [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7), [`$4252 OP1ExpToDec`](calls/42.md#s4252) |  |
| [`$4498 ErrDivBy0`](calls/44.md#s4498) | [`00:252B`](rom.md#p00252B) | TI | [`$4099 FPDiv`](calls/40.md#s4099), [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$449B ErrSingularMat`](calls/44.md#s449B) | [`00:252F`](rom.md#p00252F) | TI | [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$449E ErrDomain`](calls/44.md#s449E) | [`00:2533`](rom.md#p002533) | TI | [`$40AB LnX`](calls/40.md#s40AB), [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD) |  |
| [`$44A1 ErrIncrement`](calls/44.md#s44A1) | [`00:2537`](rom.md#p002537) | TI | [`$4741 CPYO1TOES15`](calls/47.md#s4741), [`$4A92 FORSEQINIT`](calls/4A.md#s4A92), [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$44A4 ErrNon_Real`](calls/44.md#s44A4) | [`00:253B`](rom.md#p00253B) | TI | [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$44A7 ErrSyntax`](calls/44.md#s44A7) | [`00:253F`](rom.md#p00253F) | TI | [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AAD CKENDLINERR`](calls/4A.md#s4AAD), [`$4AD4 StoOther`](calls/4A.md#s4AD4) |  |
| [`$44AA ErrDataType`](calls/44.md#s44AA) | [`00:2547`](rom.md#p002547) | TI | [`$4279 EOP1NotReal`](calls/42.md#s4279), [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D) |  |
| [`$44AD ErrArgument`](calls/44.md#s44AD) | [`00:254F`](rom.md#p00254F) | TI | [`$4675 ThreeExec`](calls/46.md#s4675), [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E) |  |
| [`$44B0 ErrDimMismatch`](calls/44.md#s44B0) | [`00:2553`](rom.md#p002553) | TI | [`$4AE3 RclVarSym`](calls/4A.md#s4AE3), [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077) |  |
| [`$44B3 ErrDimension`](calls/44.md#s44B3) | [`00:2557`](rom.md#p002557) | TI | [`$42C1 CHK_HL_999`](calls/42.md#s42C1), [`$466C SETMAT1`](calls/46.md#s466C), [`$4675 ThreeExec`](calls/46.md#s4675) |  |
| [`$44B6 ErrUndefined`](calls/44.md#s44B6) | [`00:255B`](rom.md#p00255B) | TI | [`$4741 CPYO1TOES15`](calls/47.md#s4741), [`$47D1 RclGDB2`](calls/47.md#s47D1), [`$4A1A keyscnlnk`](calls/4A.md#s4A1A) |  |
| [`$44B9 ErrMemory`](calls/44.md#s44B9) | [`00:255F`](rom.md#p00255F) | TI | [`$430C CreateCplx`](calls/43.md#s430C), [`$430F CreateReal`](calls/43.md#s430F), [`$4369 DataSizeA`](calls/43.md#s4369) |  |
| [`$44BC ErrInvalid`](calls/44.md#s44BC) | [`00:2567`](rom.md#p002567) | TI | [`$4279 EOP1NotReal`](calls/42.md#s4279), [`$4741 CPYO1TOES15`](calls/47.md#s4741), [`$488E Regraph`](calls/48.md#s488E) |  |
| [`$44BF ErrBreak`](calls/44.md#s44BF) | [`00:257B`](rom.md#p00257B) | TI | [`$42A0 CHKERRBREAK`](calls/42.md#s42A0), [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$44C2 ErrStat`](calls/44.md#s44C2) | [`00:257F`](rom.md#p00257F) | TI | [`$4666 EXMEAN1`](calls/46.md#s4666), [`$47AA DRAWSPLOT`](calls/47.md#s47AA), [`$47AD INITNEWTRACEP`](calls/47.md#s47AD) |  |
| [`$44C5 ErrSignChange`](calls/44.md#s44C5) | [`00:2587`](rom.md#p002587) | TI | [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94) |  |
| [`$44C8 ErrIterations`](calls/44.md#s44C8) | [`00:258B`](rom.md#p00258B) | TI | [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$44CB ErrBadGuess`](calls/44.md#s44CB) | [`00:258F`](rom.md#p00258F) | TI | [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$44CE ErrTolTooSmall`](calls/44.md#s44CE) | [`00:2593`](rom.md#p002593) | TI | [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83), [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$44D1 ErrStatPlot`](calls/44.md#s44D1) | [`00:2597`](rom.md#p002597) | TI | [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$4D41 ErrCustom1`](calls/4D.md#s4D41) | [`00:25AF`](rom.md#p0025AF) | WikiTI | [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$4D44 ErrCustom2`](calls/4D.md#s4D44) | [`00:25B3`](rom.md#p0025B3) | WikiTI | [`$44D7 JError`](calls/44.md#s44D7) |  |
| [`$44D4 ErrLinkXmit`](calls/44.md#s44D4) | [`00:25C7`](rom.md#p0025C7) | TI | [`$4EE2 Send4Bytes`](calls/4E.md#s4EE2), [`$4EE8 SendCByte`](calls/4E.md#s4EE8), [`$4EEB GetSmallPacket`](calls/4E.md#s4EEB) |  |
| [`$44D7 JError`](calls/44.md#s44D7) | [`00:25C9`](rom.md#p0025C9) | TI | [`$4351 DelVar`](calls/43.md#s4351), [`$4495 ErrOverflow`](calls/44.md#s4495), [`$4498 ErrDivBy0`](calls/44.md#s4498) | [errNo](ram.md#m86DD) |
| [`$4000 JErrorNo`](calls/40.md#s4000) | [`00:25CF`](rom.md#p0025CF) | TI | [`$44D7 JError`](calls/44.md#s44D7), [`$4678 RESTOREERRNO`](calls/46.md#s4678), [`$4A11 GetVarCmd`](calls/4A.md#s4A11) | [errNo](ram.md#m86DD), [errSP](ram.md#m86DE), [fpBase](ram.md#m9822), [FPS](ram.md#m9824) |
| [`$4678 RESTOREERRNO`](calls/46.md#s4678) | [`02:6333`](rom.md#p026333) | Wilson | [`$4000 JErrorNo`](calls/40.md#s4000), [`$4A41 RESTOREDATA`](calls/4A.md#s4A41) |  |

