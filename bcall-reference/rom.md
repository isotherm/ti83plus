# ROM entry index

[Reference](README.md) · [RAM index](ram.md) · [Methods](methods.md)

Each address is a physical Flash bank and a Z80 PC. The file offset points to the implementation. A ◆ marks an observed transfer between consecutive PCs. Other sites are static candidates. Each site links to the enclosing selector where known. Multiple owners can share code.

<a id="p000033"></a>
### `00:0033` · offset `$00033`

| Selector and name | Provenance |
|---|---|
| [`$4009 LdHLind`](calls/40.md#s4009) | TI |

**[Application callers](applications.md#sitelist)** 15 sites for $4009, including dan83f.8xk at `15:465C` (5×), dut83f.8xk at `15:4670` (5×), easydata.8xk at `14:5028` (12×).

- ◆ `00:073F` JP
- ◆ `00:18FE` CALL · [`$42D6 FINDSYM_GET_SIZE`](calls/42.md#s42D6)
- ◆ `00:19BB` CALL · [`$4C3C ExecuteNewPrgm`](calls/4C.md#s4C3C)
- ◆ `01:6414` CALL
- ◆ `01:6AD2` CALL
- ◆ `02:6587` CALL
- `03:61C0` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:62B4` CALL
- `03:62E6` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6443` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `03:67BA` CALL
- ◆ `03:69E4` JP · [`$47C8 GET_INDEX_LST`](calls/47.md#s47C8)
- `03:6AC5` CALL
- `05:4679` CALL
- ◆ `05:54B4` CALL
- ◆ `05:7556` JP
- ◆ `07:44F0` CALL · [`$4A0B TokToKey`](calls/4A.md#s4A0B)
- `07:5F41` CALL · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- ◆ `07:6EEC` CALL · [`$49DE DispErrorScreen`](calls/49.md#s49DE)
- ◆ `07:77D1` JP
- ◆ `18:6056` CALL · [`$4AB9 VARSYSADR`](calls/4A.md#s4AB9)
- `18:63A2` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:64F3` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6665` CALL
- ◆ `18:6E93` CALL · [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:6FF6` CALL · [`$50DA DispatchParserSubtable`](calls/50.md#s50DA)
- `18:71A5` CALL
- ◆ `19:5205` CALL
- ◆ `19:7383` CALL
- ◆ `1A:5D11` CALL · [`$4B9A ExTest_INT`](calls/4B.md#s4B9A)
- ◆ `1A:5EE9` CALL · [`$4B9D DispatchByByteOffset`](calls/4B.md#s4B9D)
- `1A:64BA` CALL
- `1A:64C1` CALL
- ◆ `1A:6708` CALL
- `1A:6F4F` CALL
- `1A:7006` CALL
- ◆ `1A:72E0` CALL
- ◆ `1A:7878` CALL
- ◆ `1A:7E40` JP
- `1B:534B` CALL
- `1C:5551` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:6418` CALL · [`$4F27 RepackTenBytes`](calls/4F.md#s4F27)
- `1D:62DE` CALL

<a id="p000087"></a>
### `00:0087` · offset `$00087`

| Selector and name | Provenance |
|---|---|
| [`$4C00 SetTblGraphDraw`](calls/4C.md#s4C00) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 7 sites for $4C00, including Omnicalc at `15:41F3` (1×), NoteFlio.8xk at `15:41C0` (1×), areaform.8xk at `15:4081` (1×).

- `00:1769` JP
- ◆ `00:1FC9` CALL · [`$4354 DELVARIO`](calls/43.md#s4354)
- `02:7ADF` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `03:5F7B` CALL
- `03:6B6D` CALL · [`$47CE StoGDB2`](calls/47.md#s47CE)
- ◆ `03:6CD0` CALL · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- `04:4DA8` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4DFD` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4EAD` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:4F3D` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:545E` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:58EA` CALL
- ◆ `04:5E75` JP · [`$4840 SetFuncM`](calls/48.md#s4840), [`$4843 SetSeqM`](calls/48.md#s4843), [`$4846 SetPolM`](calls/48.md#s4846), [`$4849 SetParM`](calls/48.md#s4849)
- ◆ `04:602B` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:6395` CALL · [`$4873 FNDDB`](calls/48.md#s4873), [`$4876 AllEq`](calls/48.md#s4876), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- `06:6E87` CALL
- `06:7519` CALL
- `06:7562` JP
- ◆ `07:661A` CALL
- ◆ `18:48A1` CALL · [`$4FCC SetAllPlots`](calls/4F.md#s4FCC)
- `18:614B` CALL · [`$4ACB StoN`](calls/4A.md#s4ACB)
- ◆ `18:62AD` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:64D2` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6503` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:654E` CALL
- `18:6C2F` JP · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:7174` CALL
- ◆ `18:7598` CALL
- ◆ `19:6941` JP · [`$508F ForceFullScreen`](calls/50.md#s508F)
- `19:6BBA` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6CC0` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6CC5` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6D4D` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1C:47C1` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)

<a id="p0001AD"></a>
### `00:01AD` · offset `$001AD`

| Selector and name | Provenance |
|---|---|
| [`$400F DivHLBy10`](calls/40.md#s400F) | TI, TI SDK, WikiTI, Wilson |

- ◆ `01:5758` CALL · [`$4507 DispHL`](calls/45.md#s4507)
- ◆ `06:59A1` CALL · [`$4999 FormReal`](calls/49.md#s4999)
- `1D:59BC` CALL

<a id="p0001AF"></a>
### `00:01AF` · offset `$001AF`

| Selector and name | Provenance |
|---|---|
| [`$4012 DivHLByA`](calls/40.md#s4012) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:01AD` fallthrough · [`$400F DivHLBy10`](calls/40.md#s400F)
- ◆ `04:4005` JP
- ◆ `06:5958` CALL · [`$4999 FormReal`](calls/49.md#s4999)

<a id="p0001C8"></a>
### `00:01C8` · offset `$001C8`

| Selector and name | Provenance |
|---|---|
| [`$4C6F GetBaseVer`](calls/4C.md#s4C6F) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 11 sites for $4C6F, including Omnicalc at `15:4212` (1×), Cramer's at `15:4070` (1×), Graph3 at `15:43B9` (77×).

- `1D:6FEE` CALL
- `1D:6FFC` CALL

<a id="p0001CD"></a>
### `00:01CD` · offset `$001CD`

| Selector and name | Provenance |
|---|---|
| [`$4C45 GetCurrentPageSub`](calls/4C.md#s4C45) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p0001E3"></a>
### `00:01E3` · offset `$001E3`

| Selector and name | Provenance |
|---|---|
| [`$501D LoadCIndPaged`](calls/50.md#s501D) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $501D, including Cramer's at `15:4258` (20×).

- ◆ `1C:6E15` CALL · [`$501A LoadDEIndPaged`](calls/50.md#s501A)
- ◆ `1C:6E22` CALL · [`$501A LoadDEIndPaged`](calls/50.md#s501A)
- `1D:6E64` CALL

<a id="p000284"></a>
### `00:0284` · offset `$00284`

| Selector and name | Provenance |
|---|---|
| [`$4C9C HandleLinkActivity`](calls/4C.md#s4C9C) | WikiTI |

- `04:75E2` CALL
- ◆ `06:4A18` CALL · [`$4972 GetKey`](calls/49.md#s4972)
- `06:4BFB` CALL · [`$4972 GetKey`](calls/49.md#s4972)
- `18:5BA6` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `1B:5762` CALL · [`$4C96 Get_NumKey`](calls/4C.md#s4C96)
- ◆ `1C:43B0` CALL · [`$4EFD Rec1stByteNC`](calls/4E.md#s4EFD)
- `1C:6F08` CALL

<a id="p0002AD"></a>
### `00:02AD` · offset `$002AD`

| Selector and name | Provenance |
|---|---|
| [`$4C93 ApdSetup`](calls/4C.md#s4C93) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4C93, including puzzpack.8xk at `15:4851` (1×).

- ◆ `00:08F0` CALL
- ◆ `06:4AE9` CALL · [`$4972 GetKey`](calls/49.md#s4972)
- ◆ `19:41B6` CALL
- `19:42E1` CALL
- `1C:502C` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:63AB` CALL · [`$4F18 Get4BytesCursor`](calls/4F.md#s4F18)
- ◆ `1C:63B8` CALL · [`$4F1B Get4BytesNC`](calls/4F.md#s4F1B)

<a id="p0002B3"></a>
### `00:02B3` · offset `$002B3`

| Selector and name | Provenance |
|---|---|
| [`$4015 KbdScan`](calls/40.md#s4015) | WikiTI |

- ◆ `00:00DC` CALL

<a id="p00038C"></a>
### `00:038C` · offset `$0038C`

| Selector and name | Provenance |
|---|---|
| [`$4018 GetCSC`](calls/40.md#s4018) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 7 sites for $4018, including Symbolic at `15:40DB` (4166×), Symbolic at `15:432D` (1964×), Symbolic at `15:42FA` (3874×).

- ◆ `00:0A21` CALL
- ◆ `03:432D` JP · [`$4744 EVALF3A`](calls/47.md#s4744)
- ◆ `04:7081` CALL
- ◆ `06:49D8` CALL · [`$4972 GetKey`](calls/49.md#s4972)
- `06:4C04` CALL · [`$4972 GetKey`](calls/49.md#s4972)
- ◆ `1B:5765` CALL · [`$4C96 Get_NumKey`](calls/4C.md#s4C96)
- ◆ `1B:74E3` CALL
- `1C:59AD` CALL

<a id="p0003A0"></a>
### `00:03A0` · offset `$003A0`

| Selector and name | Provenance |
|---|---|
| [`$4C69 CanAlphIns`](calls/4C.md#s4C69) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4C69, including PlySmlt2.8xk at `15:4E24` (1×), chihelp.8xk at `15:5A77` (1×), ctlghelp.8xk at `15:5AFD` (1×).

- ◆ `00:0A54` CALL · [`$4C90 forcecmd`](calls/4C.md#s4C90)
- ◆ `03:45E3` CALL
- `03:4825` CALL · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:483E` CALL · [`$4759 CallCommon`](calls/47.md#s4759)
- ◆ `03:4A8B` CALL · [`$476E CloseEditBufNoR`](calls/47.md#s476E)
- `04:45D3` CALL · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:4FA3` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `05:5687` CALL · [`$48D3 CloseEditBuf`](calls/48.md#s48D3)
- `06:6D67` CALL
- ◆ `06:6E48` CALL
- `06:6EBF` CALL
- ◆ `06:6F7A` CALL · [`$49C6 closeEquField`](calls/49.md#s49C6)
- ◆ `07:59E6` CALL
- ◆ `07:60D3` CALL · [`$4A80 QUAD`](calls/4A.md#s4A80)
- ◆ `18:7868` CALL
- ◆ `18:79FD` JP
- `18:7A15` CALL
- `1B:58EE` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- `1C:5B73` CALL

<a id="p0003C5"></a>
### `00:03C5` · offset `$003C5`

| Selector and name | Provenance |
|---|---|
| [`$401B coorMon`](calls/40.md#s401B) | WikiTI, Wilson |

- ◆ `00:0446` JP · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:0486` JP · [`$4021 MonForceKey`](calls/40.md#s4021)
- ◆ `00:049A` JP · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:04A0` JP · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:04B6` JP · [`$4021 MonForceKey`](calls/40.md#s4021), [`$4024 SendKPress`](calls/40.md#s4024)
- `00:04C1` JP · [`$4021 MonForceKey`](calls/40.md#s4021), [`$4024 SendKPress`](calls/40.md#s4024)

<a id="p0003CF"></a>
### `00:03CF` · offset `$003CF`

| Selector and name | Provenance |
|---|---|
| [`$401E Mon`](calls/40.md#s401E) | WikiTI, Wilson |

- `00:03CC` fallthrough · [`$401B coorMon`](calls/40.md#s401B)
- ◆ `00:0597` JP · [`$4021 MonForceKey`](calls/40.md#s4021), [`$4024 SendKPress`](calls/40.md#s4024)
- `00:0626` JP · [`$402D sysErrHandler`](calls/40.md#s402D)
- ◆ `00:07C0` JP · [`$4048 monErrHand`](calls/40.md#s4048)
- `00:0931` JP
- `00:0B6E` JP
- `18:7F0C` CALL · [`$4E5E ReadProgramString`](calls/4E.md#s4E5E), [`$4E61 ReadProgramExpression`](calls/4E.md#s4E61)
- `1B:55BF` CALL
- ◆ `1B:5808` CALL · [`$4CA8 startsmalledit`](calls/4C.md#s4CA8)

<a id="p000412"></a>
### `00:0412` · offset `$00412`

| Selector and name | Provenance |
|---|---|
| [`$4021 MonForceKey`](calls/40.md#s4021) | WikiTI |

- `00:040F` fallthrough · [`$401E Mon`](calls/40.md#s401E)
- ◆ `00:0A32` JP

<a id="p00051A"></a>
### `00:051A` · offset `$0051A`

| Selector and name | Provenance |
|---|---|
| [`$4024 SendKPress`](calls/40.md#s4024) | WikiTI |

- `00:044B` JP · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:04A6` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:04AA` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:04AE` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:04DC` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:04E0` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:04FA` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- ◆ `00:0511` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:0518` fallthrough · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:0583` JR · [`$4021 MonForceKey`](calls/40.md#s4021), [`$402A JForceCmd`](calls/40.md#s402A)
- ◆ `00:059C` JP · [`$4021 MonForceKey`](calls/40.md#s4021)
- `01:664C` JP · [`$5005 JForceGraphKey`](calls/50.md#s5005)

<a id="p0005F7"></a>
### `00:05F7` · offset `$005F7`

| Selector and name | Provenance |
|---|---|
| [`$4027 JForceCmdNoChar`](calls/40.md#s4027) | TI, TI SDK, WikiTI, Wilson |

- `00:05D3` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:05E1` JR · [`$4021 MonForceKey`](calls/40.md#s4021)
- `06:7792` JP
- ◆ `1B:709B` JP · [`$4C8A EnterKeyLoop`](calls/4C.md#s4C8A)
- ◆ `1B:709E` JP · [`$4C9F EnterKeyLoop`](calls/4C.md#s4C9F)
- `1C:546B` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:58E8` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5903` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1C:598B` JP · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:5A18` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p0005F8"></a>
### `00:05F8` · offset `$005F8`

| Selector and name | Provenance |
|---|---|
| [`$402A JForceCmd`](calls/40.md#s402A) | WikiTI, Wilson |

- ◆ `00:05F7` fallthrough · [`$4027 JForceCmdNoChar`](calls/40.md#s4027)
- `04:4754` JP · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:4F30` JP · [`$4810 GRDECODA`](calls/48.md#s4810)
- `06:77E1` JP
- `1B:7093` JP

<a id="p00061D"></a>
### `00:061D` · offset `$0061D`

| Selector and name | Provenance |
|---|---|
| [`$402D sysErrHandler`](calls/40.md#s402D) | WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p00062A"></a>
### `00:062A` · offset `$0062A`

| Selector and name | Provenance |
|---|---|
| [`$4030 NewContext`](calls/40.md#s4030) | WikiTI |

- ◆ `00:0623` CALL · [`$402D sysErrHandler`](calls/40.md#s402D)
- `18:793C` CALL
- ◆ `18:7F09` CALL · [`$4E5E ReadProgramString`](calls/4E.md#s4E5E), [`$4E61 ReadProgramExpression`](calls/4E.md#s4E61)
- `18:7F1F` CALL · [`$4E5E ReadProgramString`](calls/4E.md#s4E5E), [`$4E61 ReadProgramExpression`](calls/4E.md#s4E61)
- `19:5B95` CALL

<a id="p00063B"></a>
### `00:063B` · offset `$0063B`

| Selector and name | Provenance |
|---|---|
| [`$4033 NewContext0`](calls/40.md#s4033) | WikiTI |

- ◆ `00:05F0` CALL · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:0606` CALL · [`$402A JForceCmd`](calls/40.md#s402A)
- ◆ `00:0634` CALL · [`$4030 NewContext`](calls/40.md#s4030)
- ◆ `00:07BD` CALL · [`$4048 monErrHand`](calls/40.md#s4048)
- ◆ `00:0A64` JP · [`$4C90 forcecmd`](calls/4C.md#s4C90)
- `01:6649` CALL · [`$5005 JForceGraphKey`](calls/50.md#s5005)

<a id="p000742"></a>
### `00:0742` · offset `$00742`

| Selector and name | Provenance |
|---|---|
| [`$4036 PPutAwayPrompt`](calls/40.md#s4036) | WikiTI |

- `00:0708` CALL · [`$4033 NewContext0`](calls/40.md#s4033)
- ◆ `1C:65E0` CALL

<a id="p00074D"></a>
### `00:074D` · offset `$0074D`

| Selector and name | Provenance |
|---|---|
| [`$4039 PPutAway`](calls/40.md#s4039) | WikiTI |

- ◆ `00:0676` CALL · [`$4033 NewContext0`](calls/40.md#s4033)
- ◆ `00:0742` CALL · [`$4036 PPutAwayPrompt`](calls/40.md#s4036)
- `07:5DA5` CALL · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `19:4FED` CALL · [`$45CD PullDownChk`](calls/45.md#s45CD)

<a id="p00075B"></a>
### `00:075B` · offset `$0075B`

| Selector and name | Provenance |
|---|---|
| [`$403C PutAway`](calls/40.md#s403C) | TI, TI SDK, WikiTI |

- ◆ `00:069D` CALL · [`$4033 NewContext0`](calls/40.md#s4033)
- ◆ `00:0745` CALL · [`$4036 PPutAwayPrompt`](calls/40.md#s4036)
- `03:56E8` CALL
- `03:5714` CALL

<a id="p00076E"></a>
### `00:076E` · offset `$0076E`

| Selector and name | Provenance |
|---|---|
| [`$4C6C cxRedisp`](calls/4C.md#s4C6C) | Wilson |

- `19:5B26` CALL

<a id="p000773"></a>
### `00:0773` · offset `$00773`

| Selector and name | Provenance |
|---|---|
| [`$403F SizeWind`](calls/40.md#s403F) | WikiTI |

- ◆ `07:5A06` CALL
- ◆ `07:5AAB` CALL · [`$50C2 RestorePromptDisplayState`](calls/50.md#s50C2)

<a id="p000784"></a>
### `00:0784` · offset `$00784`

| Selector and name | Provenance |
|---|---|
| [`$4042 ErrorEP`](calls/40.md#s4042) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p000798"></a>
### `00:0798` · offset `$00798`

| Selector and name | Provenance |
|---|---|
| [`$4045 callMain`](calls/40.md#s4045) | WikiTI |

- `00:04CC` CALL · [`$4021 MonForceKey`](calls/40.md#s4021), [`$4024 SendKPress`](calls/40.md#s4024)
- ◆ `00:0543` CALL · [`$4021 MonForceKey`](calls/40.md#s4021), [`$4024 SendKPress`](calls/40.md#s4024)
- `18:7941` JP

<a id="p0007B5"></a>
### `00:07B5` · offset `$007B5`

| Selector and name | Provenance |
|---|---|
| [`$4048 monErrHand`](calls/40.md#s4048) | WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0007D4"></a>
### `00:07D4` · offset `$007D4`

| Selector and name | Provenance |
|---|---|
| [`$404B AppInit`](calls/40.md#s404B) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 14 sites for $404B, including Cramer's at `15:40EC` (1×), NoteFlio.8xk at `15:40A6` (1×), PlySmlt2.8xk at `15:408D` (1×).

- `03:56F3` CALL
- ◆ `03:5722` CALL · [`$4FC3 InitializeWindowContext`](calls/4F.md#s4FC3)
- `03:5783` CALL
- ◆ `03:57E6` CALL · [`$4789 InitNumVec`](calls/47.md#s4789)
- ◆ `04:44B2` CALL
- `05:487D` CALL
- ◆ `06:6AE1` CALL · [`$4FD5 JForceYEqu`](calls/4F.md#s4FD5)
- ◆ `06:743F` CALL
- `06:75E5` CALL
- ◆ `07:59D9` CALL
- ◆ `07:6CBF` CALL
- ◆ `18:76E3` CALL
- ◆ `18:7B03` CALL
- `18:7D5B` CALL
- `19:69D2` CALL
- `19:6DE6` CALL
- ◆ `1B:50EF` CALL
- ◆ `1B:5844` CALL
- ◆ `1B:7038` CALL · [`$4C36 ReloadAppEntryVecs`](calls/4C.md#s4C36)
- `1C:5B2B` CALL

<a id="p000876"></a>
### `00:0876` · offset `$00876`

| Selector and name | Provenance |
|---|---|
| [`$5008 PowerOff`](calls/50.md#s5008) | WikiTI, Wilson |

- `00:086F` JR
- `06:4ACC` JP · [`$4972 GetKey`](calls/49.md#s4972)

<a id="p0009C5"></a>
### `00:09C5` · offset `$009C5`

| Selector and name | Provenance |
|---|---|
| [`$404E Initialize`](calls/40.md#s404E) | WikiTI |

- `00:0912` JP
- ◆ `00:09AA` JR
- `19:453A` JP
- `1C:5C80` JP
- `1C:6378` JP

<a id="p000A54"></a>
### `00:0A54` · offset `$00A54`

| Selector and name | Provenance |
|---|---|
| [`$4C90 forcecmd`](calls/4C.md#s4C90) | Wilson |

- ◆ `00:08A1` CALL · [`$5008 PowerOff`](calls/50.md#s5008)
- `00:09BF` CALL
- `00:0AED` CALL
- `00:0B47` CALL
- `19:450C` CALL
- `19:45B3` CALL

<a id="p000AA9"></a>
### `00:0AA9` · offset `$00AA9`

| Selector and name | Provenance |
|---|---|
| [`$4051 LCD_BUSY`](calls/40.md#s4051) | TI, WikiTI |

- ◆ `00:1882` CALL · [`$42B2 LCDSetYAutoInc`](calls/42.md#s42B2), [`$42B5 LCDSetXAutoInc`](calls/42.md#s42B5)
- ◆ `01:55B5` CALL
- ◆ `01:55BC` CALL · [`$44FE sOK`](calls/44.md#s44FE)
- ◆ `01:55C1` CALL · [`$44FE sOK`](calls/44.md#s44FE)
- ◆ `01:55CC` CALL
- ◆ `01:55D1` CALL
- ◆ `01:55EE` CALL
- ◆ `01:5630` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:563F` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:5664` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:5676` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:5682` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:5693` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:569C` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:5D48` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5DF4` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5E26` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5E5F` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5E65` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5F86` CALL · [`$4570 RunIndicOff`](calls/45.md#s4570)
- ◆ `01:5F8B` CALL · [`$4570 RunIndicOff`](calls/45.md#s4570)
- ◆ `01:5F9B` CALL · [`$4570 RunIndicOff`](calls/45.md#s4570)
- ◆ `01:60AE` CALL · [`$4588 saveTR`](calls/45.md#s4588)
- ◆ `01:60B3` CALL · [`$4588 saveTR`](calls/45.md#s4588)
- ◆ `01:60C5` CALL
- ◆ `01:60EC` CALL · [`$458B restoreTR`](calls/45.md#s458B)
- ◆ `01:6362` CALL · [`$4CED ClearRow`](calls/4C.md#s4CED)
- ◆ `01:6368` CALL · [`$4CED ClearRow`](calls/4C.md#s4CED)
- ◆ `01:65FE` CALL
- ◆ `01:6616` CALL
- ◆ `01:661B` CALL
- ◆ `01:6633` CALL
- ◆ `04:4236` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)
- ◆ `04:4241` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)
- ◆ `04:4280` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)
- ◆ `04:6205` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- ◆ `04:6214` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- ◆ `04:621B` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- ◆ `04:622B` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- `04:623A` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- ◆ `04:624B` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- ◆ `04:66C9` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- ◆ `04:66CF` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- ◆ `04:66D6` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- `06:4BAE` CALL · [`$4972 GetKey`](calls/49.md#s4972)
- ◆ `06:4D10` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `06:4D17` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `06:4D1E` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `06:4D25` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `06:4D33` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `06:4D41` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `06:4D4D` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `07:54DF` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:54E8` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:54F0` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:54FB` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:5508` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:5538` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:553D` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:554A` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:5554` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- `19:4300` CALL
- ◆ `19:6133` CALL · [`$4C7B SaveDisp`](calls/4C.md#s4C7B)
- ◆ `19:6142` CALL · [`$4C7B SaveDisp`](calls/4C.md#s4C7B)
- ◆ `19:6149` CALL · [`$4C7B SaveDisp`](calls/4C.md#s4C7B)
- ◆ `19:6150` CALL · [`$4C7B SaveDisp`](calls/4C.md#s4C7B)
- ◆ `19:6155` CALL · [`$4C7B SaveDisp`](calls/4C.md#s4C7B)
- ◆ `19:6166` CALL · [`$4C7B SaveDisp`](calls/4C.md#s4C7B)
- `1B:5790` CALL · [`$4C96 Get_NumKey`](calls/4C.md#s4C96)
- ◆ `1B:61A6` CALL
- ◆ `1B:61AC` CALL
- ◆ `1B:61BA` CALL
- ◆ `1B:61BF` CALL
- ◆ `1B:61CB` CALL
- ◆ `1B:61D1` CALL
- ◆ `1B:65A3` CALL · [`$4D5C ClearRect`](calls/4D.md#s4D5C), [`$4D5F InvertRect`](calls/4D.md#s4D5F), [`$4D62 FillRect`](calls/4D.md#s4D62)
- ◆ `1B:65C6` CALL · [`$4D5C ClearRect`](calls/4D.md#s4D5C), [`$4D5F InvertRect`](calls/4D.md#s4D5F), [`$4D62 FillRect`](calls/4D.md#s4D62)
- ◆ `1B:65CB` CALL · [`$4D5C ClearRect`](calls/4D.md#s4D5C), [`$4D5F InvertRect`](calls/4D.md#s4D5F), [`$4D62 FillRect`](calls/4D.md#s4D62)
- ◆ `1B:660D` CALL · [`$4D5C ClearRect`](calls/4D.md#s4D5C), [`$4D5F InvertRect`](calls/4D.md#s4D5F), [`$4D62 FillRect`](calls/4D.md#s4D62)
- ◆ `1B:6653` CALL
- ◆ `1B:672A` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)
- `1B:67BA` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)
- `1B:6809` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)
- `1B:686F` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)
- ◆ `1B:68BE` CALL · [`$4D9E MergeMaskedPixels`](calls/4D.md#s4D9E)
- ◆ `1B:68C3` CALL · [`$4D9E MergeMaskedPixels`](calls/4D.md#s4D9E)
- ◆ `1B:68D4` CALL · [`$4D9E MergeMaskedPixels`](calls/4D.md#s4D9E)
- ◆ `1B:68D9` CALL · [`$4D9E MergeMaskedPixels`](calls/4D.md#s4D9E)
- ◆ `1B:724C` CALL · [`$4DB6 WriteDisplayByte`](calls/4D.md#s4DB6)
- ◆ `1B:7275` CALL · [`$4DB9 ReadDisplayByte`](calls/4D.md#s4DB9)
- ◆ `1B:727A` CALL · [`$4DB9 ReadDisplayByte`](calls/4D.md#s4DB9)
- ◆ `1B:743C` CALL · [`$4DC5 ApplyMouseColumnMask`](calls/4D.md#s4DC5)
- ◆ `1B:7465` CALL
- ◆ `1B:746A` CALL
- ◆ `1B:747C` CALL
- ◆ `1C:40A2` CALL · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD)
- ◆ `1C:40AA` CALL · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD)

<a id="p000AF3"></a>
### `00:0AF3` · offset `$00AF3`

| Selector and name | Provenance |
|---|---|
| [`$50B6 DelayedBatteryCheck`](calls/50.md#s50B6) | Research |

- `00:0ADC` CALL
- `00:0B60` CALL

<a id="p000AF6"></a>
### `00:0AF6` · offset `$00AF6`

| Selector and name | Provenance |
|---|---|
| [`$50B3 Chk_Batt_Low`](calls/50.md#s50B3) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $50B3, including easydata.8xk at `15:440B` (1×).

- `00:0AF3` fallthrough · [`$50B6 DelayedBatteryCheck`](calls/50.md#s50B6)
- `07:6666` CALL
- `19:457F` CALL
- `19:459A` CALL
- `19:45D8` CALL
- `19:45E6` CALL
- `1C:4808` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:511A` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5154` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:51ED` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:5221` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:52D9` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:54E6` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:55AF` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1D:6353` CALL

<a id="p000BA9"></a>
### `00:0BA9` · offset `$00BA9`

| Selector and name | Provenance |
|---|---|
| [`$50BF SetExSpeed`](calls/50.md#s50BF) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 4 sites for $50BF, including Cramer's at `15:4082` (1×), Graph3 at `15:43CB` (77×), cabrijr200.8xk at `13:6153` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p000BD5"></a>
### `00:0BD5` · offset `$00BD5`

| Selector and name | Provenance |
|---|---|
| [`$4054 Min`](calls/40.md#s4054) | TI, TI SDK, WikiTI, Wilson |

- ◆ `19:4751` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4A38` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p000BDE"></a>
### `00:0BDE` · offset `$00BDE`

| Selector and name | Provenance |
|---|---|
| [`$4057 Max`](calls/40.md#s4057) | TI, TI SDK, WikiTI, Wilson |

- `07:68FA` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6BB1` CALL
- `19:4A4C` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A79` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4E66` CALL

<a id="p000BEC"></a>
### `00:0BEC` · offset `$00BEC`

| Selector and name | Provenance |
|---|---|
| [`$405A AbsO1PAbsO2`](calls/40.md#s405A) | TI, TI SDK, WikiTI |

- ◆ `02:4618` CALL

<a id="p000BF4"></a>
### `00:0BF4` · offset `$00BF4`

| Selector and name | Provenance |
|---|---|
| [`$405D Intgr`](calls/40.md#s405D) | TI, TI SDK, WikiTI |

- `02:44B3` JP
- `02:4F7A` CALL
- `02:5891` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5BC1` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6C88` CALL · [`$4EC4 CIntgr`](calls/4E.md#s4EC4)
- ◆ `02:6C8E` CALL · [`$4EC4 CIntgr`](calls/4E.md#s4EC4)
- ◆ `04:756E` CALL · [`$489A Ceiling`](calls/48.md#s489A)
- `1A:4470` CALL
- `1A:4611` CALL
- ◆ `1A:481C` CALL
- ◆ `1A:75AB` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:77D4` CALL

<a id="p000C0A"></a>
### `00:0C0A` · offset `$00C0A`

| Selector and name | Provenance |
|---|---|
| [`$4060 Trunc`](calls/40.md#s4060) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0BFC` CALL · [`$405D Intgr`](calls/40.md#s405D)
- `02:44AB` JP
- ◆ `02:4B79` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:5B9F` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6C68` CALL · [`$4EBE CTrunc`](calls/4E.md#s4EBE)
- ◆ `02:6C6E` CALL · [`$4EBE CTrunc`](calls/4E.md#s4EBE)
- ◆ `19:4052` CALL · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:4085` CALL

<a id="p000C0E"></a>
### `00:0C0E` · offset `$00C0E`

| Selector and name | Provenance |
|---|---|
| [`$4063 InvSub`](calls/40.md#s4063) | TI, TI SDK, WikiTI, Wilson |

- `00:0C0B` fallthrough · [`$4060 Trunc`](calls/40.md#s4060)
- ◆ `02:694A` CALL
- ◆ `02:6A19` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- `03:6113` CALL
- `03:65C5` JP
- `03:6703` CALL · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:6ABF` CALL
- `04:4673` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:7C33` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D31` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:4E53` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E6B` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F7A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F9E` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FBC` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:5653` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:567E` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `19:4021` CALL · [`$4B79 Random`](calls/4B.md#s4B79)
- ◆ `19:4095` CALL
- ◆ `19:40B1` CALL
- `19:48FE` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49DF` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A64` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AA8` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AF4` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CBF` CALL
- `19:4D99` JP
- `19:4E60` CALL
- ◆ `1A:43AC` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:447D` JP
- `1A:4505` CALL
- `1A:4518` CALL
- `1A:461A` CALL
- `1A:4754` CALL
- `1A:4781` CALL
- `1A:47B2` CALL
- `1A:48C7` CALL
- `1A:494F` CALL
- `1A:4963` CALL
- `1A:49EF` CALL
- `1A:4A04` CALL
- `1A:4B75` CALL
- `1A:4B82` CALL
- `1A:4C29` CALL
- `1A:4C36` CALL
- `1A:4CD5` CALL
- `1A:696D` CALL
- `1A:6DA3` CALL
- `1A:6DB2` CALL
- `1A:6DC1` CALL
- `1A:6DD0` CALL
- `1A:6FCC` CALL
- `1A:706A` CALL
- `1A:7198` JP
- ◆ `1A:747F` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:75B7` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:75F4` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76D5` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76E7` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p000C13"></a>
### `00:0C13` · offset `$00C13`

| Selector and name | Provenance |
|---|---|
| [`$4066 Times2`](calls/40.md#s4066) | TI, TI SDK, WikiTI, Wilson |

- ◆ `02:6951` CALL
- ◆ `02:6B4E` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:6DFD` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:74F0` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `06:4E3D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FCB` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:688A` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6898` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:692E` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:69ED` CALL
- ◆ `19:497D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:73E9` JP
- `1A:4D59` CALL
- `1A:4F88` CALL
- `1A:5432` CALL
- `1A:6B30` CALL
- `1A:7149` CALL
- `1A:7154` CALL
- `1A:715F` CALL
- `1A:7818` CALL
- ◆ `1A:7831` CALL
- `1A:7AC0` CALL

<a id="p000C16"></a>
### `00:0C16` · offset `$00C16`

| Selector and name | Provenance |
|---|---|
| [`$4069 Plus1`](calls/40.md#s4069) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:18D8` CALL
- `02:4D65` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E80` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4F6D` CALL
- `02:67FC` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7508` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:77E5` CALL
- `02:77EB` CALL
- ◆ `02:781C` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `02:782A` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `03:5E82` CALL
- `03:6194` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:584A` CALL
- `04:6F18` CALL
- ◆ `05:5C8F` CALL
- `05:6DF3` CALL
- `06:5741` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `07:693A` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:69A6` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:69F0` CALL
- `19:73D0` CALL
- `19:7404` CALL
- ◆ `19:742F` CALL
- ◆ `19:7439` CALL
- ◆ `1A:4314` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43DF` CALL
- `1A:44E9` CALL
- `1A:44FC` CALL
- `1A:45B7` CALL
- `1A:4621` CALL
- `1A:4691` CALL
- ◆ `1A:481F` CALL
- `1A:48AC` CALL
- `1A:48C0` CALL
- `1A:4B4D` CALL
- `1A:4C4F` CALL
- `1A:4CAA` CALL
- `1A:4CCE` CALL
- `1A:4D11` CALL
- `1A:5021` CALL
- ◆ `1A:5510` CALL
- `1A:704D` CALL
- `1A:7104` CALL
- ◆ `1A:77CE` CALL

<a id="p000C25"></a>
### `00:0C25` · offset `$00C25`

| Selector and name | Provenance |
|---|---|
| [`$406C Minus1`](calls/40.md#s406C) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0C02` JR · [`$405D Intgr`](calls/40.md#s405D)
- ◆ `02:6DD1` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:7833` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `04:5029` JP
- `04:515A` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:53D6` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `05:6DFC` CALL
- ◆ `19:414D` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- `19:7446` JP
- ◆ `1A:4329` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4703` CALL
- `1A:4914` CALL
- `1A:49DC` CALL
- `1A:4CE1` CALL
- `1A:4D26` CALL
- `1A:5EB9` CALL
- ◆ `1A:66B8` CALL
- `1A:6B65` CALL
- `1A:6E30` CALL
- `1A:6F98` CALL

<a id="p000C28"></a>
### `00:0C28` · offset `$00C28`

| Selector and name | Provenance |
|---|---|
| [`$406F FPSub`](calls/40.md#s406F) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0C23` JR
- `00:0C25` fallthrough · [`$406C Minus1`](calls/40.md#s406C)
- ◆ `02:40AA` CALL · [`$4621 MAT_EL_DIV`](calls/46.md#s4621)
- `02:4481` JP
- ◆ `02:4B84` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4F6A` CALL
- ◆ `02:56FF` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:589C` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:65F2` CALL
- ◆ `02:6941` CALL
- ◆ `02:6A82` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6AAE` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- `02:7516` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `03:5AF7` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `03:5B13` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:5EB5` CALL
- `03:60ED` CALL
- `03:6164` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `03:6F4A` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F59` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `04:469F` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:5D8E` CALL
- ◆ `04:5DB9` CALL
- ◆ `04:5DDB` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- ◆ `04:5EB4` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:5EE3` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- `04:711A` CALL
- ◆ `06:4DC4` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E62` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E97` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F86` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FAA` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FC8` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:502C` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:503D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:504E` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:50D6` CALL
- ◆ `07:67F7` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68C4` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68CE` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6A38` CALL
- ◆ `07:6A85` CALL
- ◆ `19:497A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B06` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B92` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C27` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:4343` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4359` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43F5` CALL
- ◆ `1A:4426` CALL
- `1A:450F` CALL
- `1A:469B` CALL
- `1A:48B2` CALL
- ◆ `1A:4990` CALL
- `1A:4B88` CALL
- `1A:53A7` CALL
- ◆ `1A:54FA` CALL
- ◆ `1A:659F` CALL
- ◆ `1A:65E1` CALL
- `1A:6959` CALL
- `1A:699C` CALL
- `1A:6AA7` CALL
- `1A:6B36` CALL
- `1A:6B9A` CALL
- `1A:6C4E` CALL
- `1A:6C7C` CALL
- `1A:6FA6` CALL
- `1A:6FB8` CALL
- ◆ `1A:732B` CALL
- ◆ `1A:74BE` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:7A20` CALL
- ◆ `1B:6DB9` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DF1` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E4B` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E63` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6EAC` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6EC5` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p000C2F"></a>
### `00:0C2F` · offset `$00C2F`

| Selector and name | Provenance |
|---|---|
| [`$4072 FPAdd`](calls/40.md#s4072) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0030` JP
- ◆ `00:0BEA` JR
- ◆ `00:0BF2` JR · [`$405A AbsO1PAbsO2`](calls/40.md#s405A)
- ◆ `00:0C11` JR · [`$4063 InvSub`](calls/40.md#s4063)
- ◆ `00:0C14` JR · [`$4066 Times2`](calls/40.md#s4066)
- ◆ `00:0C19` JR · [`$4069 Plus1`](calls/40.md#s4069)
- ◆ `00:0C1E` JR
- ◆ `00:0C2E` fallthrough · [`$406F FPSub`](calls/40.md#s406F)
- ◆ `02:40A5` CALL · [`$4621 MAT_EL_DIV`](calls/46.md#s4621)
- `02:40D5` RST `00:0030`
- `02:41A8` RST `00:0030`
- `02:4296` RST `00:0030`
- `02:4744` RST `00:0030`
- `02:477E` RST `00:0030`
- `02:4B78` RST `00:0030` · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4F80` RST `00:0030`
- `02:4FB5` RST `00:0030` · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:56B3` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:57A9` RST `00:0030` · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:57C2` RST `00:0030` · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:57E2` RST `00:0030` · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:6853` RST `00:0030` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6930` RST `00:0030`
- ◆ `02:6A25` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- `02:6A4C` RST `00:0030` · [`$4E88 CAdd`](calls/4E.md#s4E88)
- `02:6A75` RST `00:0030` · [`$4E8E CMult`](calls/4E.md#s4E8E)
- `02:6AC9` RST `00:0030` · [`$4E94 CDiv`](calls/4E.md#s4E94)
- `02:6B28` RST `00:0030` · [`$4E9A SquaredMagnitude`](calls/4E.md#s4E9A)
- `02:6B3C` RST `00:0030` · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- `02:6DE6` RST `00:0030` · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- `02:752E` RST `00:0030` · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:753E` RST `00:0030` · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:7851` RST `00:0030` · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `02:7BDE` RST `00:0030`
- `03:5EDA` RST `00:0030`
- `03:6124` RST `00:0030`
- `03:620F` RST `00:0030` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:670C` RST `00:0030` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:6E78` RST `00:0030`
- `03:6E87` RST `00:0030`
- `03:6EBD` RST `00:0030`
- `03:6F62` RST `00:0030` · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `04:4403` RST `00:0030` · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:4685` RST `00:0030` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:58E1` RST `00:0030`
- `04:5915` RST `00:0030`
- `04:5922` RST `00:0030`
- `04:5955` RST `00:0030`
- `04:5DA9` RST `00:0030`
- `04:5EBE` RST `00:0030` · [`$484C ZmInt`](calls/48.md#s484C)
- `04:5EED` RST `00:0030` · [`$484C ZmInt`](calls/48.md#s484C)
- `04:6071` RST `00:0030` · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:755A` RST `00:0030`
- `05:5CB3` RST `00:0030`
- `05:6E20` RST `00:0030`
- `05:6FA0` RST `00:0030`
- `06:4DDC` RST `00:0030` · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4E39` RST `00:0030` · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4E49` RST `00:0030` · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4EC2` RST `00:0030` · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5025` RST `00:0030` · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:68E3` RST `00:0030` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:69FD` RST `00:0030`
- `07:6A2B` RST `00:0030`
- `07:6A41` RST `00:0030`
- `07:6A4B` RST `00:0030`
- `07:6A61` RST `00:0030`
- `07:6AA4` RST `00:0030`
- `07:6BB8` RST `00:0030`
- `07:6BDC` RST `00:0030`
- `18:57E8` RST `00:0030`
- `18:5B51` RST `00:0030` · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5B6D` RST `00:0030` · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:626A` RST `00:0030` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `19:4036` RST `00:0030` · [`$4B79 Random`](calls/4B.md#s4B79)
- `19:474D` RST `00:0030` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:489B` RST `00:0030` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4983` RST `00:0030` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4BB9` RST `00:0030` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4BD4` RST `00:0030` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CF5` RST `00:0030`
- `19:73DE` RST `00:0030`
- `1A:42D8` RST `00:0030`
- `1A:43C4` RST `00:0030` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:440C` RST `00:0030`
- `1A:44F5` RST `00:0030`
- `1A:4528` RST `00:0030`
- `1A:46AA` RST `00:0030`
- `1A:46AE` RST `00:0030`
- `1A:4772` RST `00:0030`
- `1A:479A` RST `00:0030`
- `1A:47A5` RST `00:0030`
- `1A:47F3` RST `00:0030`
- `1A:4897` RST `00:0030`
- `1A:48E2` RST `00:0030`
- `1A:4A13` RST `00:0030`
- `1A:4B5C` RST `00:0030`
- `1A:4B9B` RST `00:0030`
- `1A:4BCF` RST `00:0030`
- `1A:4C13` RST `00:0030`
- `1A:4C1B` RST `00:0030`
- `1A:4C3C` RST `00:0030`
- `1A:4C44` RST `00:0030`
- `1A:4C48` RST `00:0030`
- `1A:4CB6` RST `00:0030`
- `1A:4CF6` RST `00:0030`
- `1A:4D00` RST `00:0030`
- `1A:4D04` RST `00:0030`
- `1A:4D62` RST `00:0030`
- `1A:4D6C` RST `00:0030`
- `1A:5031` RST `00:0030`
- `1A:505D` RST `00:0030`
- `1A:5545` RST `00:0030`
- `1A:5E94` RST `00:0030`
- `1A:5ED0` RST `00:0030`
- `1A:65C9` RST `00:0030`
- `1A:65F4` RST `00:0030`
- `1A:6618` RST `00:0030`
- `1A:6628` RST `00:0030`
- `1A:67AC` RST `00:0030`
- `1A:67D8` RST `00:0030`
- `1A:6800` RST `00:0030`
- `1A:687B` RST `00:0030`
- `1A:68E3` RST `00:0030`
- `1A:6979` RST `00:0030`
- `1A:69AB` RST `00:0030`
- `1A:69B5` RST `00:0030`
- `1A:69BF` RST `00:0030`
- `1A:69CC` RST `00:0030`
- `1A:69DC` RST `00:0030`
- `1A:69EC` RST `00:0030`
- `1A:69F9` RST `00:0030`
- `1A:6A09` RST `00:0030`
- `1A:6A16` RST `00:0030`
- `1A:6B0D` RST `00:0030`
- `1A:6B1F` RST `00:0030`
- `1A:6BA3` RST `00:0030`
- `1A:6C72` RST `00:0030`
- `1A:6C76` RST `00:0030`
- `1A:6DF4` RST `00:0030`
- `1A:6E07` RST `00:0030`
- `1A:6E1A` RST `00:0030`
- `1A:6E5B` RST `00:0030`
- `1A:701C` RST `00:0030`
- `1A:719B` RST `00:0030`
- `1A:748B` RST `00:0030` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:74EE` RST `00:0030` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:76F3` RST `00:0030` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:778F` RST `00:0030`
- `1A:77A6` RST `00:0030`
- `1A:77EF` RST `00:0030`
- `1A:7853` RST `00:0030`
- `1A:78A0` RST `00:0030`
- `1A:7A3D` RST `00:0030`
- `1A:7AB5` RST `00:0030`
- `1B:6D9A` RST `00:0030` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6DD9` RST `00:0030` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E29` RST `00:0030` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E34` RST `00:0030` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E8E` RST `00:0030` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E9B` RST `00:0030` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p000CFC"></a>
### `00:0CFC` · offset `$00CFC`

| Selector and name | Provenance |
|---|---|
| [`$4075 DToR`](calls/40.md#s4075) | TI, TI SDK, WikiTI, Wilson |

- `02:5EA8` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `03:6E4C` CALL
- ◆ `04:60AF` CALL · [`$4861 ZmTrig`](calls/48.md#s4861)
- `04:60C0` CALL · [`$4861 ZmTrig`](calls/48.md#s4861)
- ◆ `04:6160` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)

<a id="p000D05"></a>
### `00:0D05` · offset `$00D05`

| Selector and name | Provenance |
|---|---|
| [`$4078 RToD`](calls/40.md#s4078) | TI, TI SDK, WikiTI, Wilson |

- `02:5E98` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p000D0E"></a>
### `00:0D0E` · offset `$00D0E`

| Selector and name | Provenance |
|---|---|
| [`$407B Cube`](calls/40.md#s407B) | TI, TI SDK, WikiTI, Wilson |

- `02:5DEF` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p000D13"></a>
### `00:0D13` · offset `$00D13`

| Selector and name | Provenance |
|---|---|
| [`$407E TimesPt5`](calls/40.md#s407E) | TI, TI SDK, WikiTI, Wilson |

- ◆ `02:6B3D` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- `02:752F` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:753F` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:77DC` JP · [`$40EA ATanH`](calls/40.md#s40EA)
- `03:6706` CALL · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- ◆ `04:5D78` CALL · [`$4834 XYCENT`](calls/48.md#s4834)
- ◆ `04:5D85` JP · [`$4834 XYCENT`](calls/48.md#s4834)
- ◆ `04:5D91` CALL
- `04:6072` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- ◆ `06:4E4A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E65` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FF5` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6815` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:4892` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48F5` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AAB` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4BBA` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CC2` CALL
- ◆ `1A:4446` CALL
- `1A:476E` CALL
- `1A:47E3` CALL
- `1A:47FA` CALL
- `1A:483A` CALL
- `1A:4843` CALL
- `1A:49A0` CALL
- `1A:49D0` CALL
- `1A:49F8` CALL
- `1A:4A0A` CALL
- `1A:4AFD` CALL
- `1A:4B0E` CALL
- `1A:4FF6` CALL
- ◆ `1A:7592` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7790` JP
- ◆ `1A:77D1` CALL
- `1A:77F0` CALL

<a id="p000D1B"></a>
### `00:0D1B` · offset `$00D1B`

| Selector and name | Provenance |
|---|---|
| [`$4081 FPSquare`](calls/40.md#s4081) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0D0E` CALL · [`$407B Cube`](calls/40.md#s407B)
- ◆ `02:44B8` JP
- ◆ `02:4FA6` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:4FAF` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:5B50` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6B1C` CALL · [`$4E9A SquaredMagnitude`](calls/4E.md#s4E9A)
- ◆ `02:6B22` CALL · [`$4E9A SquaredMagnitude`](calls/4E.md#s4E9A)
- ◆ `02:7819` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `03:6F4D` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F5C` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `1A:4379` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4443` CALL
- `1A:479F` CALL
- `1A:47ED` CALL
- `1A:4FB4` CALL
- ◆ `1A:65EB` CALL
- ◆ `1A:68D5` CALL
- `1A:695F` CALL
- `1A:6973` CALL
- `1A:69C6` CALL
- `1A:69F3` CALL
- `1A:6A10` CALL
- `1A:6B9D` CALL
- `1A:6CA7` CALL
- `1A:6CD4` CALL
- `1A:6E4C` CALL
- `1A:6E55` CALL
- `1A:7029` CALL
- ◆ `1A:7482` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:74E2` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)

<a id="p000D1C"></a>
### `00:0D1C` · offset `$00D1C`

| Selector and name | Provenance |
|---|---|
| [`$4084 FPMult`](calls/40.md#s4084) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4084, including easydata.8xk at `15:4BF9` (1×).

- ◆ `00:0D11` JR · [`$407B Cube`](calls/40.md#s407B)
- ◆ `00:0D19` JR · [`$407E TimesPt5`](calls/40.md#s407E), [`$4B79 Random`](calls/4B.md#s4B79)
- `00:0D1B` fallthrough · [`$4081 FPSquare`](calls/40.md#s4081)
- `02:40CF` CALL
- `02:4198` CALL
- `02:4290` CALL
- `02:42CA` CALL
- `02:42D5` CALL
- `02:43F5` CALL
- ◆ `02:4668` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:4673` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:4736` CALL
- ◆ `02:4B93` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4BB2` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4F77` CALL
- ◆ `02:4F91` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:4F9A` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:5706` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:571D` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:57BC` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:57DC` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:588E` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:69F1` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:69FA` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6A0A` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6A13` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6A5B` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6A7C` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6ABA` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6BAB` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)
- ◆ `02:6BD4` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)
- ◆ `02:6BDD` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)
- ◆ `02:6C42` CALL · [`$4EB8 CMltByReal`](calls/4E.md#s4EB8)
- ◆ `02:6C48` CALL · [`$4EB8 CMltByReal`](calls/4E.md#s4EB8)
- ◆ `02:6C9E` CALL
- ◆ `02:7839` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `03:5CE1` CALL
- ◆ `03:5E14` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:608E` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:60A2` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6104` CALL
- `03:62CB` CALL
- `03:65BC` CALL
- ◆ `04:4407` CALL · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:4464` CALL
- `04:467F` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5908` CALL
- ◆ `04:5DA0` CALL
- `04:6066` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- ◆ `04:616C` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- ◆ `04:752A` CALL
- ◆ `04:7554` CALL
- ◆ `04:7C27` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D1C` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D25` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D2B` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `05:5CA4` CALL
- `05:6E11` CALL
- ◆ `06:4F8C` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F92` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FB0` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FB6` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FF2` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:50DC` CALL
- ◆ `06:5674` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:569C` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `07:69F6` CALL
- ◆ `07:6A73` CALL
- ◆ `07:6A7C` CALL
- ◆ `07:6BA8` CALL
- `18:6262` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `19:408E` CALL
- ◆ `19:409D` CALL
- ◆ `19:40AB` CALL
- ◆ `19:415F` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- `19:4180` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:4747` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B0C` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B3D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B5E` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B9E` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4D93` CALL
- `19:4E5A` CALL
- ◆ `19:741E` CALL
- ◆ `19:743F` CALL
- ◆ `19:75CB` CALL
- ◆ `1A:42D0` CALL
- ◆ `1A:4332` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4367` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:439A` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:43A6` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43EF` CALL
- `1A:4403` CALL
- `1A:44CD` CALL
- `1A:4522` CALL
- `1A:45A7` CALL
- `1A:4710` CALL
- `1A:4794` CALL
- `1A:47AC` CALL
- `1A:4871` CALL
- `1A:488D` CALL
- `1A:48CD` CALL
- `1A:48D6` CALL
- `1A:4904` CALL
- `1A:490B` CALL
- `1A:4942` CALL
- `1A:495D` CALL
- `1A:496C` CALL
- `1A:49E2` CALL
- `1A:49FE` CALL
- `1A:4B43` CALL
- `1A:4B61` CALL
- `1A:4B95` CALL
- `1A:4BC9` CALL
- `1A:4BFD` CALL
- `1A:4C0D` CALL
- `1A:4C79` CALL
- `1A:4C98` CALL
- `1A:4CBA` CALL
- `1A:4CEA` CALL
- `1A:4D1A` CALL
- `1A:4D70` CALL
- `1A:4D80` CALL
- `1A:4D9E` CALL
- `1A:4DA4` CALL
- `1A:4DAA` CALL
- `1A:4FC7` CALL
- `1A:501E` CALL
- `1A:503B` CALL
- `1A:5057` CALL
- `1A:53B9` CALL
- ◆ `1A:550D` CALL
- ◆ `1A:5520` CALL
- ◆ `1A:5533` CALL
- `1A:5E8E` CALL
- ◆ `1A:64AE` CALL
- ◆ `1A:660F` CALL
- ◆ `1A:6622` CALL
- ◆ `1A:6772` CALL
- ◆ `1A:67A6` CALL
- ◆ `1A:682F` CALL
- ◆ `1A:6846` CALL
- ◆ `1A:686F` CALL
- ◆ `1A:68DD` CALL
- `1A:69D6` CALL
- `1A:69E6` CALL
- `1A:6A03` CALL
- `1A:6AAD` CALL
- `1A:6B19` CALL
- `1A:6B41` CALL
- `1A:6B6B` CALL
- `1A:6B71` CALL
- `1A:6C2D` CALL
- `1A:6C3C` CALL
- `1A:6C48` CALL
- `1A:6C54` CALL
- `1A:6C60` CALL
- `1A:6C6C` CALL
- `1A:6DDF` CALL
- `1A:6DEE` CALL
- `1A:6E01` CALL
- `1A:6E14` CALL
- `1A:6E8D` CALL
- `1A:6F95` CALL
- `1A:6FC6` CALL
- `1A:7016` CALL
- `1A:702F` CALL
- `1A:703B` CALL
- `1A:704A` CALL
- `1A:7056` CALL
- `1A:7101` CALL
- `1A:7146` CALL
- `1A:7191` CALL
- `1A:71A1` CALL
- `1A:71CE` CALL
- `1A:76E0` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7925` CALL
- `1A:796A` CALL
- `1A:7AB9` CALL
- ◆ `1B:6E13` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E1C` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p000E04"></a>
### `00:0E04` · offset `$00E04`

| Selector and name | Provenance |
|---|---|
| [`$4087 LJRND`](calls/40.md#s4087) | WikiTI, Wilson |

- ◆ `00:0CD5` JP · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0E88` JP · [`$4093 Frac`](calls/40.md#s4093)
- ◆ `00:0F91` JP · [`$4099 FPDiv`](calls/40.md#s4099)
- `02:6D81` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:6EDE` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:7004` CALL · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- ◆ `02:77A0` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:7864` CALL · [`$409C SqRoot`](calls/40.md#s409C)

<a id="p000E46"></a>
### `00:0E46` · offset `$00E46`

| Selector and name | Provenance |
|---|---|
| [`$408A InvOP1SC`](calls/40.md#s408A) | TI, TI SDK, WikiTI, Wilson |

- `02:5B83` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6A40` CALL · [`$4E85 CSub`](calls/4E.md#s4E85)
- `02:6B67` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)

<a id="p000E49"></a>
### `00:0E49` · offset `$00E49`

| Selector and name | Provenance |
|---|---|
| [`$408D InvOP1S`](calls/40.md#s408D) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0C05` CALL
- ◆ `00:0C0E` CALL · [`$4063 InvSub`](calls/40.md#s4063)
- `00:0E46` fallthrough · [`$408A InvOP1SC`](calls/40.md#s408A)
- `02:431E` CALL
- `02:4405` JP
- `02:4435` CALL
- ◆ `02:44A8` JP
- ◆ `02:4739` CALL
- ◆ `02:4BF4` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:5B7E` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:752B` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `02:7791` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- `02:77E2` CALL
- `03:60A5` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6AD3` JP
- ◆ `04:60E1` CALL · [`$484F ZmDecml`](calls/48.md#s484F), [`$4861 ZmTrig`](calls/48.md#s4861), [`$4864 SetXMinMax`](calls/48.md#s4864)
- ◆ `04:756B` CALL · [`$489A Ceiling`](calls/48.md#s489A)
- ◆ `04:7571` JP · [`$489A Ceiling`](calls/48.md#s489A)
- `06:5088` CALL
- `07:6903` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:690C` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:46CA` CALL · [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4A49` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B17` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4D90` JP
- `19:740B` CALL
- `1A:4406` CALL
- ◆ `1A:4449` CALL
- `1A:4D08` CALL
- `1A:4FFC` CALL
- ◆ `1A:6832` CALL
- `1A:7162` CALL

<a id="p000E59"></a>
### `00:0E59` · offset `$00E59`

| Selector and name | Provenance |
|---|---|
| [`$4090 InvOP2S`](calls/40.md#s4090) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0E46` CALL · [`$408A InvOP1SC`](calls/40.md#s408A)
- ◆ `02:6C37` CALL · [`$4EB5 Conj`](calls/4E.md#s4EB5)
- `04:43F6` CALL · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:58DE` CALL
- `04:5946` CALL
- `04:594F` CALL
- `05:6F99` CALL
- `19:4170` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:73C6` CALL
- `19:773C` CALL
- `1A:542C` CALL

<a id="p000E6F"></a>
### `00:0E6F` · offset `$00E6F`

| Selector and name | Provenance |
|---|---|
| [`$4093 Frac`](calls/40.md#s4093) | TI, TI SDK, WikiTI |

- ◆ `00:0C0B` CALL · [`$4060 Trunc`](calls/40.md#s4060)
- ◆ `02:44B0` JP
- `02:5BB0` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6C77` CALL · [`$4EC1 CFrac`](calls/4E.md#s4EC1)
- ◆ `02:6C7D` CALL · [`$4EC1 CFrac`](calls/4E.md#s4EC1)
- ◆ `06:564D` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:5678` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)

<a id="p000EC9"></a>
### `00:0EC9` · offset `$00EC9`

| Selector and name | Provenance |
|---|---|
| [`$4096 FPRecip`](calls/40.md#s4096) | TI, TI SDK, WikiTI |

- `02:42B0` CALL
- ◆ `02:4BDB` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:5AD2` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6BFB` CALL · [`$4EAF ComplexPowerContinuation`](calls/4E.md#s4EAF)
- `02:751E` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `03:5D9A` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `03:5DE9` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `04:5D9A` CALL
- ◆ `04:5E01` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- ◆ `1A:4376` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4860` CALL
- `1A:48B6` CALL
- `1A:48EC` CALL
- `1A:4CC6` CALL
- `1A:4D86` CALL
- ◆ `1A:5513` CALL
- `1A:6AA0` CALL
- `1A:6F8E` CALL
- `1A:7023` CALL
- `1A:7107` CALL

<a id="p000ECD"></a>
### `00:0ECD` · offset `$00ECD`

| Selector and name | Provenance |
|---|---|
| [`$4099 FPDiv`](calls/40.md#s4099) | TI, TI SDK, WikiTI |

- ◆ `00:0EC1` JR
- `00:0ECA` fallthrough · [`$4096 FPRecip`](calls/40.md#s4096)
- ◆ `02:409F` CALL · [`$4621 MAT_EL_DIV`](calls/46.md#s4621)
- `02:4352` CALL
- ◆ `02:46C2` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:4BF1` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:575C` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:57FD` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:580D` JP · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:6958` CALL
- ◆ `02:6B55` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:6BB8` CALL · [`$4EA6 CTenX`](calls/4E.md#s4EA6)
- ◆ `02:6BBE` CALL · [`$4EA6 CTenX`](calls/4E.md#s4EA6)
- ◆ `02:6C5A` CALL · [`$4EBB CDivByReal`](calls/4E.md#s4EBB)
- ◆ `02:6C60` CALL · [`$4EBB CDivByReal`](calls/4E.md#s4EBB)
- ◆ `02:6DEB` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:74BE` JP · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- `02:750F` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:7651` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- `02:77D6` CALL · [`$40EA ATanH`](calls/40.md#s40EA)
- ◆ `03:5B1E` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `03:5CDD` CALL
- `03:5EBB` CALL
- `03:6173` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6ACB` CALL
- `04:4B4F` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:5DE8` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- `04:7133` CALL
- ◆ `04:751E` CALL
- `04:7CD0` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CFF` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:4E33` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:501C` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:689F` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68E8` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68F4` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `18:5B4B` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5B67` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `19:407F` CALL
- ◆ `19:4BCB` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:73E3` CALL
- `19:740E` JP
- ◆ `19:7436` CALL
- ◆ `19:75B2` CALL
- ◆ `19:75BF` CALL
- `19:7728` CALL
- ◆ `1A:430B` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:436D` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:43BE` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4417` JP
- ◆ `1A:442C` CALL
- ◆ `1A:4435` CALL
- `1A:44BB` CALL
- `1A:4542` CALL
- `1A:46A1` CALL
- `1A:4887` CALL
- `1A:4B49` CALL
- `1A:4BA2` CALL
- `1A:4BD4` CALL
- `1A:4C73` CALL
- `1A:4C92` CALL
- `1A:4D77` CALL
- `1A:4D92` CALL
- `1A:4FCD` CALL
- `1A:4FD6` CALL
- `1A:5453` JP
- ◆ `1A:5500` CALL
- `1A:578B` JP
- ◆ `1A:6740` CALL
- ◆ `1A:6788` CALL
- ◆ `1A:67BC` CALL
- ◆ `1A:68C6` CALL
- `1A:6B2D` CALL
- `1A:6B54` CALL
- `1A:6BD8` CALL
- `1A:6F7F` CALL
- `1A:6FBF` CALL
- `1A:7064` CALL
- ◆ `1A:74C5` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:7A02` CALL
- `1A:7A26` CALL

<a id="p000F96"></a>
### `00:0F96` · offset `$00F96`

| Selector and name | Provenance |
|---|---|
| [`$40B1 LJNORND`](calls/40.md#s40B1) | WikiTI, Wilson |

- ◆ `00:0CBD` JP · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0CD8` JP · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0F94` JR · [`$4099 FPDiv`](calls/40.md#s4099)
- ◆ `02:6ED9` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:726F` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:72CC` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:7300` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:76D0` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:76D9` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:7760` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `03:5E32` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)

<a id="p000FAD"></a>
### `00:0FAD` · offset `$00FAD`

| Selector and name | Provenance |
|---|---|
| [`$40A5 Int`](calls/40.md#s40A5) | TI, TI SDK, WikiTI |

- `03:5E85` CALL
- `04:4461` CALL
- `04:467C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:46AA` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:5EA2` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:5ED7` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- `04:7136` CALL

<a id="p000FAF"></a>
### `00:0FAF` · offset `$00FAF`

| Selector and name | Provenance |
|---|---|
| [`$40A8 Round`](calls/40.md#s40A8) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0FAD` fallthrough · [`$40A5 Int`](calls/40.md#s40A5)
- `02:44C1` JP
- `02:557F` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6552` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6559` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:656C` CALL · [`$409F RndGuard`](calls/40.md#s409F)
- ◆ `02:6582` JP · [`$40A2 RnFx`](calls/40.md#s40A2)

<a id="p001086"></a>
### `00:1086` · offset `$01086`

| Selector and name | Provenance |
|---|---|
| [`$4C72 OPSet0DE`](calls/4C.md#s4C72) | Wilson |

- `03:61D0` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `05:5083` CALL
- ◆ `05:6DE3` CALL
- ◆ `07:4F44` CALL
- ◆ `07:509B` CALL · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)

<a id="p001091"></a>
### `00:1091` · offset `$01091`

| Selector and name | Provenance |
|---|---|
| [`$40F9 HLTimes9`](calls/40.md#s40F9) | TI, TI SDK, Wilson |

- ◆ `00:1C09` CALL
- ◆ `00:21A0` CALL · [`$4369 DataSizeA`](calls/43.md#s4369), [`$436C DataSize`](calls/43.md#s436C)
- ◆ `00:221B` CALL · [`$439F DeallocFPS`](calls/43.md#s439F)
- ◆ `00:2229` CALL · [`$43A5 AllocFPS`](calls/43.md#s43A5)
- ◆ `02:4023` CALL · [`$4609 AdrMEle`](calls/46.md#s4609)
- `02:414C` CALL
- ◆ `02:478C` CALL · [`$462D AdrLEle`](calls/46.md#s462D)
- `04:7199` CALL
- `05:5E83` CALL
- ◆ `05:6090` CALL
- ◆ `07:4D8E` CALL · [`$4A23 ConvLcToLr`](calls/4A.md#s4A23)
- ◆ `07:4EF9` CALL
- ◆ `07:4FC7` CALL · [`$4A2F DelListEl`](calls/4A.md#s4A2F)
- ◆ `07:6C17` CALL
- ◆ `18:6042` CALL · [`$4AB6 CMP_STATPTR`](calls/4A.md#s4AB6)
- `18:6D6D` CALL
- `18:6D85` CALL
- `19:732F` CALL
- ◆ `1B:56E2` CALL · [`$4C0F GetDialogNumHL`](calls/4C.md#s4C0F)

<a id="p00109B"></a>
### `00:109B` · offset `$0109B`

| Selector and name | Provenance |
|---|---|
| [`$40FC CkOP1Cplx`](calls/40.md#s40FC) | TI, TI SDK, Wilson |

- ◆ `02:4907` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- ◆ `02:4926` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- `02:49EE` CALL
- `02:5356` CALL
- `02:5425` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5441` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)

<a id="p0010A3"></a>
### `00:10A3` · offset `$010A3`

| Selector and name | Provenance |
|---|---|
| [`$40FF CkOP1Real`](calls/40.md#s40FF) | TI, TI SDK, Wilson |

- ◆ `00:153D` CALL
- ◆ `00:16BF` CALL · [`$4279 EOP1NotReal`](calls/42.md#s4279)
- ◆ `00:181C` CALL
- ◆ `00:1827` CALL
- ◆ `00:18E6` CALL · [`$42CA ErrD_OP1Not_R`](calls/42.md#s42CA)
- `00:19AD` CALL · [`$4C3C ExecuteNewPrgm`](calls/4C.md#s4C3C)
- ◆ `00:1A88` CALL
- ◆ `00:1AC7` CALL
- ◆ `00:1D82` CALL · [`$433F CHKDELA`](calls/43.md#s433F)
- ◆ `00:21E2` CALL · [`$437E PopOP1`](calls/43.md#s437E)
- ◆ `00:228B` CALL · [`$43C9 PushOP1`](calls/43.md#s43C9)
- ◆ `02:4DB8` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:5048` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:558E` CALL
- ◆ `02:59E1` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5BD5` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6004` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6069` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:609C` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:61C0` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6295` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:63C3` CALL
- `02:6422` CALL · [`$467B FourExec`](calls/46.md#s467B)
- `02:643B` CALL
- `02:664F` CALL
- ◆ `02:6663` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:669B` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6710` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6775` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6791` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6824` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:69CA` CALL · [`$4FFC EvaluateNumericalDerivative`](calls/4F.md#s4FFC)
- `03:45F5` CALL
- ◆ `03:6C27` CALL · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- `04:4A95` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4B34` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:566C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5689` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:6E91` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6EB7` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:7C1E` CALL · [`$48BB TanLnF`](calls/48.md#s48BB)
- ◆ `05:5672` CALL
- `05:58DF` CALL
- `05:59BF` CALL
- `05:617D` CALL
- ◆ `06:50E9` CALL · [`$497E FormDisp`](calls/49.md#s497E)
- ◆ `07:5134` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- ◆ `07:5177` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- ◆ `07:6733` CALL
- ◆ `07:73AF` CALL · [`$4F0F SrchVLstUp`](calls/4F.md#s4F0F)
- `07:745C` CALL
- ◆ `07:7507` CALL · [`$4F12 SrchVLstDn`](calls/4F.md#s4F12)
- `18:4EE0` CALL
- `18:4FF4` CALL
- `18:5190` CALL
- `18:51B3` CALL
- `18:5376` JP
- ◆ `18:58DC` CALL · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)
- ◆ `18:5EDF` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:5F4E` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:5F66` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:5FF5` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:6031` CALL
- ◆ `18:60FF` CALL · [`$4ABF StoAns`](calls/4A.md#s4ABF)
- ◆ `18:617E` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:61A9` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:61C1` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:6315` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:638D` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:6438` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:656C` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:66AD` CALL · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- ◆ `18:6D4F` CALL
- ◆ `18:6F1F` CALL
- `18:7109` CALL
- `18:7559` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:77BA` CALL
- `18:7D1B` CALL
- ◆ `19:403D` CALL · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:46FC` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:516D` CALL
- `19:5191` CALL
- `19:5D9D` CALL
- `19:5DB6` CALL
- `19:6046` CALL · [`$45DF MenCatRet`](calls/45.md#s45DF)
- `19:6AD1` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- ◆ `1A:6315` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:639A` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:63AF` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:63D6` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:63E4` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:63F2` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1C:47B6` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:47C4` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:4B3A` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4B8B` CALL
- `1C:4B9E` CALL
- `1C:4BB4` CALL
- ◆ `1C:4CF6` CALL
- `1C:4D87` CALL
- `1C:4DC0` CALL
- `1C:4E01` CALL
- `1C:54A0` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5CF7` CALL
- ◆ `1C:6483` CALL · [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1C:6B3A` CALL
- `1C:6B55` CALL

<a id="p0010B4"></a>
### `00:10B4` · offset `$010B4`

| Selector and name | Provenance |
|---|---|
| [`$4105 COP1Set0`](calls/41.md#s4105) | TI, TI SDK, Wilson |

- ◆ `02:6C20` JP · [`$4EAC CXrootY`](calls/4E.md#s4EAC), [`$4EB2 CYtoX`](calls/4E.md#s4EB2)
- `18:5BB6` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p0010D7"></a>
### `00:10D7` · offset `$010D7`

| Selector and name | Provenance |
|---|---|
| [`$4108 CpOP4OP3`](calls/41.md#s4108) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0010DF"></a>
### `00:10DF` · offset `$010DF`

| Selector and name | Provenance |
|---|---|
| [`$410B Mov9OP2Cp`](calls/41.md#s410B) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $410B, including easydata.8xk at `15:4C91` (1×).

- `02:65D3` CALL
- `02:67E0` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `04:53D0` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57F9` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:585B` CALL
- `04:5B2C` CALL
- ◆ `04:6041` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:713C` CALL
- `05:5F76` CALL
- `05:60C5` CALL
- `19:4CD4` CALL

<a id="p0010E4"></a>
### `00:10E4` · offset `$010E4`

| Selector and name | Provenance |
|---|---|
| [`$410E AbsO1O2Cp`](calls/41.md#s410E) | TI, TI SDK, Wilson |

- `02:41BE` CALL
- ◆ `02:41E6` CALL
- ◆ `02:4BD0` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4C04` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4C0F` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `06:4E7D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EAD` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FFB` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:67E3` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6865` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6953` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:695E` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:697E` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:4956` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:49C2` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4ADB` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B43` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B64` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C33` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C7F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CE9` CALL
- ◆ `19:4E0A` CALL

<a id="p0010EA"></a>
### `00:10EA` · offset `$010EA`

| Selector and name | Provenance |
|---|---|
| [`$4111 CpOP1OP2`](calls/41.md#s4111) | TI, TI SDK |

**[Application callers](applications.md#sitelist)** 1 site for $4111, including easydata.8xk at `15:4C79` (1×).

- ◆ `00:0BD2` JP
- ◆ `00:10DD` JR · [`$4108 CpOP4OP3`](calls/41.md#s4108)
- ◆ `00:10E2` JR · [`$410B Mov9OP2Cp`](calls/41.md#s410B)
- `00:10E7` fallthrough · [`$410E AbsO1O2Cp`](calls/41.md#s410E)
- ◆ `02:4628` CALL
- ◆ `02:4692` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:4938` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- ◆ `02:493F` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- `02:4D73` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E74` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4F61` CALL
- `02:53C4` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:548A` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:54DC` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:65FE` CALL
- `02:67D4` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:685A` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6866` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7B58` CALL
- `02:7BE5` CALL
- `02:7BF1` CALL
- `03:5E9D` CALL
- `03:5EC9` CALL
- `03:5EF2` CALL
- `03:5F95` CALL
- `03:5FB4` CALL
- `03:5FD3` CALL
- `03:5FF7` CALL
- `03:6131` CALL
- `03:6188` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6191` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:61E9` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:61F1` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6271` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `03:6A70` CALL · [`$47CB HEAP_SORT`](calls/47.md#s47CB)
- ◆ `03:6A89` CALL · [`$47CB HEAP_SORT`](calls/47.md#s47CB)
- ◆ `04:436F` CALL
- ◆ `04:437D` CALL
- `04:53FF` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5B25` CALL
- `04:6F2F` CALL
- `04:727C` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- `04:7284` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `04:72A8` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- `04:72B3` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `04:7536` CALL
- ◆ `04:7564` CALL
- ◆ `04:7585` CALL
- `04:75AF` CALL
- `04:75BB` CALL
- ◆ `04:7E68` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `06:4DAF` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4DBA` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E71` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E89` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EC9` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EDD` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EF8` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F03` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F0E` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F19` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F24` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5032` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5043` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:50E2` JP
- ◆ `07:6C38` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:7179` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:71F7` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:57FD` CALL
- `18:5814` CALL
- `18:6292` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `19:4027` CALL · [`$4B79 Random`](calls/4B.md#s4B79)
- `19:4173` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:46D3` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4710` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4731` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4849` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4865` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:487B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48B5` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48DE` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:491B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4943` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49A0` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4A91` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BA7` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DC3` CALL
- ◆ `19:4DCD` CALL
- ◆ `19:4DFB` CALL
- ◆ `19:73C9` CALL
- ◆ `19:749E` JP
- `19:773F` CALL
- ◆ `1A:42E6` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:42F2` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4301` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4322` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:446A` CALL
- `1A:449D` CALL
- `1A:44A8` CALL
- `1A:44D9` CALL
- `1A:456F` CALL
- `1A:4607` CALL
- `1A:46E1` CALL
- `1A:46EC` CALL
- `1A:46FE` CALL
- ◆ `1A:4856` CALL
- `1A:4878` CALL
- `1A:49BD` CALL
- `1A:4AE2` CALL
- `1A:4B0A` CALL
- `1A:4B3A` CALL
- `1A:4C58` CALL
- `1A:4FAC` CALL
- `1A:4FEC` CALL
- `1A:5EA5` CALL
- `1A:5ED9` CALL
- `1A:6912` CALL
- `1A:6E1E` CALL
- `1A:6F1A` CALL
- `1A:6F26` CALL
- ◆ `1A:74B7` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:75B2` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:75EF` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7600` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:762D` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7668` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7685` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76FB` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:771F` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7777` CALL
- ◆ `1A:77DA` CALL
- `1A:781F` CALL
- ◆ `1A:7838` CALL
- `1A:792B` CALL
- `1A:7970` CALL
- `1A:7AA5` JP
- `1A:7AC7` CALL
- ◆ `1B:56F3` CALL · [`$4C12 CheckInclusiveBounds`](calls/4C.md#s4C12)
- ◆ `1B:56FF` CALL · [`$4C12 CheckInclusiveBounds`](calls/4C.md#s4C12)

<a id="p001140"></a>
### `00:1140` · offset `$01140`

| Selector and name | Provenance |
|---|---|
| [`$4114 OP3ToOP4`](calls/41.md#s4114) | TI, TI SDK, Wilson |

- `00:21DA` CALL · [`$437B PopOP3`](calls/43.md#s437B)
- `1A:6F1D` CALL

<a id="p001149"></a>
### `00:1149` · offset `$01149`

| Selector and name | Provenance |
|---|---|
| [`$4117 OP1ToOP4`](calls/41.md#s4117) | TI, TI SDK, Wilson |

- ◆ `00:1C39` CALL · [`$4306 CREATEPVAR3`](calls/43.md#s4306)
- ◆ `00:1C74` CALL · [`$4309 CREATEVAR3`](calls/43.md#s4309)
- ◆ `02:492C` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- ◆ `02:4B7C` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4FA9` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:5804` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:58FA` CALL
- `02:592F` CALL
- `02:5962` CALL
- ◆ `02:69F4` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6B4B` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:6BD7` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)
- ◆ `02:6C98` CALL
- ◆ `02:6DCE` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- `02:7521` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `02:75B3` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- `02:77DF` CALL
- `03:6E6D` CALL
- `03:6E7C` CALL
- `04:466D` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:4C13` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:57BA` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:583E` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:58F9` CALL
- `04:590E` CALL
- `04:5B22` CALL
- ◆ `04:5D94` CALL
- ◆ `04:5DA3` CALL
- ◆ `04:5DB3` CALL
- ◆ `04:5EBF` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- `04:600A` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:6069` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:6E0F` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F1B` CALL
- ◆ `04:752D` CALL
- ◆ `04:755E` CALL
- ◆ `05:5C7C` CALL
- ◆ `05:5C92` CALL
- ◆ `06:4E2A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E59` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FB3` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:5650` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:567B` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `07:5334` CALL · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)
- ◆ `07:559E` CALL · [`$5041 DeleteTempPrograms`](calls/50.md#s5041)
- ◆ `07:67E0` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6A04` CALL
- ◆ `07:6C85` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `18:57E5` CALL
- ◆ `18:5EC0` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:6178` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:6B26` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:7103` CALL
- ◆ `19:4088` CALL
- ◆ `19:4AD5` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C2A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CBC` CALL
- ◆ `19:5124` CALL
- `19:514B` CALL
- `19:6B50` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6B5D` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6B80` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6B89` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- ◆ `1A:430E` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4335` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:43B5` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43F8` CALL
- `1A:483D` CALL
- ◆ `1A:485D` CALL
- `1A:48D0` CALL
- `1A:4952` CALL
- `1A:4CAD` CALL
- `1A:4CF7` CALL
- `1A:4D53` CALL
- `1A:63EA` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:65C3` CALL
- ◆ `1A:66BB` CALL
- ◆ `1A:679B` CALL
- `1A:6A97` CALL
- `1A:6BA4` CALL
- `1A:6C3F` CALL
- `1A:6C63` CALL
- `1A:6DE2` CALL
- `1A:6DF5` CALL
- `1A:6E08` CALL
- `1A:6E4F` CALL
- `1A:6F0B` CALL
- `1A:7059` CALL
- `1A:775E` CALL
- ◆ `1B:6E2A` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E8F` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1C:465B` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:47DB` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:482F` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- ◆ `1C:4956` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:4982` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:49C6` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4DB6` CALL
- `1C:5533` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1D:646B` CALL

<a id="p001152"></a>
### `00:1152` · offset `$01152`

| Selector and name | Provenance |
|---|---|
| [`$411A OP2ToOP4`](calls/41.md#s411A) | TI, TI SDK, Wilson |

- ◆ `00:0BCF` CALL
- ◆ `02:4F8B` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:6B19` CALL · [`$4E9A SquaredMagnitude`](calls/4E.md#s4E9A)
- ◆ `02:6BB0` CALL · [`$4EA6 CTenX`](calls/4E.md#s4EA6)
- ◆ `02:6C3C` CALL · [`$4EB8 CMltByReal`](calls/4E.md#s4EB8)
- ◆ `02:6C54` CALL · [`$4EBB CDivByReal`](calls/4E.md#s4EBB)
- ◆ `02:6C85` CALL · [`$4EC4 CIntgr`](calls/4E.md#s4EC4)
- `03:6498` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64A1` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:6C7F` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:728F` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `04:751B` CALL
- `1A:47DD` CALL

<a id="p00115B"></a>
### `00:115B` · offset `$0115B`

| Selector and name | Provenance |
|---|---|
| [`$411D OP4ToOP2`](calls/41.md#s411D) | TI, TI SDK, Wilson |

- ◆ `02:4B90` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4BAF` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4F9D` JP · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:4FB2` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:6A88` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E), [`$4EA9 CEtoX`](calls/4E.md#s4EA9)
- ◆ `02:6B25` CALL · [`$4E9A SquaredMagnitude`](calls/4E.md#s4E9A)
- ◆ `02:6B58` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:75D8` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- `02:77EE` JP
- `03:623C` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6E79` CALL
- `03:6E88` CALL
- ◆ `03:7022` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- `04:4682` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:590B` CALL
- `04:591F` CALL
- ◆ `04:5D9D` CALL
- ◆ `04:5DB0` CALL
- `04:6078` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:71E3` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- ◆ `04:7527` CALL
- ◆ `06:4E36` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E6E` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FC5` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `18:57F7` CALL
- ◆ `19:4B5B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C30` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CF2` CALL
- ◆ `1A:432F` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:43C1` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4409` CALL
- `1A:47F0` CALL
- `1A:4846` CALL
- `1A:4960` CALL
- `1A:4D05` CALL
- `1A:4D5F` CALL
- `1A:5788` CALL
- ◆ `1A:66C8` CALL
- ◆ `1A:67A9` CALL
- `1A:69D3` CALL
- `1A:6AAA` CALL
- `1A:6BA0` CALL
- `1A:6C4B` CALL
- `1A:6C6F` CALL
- `1A:6DF1` CALL
- `1A:6E04` CALL
- `1A:6E17` CALL
- `1A:6E58` CALL
- `1A:6F17` CALL
- `1A:7067` CALL
- `1A:7774` CALL

<a id="p001164"></a>
### `00:1164` · offset `$01164`

| Selector and name | Provenance |
|---|---|
| [`$4120 OP3ToOP2`](calls/41.md#s4120) | TI, TI SDK |

- ◆ `00:10DA` CALL · [`$4108 CpOP4OP3`](calls/41.md#s4108)
- ◆ `02:41E3` CALL
- `02:5717` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6A4D` CALL · [`$4E88 CAdd`](calls/4E.md#s4E88)
- ◆ `02:6AB4` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6C3F` CALL · [`$4EB8 CMltByReal`](calls/4E.md#s4EB8)
- ◆ `02:6C57` CALL · [`$4EBB CDivByReal`](calls/4E.md#s4EBB)
- ◆ `02:7836` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `04:53FC` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:7C30` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:4F89` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FAD` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `19:417D` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:4696` CALL · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- ◆ `19:4DC7` CALL
- ◆ `19:4DF5` CALL
- `1A:48E6` CALL
- `1A:49DF` CALL
- `1A:4D69` CALL
- `1A:5450` CALL
- `1A:6B68` CALL
- `1A:6F20` CALL
- ◆ `1A:789D` CALL
- ◆ `1B:56FC` CALL · [`$4C12 CheckInclusiveBounds`](calls/4C.md#s4C12)

<a id="p00116C"></a>
### `00:116C` · offset `$0116C`

| Selector and name | Provenance |
|---|---|
| [`$4123 OP1ToOP3`](calls/41.md#s4123) | TI, TI SDK, Wilson |

- ◆ `00:0BCC` CALL
- `02:41B8` CALL
- ◆ `02:41CF` CALL
- `02:41F3` CALL
- ◆ `02:4625` CALL
- `02:4D5E` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:55B9` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5833` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5E0B` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6385` CALL · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- `02:689E` CALL
- ◆ `02:6A46` CALL · [`$4E88 CAdd`](calls/4E.md#s4E88)
- ◆ `02:6ADE` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6C04` CALL · [`$4EB2 CYtoX`](calls/4E.md#s4EB2)
- ◆ `02:6DE0` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:75B0` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:7617` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:765F` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:76D3` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:782D` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `03:5E97` CALL
- `03:5EC3` CALL
- `03:5EEC` CALL
- `03:5F89` CALL
- `03:5FA4` CALL
- `03:5FC3` CALL
- `03:5FEB` CALL
- `03:64E8` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6566` CALL
- `04:53F0` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:579B` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:583B` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:5BCE` CALL · [`$481F YPIXSET`](calls/48.md#s481F)
- ◆ `04:5C22` CALL · [`$4822 XPIXSET`](calls/48.md#s4822)
- `04:6E0C` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F27` CALL
- `05:56BA` CALL
- `05:5F70` CALL
- `05:60BF` CALL
- ◆ `06:4F7D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FA1` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:5131` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- ◆ `07:66FA` CALL · [`$50B9 Arc_Unarc2`](calls/50.md#s50B9)
- `07:68D1` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:690F` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6A97` CALL
- ◆ `07:6C8B` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `07:6E60` CALL
- `18:51D2` CALL
- ◆ `18:588C` CALL · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- ◆ `19:414A` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:4162` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- `19:4862` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DBD` CALL
- ◆ `19:4DEC` CALL
- `19:6B4D` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6B5A` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6B7D` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6B86` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6C5B` CALL
- `1A:4614` CALL
- `1A:4646` CALL
- `1A:46CF` CALL
- `1A:47FD` CALL
- `1A:48D9` CALL
- `1A:49D6` CALL
- `1A:4B53` CALL
- `1A:4C49` CALL
- `1A:4D5C` CALL
- `1A:6B07` CALL
- `1A:6F14` CALL
- `1A:6FA9` CALL
- `1A:75F7` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:78A1` CALL
- `1A:79F1` CALL
- `1C:6CDA` CALL
- ◆ `1D:6118` CALL · [`$4C48 FindAppUp`](calls/4C.md#s4C48), [`$4C4B FindAppDn`](calls/4C.md#s4C4B)

<a id="p001174"></a>
### `00:1174` · offset `$01174`

| Selector and name | Provenance |
|---|---|
| [`$4126 OP5ToOP2`](calls/41.md#s4126) | TI, TI SDK, Wilson |

- `02:40D2` CALL
- `02:4195` CALL
- `02:4293` CALL
- ◆ `02:492F` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- ◆ `02:6A28` JP · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6B35` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- `02:753B` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `02:75C8` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:783F` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `03:5B1B` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `03:6F5F` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `04:5DA6` CALL
- `04:75B5` CALL
- `04:7D2E` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:4FB9` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FF8` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:50DF` CALL
- `07:68F7` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:695B` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:697B` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:699C` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:408B` CALL
- ◆ `19:40AE` CALL
- ◆ `19:4B61` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BA4` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1A:44A5` CALL
- `1A:46E9` CALL
- `1A:486E` CALL
- `1A:488A` CALL
- `1A:48F2` CALL
- `1A:4D6D` CALL
- `1A:4FCA` CALL
- `1A:4FD3` CALL
- ◆ `1A:6829` CALL
- ◆ `1A:6843` CALL
- ◆ `1A:68E0` CALL
- `1A:6B0A` CALL
- `1A:6B33` CALL
- ◆ `1A:7488` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:74EB` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:766D` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7682` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:777C` CALL
- ◆ `1A:783D` CALL
- `1A:7A6C` CALL
- `1A:7A87` CALL

<a id="p00117C"></a>
### `00:117C` · offset `$0117C`

| Selector and name | Provenance |
|---|---|
| [`$4129 OP5ToOP6`](calls/41.md#s4129) | TI, TI SDK, Wilson |

- `00:21CA` CALL · [`$4378 PopOP5`](calls/43.md#s4378)

<a id="p001184"></a>
### `00:1184` · offset `$01184`

| Selector and name | Provenance |
|---|---|
| [`$412C OP5ToOP4`](calls/41.md#s412C) | TI, TI SDK, Wilson |

- `1A:699F` CALL

<a id="p00118C"></a>
### `00:118C` · offset `$0118C`

| Selector and name | Provenance |
|---|---|
| [`$412F OP1ToOP2`](calls/41.md#s412F) | TI, TI SDK, Wilson |

- ◆ `00:0008` JP
- `00:0C0A` RST `00:0008` · [`$4060 Trunc`](calls/40.md#s4060)
- `00:0C13` RST `00:0008` · [`$4066 Times2`](calls/40.md#s4066)
- `00:0D1B` RST `00:0008` · [`$4081 FPSquare`](calls/40.md#s4081)
- `00:0EC9` RST `00:0008` · [`$4096 FPRecip`](calls/40.md#s4096)
- `00:185E` RST `00:0008`
- `00:21E8` RST `00:0008` · [`$437E PopOP1`](calls/43.md#s437E)
- `02:419E` RST `00:0008`
- `02:43F1` RST `00:0008`
- `02:447D` RST `00:0008`
- `02:4614` RST `00:0008`
- `02:472A` RST `00:0008`
- `02:473C` RST `00:0008`
- `02:4B7F` RST `00:0008` · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4DAE` RST `00:0008` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4FC7` RST `00:0008` · [`$40F6 RToP`](calls/40.md#s40F6)
- `02:5053` RST `00:0008` · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:542A` RST `00:0008` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:54CD` RST `00:0008` · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:55A0` RST `00:0008`
- `02:5E33` RST `00:0008` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5FAC` RST `00:0008` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:638E` RST `00:0008` · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- `02:65E8` RST `00:0008`
- `02:67CD` RST `00:0008` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6954` RST `00:0008`
- `02:6A06` RST `00:0008` · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- `02:6A6E` RST `00:0008` · [`$4E8E CMult`](calls/4E.md#s4E8E)
- `02:6B48` RST `00:0008` · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- `02:6B51` RST `00:0008` · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- `02:6B89` RST `00:0008` · [`$4EA0 CLN`](calls/4E.md#s4EA0), [`$4EA3 CLog`](calls/4E.md#s4EA3)
- `02:6BC1` RST `00:0008` · [`$4EA6 CTenX`](calls/4E.md#s4EA6)
- `02:6C4E` RST `00:0008` · [`$4EB8 CMltByReal`](calls/4E.md#s4EB8), [`$4EBB CDivByReal`](calls/4E.md#s4EBB)
- `02:6C71` RST `00:0008` · [`$4EBE CTrunc`](calls/4E.md#s4EBE)
- `02:6C91` RST `00:0008` · [`$4EC4 CIntgr`](calls/4E.md#s4EC4)
- `02:6D84` RST `00:0008` · [`$409C SqRoot`](calls/40.md#s409C)
- `02:6DE7` RST `00:0008` · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- `02:6F6C` RST `00:0008` · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- `02:750B` RST `00:0008` · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:7512` RST `00:0008` · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:7542` RST `00:0008` · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:75DD` RST `00:0008` · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- `02:76DC` RST `00:0008` · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- `02:7816` RST `00:0008` · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `02:7B99` RST `00:0008`
- `03:5DEC` RST `00:0008` · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:5E0F` RST `00:0008` · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:6491` RST `00:0008` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64C6` RST `00:0008` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6ADA` RST `00:0008`
- `04:437A` RST `00:0008`
- `04:4404` RST `00:0008` · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:49C1` RST `00:0008` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4C0F` RST `00:0008` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5797` RST `00:0008` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57BD` RST `00:0008` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5837` RST `00:0008` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5A49` RST `00:0008`
- `04:5B12` RST `00:0008`
- `04:6AA3` RST `00:0008` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B46` RST `00:0008` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6BFE` RST `00:0008` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6E17` RST `00:0008` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F2A` RST `00:0008`
- `04:6F67` RST `00:0008`
- `04:71A7` RST `00:0008` · [`$4897 YRES`](calls/48.md#s4897)
- `04:7533` RST `00:0008`
- `04:7561` RST `00:0008`
- `04:7C14` RST `00:0008` · [`$48BB TanLnF`](calls/48.md#s48BB)
- `04:7C23` RST `00:0008` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CA6` RST `00:0008` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D18` RST `00:0008` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7E20` RST `00:0008` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7E4B` RST `00:0008` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F61` RST `00:0008` · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `05:5F45` CALL
- `06:5066` RST `00:0008`
- `06:564C` RST `00:0008` · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `06:5677` RST `00:0008` · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `07:689B` RST `00:0008` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68CA` RST `00:0008` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68E4` RST `00:0008` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:69F9` RST `00:0008`
- `07:6AA9` RST `00:0008`
- ◆ `07:6BAB` CALL
- `07:6C28` RST `00:0008` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:71D1` RST `00:0008` · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:5895` RST `00:0008` · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- `18:7571` RST `00:0008` · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `19:415B` RST `00:0008` · [`$4B85 Factorial`](calls/4B.md#s4B85)
- `19:46C9` RST `00:0008` · [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CE5` RST `00:0008`
- `19:73DF` RST `00:0008`
- `19:7407` RST `00:0008`
- `19:7411` RST `00:0008`
- `19:7432` RST `00:0008`
- `19:75AE` RST `00:0008`
- `19:7723` RST `00:0008`
- `1A:4413` RST `00:0008`
- `1A:4473` RST `00:0008`
- `1A:4538` RST `00:0008`
- `1A:462D` RST `00:0008`
- `1A:4697` RST `00:0008`
- `1A:4706` RST `00:0008`
- `1A:4874` RST `00:0008`
- `1A:4883` RST `00:0008`
- `1A:4893` RST `00:0008`
- `1A:4907` RST `00:0008`
- `1A:4B5D` RST `00:0008`
- `1A:4BD0` RST `00:0008`
- `1A:4D73` RST `00:0008`
- `1A:4FA2` RST `00:0008`
- `1A:503E` RST `00:0008`
- `1A:5507` RST `00:0008`
- `1A:645F` RST `00:0008` · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:64A7` RST `00:0008`
- `1A:66BE` RST `00:0008`
- `1A:6736` RST `00:0008`
- `1A:6784` RST `00:0008`
- `1A:67F6` RST `00:0008`
- `1A:6864` RST `00:0008`
- `1A:6872` RST `00:0008`
- `1A:6AA3` RST `00:0008`
- `1A:6FB3` RST `00:0008`
- `1A:6FBB` RST `00:0008`
- `1A:7035` RST `00:0008`
- `1A:731F` RST `00:0008`
- `1A:732E` RST `00:0008`
- `1A:74C1` RST `00:0008` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:75AE` RST `00:0008` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7664` RST `00:0008` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76B7` RST `00:0008` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76F4` RST `00:0008` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7786` RST `00:0008`
- `1A:77A7` RST `00:0008`
- `1A:77E7` RST `00:0008`
- `1A:781B` RST `00:0008`
- `1A:7834` RST `00:0008`
- `1A:79FE` RST `00:0008`
- `1A:7AA0` RST `00:0008`
- `1A:7AC3` RST `00:0008`
- ◆ `1B:5851` CALL
- `1B:6E35` RST `00:0008` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E4E` RST `00:0008` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E9C` RST `00:0008` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6EC8` RST `00:0008` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p001194"></a>
### `00:1194` · offset `$01194`

| Selector and name | Provenance |
|---|---|
| [`$4132 OP6ToOP2`](calls/41.md#s4132) | TI, TI SDK, Wilson |

- ◆ `02:4BE6` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4C09` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4C17` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4F8E` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:4F97` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:4FB9` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- `02:53C1` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6A22` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `03:5CD8` CALL
- ◆ `03:5E2C` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `06:4FEF` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5019` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:50D9` CALL
- `18:5B4E` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5B6A` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `19:4B95` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BC2` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:42CD` CALL
- ◆ `1A:4356` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4894` CALL
- `1A:4FC4` CALL
- `1A:69E3` CALL
- `1A:6A00` CALL
- `1A:6B1C` CALL
- `1A:6FC3` CALL

<a id="p00119C"></a>
### `00:119C` · offset `$0119C`

| Selector and name | Provenance |
|---|---|
| [`$4135 OP6ToOP1`](calls/41.md#s4135) | TI, TI SDK, Wilson |

- ◆ `02:4B8D` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4FC8` JP · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:69F7` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6A07` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6B52` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:6B8A` CALL · [`$4EA0 CLN`](calls/4E.md#s4EA0), [`$4EA3 CLog`](calls/4E.md#s4EA3)
- ◆ `02:6BDA` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)
- ◆ `04:48A8` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$4BB8 TEXT`](calls/4B.md#s4BB8)
- ◆ `04:5F0B` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- `04:7CDA` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D22` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:4FC2` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `18:63DC` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:65F8` CALL
- ◆ `19:4071` JP · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:46F9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B58` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1A:4569` CALL
- `1A:4875` CALL
- `1A:4908` CALL
- `1A:4D23` CALL
- `1A:4D74` CALL
- `1A:4D8C` CALL
- `1A:4FB1` CALL
- `1A:5EB6` CALL
- `1A:6A0D` CALL
- `1A:6B2A` CALL
- `1A:773D` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1C:47B3` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)

<a id="p0011A1"></a>
### `00:11A1` · offset `$011A1`

| Selector and name | Provenance |
|---|---|
| [`$4138 OP4ToOP1`](calls/41.md#s4138) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4138, including easydata.8xk at `14:60D6` (1×).

- ◆ `00:0BDB` JP · [`$4054 Min`](calls/40.md#s4054)
- ◆ `00:0BE1` JP · [`$4057 Max`](calls/40.md#s4057)
- ◆ `00:10D7` CALL · [`$4108 CpOP4OP3`](calls/41.md#s4108)
- `02:56AB` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5D63` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5E63` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:62C8` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- ◆ `02:6A1F` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6BC2` CALL · [`$4EA6 CTenX`](calls/4E.md#s4EA6)
- ◆ `02:6C4F` CALL · [`$4EB8 CMltByReal`](calls/4E.md#s4EB8), [`$4EBB CDivByReal`](calls/4E.md#s4EBB)
- ◆ `02:6C92` CALL · [`$4EC4 CIntgr`](calls/4E.md#s4EC4)
- ◆ `02:6E18` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- `02:7543` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `02:75DE` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `03:6B21` CALL · [`$47CE StoGDB2`](calls/47.md#s47CE)
- ◆ `03:6F53` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `04:4D06` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5B4A` CALL
- ◆ `04:5EF7` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- `04:6C85` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F36` CALL
- `04:7281` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `04:7299` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- `04:72B0` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `04:753A` CALL
- ◆ `04:7568` JP
- ◆ `05:5C8C` CALL
- ◆ `06:566E` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:5696` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `07:55C2` CALL · [`$5041 DeleteTempPrograms`](calls/50.md#s5041)
- ◆ `07:67E7` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6A10` CALL
- ◆ `18:5D14` CALL · [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8)
- ◆ `18:5F47` JP
- ◆ `18:63E9` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:643B` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:649C` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6674` JP
- `18:66A7` CALL · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `18:6A74` CALL
- `18:6AC0` CALL
- ◆ `18:6C1F` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- ◆ `18:6FB8` JP · [`$4B6A STTMPEQ`](calls/4B.md#s4B6A)
- `18:713A` CALL
- `18:7168` CALL
- `18:7177` CALL
- `18:719C` CALL
- `18:750E` JP
- ◆ `19:40A3` CALL
- `19:4B69` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CDC` CALL
- ◆ `1A:4308` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4414` CALL
- `1A:4563` CALL
- `1A:68FE` CALL
- `1A:69AF` CALL
- `1A:69C3` CALL
- `1A:69E0` CALL
- `1A:6BF2` CALL
- `1A:6F38` JP
- ◆ `1B:6E36` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E9D` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1C:468F` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:4877` JP · [`$5080 DisplayVarInfo`](calls/50.md#s5080)
- `1C:498A` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:49A0` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- ◆ `1C:4A1C` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:61C9` CALL
- `1C:6210` CALL
- `1D:7CFE` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7ECC` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p0011A6"></a>
### `00:11A6` · offset `$011A6`

| Selector and name | Provenance |
|---|---|
| [`$413B OP5ToOP1`](calls/41.md#s413B) | TI, TI SDK, Wilson |

- ◆ `02:4BAC` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4BEE` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4C14` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4FAC` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:4FBF` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:6A10` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:7830` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `03:5ED4` CALL
- `04:5952` CALL
- ◆ `04:5DB6` CALL
- ◆ `04:5ED4` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:5F03` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:60E9` CALL · [`$484F ZmDecml`](calls/48.md#s484F), [`$4861 ZmTrig`](calls/48.md#s4861), [`$4864 SetXMinMax`](calls/48.md#s4864)
- ◆ `04:60F1` JP · [`$484F ZmDecml`](calls/48.md#s484F), [`$4861 ZmTrig`](calls/48.md#s4861), [`$4864 SetXMinMax`](calls/48.md#s4864)
- `04:75BF` CALL
- `04:7D19` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `06:5016` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5979` CALL · [`$4999 FormReal`](calls/49.md#s4999)
- ◆ `06:5AC2` CALL · [`$4999 FormReal`](calls/49.md#s4999)
- `18:57FA` CALL
- ◆ `19:4BBF` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CE6` CALL
- `19:4CEF` CALL
- `1A:4474` CALL
- `1A:4487` CALL
- `1A:4546` CALL
- `1A:459E` CALL
- `1A:4625` CALL
- `1A:46D2` CALL
- `1A:46F8` CALL
- ◆ `1A:66BF` CALL
- `1A:69B9` CALL
- `1A:69D0` CALL
- `1A:69F0` CALL
- `1A:69FD` CALL
- `1A:6F23` CALL
- `1A:6F45` CALL
- ◆ `1A:74C2` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:7665` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7815` CALL
- ◆ `1A:782E` CALL
- `1A:791F` CALL
- `1A:7930` CALL
- `1A:7964` CALL
- `1A:7975` CALL
- `1A:7AAF` CALL
- ◆ `1C:4871` CALL · [`$5080 DisplayVarInfo`](calls/50.md#s5080)

<a id="p0011AB"></a>
### `00:11AB` · offset `$011AB`

| Selector and name | Provenance |
|---|---|
| [`$413E OP3ToOP1`](calls/41.md#s413E) | TI, TI SDK, Wilson |

- ◆ `00:0BD8` JP · [`$4054 Min`](calls/40.md#s4054)
- ◆ `00:0BE4` JP · [`$4057 Max`](calls/40.md#s4057)
- ◆ `00:0F8A` CALL · [`$4099 FPDiv`](calls/40.md#s4099)
- `02:41C2` CALL
- `02:439E` CALL
- `02:454F` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:468F` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- `02:4D9F` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:5054` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:53FD` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5578` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:55CA` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:583C` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:58FE` CALL
- ◆ `02:5942` CALL · [`$4669 SET2MVLPTRS`](calls/46.md#s4669)
- ◆ `02:6321` CALL
- `02:68A6` CALL
- ◆ `02:690A` CALL
- ◆ `02:691D` CALL
- ◆ `02:693E` CALL
- ◆ `02:6973` CALL
- ◆ `02:6ACD` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6C72` CALL · [`$4EBE CTrunc`](calls/4E.md#s4EBE)
- ◆ `02:6D65` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:6DE8` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:75BF` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:7624` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:76DD` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- `03:5EA2` CALL
- `03:5ECE` CALL
- `03:5EF6` CALL
- `03:5F99` CALL
- `03:5FB8` CALL
- `03:5FD7` CALL
- `03:5FFB` CALL
- `03:6230` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:624E` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6324` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:632F` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `04:5BDB` CALL · [`$481F YPIXSET`](calls/48.md#s481F)
- ◆ `04:5C2F` CALL · [`$4822 XPIXSET`](calls/48.md#s4822)
- `04:6F3C` CALL
- `04:71E0` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `05:58E6` CALL
- `05:5F79` CALL
- `05:60C8` CALL
- ◆ `06:4D9C` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:5221` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- ◆ `07:671D` CALL · [`$50B9 Arc_Unarc2`](calls/50.md#s50B9)
- ◆ `07:684D` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68E5` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6915` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6C00` CALL
- `07:6EA0` CALL
- ◆ `07:6EB2` CALL
- `07:7222` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- ◆ `18:5A71` CALL
- ◆ `19:4153` JP · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:415C` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:46B2` CALL · [`$4B94 ITSOLVERB`](calls/4B.md#s4B94)
- ◆ `19:4DD1` CALL
- `19:6C73` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1A:461E` CALL
- `1A:465A` JP
- `1A:4707` CALL
- `1A:4807` CALL
- `1A:4B5E` CALL
- `1A:6B11` CALL
- `1A:6FBC` CALL
- `1A:7605` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:78DC` CALL
- `1A:79FF` CALL
- `1C:6CE4` CALL
- ◆ `1D:616A` CALL · [`$4C48 FindAppUp`](calls/4C.md#s4C48), [`$4C4B FindAppDn`](calls/4C.md#s4C4B)

<a id="p0011B0"></a>
### `00:11B0` · offset `$011B0`

| Selector and name | Provenance |
|---|---|
| [`$4141 OP6ToOP5`](calls/41.md#s4141) | TI, TI SDK, Wilson |

- `1A:69A2` CALL

<a id="p0011B5"></a>
### `00:11B5` · offset `$011B5`

| Selector and name | Provenance |
|---|---|
| [`$4144 OP4ToOP5`](calls/41.md#s4144) | TI, TI SDK, Wilson |

- ◆ `02:4946` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)

<a id="p0011BD"></a>
### `00:11BD` · offset `$011BD`

| Selector and name | Provenance |
|---|---|
| [`$4147 OP3ToOP5`](calls/41.md#s4147) | TI, TI SDK, Wilson |

- `07:6940` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:694A` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `1A:6F29` CALL

<a id="p0011C5"></a>
### `00:11C5` · offset `$011C5`

| Selector and name | Provenance |
|---|---|
| [`$414A OP2ToOP5`](calls/41.md#s414A) | TI, TI SDK, Wilson |

- ◆ `02:4FA0` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- `02:7524` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `19:4082` CALL
- `1A:46C3` CALL

<a id="p0011CD"></a>
### `00:11CD` · offset `$011CD`

| Selector and name | Provenance |
|---|---|
| [`$414D OP2ToOP6`](calls/41.md#s414D) | TI, TI SDK, Wilson |

- ◆ `02:69E8` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6B2F` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:6B72` CALL · [`$4EA0 CLN`](calls/4E.md#s4EA0)
- ◆ `02:6B8F` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)
- ◆ `02:6BC5` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)
- ◆ `03:5D77` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)

<a id="p0011D5"></a>
### `00:11D5` · offset `$011D5`

| Selector and name | Provenance |
|---|---|
| [`$4150 OP1ToOP6`](calls/41.md#s4150) | TI, TI SDK, Wilson |

- ◆ `02:4B65` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4F82` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:4FA3` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:4FBC` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- `02:53B8` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:580A` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:6438` CALL
- `02:681E` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6A0D` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- `02:7BBE` CALL
- ◆ `03:5B21` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `03:5DDF` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:6515` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `04:5EB7` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- `04:7CD3` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:4D7D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F8F` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FE3` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6831` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `18:5B3A` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5B57` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `19:4043` CALL · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:466F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E)
- ◆ `19:4687` CALL · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- ◆ `19:4AF7` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:4346` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:437C` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:453C` CALL
- `1A:4866` CALL
- `1A:4898` CALL
- `1A:48BA` CALL
- `1A:490E` CALL
- `1A:4D1D` CALL
- `1A:4D29` CALL
- `1A:4D7A` CALL
- `1A:4DAD` JP
- `1A:4F8E` CALL
- `1A:5E96` CALL
- `1A:5EC7` CALL
- ◆ `1A:63BE` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6970` CALL
- `1A:69A5` CALL
- `1A:6AEB` CALL
- `1A:6B20` CALL
- `1A:6FB0` CALL
- ◆ `1C:4EF2` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)

<a id="p0011DD"></a>
### `00:11DD` · offset `$011DD`

| Selector and name | Provenance |
|---|---|
| [`$4153 OP1ToOP5`](calls/41.md#s4153) | TI, TI SDK, Wilson |

- `02:40C6` CALL
- `02:4175` CALL
- `02:427A` CALL
- ◆ `02:490D` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- ◆ `02:4B55` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:57FA` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:637C` CALL · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- ◆ `02:69EB` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6A1C` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6B2C` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:75BC` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:7821` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `03:5B05` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:5EB2` CALL
- ◆ `03:6F50` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:7016` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- `04:4C06` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4E5A` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:591C` CALL
- ◆ `04:5D7B` CALL · [`$4834 XYCENT`](calls/48.md#s4834)
- ◆ `04:5EE6` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- `04:6075` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- ◆ `04:60DE` CALL · [`$484F ZmDecml`](calls/48.md#s484F), [`$4861 ZmTrig`](calls/48.md#s4861), [`$4864 SetXMinMax`](calls/48.md#s4864)
- `04:75A9` CALL
- `04:7D0C` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D1F` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `05:6E08` CALL
- ◆ `06:4F95` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FBF` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:5908` CALL · [`$4999 FormReal`](calls/49.md#s4999)
- `07:68EB` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `18:57E9` CALL
- ◆ `19:40A0` CALL
- ◆ `19:4B22` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CC5` CALL
- `1A:4535` CALL
- `1A:4863` CALL
- `1A:4890` CALL
- `1A:48A6` CALL
- `1A:48FE` CALL
- `1A:4D63` CALL
- `1A:5024` CALL
- `1A:63A7` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:669B` CALL
- ◆ `1A:66DD` CALL
- ◆ `1A:681B` CALL
- ◆ `1A:6835` CALL
- `1A:695C` CALL
- `1A:6AE8` CALL
- `1A:6B0E` CALL
- `1A:6F0E` CALL
- ◆ `1A:7476` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:7494` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:7854` JP
- ◆ `1C:485B` CALL · [`$5080 DisplayVarInfo`](calls/50.md#s5080)

<a id="p0011E5"></a>
### `00:11E5` · offset `$011E5`

| Selector and name | Provenance |
|---|---|
| [`$4156 OP2ToOP1`](calls/41.md#s4156) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $4156, including easydata.8xk at `15:447B` (1×), easydata.8xk at `15:4C50` (3×).

- ◆ `00:0C43` JP · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0C55` JP · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0CCB` CALL · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0D2A` JP · [`$4084 FPMult`](calls/40.md#s4084)
- `00:1863` JP
- `02:4DB5` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4F85` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- `02:5062` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:556E` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:55BC` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5765` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5866` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5DE4` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5E88` JP
- `02:5FA6` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6210` JP · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:74B5` JP · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:76D6` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `03:5D8A` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `03:5DE2` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:5E60` CALL
- ◆ `03:6A77` CALL · [`$47CB HEAP_SORT`](calls/47.md#s47CB)
- `04:4AAF` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:58FC` CALL
- `04:6053` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- `06:55FA` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `07:68DA` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6BD1` CALL
- ◆ `07:6C54` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:72E4` CALL
- `18:5BAC` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:756B` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:7595` JP · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- ◆ `19:4165` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:4693` CALL · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- `19:486A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:73EF` JP
- ◆ `19:73F3` CALL
- ◆ `19:742C` CALL
- ◆ `19:75A4` CALL
- ◆ `19:75DC` CALL
- `1A:43CA` CALL
- `1A:463E` CALL
- `1A:4767` CALL
- `1A:47E0` CALL
- ◆ `1A:4819` CALL
- `1A:4911` CALL
- `1A:4946` CALL
- `1A:499A` CALL
- `1A:4B65` CALL
- `1A:4FF0` CALL
- `1A:5E9C` CALL
- ◆ `1A:6469` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6B62` CALL
- `1A:6B85` CALL
- ◆ `1A:7335` CALL
- `1A:770A` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7733` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1B:5872` CALL
- ◆ `1C:646F` CALL · [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1D:58A2` CALL

<a id="p0011EB"></a>
### `00:11EB` · offset `$011EB`

| Selector and name | Provenance |
|---|---|
| [`$4159 Mov11B`](calls/41.md#s4159) | WikiTI, Wilson |

- ◆ `00:1146` JP · [`$4114 OP3ToOP4`](calls/41.md#s4114)
- ◆ `00:114F` JP · [`$4117 OP1ToOP4`](calls/41.md#s4117)
- ◆ `00:1158` JP · [`$411A OP2ToOP4`](calls/41.md#s411A)
- ◆ `00:1161` JP · [`$411D OP4ToOP2`](calls/41.md#s411D)
- ◆ `00:116A` JR · [`$4120 OP3ToOP2`](calls/41.md#s4120)
- ◆ `00:1172` JR · [`$4123 OP1ToOP3`](calls/41.md#s4123)
- ◆ `00:117A` JR · [`$4126 OP5ToOP2`](calls/41.md#s4126)
- ◆ `00:1182` JR · [`$4129 OP5ToOP6`](calls/41.md#s4129)
- ◆ `00:118A` JR · [`$412C OP5ToOP4`](calls/41.md#s412C)
- ◆ `00:1192` JR · [`$412F OP1ToOP2`](calls/41.md#s412F)
- ◆ `00:119A` JR · [`$4132 OP6ToOP2`](calls/41.md#s4132)
- ◆ `00:11BB` JR · [`$4141 OP6ToOP5`](calls/41.md#s4141), [`$4144 OP4ToOP5`](calls/41.md#s4144)
- ◆ `00:11C3` JR · [`$4147 OP3ToOP5`](calls/41.md#s4147)
- ◆ `00:11CB` JR · [`$414A OP2ToOP5`](calls/41.md#s414A)
- ◆ `00:11D3` JR · [`$414D OP2ToOP6`](calls/41.md#s414D)
- ◆ `00:11DB` JR · [`$4150 OP1ToOP6`](calls/41.md#s4150)
- ◆ `00:11E3` JR · [`$4153 OP1ToOP5`](calls/41.md#s4153)
- ◆ `00:11E8` fallthrough · [`$4135 OP6ToOP1`](calls/41.md#s4135), [`$4138 OP4ToOP1`](calls/41.md#s4138), [`$413B OP5ToOP1`](calls/41.md#s413B), [`$413E OP3ToOP1`](calls/41.md#s413E), [`$4156 OP2ToOP1`](calls/41.md#s4156), [`$4354 DELVARIO`](calls/43.md#s4354)
- ◆ `00:124A` JR · [`$416E OP2ToOP3`](calls/41.md#s416E), [`$4171 OP4ToOP3`](calls/41.md#s4171), [`$4174 OP5ToOP3`](calls/41.md#s4174)
- ◆ `00:125C` JR · [`$4177 OP4ToOP6`](calls/41.md#s4177)
- `04:7D0F` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)

<a id="p0011ED"></a>
### `00:11ED` · offset `$011ED`

| Selector and name | Provenance |
|---|---|
| [`$415C Mov10B`](calls/41.md#s415C) | TI, TI SDK, Wilson |

- ◆ `00:11EB` fallthrough · [`$4159 Mov11B`](calls/41.md#s4159)
- `07:77EB` CALL
- `1B:5BBB` CALL

<a id="p0011EF"></a>
### `00:11EF` · offset `$011EF`

| Selector and name | Provenance |
|---|---|
| [`$415F Mov9B`](calls/41.md#s415F) | TI, TI SDK, Wilson |
| [`$4162 mov9B2`](calls/41.md#s4162) | Wilson |

**[Application callers](applications.md#sitelist)** 4 sites for $415F, including easydata.8xk at `15:44C7` (1×), easydata.8xk at `15:44D0` (1×), easydata.8xk at `14:6127` (1×).

- ◆ `00:1089` JP · [`$4C72 OPSet0DE`](calls/4C.md#s4C72)
- ◆ `00:11ED` fallthrough · [`$415C Mov10B`](calls/41.md#s415C)
- ◆ `00:1261` JR · [`$417A Mov9ToOP1`](calls/41.md#s417A), [`$4180 Mov9ToOP2`](calls/41.md#s4180), [`$4183 MovFrOP1`](calls/41.md#s4183)
- ◆ `00:21B7` CALL · [`$4375 MOVCPLX`](calls/43.md#s4375)
- ◆ `00:21BC` JP · [`$4375 MOVCPLX`](calls/43.md#s4375)
- ◆ `00:220A` JP · [`$4393 PopReal`](calls/43.md#s4393)
- ◆ `00:225D` CALL · [`$43BD PushReal`](calls/43.md#s43BD), [`$43CF PushMCplx`](calls/43.md#s43CF)
- ◆ `00:22A4` CALL · [`$43CF PushMCplx`](calls/43.md#s43CF)
- ◆ `00:2372` JP · [`$4429 CpyStack`](calls/44.md#s4429)
- ◆ `00:23B4` JP · [`$4450 CpyToStack`](calls/44.md#s4450)
- ◆ `02:4057` JP
- ◆ `02:47E8` CALL · [`$4645 PutToL`](calls/46.md#s4645)
- ◆ `02:47F0` JP · [`$4636 GetLToOP1`](calls/46.md#s4636), [`$463C GETL1TOP2A`](calls/46.md#s463C), [`$4645 PutToL`](calls/46.md#s4645)
- `02:4E8C` JP
- `02:4E8F` CALL
- `02:4E92` JP
- ◆ `02:4E9C` CALL
- `02:684A` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7BA1` CALL
- `02:7BD1` CALL
- `03:4473` CALL · [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `03:448A` CALL · [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `03:4E30` CALL · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:4E36` CALL · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:61A5` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6BAA` CALL · [`$47CE StoGDB2`](calls/47.md#s47CE)
- `03:6D55` CALL · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- `03:6E61` CALL
- `03:6EA5` CALL
- `03:6EBA` CALL
- ◆ `03:6F20` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F2C` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F8B` CALL · [`$47DA Mov18B`](calls/47.md#s47DA)
- ◆ `03:6F8E` JP · [`$47DA Mov18B`](calls/47.md#s47DA)
- ◆ `03:703F` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- ◆ `03:7050` JP · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- ◆ `04:436B` CALL
- `04:580C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5937` CALL
- `04:5A46` CALL
- ◆ `04:5DD5` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- ◆ `04:5FA9` CALL · [`$4852 ZmPrev`](calls/48.md#s4852), [`$4855 ZmUsr`](calls/48.md#s4855), [`$4858 SETUZM`](calls/48.md#s4858)
- `04:6088` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- ◆ `04:67F8` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6A3E` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6AA0` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B43` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6BFB` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C11` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6D35` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6D3E` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F64` CALL
- `04:6F72` CALL
- `04:71A2` CALL
- ◆ `04:71B1` CALL · [`$4897 YRES`](calls/48.md#s4897)
- ◆ `04:7B15` CALL · [`$48A6 HorizCmd`](calls/48.md#s48A6)
- ◆ `04:7B1E` CALL · [`$48A6 HorizCmd`](calls/48.md#s48A6)
- ◆ `04:7B2F` CALL · [`$48A9 VertCmd`](calls/48.md#s48A9)
- ◆ `04:7B38` CALL · [`$48A9 VertCmd`](calls/48.md#s48A9)
- ◆ `04:7E1D` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7E8A` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F90` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)
- ◆ `05:566B` CALL
- ◆ `05:6DEC` JP
- `05:6E2F` CALL
- `05:6E9D` JP
- `05:6EE1` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- `05:6F0F` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- `05:6F68` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- ◆ `06:506E` CALL
- ◆ `06:57A0` JP
- ◆ `06:5D80` CALL · [`$49A8 MinToEdit`](calls/49.md#s49A8)
- ◆ `06:5D9D` CALL · [`$49A8 MinToEdit`](calls/49.md#s49A8)
- `06:6A8D` CALL
- `06:6A90` CALL
- ◆ `07:4D9A` CALL · [`$4A23 ConvLcToLr`](calls/4A.md#s4A23)
- ◆ `07:4F5A` CALL
- ◆ `07:4F5D` CALL
- ◆ `07:5430` CALL · [`$4A56 ConvLrToLc`](calls/4A.md#s4A56)
- ◆ `07:543C` CALL · [`$4A56 ConvLrToLc`](calls/4A.md#s4A56)
- ◆ `07:6AB3` CALL
- `07:6BCD` CALL
- `07:7207` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:6696` CALL · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `18:66B9` JP · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `18:6D16` CALL
- `18:6D22` CALL
- ◆ `19:4D86` JP
- ◆ `19:5E70` JP
- ◆ `1A:6540` CALL
- ◆ `1A:6546` CALL
- ◆ `1A:654B` CALL
- ◆ `1A:6557` CALL
- `1A:6966` CALL
- `1A:6A3E` CALL
- `1A:6A4D` CALL
- `1A:6D02` CALL
- `1A:6D12` CALL
- `1A:6D2C` CALL
- `1A:6D37` CALL
- ◆ `1A:7463` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:746C` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1B:56D1` CALL · [`$4C0C SetDialogNumOP1`](calls/4C.md#s4C0C)
- `1B:60D1` CALL · [`$4D14 AdvanceEditorLine`](calls/4D.md#s4D14)
- ◆ `1B:6DA3` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DAA` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DC4` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DCB` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DD1` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DE2` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DE9` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DFB` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6F18` CALL
- ◆ `1B:6F1D` CALL
- ◆ `1B:6F26` CALL
- ◆ `1B:6F36` CALL
- ◆ `1B:6F3B` CALL
- ◆ `1C:430E` JP · [`$4EF1 SendAck`](calls/4E.md#s4EF1)
- ◆ `1C:6271` JP
- `1C:6CF5` CALL
- `1D:56A1` CALL

<a id="p0011F1"></a>
### `00:11F1` · offset `$011F1`

| Selector and name | Provenance |
|---|---|
| [`$4165 Mov8B`](calls/41.md#s4165) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4165, including por83f.8xk at `15:6634` (1×).

- ◆ `00:11EF` fallthrough · [`$415F Mov9B`](calls/41.md#s415F), [`$4162 mov9B2`](calls/41.md#s4162)
- ◆ `00:1210` JR
- ◆ `00:121D` JR
- ◆ `00:123D` JR
- ◆ `00:13AA` CALL · [`$41EF SHRDRND`](calls/41.md#s41EF)
- ◆ `00:193F` CALL
- ◆ `02:71D4` CALL
- ◆ `03:4D91` CALL · [`$4783 Load_SFont`](calls/47.md#s4783)
- ◆ `03:5741` CALL · [`$4FC3 InitializeWindowContext`](calls/4F.md#s4FC3)
- ◆ `03:5744` CALL · [`$4FC3 InitializeWindowContext`](calls/4F.md#s4FC3)
- `03:5798` CALL
- `03:579B` CALL
- `03:57C8` CALL
- `03:57CB` CALL
- ◆ `07:4541` CALL
- ◆ `07:5A38` JP
- ◆ `07:5A8B` CALL · [`$50C2 RestorePromptDisplayState`](calls/50.md#s50C2)
- ◆ `07:5E1F` CALL
- ◆ `07:5E22` CALL
- `19:5F4F` CALL · [`$45DF MenCatRet`](calls/45.md#s45DF)
- `19:6DD0` CALL
- ◆ `1B:64A7` CALL · [`$4D89 FillRectPattern`](calls/4D.md#s4D89)
- ◆ `1B:64F0` CALL · [`$4D89 FillRectPattern`](calls/4D.md#s4D89)
- ◆ `1D:62F4` CALL

<a id="p0011F3"></a>
### `00:11F3` · offset `$011F3`

| Selector and name | Provenance |
|---|---|
| [`$4168 Mov7B`](calls/41.md#s4168) | TI, TI SDK, Wilson |
| [`$416B Mov7B2`](calls/41.md#s416B) | Wilson |

- ◆ `00:11F1` fallthrough · [`$4165 Mov8B`](calls/41.md#s4165)
- ◆ `00:1225` JR
- ◆ `00:122D` JR
- ◆ `00:1235` JR
- ◆ `00:1242` JR
- `04:4D00` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `1A:6BD5` CALL
- ◆ `1B:71FF` CALL · [`$4DAD ShiftSavedDisplayBytes`](calls/4D.md#s4DAD)
- ◆ `1C:6429` JP · [`$4F27 RepackTenBytes`](calls/4F.md#s4F27)

<a id="p001244"></a>
### `00:1244` · offset `$01244`

| Selector and name | Provenance |
|---|---|
| [`$416E OP2ToOP3`](calls/41.md#s416E) | TI, TI SDK, Wilson |

- ◆ `02:6C4B` CALL · [`$4EB8 CMltByReal`](calls/4E.md#s4EB8), [`$4EBB CDivByReal`](calls/4E.md#s4EBB)
- ◆ `02:6C65` CALL · [`$4EBE CTrunc`](calls/4E.md#s4EBE)
- ◆ `02:6CA1` JP
- ◆ `07:5243` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- `1A:6B5F` CALL
- `1D:618F` CALL · [`$4C48 FindAppUp`](calls/4C.md#s4C48), [`$4C4B FindAppDn`](calls/4C.md#s4C4B)

<a id="p00124C"></a>
### `00:124C` · offset `$0124C`

| Selector and name | Provenance |
|---|---|
| [`$4171 OP4ToOP3`](calls/41.md#s4171) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p001251"></a>
### `00:1251` · offset `$01251`

| Selector and name | Provenance |
|---|---|
| [`$4174 OP5ToOP3`](calls/41.md#s4174) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p001256"></a>
### `00:1256` · offset `$01256`

| Selector and name | Provenance |
|---|---|
| [`$4177 OP4ToOP6`](calls/41.md#s4177) | TI, TI SDK, Wilson |

- `18:63CA` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:65DB` CALL

<a id="p00125E"></a>
### `00:125E` · offset `$0125E`

| Selector and name | Provenance |
|---|---|
| [`$417A Mov9ToOP1`](calls/41.md#s417A) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 8 sites for $417A, including conicgrz.8xk at `15:419F` (1×), datamin1.8xk at `15:513C` (1×), datamin1.8xk at `15:516A` (4×).

- ◆ `00:0020` JP
- `00:1263` RST `00:0020` · [`$417D Mov9OP1OP2`](calls/41.md#s417D)
- `00:18D7` RST `00:0020`
- `00:1912` RST `00:0020` · [`$42DC Rcl_StatVar`](calls/42.md#s42DC)
- `02:4047` RST `00:0020` · [`$4615 GetMToOP1`](calls/46.md#s4615)
- `02:4B6B` RST `00:0020` · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4B83` RST `00:0020` · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4BC7` RST `00:0020` · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4BDA` RST `00:0020` · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4C28` RST `00:0020` · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4D0D` RST `00:0020` · [`$465A SEQSET`](calls/46.md#s465A)
- `02:4D64` RST `00:0020` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4D98` RST `00:0020` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:664E` RST `00:0020`
- `02:681A` RST `00:0020` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7A6D` RST `00:0020` · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `03:5C72` RST `00:0020`
- `03:602E` RST `00:0020` · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6035` RST `00:0020` · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:603C` RST `00:0020` · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6157` RST `00:0020` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:61A1` RST `00:0020` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:65BB` RST `00:0020`
- `03:6ABE` RST `00:0020`
- `03:6BC0` RST `00:0020` · [`$47CE StoGDB2`](calls/47.md#s47CE)
- `03:6E5E` RST `00:0020`
- `03:6E77` RST `00:0020`
- `03:6E86` RST `00:0020`
- `03:6EB7` RST `00:0020`
- `04:432D` RST `00:0020` · [`$47E9 ProcessSlot`](calls/47.md#s47E9)
- `04:4367` RST `00:0020`
- `04:437C` RST `00:0020`
- `04:4402` RST `00:0020` · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:4406` RST `00:0020` · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:4436` RST `00:0020` · [`$4804 XftoI`](calls/48.md#s4804)
- `04:4AA8` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4C86` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4CCC` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:50C6` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5114` RST `00:0020`
- `04:514F` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5159` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5172` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:51B0` RST `00:0020`
- `04:52DA` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:53CC` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:53E2` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:56AD` RST `00:0020` · [`$4BC1 RCL_SEQ_X`](calls/4B.md#s4BC1)
- `04:5751` RST `00:0020` · [`$4BC4 RCLSEQ2`](calls/4B.md#s4BC4)
- `04:57E0` RST `00:0020` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5857` RST `00:0020`
- `04:58D4` RST `00:0020`
- `04:5914` RST `00:0020`
- `04:5A50` RST `00:0020`
- `04:5D74` RST `00:0020` · [`$4834 XYCENT`](calls/48.md#s4834)
- `04:5D81` RST `00:0020` · [`$4834 XYCENT`](calls/48.md#s4834)
- `04:5D8D` RST `00:0020`
- `04:5D98` RST `00:0020`
- `04:5E35` RST `00:0020` · [`$4BCD CKVALDELTA`](calls/4B.md#s4BCD)
- `04:603D` RST `00:0020` · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:60BB` RST `00:0020` · [`$4861 ZmTrig`](calls/48.md#s4861)
- `04:68EC` RST `00:0020` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68F0` RST `00:0020` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6AA7` RST `00:0020` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B38` RST `00:0020` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B4D` RST `00:0020` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C02` RST `00:0020` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6D64` RST `00:0020` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F2E` RST `00:0020`
- `04:6F6B` RST `00:0020`
- `04:7118` RST `00:0020`
- `04:71AB` RST `00:0020` · [`$4897 YRES`](calls/48.md#s4897)
- `04:72C2` RST `00:0020`
- `04:72CB` RST `00:0020`
- `04:72DE` RST `00:0020`
- `04:7512` RST `00:0020`
- `04:7535` RST `00:0020`
- `04:754A` RST `00:0020`
- `04:7563` RST `00:0020`
- `04:7575` RST `00:0020`
- `04:799D` RST `00:0020`
- `04:7D4B` RST `00:0020` · [`$48BE DRAWCMD_INIT`](calls/48.md#s48BE)
- `04:7DF1` RST `00:0020` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7E27` RST `00:0020` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7E52` RST `00:0020` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F60` RST `00:0020` · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `05:5612` RST `00:0020`
- `05:5C7B` RST `00:0020`
- `05:5F49` RST `00:0020`
- `05:60AC` RST `00:0020`
- `05:66E5` RST `00:0020`
- `05:6731` RST `00:0020`
- `05:6794` RST `00:0020`
- `05:6827` RST `00:0020`
- `05:6915` RST `00:0020`
- `05:6DF2` RST `00:0020`
- `05:6DFB` RST `00:0020`
- `05:6F2D` RST `00:0020` · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- `05:6F9F` RST `00:0020`
- `06:535F` RST `00:0020` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5379` RST `00:0020` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:53C3` RST `00:0020` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:54E3` RST `00:0020` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5611` RST `00:0020` · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `06:5736` RST `00:0020` · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `06:57B3` RST `00:0020`
- `06:5B26` RST `00:0020`
- `06:5B86` RST `00:0020`
- `06:5E05` RST `00:0020` · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E0D` RST `00:0020` · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E26` RST `00:0020` · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E56` RST `00:0020` · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E92` RST `00:0020` · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5FA0` RST `00:0020` · [`$49BA DISP_INTERVAL`](calls/49.md#s49BA)
- `07:5CA1` RST `00:0020`
- `07:6E66` RST `00:0020`
- `07:718F` RST `00:0020` · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:71D8` RST `00:0020` · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:57E4` RST `00:0020`
- `18:6030` RST `00:0020`
- `18:66B6` RST `00:0020` · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `18:66CB` RST `00:0020` · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3), [`$4AE6 RclSysTok`](calls/4A.md#s4AE6)
- `18:6CFA` RST `00:0020`
- `18:6DB6` RST `00:0020` · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:7129` RST `00:0020`
- `18:7130` RST `00:0020`
- `18:77B9` RST `00:0020`
- `19:407E` RST `00:0020`
- `19:417C` RST `00:0020` · [`$4B85 Factorial`](calls/4B.md#s4B85)
- `19:4675` RST `00:0020` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E)
- `19:4741` RST `00:0020` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4D83` RST `00:0020`
- `19:4D8C` RST `00:0020`
- `19:4DEA` RST `00:0020`
- `19:4E54` RST `00:0020`
- `19:52ED` RST `00:0020` · [`$5065 DispMenuTitle`](calls/50.md#s5065)
- `19:5458` RST `00:0020`
- `19:5D2C` RST `00:0020` · [`$5053 CheckIndexedEntry`](calls/50.md#s5053)
- ◆ `19:7278` JP
- `19:7722` RST `00:0020`
- `19:7727` RST `00:0020`
- `19:772F` RST `00:0020`
- `1A:434C` RST `00:0020` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4354` RST `00:0020` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4382` RST `00:0020` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:49C8` RST `00:0020`
- `1A:502F` RST `00:0020`
- `1A:53B5` RST `00:0020`
- `1A:53DE` RST `00:0020`
- `1A:550B` RST `00:0020`
- `1A:5518` RST `00:0020`
- `1A:645E` RST `00:0020` · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6463` RST `00:0020` · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6AE4` RST `00:0020`
- `1A:6B03` RST `00:0020`
- `1A:6D00` RST `00:0020`
- `1A:6EA1` RST `00:0020`
- `1A:6FA2` RST `00:0020`
- `1A:7332` RST `00:0020`
- `1A:7360` RST `00:0020`
- `1A:74E1` RST `00:0020` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:79F7` RST `00:0020`
- `1A:7A38` RST `00:0020`
- `1A:7B32` RST `00:0020` · [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC)
- `1B:56BF` RST `00:0020` · [`$4C09 GetDialogNumOP1`](calls/4C.md#s4C09)
- `1B:6D5B` RST `00:0020`
- `1B:6D91` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6DB1` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6DD5` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6DED` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E07` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E1A` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E47` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E56` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E62` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6E7F` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6EA8` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6EC4` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6ED0` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1B:6EDD` RST `00:0020` · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1C:4651` RST `00:0020` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:47AE` RST `00:0020` · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:549A` RST `00:0020` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5547` RST `00:0020` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:6C25` RST `00:0020`

<a id="p001263"></a>
### `00:1263` · offset `$01263`

| Selector and name | Provenance |
|---|---|
| [`$417D Mov9OP1OP2`](calls/41.md#s417D) | TI, TI SDK, Wilson |

- `04:606E` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- `06:529D` CALL
- `06:5405` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5421` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:546D` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)

<a id="p001264"></a>
### `00:1264` · offset `$01264`

| Selector and name | Provenance |
|---|---|
| [`$4180 Mov9ToOP2`](calls/41.md#s4180) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4180, including easydata.8xk at `15:4C73` (1×).

- ◆ `00:0BE7` CALL
- ◆ `00:0C1B` CALL
- ◆ `00:0C20` CALL
- ◆ `00:0D16` CALL · [`$407E TimesPt5`](calls/40.md#s407E), [`$4B79 Random`](calls/4B.md#s4B79)
- ◆ `00:0EBE` CALL
- ◆ `00:10DF` CALL · [`$410B Mov9OP2Cp`](calls/41.md#s410B)
- `00:1263` fallthrough · [`$417D Mov9OP1OP2`](calls/41.md#s417D)
- ◆ `02:4B6F` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `03:5C99` CALL
- `03:615B` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:616A` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:62C3` CALL
- `03:65C2` CALL
- `04:469B` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5639` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:593D` CALL
- `04:5B09` CALL
- `04:5B1E` CALL
- ◆ `04:5D8A` CALL
- ◆ `04:5E36` CALL · [`$4BCD CKVALDELTA`](calls/4B.md#s4BCD)
- `04:70CC` CALL
- `04:7115` CALL
- `04:711E` CALL
- ◆ `04:7276` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `04:750E` CALL
- ◆ `04:757F` CALL
- `04:7EF4` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F99` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `05:561B` CALL
- ◆ `05:5CA1` CALL
- ◆ `05:5CB0` CALL
- `05:6E0E` CALL
- `05:6E1D` CALL
- `06:57AB` JP
- `06:5E0E` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E57` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- ◆ `06:5FA1` CALL · [`$49BA DISP_INTERVAL`](calls/49.md#s49BA)
- ◆ `07:7765` CALL
- `18:6266` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `19:401E` CALL · [`$4B79 Random`](calls/4B.md#s4B79)
- ◆ `19:402F` CALL · [`$4B79 Random`](calls/4B.md#s4B79)
- ◆ `19:4092` CALL
- `19:416D` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:4679` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E)
- `19:5459` CALL
- ◆ `1A:42D4` CALL
- `1A:5419` CALL
- ◆ `1A:5541` CALL
- `1A:7A39` CALL
- ◆ `1B:6D96` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DB6` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DD6` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DEE` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E10` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E25` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E2E` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E6D` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E7C` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E8B` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E95` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6EB6` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6EE5` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p001269"></a>
### `00:1269` · offset `$01269`

| Selector and name | Provenance |
|---|---|
| [`$4183 MovFrOP1`](calls/41.md#s4183) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 4 sites for $4183, including Omnicalc at `15:60A5` (1×), easydata.8xk at `15:4C24` (1×), easydata.8xk at `15:4487` (1×).

- ◆ `00:18DC` JP
- ◆ `00:190C` JP · [`$42D9 STO_STATVAR`](calls/42.md#s42D9)
- ◆ `02:4074` JP · [`$461E PutToMat`](calls/46.md#s461E)
- ◆ `02:4B4C` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4B4F` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4B5B` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4B62` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4B8A` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4BA9` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4BC1` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4BE1` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4D07` CALL · [`$465A SEQSET`](calls/46.md#s465A)
- ◆ `02:4DF9` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E02` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E0B` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E14` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E1D` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E26` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `03:4E16` CALL · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- ◆ `03:6B13` CALL · [`$47CE StoGDB2`](calls/47.md#s47CE)
- `03:6EC2` CALL
- ◆ `03:6F11` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F14` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F1A` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F26` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:7039` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- ◆ `03:704B` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- ◆ `03:74C8` CALL
- ◆ `03:74D5` CALL
- ◆ `03:74E3` CALL
- ◆ `03:74E6` CALL
- ◆ `03:74E9` CALL
- ◆ `03:74F5` CALL
- ◆ `03:74F8` CALL
- ◆ `03:74FB` CALL
- ◆ `03:7503` CALL
- ◆ `03:7506` CALL
- ◆ `03:7512` CALL
- ◆ `03:751A` CALL
- ◆ `03:7524` CALL
- ◆ `04:4339` CALL · [`$47E9 ProcessSlot`](calls/47.md#s47E9)
- ◆ `04:4415` JP · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:4A8B` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4B8C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4C72` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4CAC` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:58F0` CALL
- `04:5B78` JP
- ◆ `04:5D25` CALL · [`$4831 GRReset`](calls/48.md#s4831)
- ◆ `04:5D2E` CALL · [`$4831 GRReset`](calls/48.md#s4831)
- ◆ `04:5D56` CALL · [`$4831 GRReset`](calls/48.md#s4831)
- ◆ `04:5D59` CALL · [`$4831 GRReset`](calls/48.md#s4831)
- ◆ `04:5DFE` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- ◆ `04:5E1C` JP · [`$483A CPTDELY`](calls/48.md#s483A)
- ◆ `04:5ECB` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:5ED1` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:5F21` CALL · [`$484F ZmDecml`](calls/48.md#s484F)
- ◆ `04:5F27` CALL · [`$484F ZmDecml`](calls/48.md#s484F)
- `04:6082` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- ◆ `04:60B5` CALL · [`$4861 ZmTrig`](calls/48.md#s4861)
- ◆ `04:60CC` CALL · [`$4861 ZmTrig`](calls/48.md#s4861)
- ◆ `04:6164` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- `04:6725` JP
- ◆ `04:6801` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6A97` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C0C` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6D39` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F6D` CALL
- `04:70E4` CALL
- `04:70F1` CALL
- ◆ `04:7184` JP · [`$4894 INITNSEQ`](calls/48.md#s4894)
- ◆ `04:72A3` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `04:72E3` CALL
- ◆ `04:7B18` CALL · [`$48A6 HorizCmd`](calls/48.md#s48A6)
- ◆ `04:7B21` CALL · [`$48A6 HorizCmd`](calls/48.md#s48A6)
- ◆ `04:7B29` CALL · [`$48A9 VertCmd`](calls/48.md#s48A9)
- ◆ `04:7B32` CALL · [`$48A9 VertCmd`](calls/48.md#s48A9)
- ◆ `05:5CBD` CALL
- `05:6023` CALL
- `05:6919` CALL
- `05:6F31` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- `07:69AA` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6BC8` CALL
- ◆ `07:6EAB` CALL
- `18:4EFB` CALL
- `18:57ED` CALL
- ◆ `18:5AB0` JP · [`$4AA4 GETPARSE`](calls/4A.md#s4AA4)
- ◆ `18:5F44` CALL
- ◆ `18:6D90` JP
- ◆ `18:73C9` CALL · [`$4B55 STOCMPREALS`](calls/4B.md#s4B55)
- `18:7489` CALL
- ◆ `19:4009` CALL · [`$4B79 Random`](calls/4B.md#s4B79)
- ◆ `19:4018` CALL · [`$4B79 Random`](calls/4B.md#s4B79)
- ◆ `19:405D` CALL · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:4069` CALL · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:425C` CALL
- ◆ `19:4264` CALL
- ◆ `19:426A` CALL
- ◆ `19:426D` CALL
- `19:4C09` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C43` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4D05` CALL
- `19:7337` CALL
- `1A:45E5` CALL
- ◆ `1A:6551` CALL
- ◆ `1A:68B4` CALL
- ◆ `1A:68CD` CALL
- ◆ `1A:68E8` JP
- `1A:6A5C` CALL
- `1A:6A64` CALL
- `1A:6C15` CALL
- `1A:6D1D` CALL
- `1A:6D3F` CALL
- `1A:6D47` CALL
- `1A:6E98` CALL
- `1A:6FFD` CALL
- `1A:71D7` JP
- ◆ `1A:7466` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1B:6D9C` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DA6` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DBD` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DC7` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DDB` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DE5` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DF5` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6DFE` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6F21` CALL
- ◆ `1C:400F` CALL · [`$4EC7 SendHeaderPacket`](calls/4E.md#s4EC7)
- ◆ `1C:4F1A` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)

<a id="p00126E"></a>
### `00:126E` · offset `$0126E`

| Selector and name | Provenance |
|---|---|
| [`$4186 OP4Set1`](calls/41.md#s4186) | TI, TI SDK, Wilson |

- ◆ `1A:42F8` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)

<a id="p001273"></a>
### `00:1273` · offset `$01273`

| Selector and name | Provenance |
|---|---|
| [`$4189 OP3Set1`](calls/41.md#s4189) | TI, TI SDK, Wilson |

- ◆ `02:6A8E` CALL · [`$4E91 CRecip`](calls/4E.md#s4E91)
- ◆ `19:413C` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)

<a id="p001278"></a>
### `00:1278` · offset `$01278`

| Selector and name | Provenance |
|---|---|
| [`$418C OP2Set8`](calls/41.md#s418C) | TI, TI SDK, Wilson |

- `19:4B3A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:42EF` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)

<a id="p00127F"></a>
### `00:127F` · offset `$0127F`

| Selector and name | Provenance |
|---|---|
| [`$418F OP2Set5`](calls/41.md#s418F) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p001281"></a>
### `00:1281` · offset `$01281`

| Selector and name | Provenance |
|---|---|
| [`$4192 OP2SetA`](calls/41.md#s4192) | TI, TI SDK, Wilson |

- ◆ `00:127F` fallthrough · [`$418F OP2Set5`](calls/41.md#s418F)
- ◆ `00:12F4` JR · [`$41BC OP2Set0`](calls/41.md#s41BC)

<a id="p001286"></a>
### `00:1286` · offset `$01286`

| Selector and name | Provenance |
|---|---|
| [`$4195 OP2Set4`](calls/41.md#s4195) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p00128D"></a>
### `00:128D` · offset `$0128D`

| Selector and name | Provenance |
|---|---|
| [`$4198 OP2Set3`](calls/41.md#s4198) | TI, TI SDK, Wilson |

- `02:42CD` CALL
- ◆ `02:466B` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- `02:65FB` CALL
- ◆ `06:4E30` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `1A:431F` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:7922` CALL
- `1A:7967` CALL
- `1A:7A23` CALL
- `1A:7AB6` CALL

<a id="p001295"></a>
### `00:1295` · offset `$01295`

| Selector and name | Provenance |
|---|---|
| [`$419B OP1Set1`](calls/41.md#s419B) | TI, TI SDK, Wilson |

- ◆ `00:0ECA` CALL · [`$4096 FPRecip`](calls/40.md#s4096)
- `02:410A` CALL
- `02:4311` CALL
- `02:43EE` CALL
- ◆ `02:4B52` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4C0C` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:4C56` JP
- `02:5148` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5231` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:5787` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:5F27` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5F39` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6239` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:634D` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6371` CALL · [`$467B FourExec`](calls/46.md#s467B)
- `02:63F8` CALL · [`$467B FourExec`](calls/46.md#s467B)
- `02:6403` CALL · [`$467B FourExec`](calls/46.md#s467B)
- `02:6733` CALL
- `02:67B0` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:68F8` CALL
- `02:6F41` JP · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- `02:74FA` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:7513` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `03:5D72` JP · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:5E27` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:61F6` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:4C16` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:5EC2` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:5F1B` CALL · [`$484F ZmDecml`](calls/48.md#s484F)
- ◆ `04:60C6` CALL · [`$4861 ZmTrig`](calls/48.md#s4861)
- ◆ `04:60F4` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- ◆ `04:6126` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- `04:6B64` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C1F` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6CA8` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6CD8` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6D5B` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:7B6F` CALL
- ◆ `07:681B` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6C3C` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `18:4F33` CALL
- ◆ `18:4F37` CALL
- `18:5793` CALL
- `19:4147` JP · [`$4B85 Factorial`](calls/4B.md#s4B85)
- `19:4887` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:75AA` CALL
- ◆ `19:75D8` CALL
- `1A:44AC` CALL
- `1A:457A` CALL
- `1A:458C` CALL
- `1A:460C` CALL
- `1A:482A` JP
- `1A:484F` JP
- `1A:4AE6` JP
- `1A:4BBB` CALL
- `1A:4CA3` CALL
- `1A:5EDC` JP
- ◆ `1A:65B1` CALL
- ◆ `1A:67E7` CALL
- ◆ `1A:6818` CALL
- `1A:6AA4` CALL
- ◆ `1A:6EB7` CALL
- `1A:6F86` CALL
- `1A:75FD` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p00129A"></a>
### `00:129A` · offset `$0129A`

| Selector and name | Provenance |
|---|---|
| [`$419E OP1Set4`](calls/41.md#s419E) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0012A1"></a>
### `00:12A1` · offset `$012A1`

| Selector and name | Provenance |
|---|---|
| [`$41A1 OP1Set3`](calls/41.md#s41A1) | TI, TI SDK, Wilson |

- `02:5DF9` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5E0E` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5E34` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0012A8"></a>
### `00:12A8` · offset `$012A8`

| Selector and name | Provenance |
|---|---|
| [`$41A4 OP3Set2`](calls/41.md#s41A4) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0012AD"></a>
### `00:12AD` · offset `$012AD`

| Selector and name | Provenance |
|---|---|
| [`$41A7 OP1Set2`](calls/41.md#s41A7) | TI, TI SDK, Wilson |

- `02:750C` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `19:48EA` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:42FE` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)

<a id="p0012B2"></a>
### `00:12B2` · offset `$012B2`

| Selector and name | Provenance |
|---|---|
| [`$41AA OP2Set2`](calls/41.md#s41AA) | TI, TI SDK, Wilson |

- ◆ `02:6DE3` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `19:73DB` CALL
- ◆ `1A:4340` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:48DF` CALL
- `1A:4B07` CALL
- `1A:4C45` CALL
- `1A:53A4` CALL

<a id="p0012BD"></a>
### `00:12BD` · offset `$012BD`

| Selector and name | Provenance |
|---|---|
| [`$41AD OP2Set1`](calls/41.md#s41AD) | TI, TI SDK, Wilson |

- ◆ `00:0C16` CALL · [`$4069 Plus1`](calls/40.md#s4069)
- ◆ `00:0C25` CALL · [`$406C Minus1`](calls/40.md#s406C)
- ◆ `02:4BC8` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:4BFD` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- `02:5884` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5894` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6DEE` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:732C` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:756A` CALL · [`$40D5 ATanRad`](calls/40.md#s40D5)
- ◆ `02:7584` CALL · [`$40E1 ATan`](calls/40.md#s40E1)
- ◆ `02:75B6` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:75C2` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:77B9` CALL · [`$40EA ATanH`](calls/40.md#s40EA)
- `03:6081` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:60F3` CALL
- `18:628F` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `19:4024` CALL · [`$4B79 Random`](calls/4B.md#s4B79)
- `19:4E85` CALL
- ◆ `19:73BF` CALL
- ◆ `19:749B` CALL
- `19:7739` CALL
- `1A:4467` CALL
- ◆ `1A:447A` CALL
- `1A:449A` CALL
- `1A:456C` CALL
- `1A:46DE` CALL
- `1A:46FB` CALL
- `1A:49BA` CALL
- `1A:4A10` CALL
- `1A:5426` CALL
- `1A:5EA2` CALL
- `1A:6907` CALL
- ◆ `1A:74B4` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:76D8` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p0012CC"></a>
### `00:12CC` · offset `$012CC`

| Selector and name | Provenance |
|---|---|
| [`$41B0 Zero16D`](calls/41.md#s41B0) | TI, TI SDK, Wilson |

- ◆ `00:12FF` JR
- ◆ `02:6F7B` CALL · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- ◆ `02:76E9` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)

<a id="p0012DD"></a>
### `00:12DD` · offset `$012DD`

| Selector and name | Provenance |
|---|---|
| [`$41B3 OP5Set0`](calls/41.md#s41B3) | TI, TI SDK, Wilson |

- `1A:7658` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:77B4` CALL
- `1A:7909` CALL
- `1A:794C` CALL

<a id="p0012E2"></a>
### `00:12E2` · offset `$012E2`

| Selector and name | Provenance |
|---|---|
| [`$41B6 OP4Set0`](calls/41.md#s41B6) | TI, TI SDK, Wilson |

- `02:5556` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:56C0` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:573C` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `03:61AB` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6245` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:579E` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:735F` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)
- ◆ `04:73D8` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)
- `1A:694C` CALL
- `1A:6B8C` CALL

<a id="p0012E7"></a>
### `00:12E7` · offset `$012E7`

| Selector and name | Provenance |
|---|---|
| [`$41B9 OP3Set0`](calls/41.md#s41B9) | TI, TI SDK, Wilson |

- `02:5E29` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `1A:47D3` CALL
- ◆ `1A:7872` CALL

<a id="p0012F3"></a>
### `00:12F3` · offset `$012F3`

| Selector and name | Provenance |
|---|---|
| [`$41BC OP2Set0`](calls/41.md#s41BC) | TI, TI SDK, Wilson |

- ◆ `00:10B7` CALL · [`$4105 COP1Set0`](calls/41.md#s4105)
- ◆ `00:113B` CALL · [`$4111 CpOP1OP2`](calls/41.md#s4111)
- `00:1678` CALL · [`$4270 CkValidNum`](calls/42.md#s4270)
- `02:554C` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:56D1` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:574D` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5DFC` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6BFE` CALL · [`$4EAF ComplexPowerContinuation`](calls/4E.md#s4EAF)
- ◆ `02:7884` CALL
- `02:7B8D` CALL
- ◆ `03:59B2` CALL · [`$4792 SetXXXXOP2`](calls/47.md#s4792)
- `03:5D2C` JP
- `03:61A8` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:622D` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:728C` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `06:4DFA` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6C8E` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `18:5CAB` CALL · [`$4AB0 OP2Set60`](calls/4A.md#s4AB0)
- `1A:4ADF` CALL
- `1A:502B` CALL
- `1A:541F` CALL
- `1A:6B39` CALL
- ◆ `1A:779B` CALL

<a id="p0012F6"></a>
### `00:12F6` · offset `$012F6`

| Selector and name | Provenance |
|---|---|
| [`$41BF OP1Set0`](calls/41.md#s41BF) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 6 sites for $41BF, including conicgrz.8xk at `15:4178` (25×), conicgrz.8xk at `15:417E` (25×), datamin1.8xk at `15:5643` (1×).

- ◆ `00:0CEB` JP
- ◆ `00:0E0F` JP · [`$4087 LJRND`](calls/40.md#s4087)
- `00:0E24` JP · [`$4087 LJRND`](calls/40.md#s4087)
- `00:0EBB` JP · [`$4093 Frac`](calls/40.md#s4093)
- `00:0F0E` JP · [`$4099 FPDiv`](calls/40.md#s4099)
- ◆ `00:0FAA` JP · [`$40A8 Round`](calls/40.md#s40A8), [`$40B1 LJNORND`](calls/40.md#s40B1)
- `00:0FBE` JP · [`$40A8 Round`](calls/40.md#s40A8)
- ◆ `00:10B4` CALL · [`$4105 COP1Set0`](calls/41.md#s4105)
- ◆ `00:1134` CALL · [`$4111 CpOP1OP2`](calls/41.md#s4111)
- `00:1653` JP · [`$4264 FDiv10`](calls/42.md#s4264)
- ◆ `00:1691` CALL · [`$4270 CkValidNum`](calls/42.md#s4270)
- `02:40C3` CALL
- `02:4269` CALL
- `02:43B6` JP
- `02:444F` CALL
- ◆ `02:460E` CALL
- ◆ `02:462E` CALL
- `02:469C` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:4969` CALL · [`$4651 LSUM`](calls/46.md#s4651)
- `02:4C63` JP
- ◆ `02:4D01` CALL · [`$465A SEQSET`](calls/46.md#s465A)
- `02:5158` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:522E` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5491` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5499` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:577D` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:5CE4` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5CFD` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5D11` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5D25` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F23` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F35` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:61D7` JP · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6215` JP · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6B03` JP · [`$4E97 CAbs`](calls/4E.md#s4E97)
- `02:6D85` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- `02:6EF1` JP · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- `02:7606` JP · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- `03:5D2F` JP
- `03:6062` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:610A` CALL
- `03:614B` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6E3F` CALL
- ◆ `03:6F0B` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:74BD` CALL
- ◆ `04:4497` JP
- `04:5769` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:5D4B` CALL · [`$4831 GRReset`](calls/48.md#s4831)
- ◆ `04:6154` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- ◆ `04:67FB` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:72F4` CALL
- ◆ `04:7308` CALL
- `05:652C` CALL
- `05:6F34` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- ◆ `06:4E18` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:56CB` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:5905` CALL · [`$4999 FormReal`](calls/49.md#s4999)
- ◆ `07:509E` CALL · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- ◆ `07:50AF` CALL · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- ◆ `07:6800` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6844` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:719E` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- ◆ `18:5BEC` CALL
- `18:5CA8` JP
- ◆ `18:5F41` CALL
- `18:714F` CALL
- ◆ `18:71F7` CALL · [`$4AEF ConvOP1`](calls/4A.md#s4AEF)
- ◆ `19:4209` CALL
- ◆ `19:4253` CALL
- `1A:43DB` JP
- `1A:4440` JP
- `1A:446D` JP
- `1A:44B0` CALL
- `1A:44DE` CALL
- `1A:45BD` CALL
- `1A:45D1` CALL
- `1A:45FE` CALL
- `1A:46F0` JP
- `1A:4815` JP
- `1A:4832` JP
- `1A:48BD` CALL
- `1A:49CD` JP
- `1A:4B37` CALL
- `1A:4BB5` CALL
- `1A:4CCB` CALL
- `1A:4FA3` CALL
- `1A:5EDF` JP
- ◆ `1A:6571` CALL
- ◆ `1A:6585` CALL
- ◆ `1A:6753` CALL
- ◆ `1A:6790` CALL
- `1A:6980` CALL
- `1A:6A84` CALL
- `1A:6AD9` CALL
- `1A:6BB7` CALL
- `1A:6BBE` CALL
- `1A:6BFB` CALL
- `1A:6C0B` CALL
- `1A:6FF9` CALL
- `1A:70E0` CALL
- ◆ `1A:72F9` CALL
- ◆ `1A:746F` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:791B` CALL
- `1A:795E` CALL
- `1D:5687` CALL

<a id="p0012F9"></a>
### `00:12F9` · offset `$012F9`

| Selector and name | Provenance |
|---|---|
| [`$41C2 SetNum0`](calls/41.md#s41C2) | WikiTI |

- ◆ `00:12E0` JR · [`$41B3 OP5Set0`](calls/41.md#s41B3)
- ◆ `00:12E5` JR · [`$41B6 OP4Set0`](calls/41.md#s41B6)
- ◆ `00:12EA` JR · [`$41B9 OP3Set0`](calls/41.md#s41B9)
- ◆ `00:12F6` fallthrough · [`$41BF OP1Set0`](calls/41.md#s41BF)
- ◆ `03:599B` CALL · [`$478C SetXXOP1`](calls/47.md#s478C), [`$478F SetXXOP2`](calls/47.md#s478F)
- ◆ `04:6149` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)

<a id="p001301"></a>
### `00:1301` · offset `$01301`

| Selector and name | Provenance |
|---|---|
| [`$41C5 ZeroOP1`](calls/41.md#s41C5) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 5 sites for $41C5, including conicgrz.8xk at `15:414B` (25×), conicgrz.8xk at `15:4EBB` (25×), conicgrz.8xk at `15:4192` (1×).

- ◆ `00:10EE` CALL · [`$4111 CpOP1OP2`](calls/41.md#s4111)
- ◆ `00:1719` CALL · [`$4291 RealName`](calls/42.md#s4291)
- ◆ `02:668D` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `03:4B1D` CALL · [`$4774 varnameToOP1hl`](calls/47.md#s4774)
- ◆ `03:4B4D` CALL · [`$4777 nameToOP1`](calls/47.md#s4777)
- ◆ `03:7509` CALL
- ◆ `03:7521` CALL
- ◆ `04:6271` CALL · [`$4873 FNDDB`](calls/48.md#s4873), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- ◆ `04:6886` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:6899` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `07:55A1` CALL · [`$5041 DeleteTempPrograms`](calls/50.md#s5041)
- ◆ `07:6821` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6E86` CALL
- ◆ `18:5DD4` CALL
- ◆ `18:706D` CALL · [`$4B31 FETCHVARA`](calls/4B.md#s4B31), [`$4B34 FETCHVAR`](calls/4B.md#s4B34)
- ◆ `18:7395` CALL · [`$4B52 AnsName`](calls/4B.md#s4B52)
- ◆ `19:44C5` CALL
- ◆ `19:44DC` CALL
- `19:5D71` CALL
- ◆ `19:5E78` CALL
- `19:68F0` CALL
- `19:6A93` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- ◆ `1A:62B4` CALL
- ◆ `1A:655A` CALL
- ◆ `1A:750B` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:78B5` CALL
- `1C:5AE7` CALL
- ◆ `1C:6497` CALL · [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1C:6795` CALL
- `1D:589C` CALL
- `1D:6C91` CALL
- `1D:6CEA` CALL
- `1D:745B` CALL
- `1D:7BB3` CALL

<a id="p001306"></a>
### `00:1306` · offset `$01306`

| Selector and name | Provenance |
|---|---|
| [`$41C8 ZeroOP2`](calls/41.md#s41C8) | TI, TI SDK, Wilson |

- ◆ `00:10F5` CALL · [`$4111 CpOP1OP2`](calls/41.md#s4111)
- ◆ `02:6CF2` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:6E1B` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `07:5280` CALL
- `1D:60EC` CALL
- `1D:643D` CALL

<a id="p00130B"></a>
### `00:130B` · offset `$0130B`

| Selector and name | Provenance |
|---|---|
| [`$41CB ZeroOP3`](calls/41.md#s41CB) | TI, TI SDK, Wilson |

- ◆ `00:0D34` CALL · [`$4084 FPMult`](calls/40.md#s4084)
- ◆ `02:6CE1` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:71F5` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:7282` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)

<a id="p00130E"></a>
### `00:130E` · offset `$0130E`

| Selector and name | Provenance |
|---|---|
| [`$41CE ZeroOP`](calls/41.md#s41CE) | TI, TI SDK, Wilson |

- ◆ `00:1304` JR · [`$41C5 ZeroOP1`](calls/41.md#s41C5)
- ◆ `00:1309` JR · [`$41C8 ZeroOP2`](calls/41.md#s41C8)
- ◆ `00:130B` fallthrough · [`$41CB ZeroOP3`](calls/41.md#s41CB)
- ◆ `07:5A44` CALL
- `07:5B3F` CALL

<a id="p001316"></a>
### `00:1316` · offset `$01316`

| Selector and name | Provenance |
|---|---|
| [`$41D1 ClrLp`](calls/41.md#s41D1) | TI, TI SDK, Wilson |

- ◆ `00:1319` DJNZ
- ◆ `00:13BE` CALL · [`$41EF SHRDRND`](calls/41.md#s41EF)
- ◆ `04:5E13` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- ◆ `19:40D8` JP

<a id="p00131D"></a>
### `00:131D` · offset `$0131D`

| Selector and name | Provenance |
|---|---|
| [`$41D4 ShRAcc`](calls/41.md#s41D4) | TI, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 22 sites for $41D4, including NoteFlio.8xk at `15:79D5` (181×), PlySmlt2.8xk at `15:41A2` (180×), dan83f.8xk at `15:4087` (181×).

- ◆ `00:156F` CALL · [`$4234 CkInt`](calls/42.md#s4234), [`$4237 CkOdd`](calls/42.md#s4237)
- ◆ `00:161E` CALL · [`$4252 OP1ExpToDec`](calls/42.md#s4252)
- `02:55C7` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6E59` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:6F29` CALL · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- ◆ `02:6FFA` CALL · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- ◆ `02:7AA5` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- ◆ `03:597E` CALL
- ◆ `03:59C3` CALL · [`$4792 SetXXXXOP2`](calls/47.md#s4792)
- ◆ `03:59D6` CALL · [`$4792 SetXXXXOP2`](calls/47.md#s4792)
- ◆ `03:5E0C` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:6595` CALL
- ◆ `03:65FE` CALL
- ◆ `03:6609` CALL
- ◆ `04:6406` CALL
- ◆ `04:7DB6` JP · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `05:756B` CALL
- ◆ `06:568E` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `06:570D` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `18:7234` CALL

<a id="p001325"></a>
### `00:1325` · offset `$01325`

| Selector and name | Provenance |
|---|---|
| [`$41D7 ShLAcc`](calls/41.md#s41D7) | WikiTI, Wilson |

- ◆ `00:13F4` CALL
- ◆ `02:5044` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5D90` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6D28` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `03:59A8` CALL · [`$478C SetXXOP1`](calls/47.md#s478C), [`$478F SetXXOP2`](calls/47.md#s478F)
- ◆ `03:694D` CALL · [`$47B9 CMPBOXINFO`](calls/47.md#s47B9)
- `04:6DA3` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `07:5867` CALL
- ◆ `18:5CD2` CALL

<a id="p001333"></a>
### `00:1333` · offset `$01333`

| Selector and name | Provenance |
|---|---|
| [`$41DA ShR18`](calls/41.md#s41DA) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p001334"></a>
### `00:1334` · offset `$01334`

| Selector and name | Provenance |
|---|---|
| [`$41DD SHR18A`](calls/41.md#s41DD) | Wilson |

- ◆ `00:1333` fallthrough · [`$41DA ShR18`](calls/41.md#s41DA)

<a id="p00133C"></a>
### `00:133C` · offset `$0133C`

| Selector and name | Provenance |
|---|---|
| [`$41E0 SHR16`](calls/41.md#s41E0) | Wilson |

- ◆ `00:0C5C` CALL · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0C92` CALL · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0D45` CALL · [`$4084 FPMult`](calls/40.md#s4084)
- ◆ `00:0D96` CALL · [`$4084 FPMult`](calls/40.md#s4084)
- ◆ `00:0DF2` CALL · [`$4084 FPMult`](calls/40.md#s4084)

<a id="p001340"></a>
### `00:1340` · offset `$01340`

| Selector and name | Provenance |
|---|---|
| [`$41E3 SHR14`](calls/41.md#s41E3) | Wilson |

- ◆ `00:132E` JR
- ◆ `00:133F` fallthrough · [`$41DD SHR18A`](calls/41.md#s41DD), [`$41E0 SHR16`](calls/41.md#s41E0)
- ◆ `00:13B2` CALL · [`$41EF SHRDRND`](calls/41.md#s41EF)

<a id="p001370"></a>
### `00:1370` · offset `$01370`

| Selector and name | Provenance |
|---|---|
| [`$41E6 SHL16`](calls/41.md#s41E6) | Wilson |

- `19:5F92` CALL · [`$45DF MenCatRet`](calls/45.md#s45DF)
- `19:5F98` CALL · [`$45DF MenCatRet`](calls/45.md#s45DF)

<a id="p001374"></a>
### `00:1374` · offset `$01374`

| Selector and name | Provenance |
|---|---|
| [`$41E9 SHL14`](calls/41.md#s41E9) | Wilson |

- ◆ `00:135F` JR
- ◆ `00:1373` fallthrough · [`$41E6 SHL16`](calls/41.md#s41E6)

<a id="p001394"></a>
### `00:1394` · offset `$01394`

| Selector and name | Provenance |
|---|---|
| [`$41EC SRDO1`](calls/41.md#s41EC) | Wilson |

- ◆ `02:6E32` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:6F45` CALL · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- ◆ `02:6FBC` CALL

<a id="p0013A1"></a>
### `00:13A1` · offset `$013A1`

| Selector and name | Provenance |
|---|---|
| [`$41EF SHRDRND`](calls/41.md#s41EF) | Wilson |

- ◆ `00:1390` JR
- ◆ `00:1397` JR · [`$41EC SRDO1`](calls/41.md#s41EC)

<a id="p0013E1"></a>
### `00:13E1` · offset `$013E1`

| Selector and name | Provenance |
|---|---|
| [`$41F2 MANTPA`](calls/41.md#s41F2) | Wilson |

- ◆ `02:73BC` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)

<a id="p0013E3"></a>
### `00:13E3` · offset `$013E3`

| Selector and name | Provenance |
|---|---|
| [`$41F5 ADDPROP`](calls/41.md#s41F5) | Wilson |

- ◆ `00:13E1` fallthrough · [`$41F2 MANTPA`](calls/41.md#s41F2)
- ◆ `00:13F9` JR
- ◆ `04:4481` CALL
- ◆ `06:5A3F` CALL · [`$4999 FormReal`](calls/49.md#s4999)

<a id="p0013E4"></a>
### `00:13E4` · offset `$013E4`

| Selector and name | Provenance |
|---|---|
| [`$41F8 ADDPROPLP`](calls/41.md#s41F8) | Wilson |

- ◆ `00:13DD` JR · [`$41EF SHRDRND`](calls/41.md#s41EF)
- ◆ `00:13E3` fallthrough · [`$41F5 ADDPROP`](calls/41.md#s41F5)
- ◆ `00:13EB` DJNZ

<a id="p001427"></a>
### `00:1427` · offset `$01427`

| Selector and name | Provenance |
|---|---|
| [`$41FB ADD16D`](calls/41.md#s41FB) | Wilson |

- ◆ `00:0F19` CALL · [`$4099 FPDiv`](calls/40.md#s4099)
- ◆ `00:1401` JR
- `00:1409` JR
- ◆ `00:1411` JR
- ◆ `00:1465` JP
- ◆ `02:6D3F` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:7719` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)

<a id="p00142D"></a>
### `00:142D` · offset `$0142D`

| Selector and name | Provenance |
|---|---|
| [`$41FE ADD14D`](calls/41.md#s41FE) | Wilson |

- ◆ `00:142C` fallthrough · [`$41FB ADD16D`](calls/41.md#s41FB)
- ◆ `00:147F` JR
- ◆ `02:6D54` CALL · [`$409C SqRoot`](calls/40.md#s409C)

<a id="p00149C"></a>
### `00:149C` · offset `$0149C`

| Selector and name | Provenance |
|---|---|
| [`$4201 SUB16D`](calls/42.md#s4201) | Wilson |

- ◆ `00:0EFF` CALL · [`$4099 FPDiv`](calls/40.md#s4099)
- ◆ `00:1463` JR
- ◆ `00:1473` JR
- ◆ `00:1487` JR
- ◆ `00:1494` JR
- ◆ `02:6D0F` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:7668` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)

<a id="p0014A2"></a>
### `00:14A2` · offset `$014A2`

| Selector and name | Provenance |
|---|---|
| [`$4204 SUB14D`](calls/42.md#s4204) | Wilson |

- ◆ `00:14A1` fallthrough · [`$4201 SUB16D`](calls/42.md#s4201)
- ◆ `00:14D1` JR
- ◆ `00:14DA` JR
- ◆ `00:14E3` JR

<a id="p0014E5"></a>
### `00:14E5` · offset `$014E5`

| Selector and name | Provenance |
|---|---|
| [`$4207 OP2ExOP6`](calls/42.md#s4207) | TI, TI SDK, Wilson |

- ◆ `02:6BD1` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)

<a id="p0014EA"></a>
### `00:14EA` · offset `$014EA`

| Selector and name | Provenance |
|---|---|
| [`$420A OP5ExOP6`](calls/42.md#s420A) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0014F2"></a>
### `00:14F2` · offset `$014F2`

| Selector and name | Provenance |
|---|---|
| [`$420D OP1ExOP5`](calls/42.md#s420D) | TI, TI SDK, Wilson |

- ◆ `02:4BBB` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- `04:4C1E` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `1A:4461` CALL
- `1A:45F6` CALL

<a id="p0014F7"></a>
### `00:14F7` · offset `$014F7`

| Selector and name | Provenance |
|---|---|
| [`$4210 OP1ExOP6`](calls/42.md#s4210) | TI, TI SDK, Wilson |

- ◆ `02:4BA3` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:6B7E` CALL · [`$4EA0 CLN`](calls/4E.md#s4EA0)
- ◆ `02:6B9B` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)
- ◆ `02:6BCB` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)
- ◆ `03:5DED` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)

<a id="p0014FC"></a>
### `00:14FC` · offset `$014FC`

| Selector and name | Provenance |
|---|---|
| [`$4213 OP2ExOP4`](calls/42.md#s4213) | TI, TI SDK, Wilson |

- `02:5435` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5444` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6A72` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6AA5` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6AC0` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)

<a id="p001501"></a>
### `00:1501` · offset `$01501`

| Selector and name | Provenance |
|---|---|
| [`$4216 OP2ExOP5`](calls/42.md#s4216) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p001509"></a>
### `00:1509` · offset `$01509`

| Selector and name | Provenance |
|---|---|
| [`$4219 OP1ExOP3`](calls/42.md#s4219) | TI, TI SDK, Wilson |

- `02:5432` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:543E` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5711` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6429` CALL · [`$467B FourExec`](calls/46.md#s467B)
- ◆ `02:6C6B` CALL · [`$4EBE CTrunc`](calls/4E.md#s4EBE)

<a id="p00150E"></a>
### `00:150E` · offset `$0150E`

| Selector and name | Provenance |
|---|---|
| [`$421C OP1ExOP4`](calls/42.md#s421C) | TI, TI SDK, Wilson |

- ◆ `02:4F94` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:6A76` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6B1F` CALL · [`$4E9A SquaredMagnitude`](calls/4E.md#s4E9A)
- ◆ `02:6BBB` CALL · [`$4EA6 CTenX`](calls/4E.md#s4EA6)
- ◆ `02:6C45` CALL · [`$4EB8 CMltByReal`](calls/4E.md#s4EB8)
- ◆ `02:6C5D` CALL · [`$4EBB CDivByReal`](calls/4E.md#s4EBB)
- ◆ `02:6C8B` CALL · [`$4EC4 CIntgr`](calls/4E.md#s4EC4)
- `02:7538` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:77E8` CALL

<a id="p00151C"></a>
### `00:151C` · offset `$0151C`

| Selector and name | Provenance |
|---|---|
| [`$421F OP1ExOP2`](calls/42.md#s421F) | TI, TI SDK, Wilson |

- `02:4F59` CALL
- `02:4F64` CALL
- ◆ `02:6542` CALL · [`$4102 Angle`](calls/41.md#s4102)
- `02:6555` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:655C` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6B6C` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:6C7A` CALL · [`$4EC1 CFrac`](calls/4E.md#s4EC1)
- ◆ `02:6C80` CALL · [`$4EC1 CFrac`](calls/4E.md#s4EC1)
- ◆ `02:6CBD` CALL
- ◆ `02:6CC5` CALL
- ◆ `02:7332` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:7485` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:7490` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:760C` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:775D` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:7846` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `03:5D4E` CALL · [`$479E XRootY`](calls/47.md#s479E)
- `03:6AF3` CALL
- `04:70E7` CALL
- `04:70F4` CALL
- ◆ `06:5877` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- ◆ `06:58B7` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- ◆ `06:5FB7` CALL · [`$49BA DISP_INTERVAL`](calls/49.md#s49BA)
- ◆ `06:5FBF` CALL · [`$49BA DISP_INTERVAL`](calls/49.md#s49BA)
- `19:4A46` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AC0` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p001524"></a>
### `00:1524` · offset `$01524`

| Selector and name | Provenance |
|---|---|
| [`$4222 ExLp`](calls/42.md#s4222) | TI, TI SDK, Wilson |

- ◆ `00:1522` fallthrough · [`$4207 OP2ExOP6`](calls/42.md#s4207), [`$420A OP5ExOP6`](calls/42.md#s420A), [`$420D OP1ExOP5`](calls/42.md#s420D), [`$4210 OP1ExOP6`](calls/42.md#s4210), [`$4213 OP2ExOP4`](calls/42.md#s4213), [`$4216 OP2ExOP5`](calls/42.md#s4216), [`$4219 OP1ExOP3`](calls/42.md#s4219), [`$421C OP1ExOP4`](calls/42.md#s421C), [`$421F OP1ExOP2`](calls/42.md#s421F)
- ◆ `00:152B` DJNZ
- ◆ `00:22B7` CALL · [`$43D2 ExMCplxO1`](calls/43.md#s43D2)
- ◆ `00:22BE` JP · [`$43D5 Exch9`](calls/43.md#s43D5)
- `02:4165` CALL
- `02:4245` CALL

<a id="p00152E"></a>
### `00:152E` · offset `$0152E`

| Selector and name | Provenance |
|---|---|
| [`$4225 CkOP1C0`](calls/42.md#s4225) | TI, TI SDK, Wilson |

- `02:54B4` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6BE6` CALL · [`$4EAC CXrootY`](calls/4E.md#s4EAC)
- ◆ `02:6C0A` CALL · [`$4EB2 CYtoX`](calls/4E.md#s4EB2)

<a id="p001533"></a>
### `00:1533` · offset `$01533`

| Selector and name | Provenance |
|---|---|
| [`$4228 CkOP1FP0`](calls/42.md#s4228) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4228, including easydata.8xk at `15:4C39` (1×).

- ◆ `00:0C40` CALL · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0D23` CALL · [`$4084 FPMult`](calls/40.md#s4084)
- ◆ `00:0E49` CALL · [`$408D InvOP1S`](calls/40.md#s408D)
- ◆ `00:0E6F` CALL · [`$4093 Frac`](calls/40.md#s4093)
- ◆ `00:0EDA` CALL · [`$4099 FPDiv`](calls/40.md#s4099)
- ◆ `00:0FC7` CALL · [`$40A8 Round`](calls/40.md#s40A8)
- ◆ `00:1532` fallthrough · [`$4225 CkOP1C0`](calls/42.md#s4225)
- ◆ `00:164C` CALL · [`$4264 FDiv10`](calls/42.md#s4264)
- ◆ `00:168C` CALL · [`$4270 CkValidNum`](calls/42.md#s4270)
- ◆ `00:18F3` CALL · [`$42D3 ErrD_OP1_0`](calls/42.md#s42D3)
- `02:43A1` CALL
- `02:4C49` CALL
- `02:68C3` CALL
- ◆ `02:6B43` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:6CDD` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:727C` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:7327` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:75A5` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:7600` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:7612` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:7647` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:77FF` CALL · [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `02:786E` CALL
- ◆ `03:5AFA` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `03:5B16` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `03:5C91` CALL
- ◆ `03:5D0A` CALL
- ◆ `03:5D41` CALL · [`$479E XRootY`](calls/47.md#s479E)
- ◆ `03:5D5E` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `03:5E22` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:617D` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `04:5DF6` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- ◆ `04:7579` CALL
- ◆ `06:4DCD` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FCE` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:5840` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- ◆ `06:5902` CALL · [`$4999 FormReal`](calls/49.md#s4999)
- `07:68AB` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `18:4FFD` CALL
- `18:5174` CALL
- ◆ `18:5886` CALL · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- ◆ `19:4055` CALL · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:40B5` CALL
- ◆ `19:4144` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:4150` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:4836` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4884` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48E7` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4ACC` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DD9` CALL
- `1A:4493` CALL
- `1A:4587` CALL
- `1A:49AF` CALL
- `1A:4F94` CALL
- `1A:53D6` CALL
- `1A:53DF` CALL
- `1A:55A2` CALL
- `1A:5EBC` CALL
- ◆ `1A:6775` CALL
- `1A:6AB1` CALL
- `1A:6AC2` CALL
- `1A:6D8E` CALL
- `1A:6E36` CALL
- `1A:6EFE` CALL
- ◆ `1A:75D0` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:787F` CALL

<a id="p001538"></a>
### `00:1538` · offset `$01538`

| Selector and name | Provenance |
|---|---|
| [`$422B CkOP2FP0`](calls/42.md#s422B) | TI, TI SDK, Wilson |

- ◆ `00:0C3C` CALL · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0D27` CALL · [`$4084 FPMult`](calls/40.md#s4084)
- ◆ `00:0E59` CALL · [`$4090 InvOP2S`](calls/40.md#s4090)
- ◆ `00:0ED4` CALL · [`$4099 FPDiv`](calls/40.md#s4099)
- `00:1673` CALL · [`$4270 CkValidNum`](calls/42.md#s4270)
- ◆ `02:4BE9` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `02:74B8` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:75FB` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `03:5C9C` CALL
- ◆ `03:5D0E` CALL
- ◆ `03:5D63` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `03:5D6F` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:616D` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:7289` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `04:7513` CALL
- `04:7CCB` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CFA` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:5835` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- ◆ `19:4742` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:483B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4D8D` CALL
- `19:4E55` CALL
- ◆ `19:73EC` CALL
- `1A:453F` CALL
- ◆ `1A:484C` CALL
- `1A:542F` CALL
- ◆ `1A:67B7` CALL

<a id="p001541"></a>
### `00:1541` · offset `$01541`

| Selector and name | Provenance |
|---|---|
| [`$422E PosNo0Int`](calls/42.md#s422E) | TI, TI SDK, Wilson |

- `02:60C6` CALL
- `02:6128` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `07:7156` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:715F` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `1A:4A87` CALL

<a id="p001547"></a>
### `00:1547` · offset `$01547`

| Selector and name | Provenance |
|---|---|
| [`$4231 CkPosInt`](calls/42.md#s4231) | TI, TI SDK |

- ◆ `00:1546` fallthrough · [`$422E PosNo0Int`](calls/42.md#s422E)
- ◆ `00:18EB` CALL · [`$42CD ErrD_OP1NotPosInt`](calls/42.md#s42CD)
- `02:68BD` CALL
- ◆ `18:6212` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:718D` CALL

<a id="p001550"></a>
### `00:1550` · offset `$01550`

| Selector and name | Provenance |
|---|---|
| [`$4234 CkInt`](calls/42.md#s4234) | TI, TI SDK |

- ◆ `00:154D` fallthrough · [`$4231 CkPosInt`](calls/42.md#s4231)
- ◆ `03:5DBB` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `03:5DFF` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)

<a id="p001554"></a>
### `00:1554` · offset `$01554`

| Selector and name | Provenance |
|---|---|
| [`$4237 CkOdd`](calls/42.md#s4237) | TI, TI SDK |

- `03:5DA5` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `03:5DC4` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)

<a id="p001589"></a>
### `00:1589` · offset `$01589`

| Selector and name | Provenance |
|---|---|
| [`$423A CKOP1M`](calls/42.md#s423A) | Wilson |

- ◆ `00:1586` JR
- `02:725C` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)

<a id="p001598"></a>
### `00:1598` · offset `$01598`

| Selector and name | Provenance |
|---|---|
| [`$423D GETCONOP1`](calls/42.md#s423D) | WikiTI, Wilson |

- `02:5D02` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:767A` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- `18:5BC2` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `1A:43A0` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4400` CALL
- `1A:495A` CALL
- `1A:49F5` CALL

<a id="p00159D"></a>
### `00:159D` · offset `$0159D`

| Selector and name | Provenance |
|---|---|
| [`$4240 GETCONOP2`](calls/42.md#s4240) | WikiTI, Wilson |

- ◆ `00:0CF3` CALL
- ◆ `02:6BA8` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)
- ◆ `02:6BB5` CALL · [`$4EA6 CTenX`](calls/4E.md#s4EA6)
- ◆ `02:7772` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:7786` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)

<a id="p0015B9"></a>
### `00:15B9` · offset `$015B9`

| Selector and name | Provenance |
|---|---|
| [`$4243 PIDIV2`](calls/42.md#s4243) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0015C2"></a>
### `00:15C2` · offset `$015C2`

| Selector and name | Provenance |
|---|---|
| [`$4246 PIDIV4`](calls/42.md#s4246) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0015EF"></a>
### `00:15EF` · offset `$015EF`

| Selector and name | Provenance |
|---|---|
| [`$4249 TwoPiDigits`](calls/42.md#s4249) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p0015F6"></a>
### `00:15F6` · offset `$015F6`

| Selector and name | Provenance |
|---|---|
| [`$424C PiDigits`](calls/42.md#s424C) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p00160B"></a>
### `00:160B` · offset `$0160B`

| Selector and name | Provenance |
|---|---|
| [`$424F ExpToHex`](calls/42.md#s424F) | TI, TI SDK, Wilson |

- ◆ `00:1618` CALL · [`$4252 OP1ExpToDec`](calls/42.md#s4252)

<a id="p001615"></a>
### `00:1615` · offset `$01615`

| Selector and name | Provenance |
|---|---|
| [`$4252 OP1ExpToDec`](calls/42.md#s4252) | TI, TI SDK, Wilson |

- ◆ `02:6EB3` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)

<a id="p001632"></a>
### `00:1632` · offset `$01632`

| Selector and name | Provenance |
|---|---|
| [`$4255 CkOP2Pos`](calls/42.md#s4255) | TI, TI SDK |

- ◆ `02:75F2` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- `02:7BDA` CALL
- ◆ `03:5D68` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `06:57FB` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- `18:580C` CALL
- ◆ `19:49BC` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1A:44E4` CALL
- ◆ `1A:4812` CALL
- `1A:5396` CALL
- ◆ `1A:5539` CALL

<a id="p001637"></a>
### `00:1637` · offset `$01637`

| Selector and name | Provenance |
|---|---|
| [`$4258 CkOP1Pos`](calls/42.md#s4258) | TI, TI SDK, Wilson |

- ◆ `00:18DF` CALL · [`$42C7 ErrD_OP1NotPos`](calls/42.md#s42C7)
- ◆ `02:5796` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:5CFA` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6D73` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:6D98` CALL · [`$40AB LnX`](calls/40.md#s40AB)
- `02:6DA2` CALL
- ◆ `02:6DBC` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:6DDB` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- `02:6EEE` CALL · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- ◆ `02:75E9` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `03:5D7A` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:6206` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:515D` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:5DDE` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- ◆ `06:4DC7` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FD3` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:5767` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `06:589A` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- ◆ `19:40BA` CALL
- ◆ `19:413F` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- ◆ `19:4156` CALL · [`$4B85 Factorial`](calls/4B.md#s4B85)
- `19:488A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48ED` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:49B8` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AB8` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B12` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:73FB` CALL
- `1A:43D3` CALL
- `1A:4464` CALL
- `1A:45F9` CALL
- `1A:4803` CALL
- `1A:4827` CALL
- `1A:49AA` CALL
- `1A:55A8` CALL

<a id="p00163D"></a>
### `00:163D` · offset `$0163D`

| Selector and name | Provenance |
|---|---|
| [`$425B ClrOP2S`](calls/42.md#s425B) | TI, TI SDK, Wilson |

- ◆ `00:0BEF` CALL · [`$405A AbsO1PAbsO2`](calls/40.md#s405A)
- ◆ `00:10E7` CALL · [`$410E AbsO1O2Cp`](calls/41.md#s410E)
- ◆ `02:4C1A` CALL · [`$4657 ToFrac`](calls/46.md#s4657)
- ◆ `04:7518` CALL
- ◆ `04:7582` CALL
- ◆ `19:4A76` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p001642"></a>
### `00:1642` · offset `$01642`

| Selector and name | Provenance |
|---|---|
| [`$425E ClrOP1S`](calls/42.md#s425E) | TI, TI SDK, Wilson |

- ◆ `00:0BEC` CALL · [`$405A AbsO1PAbsO2`](calls/40.md#s405A)
- ◆ `00:10E4` CALL · [`$410E AbsO1O2Cp`](calls/41.md#s410E)
- ◆ `02:41CC` CALL
- `02:41F0` CALL
- `02:44A3` JP
- `02:5C1A` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6F54` CALL · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- ◆ `02:7272` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:74CF` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `02:7654` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:76E3` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)
- ◆ `02:77BC` CALL · [`$40EA ATanH`](calls/40.md#s40EA)
- ◆ `02:77F1` CALL · [`$40ED ASinH`](calls/40.md#s40ED)
- ◆ `03:5DDC` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:60F0` CALL
- `03:6176` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `04:754B` CALL
- ◆ `04:7576` CALL
- ◆ `06:4E21` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E56` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FE0` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:5649` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:58AD` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- `07:68C7` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6B9D` CALL
- ◆ `19:404F` CALL · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:474A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4898` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48FB` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A67` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A73` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B52` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CC8` CALL
- `19:4D96` CALL
- ◆ `19:4DE4` JP
- `19:4E5D` CALL
- ◆ `19:7498` CALL
- `1A:4F91` CALL
- `1A:5413` CALL
- ◆ `1A:5504` CALL

<a id="p001649"></a>
### `00:1649` · offset `$01649`

| Selector and name | Provenance |
|---|---|
| [`$4261 FDiv100`](calls/42.md#s4261) | WikiTI |

- `02:5F9D` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5FA9` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5FB0` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `19:75B9` CALL
- `19:7736` CALL

<a id="p00164C"></a>
### `00:164C` · offset `$0164C`

| Selector and name | Provenance |
|---|---|
| [`$4264 FDiv10`](calls/42.md#s4264) | WikiTI |

- ◆ `00:1649` fallthrough · [`$4261 FDiv100`](calls/42.md#s4261)
- ◆ `04:5F3F` CALL · [`$484F ZmDecml`](calls/48.md#s484F)
- ◆ `04:60D8` CALL
- `19:49E2` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p001657"></a>
### `00:1657` · offset `$01657`

| Selector and name | Provenance |
|---|---|
| [`$4267 DecO1Exp`](calls/42.md#s4267) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0E8E` CALL · [`$4093 Frac`](calls/40.md#s4093)
- ◆ `00:0FA4` CALL · [`$40B1 LJNORND`](calls/40.md#s40B1)
- ◆ `00:1650` CALL · [`$4264 FDiv10`](calls/42.md#s4264)
- ◆ `02:6DF5` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- `02:72AA` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- `02:73DE` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:77C5` CALL · [`$40EA ATanH`](calls/40.md#s40EA), [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `18:5BEF` CALL
- `18:5C2E` CALL

<a id="p00165F"></a>
### `00:165F` · offset `$0165F`

| Selector and name | Provenance |
|---|---|
| [`$426A IncO1Exp`](calls/42.md#s426A) | WikiTI |

- ◆ `00:0CB0` CALL · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:0DF7` CALL · [`$4084 FPMult`](calls/40.md#s4084)
- ◆ `00:0E43` JP · [`$4072 FPAdd`](calls/40.md#s4072), [`$4075 DToR`](calls/40.md#s4075), [`$4078 RToD`](calls/40.md#s4078), [`$4084 FPMult`](calls/40.md#s4084), [`$4087 LJRND`](calls/40.md#s4087)
- `00:101E` JP · [`$40A8 Round`](calls/40.md#s40A8)
- `02:6578` JP · [`$409F RndGuard`](calls/40.md#s409F)
- `02:6EA1` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- `02:6F67` CALL · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- `02:6FCD` CALL
- ◆ `02:72EA` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- `02:7431` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:785D` CALL
- ◆ `04:448D` JP
- ◆ `04:5EC5` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:6109` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- ◆ `04:6138` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- ◆ `18:5CDC` JP

<a id="p001662"></a>
### `00:1662` · offset `$01662`

| Selector and name | Provenance |
|---|---|
| [`$426D INCEXP`](calls/42.md#s426D) | Wilson |

- ◆ `00:165F` fallthrough · [`$426A IncO1Exp`](calls/42.md#s426A)
- `04:5943` CALL

<a id="p001667"></a>
### `00:1667` · offset `$01667`

| Selector and name | Provenance |
|---|---|
| [`$4270 CkValidNum`](calls/42.md#s4270) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4270, including conicgrz.8xk at `15:4EB5` (25×).

- ◆ `00:1904` CALL · [`$42D9 STO_STATVAR`](calls/42.md#s42D9)
- ◆ `02:4070` CALL · [`$461E PutToMat`](calls/46.md#s461E)
- ◆ `02:47E0` CALL · [`$4645 PutToL`](calls/46.md#s4645)
- `02:681B` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7BBB` CALL
- `03:60CD` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6116` CALL
- `03:6125` CALL
- ◆ `04:4411` CALL · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:49C8` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4A9A` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5919` CALL
- `04:5923` CALL
- ◆ `04:5BBD` CALL · [`$481F YPIXSET`](calls/48.md#s481F)
- ◆ `04:5C11` CALL · [`$4822 XPIXSET`](calls/48.md#s4822)
- ◆ `04:5DAD` CALL
- ◆ `04:5DBF` JP
- ◆ `04:5DF3` CALL · [`$483A CPTDELY`](calls/48.md#s483A)
- `04:5FEF` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:5FFB` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:6007` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:6013` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:6419` CALL
- `04:70DD` CALL
- `04:70EA` CALL
- ◆ `04:729C` CALL · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- ◆ `05:5C9B` CALL
- ◆ `05:5CB4` CALL
- `05:6E05` CALL
- `05:6E21` CALL
- ◆ `18:5CA2` JP
- `18:6272` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:69CF` CALL
- `18:6E0E` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `19:4C02` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C3C` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4CFE` CALL
- ◆ `1A:68E4` CALL

<a id="p0016A7"></a>
### `00:16A7` · offset `$016A7`

| Selector and name | Provenance |
|---|---|
| [`$4273 GETEXP`](calls/42.md#s4273) | Wilson |

- ◆ `00:0FAF` CALL · [`$40A8 Round`](calls/40.md#s40A8)
- ◆ `02:6E8E` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:6E97` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:7292` CALL · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:74D7` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `02:780A` CALL · [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `02:7849` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- ◆ `02:7872` CALL
- ◆ `03:5D8D` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- ◆ `04:7DAB` CALL
- `19:488F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48F2` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1A:4BE0` CALL
- `1A:4F98` CALL
- ◆ `1A:66B3` CALL
- `1A:6AB6` CALL

<a id="p0016B3"></a>
### `00:16B3` · offset `$016B3`

| Selector and name | Provenance |
|---|---|
| [`$4276 HTimesL`](calls/42.md#s4276) | TI, TI SDK, Wilson |

- ◆ `00:1CEA` CALL · [`$4321 CreateRMat`](calls/43.md#s4321)
- ◆ `00:219D` CALL · [`$4369 DataSizeA`](calls/43.md#s4369), [`$436C DataSize`](calls/43.md#s436C)
- ◆ `07:4DBC` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- ◆ `07:4DD0` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- `18:6CDD` CALL
- `18:713F` CALL

<a id="p0016BF"></a>
### `00:16BF` · offset `$016BF`

| Selector and name | Provenance |
|---|---|
| [`$4279 EOP1NotReal`](calls/42.md#s4279) | TI, TI SDK, Wilson |

- ◆ `00:18BD` CALL
- `02:605E` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:60C3` CALL
- ◆ `02:60DB` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6122` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6197` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6243` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6252` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6261` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6382` CALL · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- `02:638B` CALL · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- ◆ `02:63DF` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$467B FourExec`](calls/46.md#s467B), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6512` CALL
- `02:65C7` CALL
- `02:6761` CALL
- `02:68BA` CALL
- ◆ `02:6907` CALL
- ◆ `02:698C` JP
- ◆ `02:7A6E` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `02:7BB8` CALL
- `03:4ACF` CALL · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- `04:5AE2` CALL
- ◆ `05:58D9` JP · [`$48D6 parseEditBuf`](calls/48.md#s48D6)
- ◆ `06:508B` JP
- ◆ `07:67DD` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6ACD` JP
- `18:57DF` CALL
- ◆ `18:5883` CALL · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- ◆ `18:5892` CALL · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- ◆ `18:612B` CALL · [`$4ACB StoN`](calls/4A.md#s4ACB)
- ◆ `18:6F03` CALL
- `19:7325` CALL
- `1B:51BD` CALL

<a id="p0016F5"></a>
### `00:16F5` · offset `$016F5`

| Selector and name | Provenance |
|---|---|
| [`$427C ThetaName`](calls/42.md#s427C) | TI, TI SDK, Wilson |

- ◆ `02:69B6` CALL
- ◆ `02:69DF` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- `04:46ED` CALL
- `04:49B3` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- ◆ `04:69E3` CALL · [`$4891 DOREFFLAGS02`](calls/48.md#s4891)
- `04:7D03` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `18:6112` CALL · [`$4AC2 StoTheta`](calls/4A.md#s4AC2)

<a id="p0016F9"></a>
### `00:16F9` · offset `$016F9`

| Selector and name | Provenance |
|---|---|
| [`$427F RName`](calls/42.md#s427F) | TI, TI SDK, Wilson |

- ◆ `02:6A00` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- `04:49A8` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7D12` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `05:6129` CALL
- ◆ `18:611A` CALL · [`$4AC5 StoR`](calls/4A.md#s4AC5)

<a id="p0016FD"></a>
### `00:16FD` · offset `$016FD`

| Selector and name | Provenance |
|---|---|
| [`$4282 RegEqName`](calls/42.md#s4282) | WikiTI |

- ◆ `07:5C80` CALL · [`$4A71 RclRegEq`](calls/4A.md#s4A71), [`$4A74 initNamePrompt`](calls/4A.md#s4A74)
- ◆ `07:7637` CALL · [`$4A20 DelRes`](calls/4A.md#s4A20)
- `1A:6487` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:71F0` CALL
- ◆ `1A:7319` CALL

<a id="p001703"></a>
### `00:1703` · offset `$01703`

| Selector and name | Provenance |
|---|---|
| [`$4285 nName`](calls/42.md#s4285) | WikiTI |

- `04:46F3` CALL
- `04:51C3` CALL
- `04:5B6B` CALL
- ◆ `04:69FB` CALL · [`$4891 DOREFFLAGS02`](calls/48.md#s4891)
- `04:7698` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- ◆ `18:612E` CALL · [`$4ACB StoN`](calls/4A.md#s4ACB)
- ◆ `18:663F` CALL · [`$4ADD RclN`](calls/4A.md#s4ADD)

<a id="p00170E"></a>
### `00:170E` · offset `$0170E`

| Selector and name | Provenance |
|---|---|
| [`$4288 XName`](calls/42.md#s4288) | TI, TI SDK, Wilson |

- ◆ `02:69AE` CALL
- `04:46E1` CALL
- `04:4C10` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D17` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:69D3` CALL · [`$4891 DOREFFLAGS02`](calls/48.md#s4891)
- ◆ `07:6C2D` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `18:615A` CALL · [`$4AD1 StoX`](calls/4A.md#s4AD1)
- ◆ `18:6644` CALL · [`$4AE0 RclX`](calls/4A.md#s4AE0)
- ◆ `19:468A` CALL · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- ◆ `1A:72F4` CALL

<a id="p001712"></a>
### `00:1712` · offset `$01712`

| Selector and name | Provenance |
|---|---|
| [`$428B YName`](calls/42.md#s428B) | TI, TI SDK, Wilson |

- ◆ `18:6122` CALL · [`$4AC8 StoY`](calls/4A.md#s4AC8)
- ◆ `18:663A` CALL · [`$4ADA RclY`](calls/4A.md#s4ADA)

<a id="p001716"></a>
### `00:1716` · offset `$01716`

| Selector and name | Provenance |
|---|---|
| [`$428E TName`](calls/42.md#s428E) | TI, TI SDK, Wilson |

- `04:46E7` CALL
- ◆ `04:69F0` CALL · [`$4891 DOREFFLAGS02`](calls/48.md#s4891)
- ◆ `18:6152` CALL · [`$4ACE StoT`](calls/4A.md#s4ACE)

<a id="p001718"></a>
### `00:1718` · offset `$01718`

| Selector and name | Provenance |
|---|---|
| [`$4291 RealName`](calls/42.md#s4291) | WikiTI |

- ◆ `00:16F7` JR · [`$427C ThetaName`](calls/42.md#s427C)
- ◆ `00:16FB` JR · [`$427F RName`](calls/42.md#s427F)
- ◆ `00:1710` JR · [`$4288 XName`](calls/42.md#s4288)
- ◆ `00:1714` JR · [`$428B YName`](calls/42.md#s428B)
- ◆ `00:1716` fallthrough · [`$428E TName`](calls/42.md#s428E)
- ◆ `04:76B7` CALL · [`$4816 COORDISP`](calls/48.md#s4816), [`$489D PutXY`](calls/48.md#s489D)

<a id="p001721"></a>
### `00:1721` · offset `$01721`

| Selector and name | Provenance |
|---|---|
| [`$4294 SETesTOfps`](calls/42.md#s4294) | Wilson |

- `02:50C0` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:63AF` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$467B FourExec`](calls/46.md#s467B)
- `02:67BB` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67F6` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6923` CALL
- ◆ `02:6937` CALL
- `02:7B7A` CALL
- `02:7BB5` CALL
- ◆ `06:4D99` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:5082` CALL
- ◆ `19:4D2D` CALL
- `1A:697D` CALL
- `1A:6BF8` CALL
- ◆ `1A:7596` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p001728"></a>
### `00:1728` · offset `$01728`

| Selector and name | Provenance |
|---|---|
| [`$4297 MarkTempDirty`](calls/42.md#s4297) | WikiTI |

- `02:6726` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67A6` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6976` CALL
- `02:7C16` CALL
- `04:4AB5` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:7CA9` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:50B5` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:69DA` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `18:49BF` CALL
- ◆ `19:4D22` CALL

<a id="p00176C"></a>
### `00:176C` · offset `$0176C`

| Selector and name | Provenance |
|---|---|
| [`$429A OP1MOP2EXP`](calls/42.md#s429A) | Wilson |

- ◆ `00:0C46` CALL · [`$4072 FPAdd`](calls/40.md#s4072)
- ◆ `00:1106` CALL · [`$4111 CpOP1OP2`](calls/41.md#s4111)
- ◆ `02:6CA4` CALL
- ◆ `02:762B` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40D8 ATan2Rad`](calls/40.md#s40D8), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4), [`$40E7 ATan2`](calls/40.md#s40E7)

<a id="p001776"></a>
### `00:1776` · offset `$01776`

| Selector and name | Provenance |
|---|---|
| [`$429D OP1EXPMinusE`](calls/42.md#s429D) | Wilson |

- ◆ `00:177D` JR
- ◆ `02:6B00` CALL · [`$4E97 CAbs`](calls/4E.md#s4E97)
- ◆ `02:74F5` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `02:759E` CALL · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)

<a id="p00178A"></a>
### `00:178A` · offset `$0178A`

| Selector and name | Provenance |
|---|---|
| [`$42A0 CHKERRBREAK`](calls/42.md#s42A0) | Wilson |

- `02:45EB` CALL
- `02:6026` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6152` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `18:5974` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:6FFD` CALL · [`$4B70 BRKINC`](calls/4B.md#s4B70)
- ◆ `19:4D28` CALL
- ◆ `1C:4148` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F), [`$50A1 SendArcPacket`](calls/50.md#s50A1)
- ◆ `1C:42A7` CALL · [`$5092 GetVariableData`](calls/50.md#s5092)
- ◆ `1C:43AD` CALL · [`$4EFD Rec1stByteNC`](calls/4E.md#s4EFD)
- `1C:6564` CALL
- ◆ `1C:67F5` CALL
- `1C:6CBA` CALL
- `1C:6F05` CALL
- `1D:71F9` CALL

<a id="p00179C"></a>
### `00:179C` · offset `$0179C`

| Selector and name | Provenance |
|---|---|
| [`$42A3 IsA2ByteTok`](calls/42.md#s42A3) | TI, TI SDK, WikiTI |

**[Application callers](applications.md#sitelist)** 2 sites for $42A3, including Symbolic at `15:4864` (3×), Symbolic at `15:48DD` (3×).

- `06:430C` CALL
- ◆ `18:414C` CALL
- `18:4788` CALL
- `18:537D` CALL
- ◆ `18:7305` CALL · [`$4B49 AHEADEQUAL`](calls/4B.md#s4B49), [`$4B4C PARSAHEADS`](calls/4B.md#s4B4C), [`$4B4F PARSAHEAD`](calls/4B.md#s4B4F)
- ◆ `18:7678` CALL

<a id="p0017B4"></a>
### `00:17B4` · offset `$017B4`

| Selector and name | Provenance |
|---|---|
| [`$42A6 GETLASTENTRY`](calls/42.md#s42A6) | Wilson |

- `03:4847` CALL · [`$4759 CallCommon`](calls/47.md#s4759)
- `06:6ECC` CALL
- `18:7A18` CALL

<a id="p0017CF"></a>
### `00:17CF` · offset `$017CF`

| Selector and name | Provenance |
|---|---|
| [`$42A9 GETLASTENTRYPTR`](calls/42.md#s42A9) | Wilson |

- ◆ `00:17C5` JR · [`$42A6 GETLASTENTRY`](calls/42.md#s42A6)
- `18:78B1` CALL

<a id="p0017E5"></a>
### `00:17E5` · offset `$017E5`

| Selector and name | Provenance |
|---|---|
| [`$42AC REGCLRCHNG`](calls/42.md#s42AC) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p00183A"></a>
### `00:183A` · offset `$0183A`

| Selector and name | Provenance |
|---|---|
| [`$49F0 CheckSplitFlag`](calls/49.md#s49F0) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:06EA` CALL · [`$4033 NewContext0`](calls/40.md#s4033)
- ◆ `00:17DB` CALL
- ◆ `00:1868` CALL · [`$42AF RESETWINTOP`](calls/42.md#s42AF)
- ◆ `01:599C` CALL · [`$4528 whomeup`](calls/45.md#s4528)
- ◆ `01:5B97` CALL · [`$4543 ClrLCD`](calls/45.md#s4543)
- ◆ `01:600A` CALL · [`$4579 rstrShadow`](calls/45.md#s4579)
- ◆ `03:43C6` CALL · [`$4747 GetK`](calls/47.md#s4747)
- ◆ `03:43E5` CALL
- ◆ `03:45CE` CALL
- `03:6097` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:65A0` CALL
- ◆ `04:44FC` CALL · [`$4BB5 CentCursor`](calls/4B.md#s4BB5)
- ◆ `04:4860` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:61AB` CALL · [`$5071 BufCpy`](calls/50.md#s5071)
- ◆ `04:61F2` CALL · [`$486D DRAWSPLITLINE`](calls/48.md#s486D)
- ◆ `04:66A6` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- ◆ `04:75F9` CALL · [`$4BE8 setPenX`](calls/4B.md#s4BE8), [`$4BEB setPenY`](calls/4B.md#s4BEB)
- ◆ `04:7BD7` CALL · [`$48B5 PixelTest`](calls/48.md#s48B5), [`$48B8 PixelCmd`](calls/48.md#s48B8)
- ◆ `05:4305` CALL
- ◆ `05:5446` CALL
- ◆ `05:5C31` CALL
- ◆ `05:62FD` CALL
- ◆ `05:6316` CALL
- ◆ `06:5C8A` CALL · [`$499F setwinabove`](calls/49.md#s499F)
- ◆ `06:6B19` CALL · [`$4FD5 JForceYEqu`](calls/4F.md#s4FD5)
- ◆ `06:6C50` CALL
- ◆ `06:6C6F` CALL
- ◆ `06:6C8E` CALL
- `06:6DE6` CALL
- ◆ `06:6FCA` CALL · [`$49C9 AutoSelect`](calls/49.md#s49C9)
- `06:702E` CALL · [`$49C9 AutoSelect`](calls/49.md#s49C9)
- ◆ `07:545F` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59)
- ◆ `07:5470` CALL · [`$4A5C TblScreenUp`](calls/4A.md#s4A5C)
- ◆ `18:7732` CALL
- ◆ `19:448E` CALL
- ◆ `19:58FB` CALL
- ◆ `19:5A51` CALL
- `1A:7B71` CALL · [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC)
- ◆ `1A:7B9A` CALL

<a id="p001866"></a>
### `00:1866` · offset `$01866`

| Selector and name | Provenance |
|---|---|
| [`$42AF RESETWINTOP`](calls/42.md#s42AF) | Wilson |

- `03:56DC` CALL
- ◆ `06:5D08` CALL · [`$49A2 disarmScroll`](calls/49.md#s49A2)
- ◆ `06:6AC6` CALL
- ◆ `06:6AEC` CALL · [`$4FD5 JForceYEqu`](calls/4F.md#s4FD5)
- `18:5981` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:7725` CALL
- `18:77A9` CALL
- `18:7973` CALL
- `19:6E00` CALL
- ◆ `19:72E6` CALL · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- ◆ `1B:51FF` CALL

<a id="p00187F"></a>
### `00:187F` · offset `$0187F`

| Selector and name | Provenance |
|---|---|
| [`$42B2 LCDSetYAutoInc`](calls/42.md#s42B2) | WikiTI |

- ◆ `01:55E5` CALL
- ◆ `04:4233` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)
- ◆ `04:6211` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- ◆ `04:66C6` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- ◆ `07:54E5` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:5505` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:5535` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `19:613F` CALL · [`$4C7B SaveDisp`](calls/4C.md#s4C7B)
- ◆ `1B:61A3` CALL
- ◆ `1B:61B7` CALL
- ◆ `1B:6593` CALL · [`$4D5C ClearRect`](calls/4D.md#s4D5C), [`$4D5F InvertRect`](calls/4D.md#s4D5F), [`$4D62 FillRect`](calls/4D.md#s4D62)
- ◆ `1B:6713` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)
- ◆ `1C:4097` CALL · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD)

<a id="p001889"></a>
### `00:1889` · offset `$01889`

| Selector and name | Provenance |
|---|---|
| [`$42B5 LCDSetXAutoInc`](calls/42.md#s42B5) | WikiTI |

- ◆ `01:55E0` CALL · [`$44FE sOK`](calls/44.md#s44FE)
- ◆ `01:563B` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:5D33` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5F83` CALL · [`$4570 RunIndicOff`](calls/45.md#s4570)
- ◆ `01:5F97` CALL · [`$4570 RunIndicOff`](calls/45.md#s4570)
- ◆ `01:60CF` CALL
- ◆ `01:635C` CALL · [`$4CED ClearRow`](calls/4C.md#s4CED)
- ◆ `01:6613` CALL
- ◆ `01:6625` CALL
- ◆ `04:423B` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)
- ◆ `04:66F7` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- ◆ `07:54ED` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:550D` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `07:5546` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C), [`$4A62 ScreenUpDown`](calls/4A.md#s4A62), [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29)
- ◆ `1B:61B2` CALL
- ◆ `1B:61C7` CALL
- ◆ `1B:6633` CALL · [`$4D5C ClearRect`](calls/4D.md#s4D5C), [`$4D5F InvertRect`](calls/4D.md#s4D5F), [`$4D62 FillRect`](calls/4D.md#s4D62)
- ◆ `1B:689F` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)
- ◆ `1B:73B7` CALL · [`$4DC2 ProcessMouseColumns`](calls/4D.md#s4DC2)

<a id="p00188E"></a>
### `00:188E` · offset `$0188E`

| Selector and name | Provenance |
|---|---|
| [`$42B8 ISO1NONTLSTorPROG`](calls/42.md#s42B8) | Wilson |

- ◆ `07:5142` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- `07:772D` CALL

<a id="p001896"></a>
### `00:1896` · offset `$01896`

| Selector and name | Provenance |
|---|---|
| [`$42BB ISO1NONTEMPLST`](calls/42.md#s42BB) | Wilson |

- ◆ `00:1895` fallthrough · [`$42B8 ISO1NONTLSTorPROG`](calls/42.md#s42B8)
- ◆ `00:1BE1` CALL
- ◆ `07:5686` CALL
- ◆ `07:56B1` CALL
- ◆ `18:5F5B` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:63EC` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `1C:49B5` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:49F3` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:5D13` CALL
- `1D:7EFE` CALL

<a id="p00189C"></a>
### `00:189C` · offset `$0189C`

| Selector and name | Provenance |
|---|---|
| [`$42BE IS_A_LSTorCLST`](calls/42.md#s42BE) | Wilson |

- ◆ `00:1A8B` CALL
- ◆ `00:1ACA` CALL
- ◆ `00:1FD9` CALL · [`$4354 DELVARIO`](calls/43.md#s4354)
- ◆ `00:20AF` CALL · [`$4363 IsFixedName`](calls/43.md#s4363)
- ◆ `07:5137` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- ◆ `07:51BA` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- ◆ `07:525D` CALL
- ◆ `07:5278` CALL
- ◆ `07:5293` CALL
- `07:76E6` CALL
- ◆ `18:5E48` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:66ED` CALL · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `18:755C` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `19:5194` CALL
- `19:6AC1` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6AD4` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1C:6E63` CALL
- ◆ `1D:6A41` CALL
- `1D:6C5C` CALL
- `1D:6D12` CALL

<a id="p0018A2"></a>
### `00:18A2` · offset `$018A2`

| Selector and name | Provenance |
|---|---|
| [`$42C1 CHK_HL_999`](calls/42.md#s42C1) | Wilson |

- `02:55F5` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6132` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `18:6CC3` CALL

<a id="p0018C3"></a>
### `00:18C3` · offset `$018C3`

| Selector and name | Provenance |
|---|---|
| [`$42C4 Equ_or_NewEqu`](calls/42.md#s42C4) | TI, TI SDK |

- ◆ `04:6289` CALL · [`$4873 FNDDB`](calls/48.md#s4873), [`$4876 AllEq`](calls/48.md#s4876), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- ◆ `06:5EB7` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- ◆ `18:5F03` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:5FF8` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:6F73` CALL · [`$4B6A STTMPEQ`](calls/4B.md#s4B6A)
- `19:7130` CALL
- ◆ `1C:4CF9` CALL

<a id="p0018DF"></a>
### `00:18DF` · offset `$018DF`

| Selector and name | Provenance |
|---|---|
| [`$42C7 ErrD_OP1NotPos`](calls/42.md#s42C7) | TI, TI SDK |

- ◆ `00:18F0` CALL · [`$42D0 ErrD_OP1_LE_0`](calls/42.md#s42D0)
- ◆ `02:6515` CALL
- `02:65F5` CALL
- ◆ `02:6CCE` CALL
- ◆ `02:6CD3` CALL · [`$409C SqRoot`](calls/40.md#s409C)
- ◆ `02:6DB3` CALL · [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:7804` CALL · [`$40F0 ACosH`](calls/40.md#s40F0)
- `18:625F` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `1A:43C6` CALL
- `1A:46C0` CALL
- `1A:46C9` JP
- `1A:5048` CALL
- `1A:504E` CALL
- `1A:5E9F` CALL
- `1A:6EC6` JP

<a id="p0018E6"></a>
### `00:18E6` · offset `$018E6`

| Selector and name | Provenance |
|---|---|
| [`$42CA ErrD_OP1Not_R`](calls/42.md#s42CA) | TI, TI SDK, Wilson |

- ◆ `1A:65BA` CALL

<a id="p0018EB"></a>
### `00:18EB` · offset `$018EB`

| Selector and name | Provenance |
|---|---|
| [`$42CD ErrD_OP1NotPosInt`](calls/42.md#s42CD) | TI, TI SDK, Wilson |

- `02:453E` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5595` CALL
- `02:6764` JP
- ◆ `02:7A8A` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `04:5B03` CALL
- ◆ `04:7BEF` CALL
- `05:5F6D` CALL
- `05:60BC` CALL
- `18:5009` CALL
- ◆ `18:6128` CALL · [`$4ACB StoN`](calls/4A.md#s4ACB)
- `18:62BF` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `1A:464C` CALL
- `1A:6904` CALL

<a id="p0018F0"></a>
### `00:18F0` · offset `$018F0`

| Selector and name | Provenance |
|---|---|
| [`$42D0 ErrD_OP1_LE_0`](calls/42.md#s42D0) | TI, TI SDK, Wilson |

- `07:714D` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:62BC` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `19:75A7` CALL
- ◆ `19:75DF` CALL
- ◆ `1A:42DB` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:441A` CALL
- `1A:476A` CALL
- `1A:47BB` CALL
- ◆ `1A:480F` CALL
- ◆ `1A:4849` CALL
- ◆ `1A:4979` CALL
- `1A:49A3` CALL
- `1A:4BE7` CALL
- `1A:4BED` CALL
- `1A:5042` CALL
- `1A:53AF` CALL
- `1A:6901` CALL
- `1A:6B88` CALL

<a id="p0018F3"></a>
### `00:18F3` · offset `$018F3`

| Selector and name | Provenance |
|---|---|
| [`$42D3 ErrD_OP1_0`](calls/42.md#s42D3) | TI, TI SDK, Wilson |

- `00:18F0` fallthrough · [`$42D0 ErrD_OP1_LE_0`](calls/42.md#s42D0)
- `02:6413` CALL · [`$467B FourExec`](calls/46.md#s467B)
- ◆ `02:6518` JP
- `02:65F8` CALL
- `02:67C4` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6DB9` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)
- ◆ `02:7A7F` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `04:7CE0` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `18:621D` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:625C` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `1A:6733` CALL
- `1A:6769` CALL
- `1A:70D7` CALL

<a id="p0018F9"></a>
### `00:18F9` · offset `$018F9`

| Selector and name | Provenance |
|---|---|
| [`$42D6 FINDSYM_GET_SIZE`](calls/42.md#s42D6) | Wilson |

- `06:7014` CALL · [`$49C9 AutoSelect`](calls/49.md#s49C9)
- `1A:4667` CALL
- ◆ `1C:63F7` CALL · [`$4F1E CompactReceivedElements`](calls/4F.md#s4F1E)

<a id="p001903"></a>
### `00:1903` · offset `$01903`

| Selector and name | Provenance |
|---|---|
| [`$42D9 STO_STATVAR`](calls/42.md#s42D9) | Wilson |

- `03:4AD3` CALL · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- ◆ `1A:539E` JP
- `1A:53AC` CALL
- `1A:53D3` CALL
- `1A:540B` CALL
- ◆ `1A:6466` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:646E` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:6686` CALL
- ◆ `1A:678D` CALL
- ◆ `1A:67CA` CALL
- `1A:6E61` CALL
- `1A:6E69` CALL
- `1A:6E71` CALL
- `1A:6E81` CALL
- `1A:6EE5` CALL
- `1A:6F40` CALL
- `1A:6F48` CALL
- `1A:714E` CALL
- `1A:7159` CALL
- `1A:716A` CALL
- ◆ `1A:74A8` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:74D4` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:74F1` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:751C` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:7524` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:752C` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:7534` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:753C` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:7A07` CALL
- `1A:7A2B` CALL
- `1A:7A4D` CALL

<a id="p00190F"></a>
### `00:190F` · offset `$0190F`

| Selector and name | Provenance |
|---|---|
| [`$42DC Rcl_StatVar`](calls/42.md#s42DC) | TI, TI SDK, Wilson |

- `03:457C` CALL · [`$474A setTitlE`](calls/47.md#s474A), [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `03:45F2` CALL
- `18:7D14` CALL
- ◆ `1A:7427` CALL

<a id="p001914"></a>
### `00:1914` · offset `$01914`

| Selector and name | Provenance |
|---|---|
| [`$42DF CkOP2Real`](calls/42.md#s42DF) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p001923"></a>
### `00:1923` · offset `$01923`

| Selector and name | Provenance |
|---|---|
| [`$4FA8 Bit_VertSplit`](calls/4F.md#s4FA8) | TI, TI SDK, WikiTI, Wilson |

- ◆ `01:5D59` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5EDC` CALL · [`$4567 vputsnG`](calls/45.md#s4567)
- ◆ `02:5008` CALL
- ◆ `03:6009` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:65A7` CALL
- `03:6852` CALL · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- ◆ `04:4271` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)
- `04:479D` CALL · [`$480D GDISPTOKEN`](calls/48.md#s480D)
- ◆ `04:486A` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:504D` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5872` CALL
- ◆ `04:5FC1` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- ◆ `04:6185` CALL · [`$4BD3 GRBUFCPY_V`](calls/4B.md#s4BD3)
- ◆ `04:61D7` CALL · [`$486D DRAWSPLITLINE`](calls/48.md#s486D)
- ◆ `04:6222` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- ◆ `04:6232` CALL · [`$4870 RestoreDisp`](calls/48.md#s4870)
- ◆ `04:66B0` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- ◆ `04:66DD` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- ◆ `04:66EA` CALL · [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9)
- ◆ `04:6833` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:75E8` CALL · [`$4BE8 setPenX`](calls/4B.md#s4BE8)
- ◆ `04:7604` CALL · [`$4BEB setPenY`](calls/4B.md#s4BEB)
- ◆ `04:761E` CALL · [`$4BEE setPenT`](calls/4B.md#s4BEE)
- `04:7659` CALL
- ◆ `04:779D` CALL
- ◆ `04:77BC` CALL
- `04:7865` CALL · [`$48A0 PUTEQUNO`](calls/48.md#s48A0)
- `04:7880` CALL · [`$48A0 PUTEQUNO`](calls/48.md#s48A0)
- ◆ `04:78B0` CALL · [`$4BF4 PutAns`](calls/4B.md#s4BF4)
- `04:793C` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- ◆ `04:7AE6` CALL · [`$48A3 PDspGrph`](calls/48.md#s48A3)
- ◆ `04:7BDE` CALL · [`$48B5 PixelTest`](calls/48.md#s48B5), [`$48B8 PixelCmd`](calls/48.md#s48B8)
- ◆ `05:5A71` CALL
- ◆ `05:5A76` CALL
- ◆ `05:5AAD` CALL
- ◆ `05:5B8B` CALL · [`$48DC DspCurTbl`](calls/48.md#s48DC)
- `05:5D15` CALL
- ◆ `05:5EFE` CALL
- ◆ `05:61E1` CALL
- `05:62D9` CALL
- ◆ `05:6323` CALL
- ◆ `05:6356` CALL
- ◆ `05:6368` CALL · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- ◆ `05:64AB` CALL · [`$48EB DispTblTop`](calls/48.md#s48EB)
- `05:64D0` CALL · [`$48EB DispTblTop`](calls/48.md#s48EB)
- `05:64F7` CALL · [`$48EB DispTblTop`](calls/48.md#s48EB)
- ◆ `05:650F` CALL
- ◆ `05:6521` CALL
- `05:6546` CALL
- `05:663A` CALL
- `05:6642` CALL
- `05:66C7` CALL
- ◆ `05:670E` CALL
- ◆ `05:6754` CALL
- ◆ `05:6BAD` CALL
- ◆ `05:6E39` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- ◆ `06:74F4` CALL
- `06:7541` CALL
- ◆ `06:75CB` CALL
- ◆ `07:547D` CALL · [`$4A59 TblScreenDn`](calls/4A.md#s4A59), [`$4A5C TblScreenUp`](calls/4A.md#s4A5C)
- `07:732F` CALL
- `07:7358` CALL
- `18:671D` CALL · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- ◆ `19:692D` CALL · [`$508F ForceFullScreen`](calls/50.md#s508F)

<a id="p001928"></a>
### `00:1928` · offset `$01928`

| Selector and name | Provenance |
|---|---|
| [`$42E2 GET_X_INDIRECT`](calls/42.md#s42E2) | Wilson |

- `03:654E` CALL
- `03:675E` CALL
- ◆ `1A:7550` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:7556` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76F8` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:771C` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7771` CALL
- `1A:778C` CALL
- `1A:77EC` CALL
- ◆ `1A:7864` CALL
- `1A:7AA2` CALL

<a id="p001944"></a>
### `00:1944` · offset `$01944`

| Selector and name | Provenance |
|---|---|
| [`$4F54 GetBytePaged`](calls/4F.md#s4F54) | WikiTI |

- ◆ `1B:769B` CALL · [`$4F51 GetHookByte`](calls/4F.md#s4F51)

<a id="p001982"></a>
### `00:1982` · offset `$01982`

| Selector and name | Provenance |
|---|---|
| [`$492D IsEditEmpty`](calls/49.md#s492D) | TI, TI SDK, Wilson |

- `03:46C2` CALL
- `03:47A0` CALL
- ◆ `03:4A97` CALL · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- `04:45CE` CALL · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:45DA` CALL · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `05:511E` CALL
- `05:5145` CALL
- `05:5691` CALL
- `05:585E` CALL
- `05:5880` CALL
- `05:5954` CALL
- ◆ `06:6E4B` CALL
- ◆ `06:709C` CALL
- `06:70BE` CALL
- ◆ `18:786F` CALL
- ◆ `18:79E2` CALL
- `19:4371` CALL
- `1B:5901` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- ◆ `1B:5BFB` CALL

<a id="p001986"></a>
### `00:1986` · offset `$01986`

| Selector and name | Provenance |
|---|---|
| [`$4930 IsAtTop`](calls/49.md#s4930) | Wilson |

- ◆ `00:1985` fallthrough · [`$492D IsEditEmpty`](calls/49.md#s492D)
- ◆ `03:486A` CALL · [`$475C CommonKeys`](calls/47.md#s475C)
- ◆ `06:4344` CALL · [`$4903 BufLeft`](calls/49.md#s4903)
- ◆ `06:44DC` CALL · [`$4939 JcursorFirst`](calls/49.md#s4939)
- ◆ `06:46DE` CALL · [`$4951 FDISPBOL1`](calls/49.md#s4951)
- `06:6D51` CALL
- `06:6D78` CALL
- `06:6E50` CALL
- `06:6EC2` CALL
- `1B:593C` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- ◆ `1B:5AC3` CALL · [`$4CF0 LocatePreviousEditorToken`](calls/4C.md#s4CF0)

<a id="p00198F"></a>
### `00:198F` · offset `$0198F`

| Selector and name | Provenance |
|---|---|
| [`$4933 IsAtBtm`](calls/49.md#s4933) | Wilson |

- ◆ `00:1982` CALL · [`$492D IsEditEmpty`](calls/49.md#s492D)
- ◆ `05:7ADC` CALL · [`$45C7 showCursor`](calls/45.md#s45C7)
- `06:6CF8` CALL

<a id="p001996"></a>
### `00:1996` · offset `$01996`

| Selector and name | Provenance |
|---|---|
| [`$400C CpHLDE`](calls/40.md#s400C) | TI, TI SDK, WikiTI, Wilson |

- `00:0565` CALL · [`$4021 MonForceKey`](calls/40.md#s4021), [`$4024 SendKPress`](calls/40.md#s4024)
- ◆ `00:098E` CALL
- ◆ `00:09A7` CALL
- ◆ `00:198D` JR · [`$4930 IsAtTop`](calls/49.md#s4930)
- ◆ `00:1993` fallthrough · [`$4933 IsAtBtm`](calls/49.md#s4933)
- ◆ `01:5807` CALL · [`$4519 putbuf1`](calls/45.md#s4519)
- ◆ `01:58B4` CALL · [`$451C wputc`](calls/45.md#s451C)
- ◆ `01:58D6` CALL · [`$451C wputc`](calls/45.md#s451C)
- ◆ `01:58E7` CALL · [`$451C wputc`](calls/45.md#s451C)
- ◆ `01:597F` CALL · [`$4525 wdispEOL`](calls/45.md#s4525)
- `01:6230` CALL · [`$459A PUTBPATBUF2`](calls/45.md#s459A), [`$45A0 putbPAT`](calls/45.md#s45A0)
- ◆ `01:63E8` CALL · [`$45B8 finishoutput`](calls/45.md#s45B8)
- ◆ `02:4985` CALL · [`$4651 LSUM`](calls/46.md#s4651)
- ◆ `02:499D` CALL · [`$4654 CUMSUM`](calls/46.md#s4654)
- `02:6091` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:60F4` CALL
- ◆ `03:4E0D` CALL · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:6745` CALL
- `03:6930` JP
- ◆ `03:6A0C` CALL · [`$47CB HEAP_SORT`](calls/47.md#s47CB)
- ◆ `03:6A54` CALL · [`$47CB HEAP_SORT`](calls/47.md#s47CB)
- `04:5CF6` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$482E RSTGFLAGS`](calls/48.md#s482E)
- `05:4F20` CALL
- `05:5178` CALL
- `05:5366` CALL · [`$48D0 dsplsts`](calls/48.md#s48D0)
- `05:5417` CALL
- ◆ `05:5478` CALL
- `05:5497` CALL
- ◆ `05:5558` CALL
- ◆ `05:5572` CALL
- ◆ `05:557A` CALL
- `05:5B1A` JP
- ◆ `06:437F` CALL · [`$4906 BufRight`](calls/49.md#s4906)
- ◆ `06:43C8` CALL · [`$490C bufQueueChar`](calls/49.md#s490C)
- ◆ `06:43E1` CALL
- ◆ `06:43FC` CALL · [`$490F BufReplace`](calls/49.md#s490F)
- ◆ `06:4419` CALL · [`$490F BufReplace`](calls/49.md#s490F)
- ◆ `06:4453` CALL · [`$4912 BufDelete`](calls/49.md#s4912)
- ◆ `06:4463` CALL · [`$491B BUFPEEK2`](calls/49.md#s491B)
- ◆ `06:44C5` JP · [`$492A isEditFull`](calls/49.md#s492A)
- ◆ `06:45EC` CALL · [`$4945 cursorUp`](calls/49.md#s4945)
- ◆ `06:462D` CALL · [`$4948 CursorDown`](calls/49.md#s4948)
- ◆ `06:4644` CALL · [`$4CD8 SeekErrorOffset`](calls/4C.md#s4CD8)
- ◆ `06:467C` CALL · [`$494E InsDisp`](calls/49.md#s494E)
- `06:474F` CALL
- ◆ `06:4830` CALL · [`$4969 SetEmptyEditPtr`](calls/49.md#s4969)
- `06:51DA` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:51EB` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5223` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:534F` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5386` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:53F5` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5430` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:54F1` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5BDE` CALL · [`$499C formScrollUp`](calls/49.md#s499C)
- ◆ `07:44F3` CALL · [`$4A0B TokToKey`](calls/4A.md#s4A0B)
- ◆ `07:44FF` CALL · [`$4A0B TokToKey`](calls/4A.md#s4A0B)
- `07:450B` CALL · [`$4A0B TokToKey`](calls/4A.md#s4A0B)
- `07:5B1A` CALL
- `07:5B26` CALL
- ◆ `07:605E` JP
- ◆ `07:607C` CALL
- ◆ `07:6CCC` CALL
- `07:6CE2` CALL
- `18:47A6` CALL
- `18:7161` CALL
- `18:71A9` CALL
- `19:51C0` CALL
- `1A:4555` CALL
- `1A:64C4` CALL
- `1A:6A1D` CALL
- `1A:6AF9` CALL
- `1A:6BAA` CALL
- `1A:6CE7` CALL
- `1A:7765` CALL
- ◆ `1A:77AB` CALL
- `1A:78F9` CALL
- `1A:7A77` CALL
- ◆ `1B:5AF7` CALL · [`$4CD2 RenderBeforeCursor`](calls/4C.md#s4CD2), [`$4CF0 LocatePreviousEditorToken`](calls/4C.md#s4CF0)
- `1B:5E1C` CALL · [`$4CD5 MeasureEditorToken`](calls/4C.md#s4CD5), [`$4CF9 DrawEditorTokenBackward`](calls/4C.md#s4CF9)
- ◆ `1B:5F0D` CALL · [`$4CFC SeekEditorStart`](calls/4C.md#s4CFC)
- ◆ `1B:5F4E` CALL · [`$4CFF SeekEditorEnd`](calls/4C.md#s4CFF)
- ◆ `1B:5FA0` CALL
- `1C:4102` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- `1C:4E13` CALL
- `1C:5187` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:6492` CALL · [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1C:6E90` CALL

<a id="p00199C"></a>
### `00:199C` · offset `$0199C`

| Selector and name | Provenance |
|---|---|
| [`$4C3C ExecuteNewPrgm`](calls/4C.md#s4C3C) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p0019CC"></a>
### `00:19CC` · offset `$019CC`

| Selector and name | Provenance |
|---|---|
| [`$5011 FillBasePageTable`](calls/50.md#s5011) | WikiTI |

- `1C:729F` CALL
- `1C:7C35` CALL
- `1D:62FF` CALL

<a id="p001A1C"></a>
### `00:1A1C` · offset `$01A1C`

| Selector and name | Provenance |
|---|---|
| [`$42E5 MemChk`](calls/42.md#s42E5) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $42E5, including easydata.8xk at `15:4B29` (1×).

- ◆ `00:1BA0` CALL · [`$42FD EnoughMem`](calls/42.md#s42FD)
- ◆ `07:6CC6` CALL
- `19:532B` CALL · [`$5065 DispMenuTitle`](calls/50.md#s5065)
- ◆ `1C:6458` CALL · [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)

<a id="p001A2E"></a>
### `00:1A2E` · offset `$01A2E`

| Selector and name | Provenance |
|---|---|
| [`$42E8 CMPPRGNAMLEN1`](calls/42.md#s42E8) | Wilson |

- ◆ `18:6F79` CALL · [`$4B6A STTMPEQ`](calls/4B.md#s4B6A)

<a id="p001A31"></a>
### `00:1A31` · offset `$01A31`

| Selector and name | Provenance |
|---|---|
| [`$42EB CMPPRGNAMLEN`](calls/42.md#s42EB) | Wilson |

- `00:1BDC` CALL
- `00:1BE6` CALL
- ◆ `00:1C24` CALL · [`$430C CreateCplx`](calls/43.md#s430C), [`$430F CreateReal`](calls/43.md#s430F)
- ◆ `00:1C2A` CALL · [`$430C CreateCplx`](calls/43.md#s430C), [`$430F CreateReal`](calls/43.md#s430F)
- ◆ `03:67DA` CALL
- ◆ `07:5149` CALL · [`$4A44 FindAlphaUp`](calls/4A.md#s4A44), [`$4A47 FindAlphaDn`](calls/4A.md#s4A47)
- ◆ `07:5640` CALL
- ◆ `07:5647` CALL
- `19:6F92` CALL · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `1C:49B0` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:49BA` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:49F9` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4A00` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1D:7F04` CALL
- `1D:7F0B` CALL

<a id="p001A4F"></a>
### `00:1A4F` · offset `$01A4F`

| Selector and name | Provenance |
|---|---|
| [`$500E FindGroupSym`](calls/50.md#s500E) | WikiTI |

- ◆ `19:69E8` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- ◆ `19:72C7` CALL · [`$50C5 GroupAllVars`](calls/50.md#s50C5)

<a id="p001A53"></a>
### `00:1A53` · offset `$01A53`

| Selector and name | Provenance |
|---|---|
| [`$42EE FINDPROGSYM`](calls/42.md#s42EE) | Wilson |

- ◆ `00:17CA` CALL · [`$42A6 GETLASTENTRY`](calls/42.md#s42A6)
- ◆ `00:19A5` CALL · [`$4C3C ExecuteNewPrgm`](calls/4C.md#s4C3C)
- ◆ `06:47F7` CALL · [`$4963 setupEditCmd`](calls/49.md#s4963)
- ◆ `07:5740` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:5CA2` CALL
- `18:77C6` CALL
- ◆ `18:7882` CALL
- ◆ `18:78E2` CALL
- ◆ `18:78EF` CALL
- ◆ `18:7AE2` CALL
- ◆ `18:7AF1` CALL
- ◆ `18:7B0E` CALL
- `1B:7075` CALL
- `1C:715B` CALL

<a id="p001A59"></a>
### `00:1A59` · offset `$01A59`

| Selector and name | Provenance |
|---|---|
| [`$42F1 ChkFindSym`](calls/42.md#s42F1) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 22 sites for $42F1, including Symbolic at `15:4839` (1×), Omnicalc at `15:4090` (1×), Omnicalc at `15:40AB` (1×).

- ◆ `00:1760` CALL
- ◆ `00:2478` CALL
- `07:55B5` CALL · [`$5041 DeleteTempPrograms`](calls/50.md#s5041)
- ◆ `07:66FD` CALL · [`$50B9 Arc_Unarc2`](calls/50.md#s50B9)
- ◆ `07:7709` CALL
- ◆ `18:5A8D` CALL · [`$4AA4 GETPARSE`](calls/4A.md#s4AA4)
- ◆ `18:5AC8` CALL
- `19:5D57` CALL
- `19:6907` CALL
- `19:6B1E` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1B:6D5C` CALL
- ◆ `1C:481A` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:483D` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- ◆ `1C:4959` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:4A36` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:54FE` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5D69` CALL
- ◆ `1C:6B45` CALL
- `1C:79E8` CALL
- `1D:6C9D` CALL
- ◆ `1D:7CB9` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7D0D` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7ECF` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7EDA` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p001A5E"></a>
### `00:1A5E` · offset `$01A5E`

| Selector and name | Provenance |
|---|---|
| [`$42F4 FindSym`](calls/42.md#s42F4) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 4 sites for $42F4, including datamin1.8xk at `15:513F` (1×), datamin1.8xk at `15:5171` (3×), datamin2.8xk at `15:513F` (1×).

- ◆ `00:0010` JP
- `00:172C` RST `00:0010` · [`$4297 MarkTempDirty`](calls/42.md#s4297)
- `00:185F` RST `00:0010`
- ◆ `00:1A5C` fallthrough · [`$42F1 ChkFindSym`](calls/42.md#s42F1)
- `00:1FF8` RST `00:0010` · [`$4354 DELVARIO`](calls/43.md#s4354)
- `00:2488` RST `00:0010`
- `00:2493` RST `00:0010` · [`$4B67 FIND_E_UNDEF`](calls/4B.md#s4B67)
- `02:5839` RST `00:0010` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5AF8` RST `00:0010` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6585` RST `00:0010`
- `02:66F4` RST `00:0010` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6787` RST `00:0010` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:683D` RST `00:0010` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6885` RST `00:0010`
- `02:68A4` RST `00:0010`
- `02:7AF0` RST `00:0010` · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `02:7B00` RST `00:0010` · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `02:7B9D` RST `00:0010`
- `02:7BC4` RST `00:0010`
- `03:4AF5` RST `00:0010` · [`$4771 ReleaseBuffer`](calls/47.md#s4771)
- `03:4E25` RST `00:0010` · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:4E3E` RST `00:0010` · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:6411` RST `00:0010` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6BC1` RST `00:0010` · [`$47CE StoGDB2`](calls/47.md#s47CE)
- `04:49AB` RST `00:0010` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:49B6` RST `00:0010` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4D24` RST `00:0010` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:51C6` RST `00:0010`
- `04:5B6E` RST `00:0010`
- `04:6381` RST `00:0010` · [`$4873 FNDDB`](calls/48.md#s4873), [`$4876 AllEq`](calls/48.md#s4876), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- `04:6786` RST `00:0010`
- `04:6A06` RST `00:0010` · [`$4891 DOREFFLAGS02`](calls/48.md#s4891)
- `04:7068` RST `00:0010`
- `04:76C5` RST `00:0010` · [`$4816 COORDISP`](calls/48.md#s4816), [`$489D PutXY`](calls/48.md#s489D)
- `04:77E2` RST `00:0010`
- `04:7816` RST `00:0010` · [`$4BF1 TAN_EQU_DISP`](calls/4B.md#s4BF1)
- `05:465C` RST `00:0010`
- `05:479A` RST `00:0010`
- `05:4DC8` RST `00:0010`
- `05:5041` RST `00:0010`
- `05:510C` RST `00:0010`
- `05:5240` RST `00:0010`
- `05:55DD` RST `00:0010`
- `05:59E2` RST `00:0010`
- `05:59F3` RST `00:0010`
- `05:5A22` RST `00:0010`
- `05:5A35` RST `00:0010`
- `05:6FEC` RST `00:0010` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `06:4492` RST `00:0010` · [`$4924 setupEditEqu`](calls/49.md#s4924)
- `06:4825` RST `00:0010` · [`$4966 setEmptyEditEqu`](calls/49.md#s4966)
- `06:506A` RST `00:0010`
- `06:5FE1` RST `00:0010` · [`$49BD DisplstName`](calls/49.md#s49BD)
- `06:6F53` RST `00:0010` · [`$49C3 EditEqu`](calls/49.md#s49C3)
- `06:70B0` RST `00:0010`
- `06:71EC` RST `00:0010` · [`$49D2 GetEndVar`](calls/49.md#s49D2)
- `06:72CA` RST `00:0010` · [`$49D8 DispYPrompt2`](calls/49.md#s49D8)
- `06:73C8` RST `00:0010`
- `07:50D3` RST `00:0010` · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- `07:5115` RST `00:0010` · [`$4A41 RESTOREDATA`](calls/4A.md#s4A41)
- `07:52F0` RST `00:0010` · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)
- `07:5337` RST `00:0010` · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)
- `07:544F` RST `00:0010` · [`$4A56 ConvLrToLc`](calls/4A.md#s4A56)
- `07:5C83` RST `00:0010` · [`$4A71 RclRegEq`](calls/4A.md#s4A71), [`$4A74 initNamePrompt`](calls/4A.md#s4A74)
- `07:5CD1` RST `00:0010`
- `07:6E7B` RST `00:0010`
- `07:763A` RST `00:0010` · [`$4A20 DelRes`](calls/4A.md#s4A20)
- `18:6513` RST `00:0010` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:65FB` RST `00:0010`
- `18:6D58` RST `00:0010`
- `18:7504` RST `00:0010`
- `18:757E` RST `00:0010` · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:7D64` RST `00:0010`
- `18:7EF0` RST `00:0010`
- `19:44ED` RST `00:0010`
- `19:46B5` RST `00:0010` · [`$4B94 ITSOLVERB`](calls/4B.md#s4B94)
- `19:4701` RST `00:0010` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:6902` RST `00:0010`
- `19:6C6A` RST `00:0010` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:7289` RST `00:0010`
- `1A:62BC` RST `00:0010`
- `1A:6ACB` RST `00:0010`
- `1A:6E45` RST `00:0010`
- `1A:6FF0` RST `00:0010`
- `1A:7170` RST `00:0010`
- `1A:72F7` RST `00:0010`
- `1A:7333` RST `00:0010`
- `1A:7361` RST `00:0010`
- `1A:7513` RST `00:0010` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:78C7` RST `00:0010`
- `1B:5875` RST `00:0010`
- `1C:4AB9` RST `00:0010` · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:5548` RST `00:0010` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5DCA` RST `00:0010`
- `1C:5DDA` RST `00:0010`

<a id="p001B7A"></a>
### `00:1B7A` · offset `$01B7A`

| Selector and name | Provenance |
|---|---|
| [`$42F7 InsertMem`](calls/42.md#s42F7) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:1D9A` CALL · [`$433F CHKDELA`](calls/43.md#s433F)
- `07:4EC2` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- ◆ `07:4FA0` CALL · [`$4A2C InsertList`](calls/4A.md#s4A2C)
- `07:531B` CALL · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)
- ◆ `07:5405` CALL · [`$4A56 ConvLrToLc`](calls/4A.md#s4A56)
- ◆ `07:57D5` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:5833` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)

<a id="p001B84"></a>
### `00:1B84` · offset `$01B84`

| Selector and name | Provenance |
|---|---|
| [`$42FA InsertMemNoUpdateVAT`](calls/42.md#s42FA) | WikiTI |

- ◆ `00:1B7A` CALL · [`$42F7 InsertMem`](calls/42.md#s42F7)
- `07:4E73` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)

<a id="p001B9F"></a>
### `00:1B9F` · offset `$01B9F`

| Selector and name | Provenance |
|---|---|
| [`$42FD EnoughMem`](calls/42.md#s42FD) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 5 sites for $42FD, including conicgrz.8xk at `15:4122` (1×), datamin1.8xk at `15:426B` (1×), datamin2.8xk at `15:426B` (1×).

- ◆ `00:07CD` CALL
- ◆ `00:1C01` CALL · [`$4300 CMPMEMNEED`](calls/43.md#s4300)
- ◆ `00:2427` CALL · [`$448C ErrNotEnoughMem`](calls/44.md#s448C)
- ◆ `07:66C7` CALL · [`$4FDE UnarchiveVar`](calls/4F.md#s4FDE)
- `07:6986` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:6B33` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6CF3` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1C:4973` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)

<a id="p001BFC"></a>
### `00:1BFC` · offset `$01BFC`

| Selector and name | Provenance |
|---|---|
| [`$4300 CMPMEMNEED`](calls/43.md#s4300) | Wilson |

- ◆ `00:1C2E` CALL · [`$430C CreateCplx`](calls/43.md#s430C), [`$430F CreateReal`](calls/43.md#s430F)
- ◆ `00:1C66` CALL · [`$430C CreateCplx`](calls/43.md#s430C), [`$430F CreateReal`](calls/43.md#s430F)
- ◆ `1C:49BE` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1D:7CDD` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p001C06"></a>
### `00:1C06` · offset `$01C06`

| Selector and name | Provenance |
|---|---|
| [`$4303 CREATEPVAR4`](calls/43.md#s4303) | Wilson |

- `1C:4A04` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1D:7CE8` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p001C33"></a>
### `00:1C33` · offset `$01C33`

| Selector and name | Provenance |
|---|---|
| [`$4306 CREATEPVAR3`](calls/43.md#s4306) | Wilson |

- ◆ `00:1C07` JR · [`$4303 CREATEPVAR4`](calls/43.md#s4303)
- ◆ `00:1C31` fallthrough · [`$430C CreateCplx`](calls/43.md#s430C), [`$430F CreateReal`](calls/43.md#s430F)

<a id="p001C6B"></a>
### `00:1C6B` · offset `$01C6B`

| Selector and name | Provenance |
|---|---|
| [`$4309 CREATEVAR3`](calls/43.md#s4309) | Wilson |

- ◆ `00:1C69` fallthrough · [`$430C CreateCplx`](calls/43.md#s430C), [`$430F CreateReal`](calls/43.md#s430F)
- ◆ `1C:4A09` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1D:7CED` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p001C99"></a>
### `00:1C99` · offset `$01C99`

| Selector and name | Provenance |
|---|---|
| [`$430C CreateCplx`](calls/43.md#s430C) | TI, TI SDK, WikiTI, Wilson |

- `18:641E` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)

<a id="p001CA1"></a>
### `00:1CA1` · offset `$01CA1`

| Selector and name | Provenance |
|---|---|
| [`$430F CreateReal`](calls/43.md#s430F) | TI, TI SDK, WikiTI, Wilson |

- ◆ `07:5098` CALL · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- ◆ `18:5F3E` CALL
- ◆ `18:64AA` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:75E1` CALL

<a id="p001CA8"></a>
### `00:1CA8` · offset `$01CA8`

| Selector and name | Provenance |
|---|---|
| [`$4312 CreateTempRList`](calls/43.md#s4312) | WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4312, including easydata.8xk at `14:60E1` (1×).

- `02:53ED` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:59B3` CALL · [`$466F CREATETLIST`](calls/46.md#s466F)
- `02:613F` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6759` CALL
- `02:6893` CALL
- `02:7B74` CALL
- `18:6AB3` CALL
- `1A:455C` CALL

<a id="p001CAE"></a>
### `00:1CAE` · offset `$01CAE`

| Selector and name | Provenance |
|---|---|
| [`$4315 CreateRList`](calls/43.md#s4315) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4315, including datamin1.8xk at `15:5153` (2×), datamin2.8xk at `15:5153` (2×), easydata.8xk at `14:4F3C` (6×).

- ◆ `00:1CAD` fallthrough · [`$4312 CreateTempRList`](calls/43.md#s4312)
- `05:507E` CALL
- `05:5995` CALL
- `18:6465` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:64ED` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6B7B` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:71C3` CALL
- `18:7614` CALL
- ◆ `19:44FD` CALL
- ◆ `1A:72EB` CALL

<a id="p001CD7"></a>
### `00:1CD7` · offset `$01CD7`

| Selector and name | Provenance |
|---|---|
| [`$4318 CreateTempCList`](calls/43.md#s4318) | WikiTI |

- ◆ `02:59B7` CALL · [`$466F CREATETLIST`](calls/46.md#s466F)
- `18:6AAE` CALL

<a id="p001CDD"></a>
### `00:1CDD` · offset `$01CDD`

| Selector and name | Provenance |
|---|---|
| [`$431B CreateCList`](calls/43.md#s431B) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:1CDC` fallthrough · [`$4318 CreateTempCList`](calls/43.md#s4318)
- `18:6419` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6B7F` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)

<a id="p001CE3"></a>
### `00:1CE3` · offset `$01CE3`

| Selector and name | Provenance |
|---|---|
| [`$431E CreateTempRMat`](calls/43.md#s431E) | WikiTI |

- `02:45AB` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5871` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:59AA` CALL
- `02:5C3E` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `18:6A6C` CALL
- ◆ `1A:6567` CALL
- `1A:6A29` CALL
- `1A:6BEB` CALL
- `1A:6FD5` CALL

<a id="p001CE9"></a>
### `00:1CE9` · offset `$01CE9`

| Selector and name | Provenance |
|---|---|
| [`$4321 CreateRMat`](calls/43.md#s4321) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:1CE8` fallthrough · [`$431E CreateTempRMat`](calls/43.md#s431E)
- `18:64D5` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:7143` CALL
- `18:75FA` CALL

<a id="p001CF1"></a>
### `00:1CF1` · offset `$01CF1`

| Selector and name | Provenance |
|---|---|
| [`$4324 CreateTempString`](calls/43.md#s4324) | WikiTI, Wilson |

- `02:5690` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5AE7` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:62B5` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- ◆ `18:5D03` CALL · [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8)
- `1A:78E9` CALL

<a id="p001CF7"></a>
### `00:1CF7` · offset `$01CF7`

| Selector and name | Provenance |
|---|---|
| [`$4327 CreateStrng`](calls/43.md#s4327) | TI, TI SDK, Wilson |

- ◆ `00:1CF6` fallthrough · [`$4324 CreateTempString`](calls/43.md#s4324)
- `03:644B` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `06:5C25` CALL
- `18:64E1` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:762E` CALL
- ◆ `1A:78CE` CALL

<a id="p001CF9"></a>
### `00:1CF9` · offset `$01CF9`

| Selector and name | Provenance |
|---|---|
| [`$4E70 CreateVar`](calls/4E.md#s4E70) | WikiTI |

- ◆ `00:19C0` CALL · [`$4C3C ExecuteNewPrgm`](calls/4C.md#s4C3C)
- ◆ `00:1CF7` fallthrough · [`$4327 CreateStrng`](calls/43.md#s4327)
- ◆ `00:1D12` JR · [`$4330 CreateEqu`](calls/43.md#s4330)
- ◆ `00:1D19` JR · [`$4333 CreatePict`](calls/43.md#s4333)
- ◆ `00:1D1D` JR · [`$4336 CreateGDB`](calls/43.md#s4336)
- ◆ `00:1D21` JR · [`$4E6A CreateAppVar`](calls/4E.md#s4E6A)
- ◆ `00:1D25` JR · [`$4E6D CreateProtProg`](calls/4E.md#s4E6D)
- ◆ `00:1D29` JR · [`$4339 CreateProg`](calls/43.md#s4339)

<a id="p001D05"></a>
### `00:1D05` · offset `$01D05`

| Selector and name | Provenance |
|---|---|
| [`$432A Create0Equ`](calls/43.md#s432A) | TI, TI SDK, WikiTI, Wilson |

- `03:6DF0` CALL
- ◆ `19:4216` CALL
- ◆ `19:4222` CALL
- ◆ `19:422A` CALL
- ◆ `19:4232` CALL
- ◆ `19:423E` CALL

<a id="p001D0A"></a>
### `00:1D0A` · offset `$01D0A`

| Selector and name | Provenance |
|---|---|
| [`$432D CreateTempEqu`](calls/43.md#s432D) | WikiTI, Wilson |

- ◆ `04:4D37` CALL · [`$4819 TMPEQUNOSRC`](calls/48.md#s4819)
- ◆ `18:6F89` CALL · [`$4B6A STTMPEQ`](calls/4B.md#s4B6A)

<a id="p001D10"></a>
### `00:1D10` · offset `$01D10`

| Selector and name | Provenance |
|---|---|
| [`$4330 CreateEqu`](calls/43.md#s4330) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:1D08` JR · [`$432A Create0Equ`](calls/43.md#s432A)
- ◆ `00:1D0F` fallthrough · [`$432D CreateTempEqu`](calls/43.md#s432D)
- ◆ `03:466A` CALL · [`$4753 createNumEditBuf`](calls/47.md#s4753)
- ◆ `03:6DFE` CALL
- `18:6526` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:662D` CALL · [`$4B0D CreatePair`](calls/4B.md#s4B0D)
- `18:7D6A` CALL
- ◆ `1A:71F4` CALL

<a id="p001D14"></a>
### `00:1D14` · offset `$01D14`

| Selector and name | Provenance |
|---|---|
| [`$4333 CreatePict`](calls/43.md#s4333) | TI, TI SDK, WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p001D1B"></a>
### `00:1D1B` · offset `$01D1B`

| Selector and name | Provenance |
|---|---|
| [`$4336 CreateGDB`](calls/43.md#s4336) | WikiTI, Wilson |

- ◆ `03:6B56` CALL · [`$47CE StoGDB2`](calls/47.md#s47CE)

<a id="p001D1F"></a>
### `00:1D1F` · offset `$01D1F`

| Selector and name | Provenance |
|---|---|
| [`$4E6A CreateAppVar`](calls/4E.md#s4E6A) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 8 sites for $4E6A, including Omnicalc at `15:4098` (1×), Omnicalc at `15:40B3` (1×), easydata.8xk at `14:5699` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p001D23"></a>
### `00:1D23` · offset `$01D23`

| Selector and name | Provenance |
|---|---|
| [`$4E6D CreateProtProg`](calls/4E.md#s4E6D) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4E6D, including Cramer's at `15:4300` (2×).

- ◆ `07:5748` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)

<a id="p001D27"></a>
### `00:1D27` · offset `$01D27`

| Selector and name | Provenance |
|---|---|
| [`$4339 CreateProg`](calls/43.md#s4339) | TI, TI SDK, WikiTI, Wilson |

- ◆ `18:7AEB` CALL
- ◆ `18:7AFD` CALL
- `1B:7081` CALL

<a id="p001D5B"></a>
### `00:1D5B` · offset `$01D5B`

| Selector and name | Provenance |
|---|---|
| [`$433C CHKDEL`](calls/43.md#s433C) | Wilson |

- ◆ `18:63E6` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)

<a id="p001D64"></a>
### `00:1D64` · offset `$01D64`

| Selector and name | Provenance |
|---|---|
| [`$433F CHKDELA`](calls/43.md#s433F) | Wilson |

- `00:1D61` fallthrough · [`$433C CHKDEL`](calls/43.md#s433C)
- `03:6B70` CALL · [`$47CE StoGDB2`](calls/47.md#s47CE)

<a id="p001D9F"></a>
### `00:1D9F` · offset `$01D9F`

| Selector and name | Provenance |
|---|---|
| [`$4342 ADJPARSER`](calls/43.md#s4342) | Wilson |

- ◆ `00:1B6B` CALL
- ◆ `00:203A` CALL · [`$435D DELVAR3C`](calls/43.md#s435D)

<a id="p001DC0"></a>
### `00:1DC0` · offset `$01DC0`

| Selector and name | Provenance |
|---|---|
| [`$4345 AdjMath`](calls/43.md#s4345) | WikiTI |

- ◆ `00:1B6E` CALL
- ◆ `00:2023` CALL · [`$435A DELVAR3D`](calls/43.md#s435A)
- ◆ `07:539D` CALL · [`$4A50 CleanAll`](calls/4A.md#s4A50)

<a id="p001E15"></a>
### `00:1E15` · offset `$01E15`

| Selector and name | Provenance |
|---|---|
| [`$4348 ADJM7`](calls/43.md#s4348) | Wilson |

- ◆ `00:1E0A` JR · [`$4345 AdjMath`](calls/43.md#s4345)
- ◆ `00:1E0C` JR · [`$4345 AdjMath`](calls/43.md#s4345)
- ◆ `00:1E12` fallthrough · [`$4345 AdjMath`](calls/43.md#s4345)
- ◆ `07:5021` CALL · [`$4A32 EditProg`](calls/4A.md#s4A32)
- ◆ `07:5045` CALL · [`$4A35 CloseProg`](calls/4A.md#s4A35)

<a id="p001F46"></a>
### `00:1F46` · offset `$01F46`

| Selector and name | Provenance |
|---|---|
| [`$434B DELMEMA`](calls/43.md#s434B) | Wilson |

- ◆ `00:2020` CALL · [`$4357 DelMem`](calls/43.md#s4357)
- ◆ `07:4E13` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)

<a id="p001F5C"></a>
### `00:1F5C` · offset `$01F5C`

| Selector and name | Provenance |
|---|---|
| [`$434E GET_FORM_NUM`](calls/43.md#s434E) | Wilson |

- ◆ `00:1FE0` CALL · [`$4354 DELVARIO`](calls/43.md#s4354)
- `05:4DFA` CALL
- `05:50C8` CALL
- `05:55D1` CALL
- ◆ `05:5A38` CALL
- ◆ `06:5FE9` CALL · [`$49BD DisplstName`](calls/49.md#s49BD)
- `18:63B4` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:63BF` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6506` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:65FF` CALL
- ◆ `18:74EF` CALL
- ◆ `18:7525` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)

<a id="p001F94"></a>
### `00:1F94` · offset `$01F94`

| Selector and name | Provenance |
|---|---|
| [`$4FC6 DelVarArc`](calls/4F.md#s4FC6) | TI, TI SDK, WikiTI, Wilson |

- `07:55BA` CALL · [`$5041 DeleteTempPrograms`](calls/50.md#s5041)
- `19:72CC` CALL · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- ◆ `1C:4990` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:499A` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:5503` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1D:7CC8` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7ED2` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p001FC0"></a>
### `00:1FC0` · offset `$01FC0`

| Selector and name | Provenance |
|---|---|
| [`$4351 DelVar`](calls/43.md#s4351) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $4351, including datamin1.8xk at `15:514F` (1×), datamin2.8xk at `15:514F` (1×).

- `00:19B5` CALL · [`$4C3C ExecuteNewPrgm`](calls/4C.md#s4C3C)
- `00:1BC9` CALL · [`$42FD EnoughMem`](calls/42.md#s42FD)
- `00:1FF9` CALL · [`$4354 DELVARIO`](calls/43.md#s4354)
- ◆ `03:4AF6` CALL · [`$4771 ReleaseBuffer`](calls/47.md#s4771)
- `03:6412` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `04:63CD` CALL · [`$4873 FNDDB`](calls/48.md#s4873), [`$4876 AllEq`](calls/48.md#s4876), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- `04:6787` CALL
- `05:598F` CALL
- ◆ `07:5116` JP · [`$4A41 RESTOREDATA`](calls/4A.md#s4A41)
- `07:763B` CALL · [`$4A20 DelRes`](calls/4A.md#s4A20)
- `18:7505` CALL
- `18:7AE5` CALL
- `18:7AF4` CALL
- `18:7EF1` CALL
- `19:6BC9` CALL · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1A:62BD` CALL
- `1A:7362` CALL
- ◆ `1A:7514` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:78C8` CALL
- `1B:7078` CALL

<a id="p001FC6"></a>
### `00:1FC6` · offset `$01FC6`

| Selector and name | Provenance |
|---|---|
| [`$4FC9 DelVarNoArc`](calls/4F.md#s4FC9) | TI, TI SDK, Wilson |

- ◆ `00:1F97` JR · [`$4FC6 DelVarArc`](calls/4F.md#s4FC6)
- ◆ `00:1FC3` fallthrough · [`$4351 DelVar`](calls/43.md#s4351)
- `06:5D21` CALL · [`$49A2 disarmScroll`](calls/49.md#s49A2)

<a id="p001FC7"></a>
### `00:1FC7` · offset `$01FC7`

| Selector and name | Provenance |
|---|---|
| [`$4354 DELVARIO`](calls/43.md#s4354) | Wilson |

- ◆ `00:1FC6` fallthrough · [`$4FC9 DelVarNoArc`](calls/4F.md#s4FC9)
- `1D:7EEB` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p002020"></a>
### `00:2020` · offset `$02020`

| Selector and name | Provenance |
|---|---|
| [`$4357 DelMem`](calls/43.md#s4357) | TI, TI SDK, WikiTI, Wilson |

- `00:1D7C` CALL · [`$433F CHKDELA`](calls/43.md#s433F)
- `00:201D` fallthrough · [`$4354 DELVARIO`](calls/43.md#s4354)
- ◆ `07:4DAC` CALL · [`$4A23 ConvLcToLr`](calls/4A.md#s4A23)
- `07:4EE3` CALL
- ◆ `07:4FCF` CALL · [`$4A2F DelListEl`](calls/4A.md#s4A2F)
- `07:5346` CALL · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)
- ◆ `07:5819` JP · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- ◆ `07:65C7` CALL · [`$4FDB ArchiveVar`](calls/4F.md#s4FDB)
- `1C:4A69` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:6410` JP · [`$4F1E CompactReceivedElements`](calls/4F.md#s4F1E)
- `1D:7D44` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p002023"></a>
### `00:2023` · offset `$02023`

| Selector and name | Provenance |
|---|---|
| [`$435A DELVAR3D`](calls/43.md#s435A) | Wilson |

- `00:2020` fallthrough · [`$4357 DelMem`](calls/43.md#s4357)
- ◆ `00:2053` JR · [`$4360 DelVar3DC`](calls/43.md#s4360)
- ◆ `07:4E29` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)

<a id="p002028"></a>
### `00:2028` · offset `$02028`

| Selector and name | Provenance |
|---|---|
| [`$435D DELVAR3C`](calls/43.md#s435D) | Wilson |

- ◆ `00:2027` fallthrough · [`$435A DELVAR3D`](calls/43.md#s435A)
- ◆ `07:5024` JP · [`$4A32 EditProg`](calls/4A.md#s4A32)
- ◆ `07:5048` JP · [`$4A35 CloseProg`](calls/4A.md#s4A35)
- `1C:4767` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p002050"></a>
### `00:2050` · offset `$02050`

| Selector and name | Provenance |
|---|---|
| [`$4360 DelVar3DC`](calls/43.md#s4360) | WikiTI |

- ◆ `00:1B7F` CALL · [`$42F7 InsertMem`](calls/42.md#s42F7)
- `07:4E96` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)

<a id="p0020A8"></a>
### `00:20A8` · offset `$020A8`

| Selector and name | Provenance |
|---|---|
| [`$4363 IsFixedName`](calls/43.md#s4363) | WikiTI |

- `00:1FA6` CALL
- ◆ `00:1FD1` CALL · [`$4354 DELVARIO`](calls/43.md#s4354)
- ◆ `00:2088` CALL · [`$435D DELVAR3C`](calls/43.md#s435D)
- ◆ `07:53C8` CALL · [`$4A53 MoveToNextSym`](calls/4A.md#s4A53)

<a id="p0020CA"></a>
### `00:20CA` · offset `$020CA`

| Selector and name | Provenance |
|---|---|
| [`$4366 DelVarEntry`](calls/43.md#s4366) | WikiTI |

- ◆ `00:1F90` CALL

<a id="p00215A"></a>
### `00:215A` · offset `$0215A`

| Selector and name | Provenance |
|---|---|
| [`$4369 DataSizeA`](calls/43.md#s4369) | TI, TI SDK, Wilson |

- ◆ `07:5305` CALL · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)

<a id="p002172"></a>
### `00:2172` · offset `$02172`

| Selector and name | Provenance |
|---|---|
| [`$436C DataSize`](calls/43.md#s436C) | TI, TI SDK, Wilson |

- ◆ `00:1D61` CALL · [`$433C CHKDEL`](calls/43.md#s433C)
- ◆ `00:1D6B` CALL · [`$433F CHKDELA`](calls/43.md#s433F)
- ◆ `00:201D` CALL · [`$4354 DELVARIO`](calls/43.md#s4354)
- `02:4531` CALL
- ◆ `07:52FA` CALL · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)
- ◆ `07:53F5` CALL · [`$4A56 ConvLrToLc`](calls/4A.md#s4A56)
- ◆ `07:65FC` CALL
- `07:774D` CALL
- `18:6485` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6661` CALL
- ◆ `1C:4964` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:5A26` CALL
- ◆ `1C:6B41` CALL

<a id="p0021B1"></a>
### `00:21B1` · offset `$021B1`

| Selector and name | Provenance |
|---|---|
| [`$436F PopMCplxO1`](calls/43.md#s436F) | TI, TI SDK |

- `02:53CE` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:53D3` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5587` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6146` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6155` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `03:63BD` CALL · [`$47A7 POINT_STAT_HLP`](calls/47.md#s47A7)
- ◆ `03:63DB` CALL · [`$47A7 POINT_STAT_HLP`](calls/47.md#s47A7)
- `04:585F` CALL
- `04:71FB` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `04:720A` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `18:6427` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `1A:4660` CALL
- ◆ `1B:6F3E` CALL

<a id="p0021B4"></a>
### `00:21B4` · offset `$021B4`

| Selector and name | Provenance |
|---|---|
| [`$4372 POPMCPLX`](calls/43.md#s4372) | Wilson |

- ◆ `00:21B1` fallthrough · [`$436F PopMCplxO1`](calls/43.md#s436F)

<a id="p0021B7"></a>
### `00:21B7` · offset `$021B7`

| Selector and name | Provenance |
|---|---|
| [`$4375 MOVCPLX`](calls/43.md#s4375) | Wilson |

- `00:21B4` fallthrough · [`$4372 POPMCPLX`](calls/43.md#s4372)
- ◆ `02:47AB` JP · [`$4636 GetLToOP1`](calls/46.md#s4636), [`$463C GETL1TOP2A`](calls/46.md#s463C)

<a id="p0021BF"></a>
### `00:21BF` · offset `$021BF`

| Selector and name | Provenance |
|---|---|
| [`$4378 PopOP5`](calls/43.md#s4378) | TI, TI SDK |

No incoming transfer resolved in the static ROM walk.


<a id="p0021CF"></a>
### `00:21CF` · offset `$021CF`

| Selector and name | Provenance |
|---|---|
| [`$437B PopOP3`](calls/43.md#s437B) | TI, TI SDK |

- `02:61BD` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:63C0` CALL

<a id="p0021DF"></a>
### `00:21DF` · offset `$021DF`

| Selector and name | Provenance |
|---|---|
| [`$437E PopOP1`](calls/43.md#s437E) | TI, TI SDK |

- `02:5416` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5465` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5651` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:608A` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6099` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:61BA` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6286` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6292` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- ◆ `02:6327` JP
- `05:56BD` CALL
- ◆ `18:5A77` JP
- `18:5DB1` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:6471` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6AE0` CALL
- ◆ `18:6BD9` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6BFD` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6C0F` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- ◆ `18:6C28` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- ◆ `18:6C5A` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:7F26` JP · [`$4E5E ReadProgramString`](calls/4E.md#s4E5E), [`$4E61 ReadProgramExpression`](calls/4E.md#s4E61)
- ◆ `19:4500` CALL
- ◆ `1A:5D23` CALL · [`$4B9A ExTest_INT`](calls/4B.md#s4B9A)
- `1A:63AA` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:63D1` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:63ED` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:734A` CALL

<a id="p0021EB"></a>
### `00:21EB` · offset `$021EB`

| Selector and name | Provenance |
|---|---|
| [`$4381 PopRealO6`](calls/43.md#s4381) | TI, TI SDK, Wilson |

- `02:5353` CALL
- ◆ `03:5A13` CALL
- `04:595A` CALL
- ◆ `1A:6360` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:643C` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)

<a id="p0021F0"></a>
### `00:21F0` · offset `$021F0`

| Selector and name | Provenance |
|---|---|
| [`$4384 PopRealO5`](calls/43.md#s4384) | TI, TI SDK, Wilson |

- ◆ `00:21BF` CALL · [`$4378 PopOP5`](calls/43.md#s4378)
- `00:21CD` JR · [`$4378 PopOP5`](calls/43.md#s4378)
- ◆ `03:5A16` CALL
- ◆ `03:7025` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)

<a id="p0021F5"></a>
### `00:21F5` · offset `$021F5`

| Selector and name | Provenance |
|---|---|
| [`$4387 PopRealO4`](calls/43.md#s4387) | TI, TI SDK, Wilson |

- `02:5468` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:547B` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:638F` CALL · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- `04:71F5` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `18:6BD6` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `1A:62EF` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:77F6` CALL

<a id="p0021FA"></a>
### `00:21FA` · offset `$021FA`

| Selector and name | Provenance |
|---|---|
| [`$438A PopRealO3`](calls/43.md#s438A) | TI, TI SDK, Wilson |

- ◆ `00:21CF` CALL · [`$437B PopOP3`](calls/43.md#s437B)
- `00:21DD` JR · [`$437B PopOP3`](calls/43.md#s437B)
- ◆ `02:631B` CALL
- `02:641F` CALL · [`$467B FourExec`](calls/46.md#s467B)
- ◆ `02:6934` CALL
- ◆ `02:696F` CALL
- `04:4C09` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:71F8` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- ◆ `18:5A6B` CALL
- `18:5DAE` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `19:46A8` CALL · [`$4B94 ITSOLVERB`](calls/4B.md#s4B94)
- ◆ `1A:6336` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:77F3` CALL

<a id="p0021FF"></a>
### `00:21FF` · offset `$021FF`

| Selector and name | Provenance |
|---|---|
| [`$438D PopRealO2`](calls/43.md#s438D) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $438D, including easydata.8xk at `15:4C36` (1×).

- `02:45BF` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:4F74` CALL
- `02:4F7D` CALL
- ◆ `02:57F4` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:6604` CALL
- ◆ `02:6947` CALL
- ◆ `02:6A16` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6A7F` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6AE1` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6B81` CALL · [`$4EA0 CLN`](calls/4E.md#s4EA0)
- ◆ `02:6B9E` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)
- ◆ `03:5DD6` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:5EAF` CALL
- `03:5EB8` CALL
- `03:6121` CALL
- `03:618E` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `03:7042` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- `04:4670` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:7C85` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CC8` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `19:741B` CALL
- ◆ `19:743C` CALL
- ◆ `19:75C2` CALL
- ◆ `19:75C8` CALL
- `19:7748` CALL
- ◆ `1A:4360` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:436A` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4397` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:43A9` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:43BB` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43F2` CALL
- ◆ `1A:4432` CALL
- `1A:4515` CALL
- `1A:4525` CALL
- `1A:470D` CALL
- `1A:4751` CALL
- `1A:477E` CALL
- `1A:4797` CALL
- `1A:47AF` CALL
- ◆ `1A:4822` CALL
- `1A:494C` CALL
- `1A:4969` CALL
- ◆ `1A:498D` CALL
- `1A:49EC` CALL
- `1A:4A01` CALL
- `1A:4B72` CALL
- `1A:4B7F` CALL
- `1A:4B85` CALL
- `1A:4B98` CALL
- `1A:4C10` CALL
- `1A:4C26` CALL
- `1A:4C33` CALL
- `1A:4C39` CALL
- `1A:4C76` CALL
- `1A:4C95` CALL
- `1A:5054` CALL
- `1A:505A` CALL
- ◆ `1A:5530` CALL
- ◆ `1A:5536` CALL
- `1A:5E8B` CALL
- `1A:5E91` CALL
- `1A:62EC` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:660C` CALL
- ◆ `1A:661F` CALL
- ◆ `1A:679E` CALL
- `1A:6940` CALL
- `1A:6B51` CALL
- `1A:6B6E` CALL
- `1A:6BBA` CALL
- `1A:6C51` CALL
- `1A:7194` CALL
- `1A:76EA` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7A1D` CALL
- `1C:5E08` CALL

<a id="p002204"></a>
### `00:2204` · offset `$02204`

| Selector and name | Provenance |
|---|---|
| [`$4390 PopRealO1`](calls/43.md#s4390) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4390, including easydata.8xk at `15:4C76` (1×).

- ◆ `00:21DF` CALL · [`$437E PopOP1`](calls/43.md#s437E)
- `00:21E9` JR · [`$437E PopOP1`](calls/43.md#s437E)
- `02:4576` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:4636` JP
- ◆ `02:46D4` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- `02:4DAF` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4DF3` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4DFC` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E05` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E0E` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E17` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:4E20` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:563A` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5677` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:57F7` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:5807` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:5836` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:58B6` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5AF5` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5AFB` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$467B FourExec`](calls/46.md#s467B), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5FAD` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6045` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6187` JP · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:637F` CALL · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- `02:6388` CALL · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- `02:6392` CALL · [`$467B FourExec`](calls/46.md#s467B), [`$467E FiveExec`](calls/46.md#s467E)
- `02:6459` CALL
- `02:6462` CALL
- `02:6498` CALL
- `02:6729` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67A9` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:682F` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:68C9` CALL
- ◆ `02:6955` CALL
- ◆ `02:6979` JP
- ◆ `02:6A49` CALL · [`$4E88 CAdd`](calls/4E.md#s4E88)
- ◆ `02:6AE7` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `03:5DD9` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:607E` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:611E` CALL
- `03:6268` JP · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6795` CALL · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- ◆ `03:7045` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- `04:45FC` CALL · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:463B` CALL · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:46C0` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:49D4` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4C0C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D21` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:51B5` CALL
- ◆ `04:5333` CALL · [`$4BBE TRCYFUNC`](calls/4B.md#s4BBE)
- `04:564E` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5B13` CALL
- `04:5B70` CALL
- `04:6001` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:600D` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:7B7F` CALL
- ◆ `04:7B88` CALL · [`$48B2 PointCmd`](calls/48.md#s48B2)
- ◆ `04:7BEC` CALL
- ◆ `04:7C8B` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7C97` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7CAC` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7DA2` CALL
- `04:7EB9` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7EE4` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `05:5FC3` CALL
- `05:6162` CALL
- `05:6F51` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- ◆ `07:50D6` CALL · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- `07:583A` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- ◆ `07:6C9E` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:7276` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:49BC` CALL
- `18:5171` CALL
- `18:51D5` CALL
- `18:51DC` CALL
- ◆ `18:588F` CALL · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- ◆ `18:5896` CALL · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- ◆ `18:5A80` CALL · [`$4AA1 PARSESCAN`](calls/4A.md#s4AA1)
- `18:5BD9` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:61EB` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:61F4` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:620C` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:6227` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:6297` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:62CB` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:64B6` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:650B` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:65D7` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:6630` CALL · [`$4B0D CreatePair`](calls/4B.md#s4B0D)
- `18:6AF1` CALL
- `18:717D` CALL
- `18:7576` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:758F` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `19:4E46` CALL
- `19:733F` CALL
- ◆ `19:73E0` CALL
- ◆ `19:73FE` JP
- `19:7408` CALL
- ◆ `19:7412` CALL
- ◆ `19:7492` CALL
- ◆ `1A:433A` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:43B8` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4539` CALL
- `1A:4634` CALL
- `1A:4678` JP
- `1A:4800` CALL
- `1A:4921` CALL
- `1A:49B4` CALL
- `1A:4D2C` CALL
- `1A:5EC1` CALL
- ◆ `1A:6312` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:661C` CALL
- ◆ `1A:6681` CALL
- ◆ `1A:71EB` JP
- ◆ `1A:7517` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:751F` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:7527` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:752F` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:7537` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:7AC4` CALL
- ◆ `1C:4993` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:499D` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)

<a id="p002207"></a>
### `00:2207` · offset `$02207`

| Selector and name | Provenance |
|---|---|
| [`$4393 PopReal`](calls/43.md#s4393) | TI, TI SDK, Wilson |

- ◆ `00:21EE` JR · [`$4381 PopRealO6`](calls/43.md#s4381)
- ◆ `00:21F3` JR · [`$4384 PopRealO5`](calls/43.md#s4384)
- ◆ `00:21F8` JR · [`$4387 PopRealO4`](calls/43.md#s4387)
- ◆ `00:21FD` JR · [`$438A PopRealO3`](calls/43.md#s438A)
- ◆ `00:2202` JR · [`$438D PopRealO2`](calls/43.md#s438D)
- ◆ `00:2204` fallthrough · [`$4390 PopRealO1`](calls/43.md#s4390)

<a id="p00220D"></a>
### `00:220D` · offset `$0220D`

| Selector and name | Provenance |
|---|---|
| [`$4396 FPOPCPLX`](calls/43.md#s4396) | Wilson |

- ◆ `00:21B4` CALL · [`$4372 POPMCPLX`](calls/43.md#s4372)
- `02:53D7` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6048` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6181` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:63B7` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$467B FourExec`](calls/46.md#s467B)
- ◆ `02:6A85` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6C1D` CALL · [`$4EAC CXrootY`](calls/4E.md#s4EAC), [`$4EB2 CYtoX`](calls/4E.md#s4EB2)
- `03:5C10` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:5C2B` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:60DC` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:63A2` JP · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `03:6BC9` JP · [`$47CE StoGDB2`](calls/47.md#s47CE)
- ◆ `03:6CA5` CALL · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- ◆ `04:43AC` JP · [`$47F5 CPointS`](calls/47.md#s47F5)
- ◆ `04:43B0` JP · [`$47F5 CPointS`](calls/47.md#s47F5)
- `04:5ACD` CALL
- `04:6E28` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:7237` CALL
- ◆ `04:7D98` CALL · [`$4BFD ENDDRAW`](calls/4B.md#s4BFD)
- ◆ `07:5762` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:724B` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:7292` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:7295` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:4F45` CALL
- ◆ `19:75CE` CALL
- `1A:4410` JP
- ◆ `1A:452C` CALL
- ◆ `1A:452F` JP
- `1A:4757` CALL
- `1A:4933` CALL
- `1A:496F` JP
- `1A:49CA` CALL
- `1A:4A0D` JP
- ◆ `1A:6689` CALL
- ◆ `1A:74CC` JP · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:74F4` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:7569` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7A35` JP
- ◆ `1B:6EF2` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p002210"></a>
### `00:2210` · offset `$02210`

| Selector and name | Provenance |
|---|---|
| [`$4399 FPOPREAL`](calls/43.md#s4399) | Wilson |

- ◆ `00:2207` CALL · [`$4393 PopReal`](calls/43.md#s4393)
- ◆ `00:220D` fallthrough · [`$4396 FPOPCPLX`](calls/43.md#s4396)
- `02:43B3` CALL
- `02:43E8` CALL
- `02:4417` CALL
- ◆ `02:4714` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:4E77` JP · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:5041` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:545A` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:545F` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:57E6` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:5801` JP · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:58B3` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6184` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:65E4` CALL
- `02:696C` JP
- ◆ `02:6AE4` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- `02:7ABA` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- ◆ `02:7AE4` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `03:60E3` JP · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `04:51AA` CALL
- `04:53DC` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:749E` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)
- ◆ `04:74F2` JP
- ◆ `04:7C88` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7EC0` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `04:7F24` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `07:7248` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:728F` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:7301` CALL
- `07:730E` CALL
- `18:4F0C` JP
- ◆ `18:58CB` CALL · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)
- `18:6CEC` CALL
- `18:6D1E` CALL
- `18:7581` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `19:4E35` CALL
- ◆ `1A:4373` JP · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43D8` CALL
- ◆ `1A:4438` JP
- `1A:45F3` CALL
- `1A:4601` JP
- `1A:46E6` CALL
- `1A:46F3` CALL
- `1A:4733` JP
- `1A:475A` JP
- `1A:49B7` CALL
- `1A:4FD0` JP
- `1A:4FD9` CALL
- `1A:505E` JP
- `1A:5EC4` JP
- `1A:6491` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:7092` CALL
- `1A:712C` CALL
- `1A:71C5` CALL
- ◆ `1A:753F` JP · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:7A32` CALL
- `1C:4978` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:5C2D` CALL
- `1C:5C61` CALL

<a id="p002213"></a>
### `00:2213` · offset `$02213`

| Selector and name | Provenance |
|---|---|
| [`$439C FPOPFPS`](calls/43.md#s439C) | Wilson |

- ◆ `00:2210` fallthrough · [`$4399 FPOPREAL`](calls/43.md#s4399)
- `1A:4C82` JP
- `1A:4D50` JP
- `1A:537A` JP
- ◆ `1A:66F9` CALL
- `1A:756C` JP · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p00221B"></a>
### `00:221B` · offset `$0221B`

| Selector and name | Provenance |
|---|---|
| [`$439F DeallocFPS`](calls/43.md#s439F) | TI, TI SDK, Wilson |

- `1A:7176` CALL

<a id="p00221F"></a>
### `00:221F` · offset `$0221F`

| Selector and name | Provenance |
|---|---|
| [`$43A2 DeallocFPS1`](calls/43.md#s43A2) | TI, TI SDK, Wilson |

- ◆ `00:221E` fallthrough · [`$439F DeallocFPS`](calls/43.md#s439F)
- `02:6042` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- ◆ `02:66CA` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6835` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6961` CALL
- `02:7C1F` JP
- ◆ `03:5D3B` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `03:60C1` JP · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6261` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6547` JP · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `03:69B7` CALL · [`$47C2 CLRPREVPLOT`](calls/47.md#s47C2)
- `03:6ED0` JP
- ◆ `04:7B4A` JP · [`$48AC LineCmd`](calls/48.md#s48AC), [`$48AF UnLineCmd`](calls/48.md#s48AF)
- `05:6F5D` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- ◆ `06:50BE` JP · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:4E18` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- `07:6967` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:69E7` JP · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6CA4` JP · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `18:57B7` CALL
- `18:57C7` CALL
- ◆ `19:4CA3` JP · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1A:4BA8` JP
- `1A:6E87` JP
- ◆ `1A:76B4` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1B:6F10` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p002229"></a>
### `00:2229` · offset `$02229`

| Selector and name | Provenance |
|---|---|
| [`$43A5 AllocFPS`](calls/43.md#s43A5) | TI, TI SDK, Wilson |

- `1A:6FDE` CALL

<a id="p00222C"></a>
### `00:222C` · offset `$0222C`

| Selector and name | Provenance |
|---|---|
| [`$43A8 AllocFPS1`](calls/43.md#s43A8) | TI, TI SDK, Wilson |

- `00:2229` fallthrough · [`$43A5 AllocFPS`](calls/43.md#s43A5)
- ◆ `03:601C` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- ◆ `03:6EE6` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `04:7B07` CALL
- `05:6EFD` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- ◆ `06:4D93` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:6996` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:4D6B` CALL
- ◆ `1B:6D8B` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p002235"></a>
### `00:2235` · offset `$02235`

| Selector and name | Provenance |
|---|---|
| [`$43AB PushRealO6`](calls/43.md#s43AB) | TI, TI SDK, Wilson |

- `02:52FB` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5447` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6021` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:614C` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `06:4D96` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `1A:4936` CALL
- ◆ `1A:6357` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:642A` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6922` CALL
- `1A:79A0` CALL

<a id="p00223A"></a>
### `00:223A` · offset `$0223A`

| Selector and name | Provenance |
|---|---|
| [`$43AE PushRealO5`](calls/43.md#s43AE) | TI, TI SDK, Wilson |

- ◆ `00:226C` JR · [`$43C0 PushOP5`](calls/43.md#s43C0)
- ◆ `03:7007` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- ◆ `06:4D8A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `1A:4484` CALL
- `1A:6367` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:691C` CALL
- ◆ `1A:757E` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p00223F"></a>
### `00:223F` · offset `$0223F`

| Selector and name | Provenance |
|---|---|
| [`$43B1 PushRealO4`](calls/43.md#s43B1) | TI, TI SDK, Wilson |

- `02:4566` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:45B5` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:52F8` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5419` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:546E` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:55FB` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:56EE` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5878` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:59A7` JP
- `02:5AEE` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5C45` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5DA8` JP
- `02:5F53` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6149` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:649B` JP
- `02:675C` CALL
- `02:6896` CALL
- `02:7B77` CALL
- ◆ `03:6F3D` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `04:7C58` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `06:4D8D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `18:6BC8` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- ◆ `1A:433D` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:6536` CALL
- ◆ `1A:656E` CALL
- ◆ `1A:65D6` CALL
- `1A:691F` CALL
- `1A:6A71` CALL
- `1A:6FD8` CALL
- `1A:78ED` CALL

<a id="p002244"></a>
### `00:2244` · offset `$02244`

| Selector and name | Provenance |
|---|---|
| [`$43B4 PushRealO3`](calls/43.md#s43B4) | TI, TI SDK, Wilson |

- ◆ `00:227A` JR · [`$43C3 PushOP3`](calls/43.md#s43C3)
- `02:5081` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:50B1` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5405` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:562D` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5644` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:565B` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5E26` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5E2C` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:642F` CALL · [`$467B FourExec`](calls/46.md#s467B)
- ◆ `02:6A91` CALL · [`$4E91 CRecip`](calls/4E.md#s4E91)
- ◆ `02:6A98` CALL · [`$4E91 CRecip`](calls/4E.md#s4E91)
- `04:7EAB` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `18:589F` JP · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- `18:5DB4` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)

<a id="p002249"></a>
### `00:2249` · offset `$02249`

| Selector and name | Provenance |
|---|---|
| [`$43B7 PushRealO2`](calls/43.md#s43B7) | TI, TI SDK, Wilson |

- `02:4F67` CALL
- `02:7B90` CALL
- `03:615F` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:678F` CALL · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `04:49CE` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:5648` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `05:5F64` CALL
- ◆ `06:4DFD` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6C35` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `18:4EEC` CALL
- `18:57A2` CALL
- ◆ `18:589C` CALL · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)
- ◆ `19:7415` CALL
- `1A:47E7` CALL
- ◆ `1A:4853` CALL
- `1A:4C62` CALL
- `1A:5E82` CALL
- `1A:62F2` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:6533` CALL
- ◆ `1A:779E` CALL

<a id="p00224E"></a>
### `00:224E` · offset `$0224E`

| Selector and name | Provenance |
|---|---|
| [`$43BA PushRealO1`](calls/43.md#s43BA) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:0018` JP
- ◆ `00:18C0` JP
- ◆ `00:2290` JR · [`$43C9 PushOP1`](calls/43.md#s43C9)
- `02:42D8` CALL
- ◆ `02:4611` CALL
- `02:4676` RST `00:0018` · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- `02:46B5` RST `00:0018` · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- `02:4CDB` RST `00:0018` · [`$465A SEQSET`](calls/46.md#s465A)
- `02:4D13` RST `00:0018` · [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4DC2` RST `00:0018` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4DCE` RST `00:0018` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4F70` RST `00:0018`
- `02:5061` RST `00:0018` · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5764` RST `00:0018` · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5780` RST `00:0018` · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:5781` RST `00:0018` · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:5782` RST `00:0018` · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:57A5` RST `00:0018` · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:587B` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5F26` RST `00:0018` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F38` RST `00:0018` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F64` RST `00:0018` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F74` RST `00:0018` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5FA5` RST `00:0018` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6024` RST `00:0018` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6025` RST `00:0018` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:602C` RST `00:0018` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6030` RST `00:0018` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:634C` RST `00:0018` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6370` RST `00:0018` · [`$467B FourExec`](calls/46.md#s467B)
- `02:6402` RST `00:0018` · [`$467B FourExec`](calls/46.md#s467B)
- `02:6694` RST `00:0018` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:66B1` RST `00:0018` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6700` RST `00:0018` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6732` RST `00:0018`
- `02:6736` RST `00:0018`
- `02:6783` RST `00:0018` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:678D` RST `00:0018` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67AF` RST `00:0018` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67B3` RST `00:0018` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67B4` RST `00:0018` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:68F7` RST `00:0018`
- `02:6903` RST `00:0018`
- `02:691C` RST `00:0018`
- `02:692C` RST `00:0018`
- `02:693A` RST `00:0018`
- `02:694D` RST `00:0018`
- `02:6972` RST `00:0018`
- `02:697C` RST `00:0018`
- ◆ `02:69AB` CALL
- ◆ `02:69B3` CALL
- `02:69C1` RST `00:0018` · [`$4FFC EvaluateNumericalDerivative`](calls/4F.md#s4FFC)
- `02:69DE` RST `00:0018` · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6A55` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6AA2` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6B75` CALL · [`$4EA0 CLN`](calls/4E.md#s4EA0)
- ◆ `02:6B92` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)
- `02:7A5A` RST `00:0018` · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `03:5E88` RST `00:0018`
- `03:5E91` RST `00:0018`
- `03:605B` RST `00:0018` · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6065` RST `00:0018` · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6151` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:615E` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6162` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6163` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6179` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:62FE` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:62FF` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6344` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:634D` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:648C` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64C5` RST `00:0018` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6E42` RST `00:0018`
- `03:6E4F` RST `00:0018`
- `03:6F3C` RST `00:0018` · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `03:6F66` RST `00:0018` · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `04:4629` RST `00:0018` · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:4669` RST `00:0018` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:46B6` RST `00:0018` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:4B2A` RST `00:0018` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D09` RST `00:0018` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D0A` RST `00:0018` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D1A` RST `00:0018` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:51B1` RST `00:0018`
- `04:5332` RST `00:0018` · [`$4BBE TRCYFUNC`](calls/4B.md#s4BBE)
- `04:5772` RST `00:0018` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5956` RST `00:0018`
- `04:59E5` RST `00:0018`
- `04:59E6` RST `00:0018`
- `04:5B0E` RST `00:0018`
- `04:5B6A` RST `00:0018`
- `04:6274` RST `00:0018` · [`$4873 FNDDB`](calls/48.md#s4873), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- `04:6275` RST `00:0018` · [`$4873 FNDDB`](calls/48.md#s4873), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- `04:6889` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:688A` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68DD` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68E8` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68EE` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68F1` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68FB` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6A8E` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6ADE` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6ADF` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6BCF` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6BE6` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6D95` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6DCE` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6E35` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6E36` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6E37` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6E38` RST `00:0018` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6EAE` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6EDB` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:753D` RST `00:0018`
- `04:7B84` RST `00:0018` · [`$48B2 PointCmd`](calls/48.md#s48B2)
- `04:7C10` RST `00:0018` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7C36` RST `00:0018` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CBE` RST `00:0018` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CD9` RST `00:0018` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D02` RST `00:0018` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D4C` RST `00:0018` · [`$48BE DRAWCMD_INIT`](calls/48.md#s48BE)
- `04:7D4D` RST `00:0018` · [`$48BE DRAWCMD_INIT`](calls/48.md#s48BE)
- `04:7DF2` RST `00:0018` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7DF3` RST `00:0018` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7DF4` RST `00:0018` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7EAE` RST `00:0018` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `05:5F42` CALL
- `05:60A5` CALL
- `05:6F21` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- `07:5092` RST `00:0018` · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- ◆ `07:5712` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- ◆ `07:572E` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:581C` RST `00:0018` · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:67CE` RST `00:0018` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6806` RST `00:0018` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6847` RST `00:0018` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6848` RST `00:0018` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6849` RST `00:0018` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6C23` RST `00:0018` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:6C27` RST `00:0018` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:6C2C` RST `00:0018` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:6C30` RST `00:0018` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:6C34` RST `00:0018` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:6C47` RST `00:0018` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:7190` RST `00:0018` · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:71A1` RST `00:0018` · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:71A2` RST `00:0018` · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:72DB` CALL
- `07:72E1` CALL
- `18:4F36` RST `00:0018`
- `18:4F3A` RST `00:0018`
- `18:4FD3` RST `00:0018`
- `18:516B` RST `00:0018`
- `18:517D` RST `00:0018`
- `18:51A2` RST `00:0018`
- `18:51F8` RST `00:0018`
- `18:5333` RST `00:0018`
- `18:5350` RST `00:0018`
- `18:5792` RST `00:0018`
- `18:5F30` RST `00:0018` · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:6127` RST `00:0018` · [`$4ACB StoN`](calls/4A.md#s4ACB)
- `18:61D6` RST `00:0018` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:62C7` RST `00:0018` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:63C9` RST `00:0018` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6596` RST `00:0018` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:65DA` RST `00:0018`
- `18:6621` RST `00:0018` · [`$4B0D CreatePair`](calls/4B.md#s4B0D)
- `18:6A40` RST `00:0018`
- `18:7534` RST `00:0018` · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:7569` RST `00:0018` · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:756A` RST `00:0018` · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `19:4E27` RST `00:0018`
- `19:6DE0` CALL
- ◆ `19:72D3` CALL · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:73DA` RST `00:0018`
- `19:73F2` RST `00:0018`
- `19:742B` RST `00:0018`
- `19:7497` RST `00:0018`
- `19:75AD` RST `00:0018`
- `19:75B5` RST `00:0018`
- `19:75D7` RST `00:0018`
- `19:75DB` RST `00:0018`
- `19:772B` RST `00:0018`
- `1A:42EE` RST `00:0018` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4350` RST `00:0018` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4363` RST `00:0018` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:4386` RST `00:0018` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:438D` RST `00:0018` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:439D` RST `00:0018` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43C9` RST `00:0018`
- `1A:43DE` RST `00:0018`
- `1A:43E5` RST `00:0018`
- `1A:4483` RST `00:0018`
- `1A:4508` RST `00:0018`
- `1A:451B` RST `00:0018`
- `1A:4545` RST `00:0018`
- `1A:454C` RST `00:0018`
- `1A:45AA` RST `00:0018`
- `1A:45C0` RST `00:0018`
- `1A:461D` RST `00:0018`
- `1A:4624` RST `00:0018`
- `1A:463D` RST `00:0018`
- `1A:4666` RST `00:0018`
- `1A:46BF` RST `00:0018`
- `1A:4739` RST `00:0018`
- `1A:473A` RST `00:0018`
- `1A:4766` RST `00:0018`
- `1A:476D` RST `00:0018`
- `1A:4771` RST `00:0018`
- `1A:4773` RST `00:0018`
- `1A:4777` RST `00:0018`
- `1A:478A` RST `00:0018`
- `1A:479B` RST `00:0018`
- `1A:47D2` RST `00:0018`
- `1A:47E6` RST `00:0018`
- `1A:4818` RST `00:0018`
- `1A:4852` RST `00:0018`
- `1A:48B5` RST `00:0018`
- `1A:48B9` RST `00:0018`
- `1A:48C3` RST `00:0018`
- `1A:4945` RST `00:0018`
- `1A:497C` RST `00:0018`
- `1A:497D` RST `00:0018`
- `1A:4999` RST `00:0018`
- `1A:49A6` RST `00:0018`
- `1A:49E5` RST `00:0018`
- `1A:49F2` RST `00:0018`
- `1A:4AEE` RST `00:0018`
- `1A:4AF2` RST `00:0018`
- `1A:4AFC` RST `00:0018`
- `1A:4B00` RST `00:0018`
- `1A:4B11` RST `00:0018`
- `1A:4B4C` RST `00:0018`
- `1A:4B64` RST `00:0018`
- `1A:4B6B` RST `00:0018`
- `1A:4B78` RST `00:0018`
- `1A:4B8B` RST `00:0018`
- `1A:4C00` RST `00:0018`
- `1A:4C14` RST `00:0018`
- `1A:4C1F` RST `00:0018`
- `1A:4C2C` RST `00:0018`
- `1A:4C40` RST `00:0018`
- `1A:4C65` RST `00:0018`
- `1A:4C6C` RST `00:0018`
- `1A:4C8B` RST `00:0018`
- `1A:4CA6` RST `00:0018`
- `1A:4CC9` RST `00:0018`
- `1A:4CCA` RST `00:0018`
- `1A:4CD1` RST `00:0018`
- `1A:5018` RST `00:0018`
- `1A:5041` RST `00:0018`
- `1A:5503` RST `00:0018`
- `1A:5516` RST `00:0018`
- `1A:5E81` RST `00:0018`
- `1A:5EAE` RST `00:0018`
- `1A:5EAF` RST `00:0018`
- ◆ `1A:630F` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:648A` RST `00:0018` · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6532` RST `00:0018`
- `1A:6539` RST `00:0018`
- `1A:6561` RST `00:0018`
- `1A:6574` RST `00:0018`
- `1A:6575` RST `00:0018`
- `1A:657A` RST `00:0018`
- `1A:65EA` RST `00:0018`
- `1A:6603` RST `00:0018`
- `1A:6696` RST `00:0018`
- `1A:6719` RST `00:0018`
- `1A:6943` RST `00:0018`
- `1A:6969` RST `00:0018`
- `1A:6983` RST `00:0018`
- `1A:6984` RST `00:0018`
- `1A:6985` RST `00:0018`
- `1A:6986` RST `00:0018`
- `1A:6987` RST `00:0018`
- `1A:6988` RST `00:0018`
- `1A:6989` RST `00:0018`
- `1A:698A` RST `00:0018`
- `1A:6A87` RST `00:0018`
- `1A:6A88` RST `00:0018`
- `1A:6A89` RST `00:0018`
- `1A:6A8A` RST `00:0018`
- `1A:6AB0` RST `00:0018`
- `1A:6B44` RST `00:0018`
- `1A:6B8B` RST `00:0018`
- `1A:6BBD` RST `00:0018`
- `1A:6BC1` RST `00:0018`
- `1A:6BC2` RST `00:0018`
- `1A:6BC3` RST `00:0018`
- `1A:6BC7` RST `00:0018`
- `1A:6BC8` RST `00:0018`
- `1A:6C01` RST `00:0018`
- `1A:6C29` RST `00:0018`
- `1A:6F6D` RST `00:0018`
- `1A:6F82` RST `00:0018`
- `1A:6F91` RST `00:0018`
- `1A:6F9E` RST `00:0018`
- `1A:6FC2` RST `00:0018`
- `1A:7075` RST `00:0018`
- `1A:710A` RST `00:0018`
- `1A:7189` RST `00:0018`
- `1A:71A4` RST `00:0018`
- `1A:71E3` RST `00:0018`
- `1A:754C` RST `00:0018` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7553` RST `00:0018` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7559` RST `00:0018` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7577` RST `00:0018` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:758E` RST `00:0018` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7595` RST `00:0018` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76E3` RST `00:0018` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:77B3` RST `00:0018`
- `1A:7900` RST `00:0018`
- `1A:791E` RST `00:0018`
- `1A:7A16` RST `00:0018`
- `1A:7ABC` RST `00:0018`
- `1C:482C` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1D:6473` RST `00:0018`

<a id="p002251"></a>
### `00:2251` · offset `$02251`

| Selector and name | Provenance |
|---|---|
| [`$43BD PushReal`](calls/43.md#s43BD) | TI, TI SDK, Wilson |

- ◆ `00:2238` JR · [`$43AB PushRealO6`](calls/43.md#s43AB)
- ◆ `00:223D` JR · [`$43AE PushRealO5`](calls/43.md#s43AE)
- ◆ `00:2242` JR · [`$43B1 PushRealO4`](calls/43.md#s43B1)
- ◆ `00:2247` JR · [`$43B4 PushRealO3`](calls/43.md#s43B4)
- ◆ `00:224C` JR · [`$43B7 PushRealO2`](calls/43.md#s43B7)
- ◆ `00:224E` fallthrough · [`$43BA PushRealO1`](calls/43.md#s43BA)
- `04:4D57` CALL
- `04:4D5F` CALL
- ◆ `18:4F2A` CALL
- ◆ `18:4F30` CALL
- ◆ `18:5AC5` JP · [`$4AA7 SAVEPARSE`](calls/4A.md#s4AA7)

<a id="p002265"></a>
### `00:2265` · offset `$02265`

| Selector and name | Provenance |
|---|---|
| [`$43C0 PushOP5`](calls/43.md#s43C0) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p002273"></a>
### `00:2273` · offset `$02273`

| Selector and name | Provenance |
|---|---|
| [`$43C3 PushOP3`](calls/43.md#s43C3) | TI, TI SDK, Wilson |

- `02:544A` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)

<a id="p002286"></a>
### `00:2286` · offset `$02286`

| Selector and name | Provenance |
|---|---|
| [`$43C6 PushMCplxO3`](calls/43.md#s43C6) | TI, TI SDK |

- `00:2283` fallthrough · [`$43C3 PushOP3`](calls/43.md#s43C3)
- `02:5559` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:56C3` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:573F` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `03:5A41` CALL · [`$4798 CLine`](calls/47.md#s4798)
- `04:71DD` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- ◆ `1A:757B` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p00228B"></a>
### `00:228B` · offset `$0228B`

| Selector and name | Provenance |
|---|---|
| [`$43C9 PushOP1`](calls/43.md#s43C9) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $43C9, including conicgrz.8xk at `15:413A` (12×), conicgrz.8xk at `15:417B` (25×), conicgrz.8xk at `15:4EB8` (25×).

- ◆ `02:496F` CALL · [`$4651 LSUM`](calls/46.md#s4651)
- ◆ `02:49A3` CALL · [`$4654 CUMSUM`](calls/46.md#s4654)
- `02:4A0F` CALL
- `02:530A` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:53B2` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:53FA` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:541C` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:546B` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:566E` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5F20` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F32` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6236` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:631E` CALL
- `02:63F5` CALL · [`$467B FourExec`](calls/46.md#s467B)
- ◆ `02:6660` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `04:7B6C` CALL
- `04:7B77` CALL
- `05:56B4` CALL
- `05:58E3` CALL
- `05:59DC` CALL
- ◆ `07:50B2` CALL · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- ◆ `18:4F10` CALL
- ◆ `18:5A6E` CALL
- ◆ `18:60E9` CALL · [`$4ABC StoSysTok`](calls/4A.md#s4ABC)
- ◆ `18:6107` CALL · [`$4ABF StoAns`](calls/4A.md#s4ABF)
- ◆ `18:610F` CALL · [`$4AC2 StoTheta`](calls/4A.md#s4AC2)
- ◆ `18:6117` CALL · [`$4AC5 StoR`](calls/4A.md#s4AC5)
- ◆ `18:611F` CALL · [`$4AC8 StoY`](calls/4A.md#s4AC8)
- ◆ `18:614F` CALL · [`$4ACE StoT`](calls/4A.md#s4ACE)
- ◆ `18:6157` CALL · [`$4AD1 StoX`](calls/4A.md#s4AD1)
- ◆ `18:68C8` CALL · [`$4B10 PUSHNUM`](calls/4B.md#s4B10)
- `18:6A9B` CALL
- ◆ `18:6BDC` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6C02` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6C14` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- ◆ `18:6C5D` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:7F13` CALL · [`$4E5E ReadProgramString`](calls/4E.md#s4E5E), [`$4E61 ReadProgramExpression`](calls/4E.md#s4E61)
- ◆ `19:44EA` CALL
- ◆ `1A:5D15` CALL · [`$4B9A ExTest_INT`](calls/4B.md#s4B9A)
- ◆ `1A:7303` CALL

<a id="p002295"></a>
### `00:2295` · offset `$02295`

| Selector and name | Provenance |
|---|---|
| [`$43CC PushMCplxO1`](calls/43.md#s43CC) | TI, TI SDK |

- `00:2292` fallthrough · [`$43C9 PushOP1`](calls/43.md#s43C9)
- `02:5110` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:511F` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5138` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5145` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5155` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5228` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5DF6` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:60EB` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:614F` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6158` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6A52` CALL · [`$4E8B CSquare`](calls/4E.md#s4E8B)
- ◆ `03:5A44` CALL · [`$4798 CLine`](calls/47.md#s4798)
- ◆ `03:5D7F` CALL · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `03:6338` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6554` CALL
- `03:6E94` CALL
- ◆ `03:7028` CALL · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- ◆ `04:438D` CALL · [`$4DC8 CPoint`](calls/4D.md#s4DC8)
- `04:5851` CALL
- `04:6AD2` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C4B` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C56` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6D23` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:71DA` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `04:7204` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `04:721F` CALL
- ◆ `04:7C91` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7F62` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)
- ◆ `19:75A1` CALL
- `1A:4C85` CALL
- ◆ `1A:7454` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:7578` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p002298"></a>
### `00:2298` · offset `$02298`

| Selector and name | Provenance |
|---|---|
| [`$43CF PushMCplx`](calls/43.md#s43CF) | WikiTI |

- `00:2271` JR · [`$43C0 PushOP5`](calls/43.md#s43C0)
- ◆ `00:2289` JR · [`$43C6 PushMCplxO3`](calls/43.md#s43C6)
- ◆ `00:2295` fallthrough · [`$43CC PushMCplxO1`](calls/43.md#s43CC)

<a id="p0022AB"></a>
### `00:22AB` · offset `$022AB`

| Selector and name | Provenance |
|---|---|
| [`$43D2 ExMCplxO1`](calls/43.md#s43D2) | Wilson |

- `02:54AB` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6BE3` CALL · [`$4EAC CXrootY`](calls/4E.md#s4EAC)
- ◆ `02:6C07` CALL · [`$4EB2 CYtoX`](calls/4E.md#s4EB2)

<a id="p0022BC"></a>
### `00:22BC` · offset `$022BC`

| Selector and name | Provenance |
|---|---|
| [`$43D5 Exch9`](calls/43.md#s43D5) | TI, TI SDK, Wilson |

- ◆ `00:22BB` fallthrough · [`$43D2 ExMCplxO1`](calls/43.md#s43D2)
- ◆ `02:6A6B` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)

<a id="p0022C1"></a>
### `00:22C1` · offset `$022C1`

| Selector and name | Provenance |
|---|---|
| [`$43D8 CpyTo1FPS11`](calls/43.md#s43D8) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0022CC"></a>
### `00:22CC` · offset `$022CC`

| Selector and name | Provenance |
|---|---|
| [`$43DB CpyTo2FPS5`](calls/43.md#s43DB) | TI, TI SDK, Wilson |

- `03:690C` CALL
- `03:691C` CALL
- `1A:4B9F` CALL
- `1A:4CD2` CALL
- `1A:4CFD` CALL
- ◆ `1A:68C1` CALL
- ◆ `1A:68DA` CALL
- `1A:69A8` CALL

<a id="p0022D1"></a>
### `00:22D1` · offset `$022D1`

| Selector and name | Provenance |
|---|---|
| [`$43DE CpyTo1FPS5`](calls/43.md#s43DE) | TI, TI SDK, Wilson |

- `02:6029` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:602D` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `03:6738` CALL
- ◆ `04:7E2B` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `07:72DE` CALL
- ◆ `1A:66B0` CALL
- `1A:6AC8` CALL
- `1A:761D` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p0022DC"></a>
### `00:22DC` · offset `$022DC`

| Selector and name | Provenance |
|---|---|
| [`$43E1 CpyTo2FPS6`](calls/43.md#s43E1) | TI, TI SDK, Wilson |

- `1A:69BC` CALL

<a id="p0022E1"></a>
### `00:22E1` · offset `$022E1`

| Selector and name | Provenance |
|---|---|
| [`$43E4 CpyTo1FPS6`](calls/43.md#s43E4) | TI, TI SDK, Wilson |

- ◆ `04:7E08` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `1A:4CDE` CALL
- `1A:4CF0` CALL
- `1A:4CFA` CALL
- `1A:4D0E` CALL
- `1A:4D66` CALL
- ◆ `1A:66DA` CALL
- ◆ `1A:68D0` CALL
- `1A:6A58` CALL
- `1A:6ACE` CALL
- ◆ `1A:7581` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p0022EB"></a>
### `00:22EB` · offset `$022EB`

| Selector and name | Provenance |
|---|---|
| [`$43E7 CpyTo2FPS7`](calls/43.md#s43E7) | TI, TI SDK, Wilson |

- `1A:69B2` CALL

<a id="p0022F0"></a>
### `00:22F0` · offset `$022F0`

| Selector and name | Provenance |
|---|---|
| [`$43EA CpyTo1FPS7`](calls/43.md#s43EA) | TI, TI SDK, Wilson |

- `1A:6D43` CALL

<a id="p0022FA"></a>
### `00:22FA` · offset `$022FA`

| Selector and name | Provenance |
|---|---|
| [`$43ED CpyTo1FPS8`](calls/43.md#s43ED) | TI, TI SDK, Wilson |

- `1A:6B45` CALL

<a id="p0022FF"></a>
### `00:22FF` · offset `$022FF`

| Selector and name | Provenance |
|---|---|
| [`$43F0 CpyTo2FPS8`](calls/43.md#s43F0) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p002309"></a>
### `00:2309` · offset `$02309`

| Selector and name | Provenance |
|---|---|
| [`$43F3 CpyTo1FPS10`](calls/43.md#s43F3) | TI, TI SDK, Wilson |

- `1A:6D19` CALL

<a id="p002313"></a>
### `00:2313` · offset `$02313`

| Selector and name | Provenance |
|---|---|
| [`$43F6 CpyTo1FPS9`](calls/43.md#s43F6) | TI, TI SDK, Wilson |

- `1A:6D3B` CALL

<a id="p00231D"></a>
### `00:231D` · offset `$0231D`

| Selector and name | Provenance |
|---|---|
| [`$43F9 CpyTo2FPS4`](calls/43.md#s43F9) | TI, TI SDK, Wilson |

- `03:5EC6` CALL
- `03:5ED7` CALL
- `03:626E` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `1A:48C4` CALL
- `1A:4B34` CALL
- `1A:4DA7` CALL
- `1A:69C9` CALL
- `1A:7715` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p002327"></a>
### `00:2327` · offset `$02327`

| Selector and name | Provenance |
|---|---|
| [`$43FC CpyTo6FPS3`](calls/43.md#s43FC) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p00232C"></a>
### `00:232C` · offset `$0232C`

| Selector and name | Provenance |
|---|---|
| [`$43FF CpyTo6FPS2`](calls/43.md#s43FF) | TI, TI SDK, Wilson |

- `02:60FC` CALL

<a id="p002331"></a>
### `00:2331` · offset `$02331`

| Selector and name | Provenance |
|---|---|
| [`$4402 CpyTo2FPS3`](calls/44.md#s4402) | TI, TI SDK, Wilson |

- ◆ `02:57DF` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `03:5AEF` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:5FF4` CALL
- `04:75AC` CALL
- ◆ `07:6C4B` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:7173` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:7255` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:72C0` CALL
- `1A:44CA` CALL
- `1A:451F` CALL
- `1A:46A7` CALL
- `1A:47A2` CALL
- `1A:4BC6` CALL
- `1A:4C8F` CALL
- `1A:4D8F` CALL
- `1A:69D9` CALL
- `1A:6C5D` CALL
- `1A:6DDC` CALL
- `1A:6E8A` CALL
- `1A:7047` CALL

<a id="p002336"></a>
### `00:2336` · offset `$02336`

| Selector and name | Provenance |
|---|---|
| [`$4405 CPYCTO1FPS3`](calls/44.md#s4405) | Wilson |

- `02:53BB` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)

<a id="p002339"></a>
### `00:2339` · offset `$02339`

| Selector and name | Provenance |
|---|---|
| [`$4408 CpyTo1FPS3`](calls/44.md#s4408) | TI, TI SDK, Wilson |

- `00:2336` fallthrough · [`$4405 CPYCTO1FPS3`](calls/44.md#s4405)
- `02:6707` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6737` CALL
- `03:5A7E` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:627F` CALL
- `03:677B` JP
- `04:5FF5` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:71EC` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- ◆ `07:6C61` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `07:6C88` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:725E` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:579C` CALL
- `18:57D6` CALL
- ◆ `19:75B6` CALL
- `1A:44A2` CALL
- `1A:44D3` CALL
- `1A:45B4` CALL
- `1A:4728` CALL
- `1A:473B` JP
- `1A:478B` CALL
- ◆ `1A:497E` CALL
- `1A:4AEF` CALL
- `1A:4AF3` CALL
- `1A:4B40` CALL
- `1A:4B6C` CALL
- `1A:4C15` CALL
- `1A:4C2D` CALL
- `1A:4C4C` CALL
- `1A:4C66` CALL
- `1A:4C88` CALL
- `1A:4C9D` CALL
- `1A:4CA7` CALL
- `1A:4CB0` CALL
- ◆ `1A:66E0` CALL
- `1A:6A60` CALL
- `1A:6C86` CALL
- `1A:6C92` CALL
- `1A:6E49` CALL
- `1A:6E74` CALL
- ◆ `1A:758F` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:75AF` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p00233C"></a>
### `00:233C` · offset `$0233C`

| Selector and name | Provenance |
|---|---|
| [`$440B CPYFPS3`](calls/44.md#s440B) | Wilson |

- ◆ `00:232A` JR · [`$43FC CpyTo6FPS3`](calls/43.md#s43FC)
- ◆ `00:2334` JR · [`$4402 CpyTo2FPS3`](calls/44.md#s4402)
- ◆ `00:2339` fallthrough · [`$4408 CpyTo1FPS3`](calls/44.md#s4408)

<a id="p002343"></a>
### `00:2343` · offset `$02343`

| Selector and name | Provenance |
|---|---|
| [`$440E CpyTo1FPS4`](calls/44.md#s440E) | TI, TI SDK, Wilson |

- `03:6058` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6770` JP
- ◆ `07:6C31` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `1A:4509` CALL
- `1A:4698` CALL
- `1A:471D` CALL
- `1A:479C` CALL
- ◆ `1A:4987` CALL
- `1A:4B79` CALL
- `1A:4BC3` CALL
- `1A:4C20` CALL
- ◆ `1A:66D1` CALL
- `1A:6BC4` CALL
- `1A:6C42` CALL
- `1A:6E42` CALL
- `1A:7041` CALL
- ◆ `1A:762A` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p002348"></a>
### `00:2348` · offset `$02348`

| Selector and name | Provenance |
|---|---|
| [`$4411 CpyTo3FPS2`](calls/44.md#s4411) | TI, TI SDK, Wilson |

- `03:622A` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `07:71CB` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)

<a id="p00234D"></a>
### `00:234D` · offset `$0234D`

| Selector and name | Provenance |
|---|---|
| [`$4414 CpyTo5FPST`](calls/44.md#s4414) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p002352"></a>
### `00:2352` · offset `$02352`

| Selector and name | Provenance |
|---|---|
| [`$4417 CpyTo6FPST`](calls/44.md#s4417) | TI, TI SDK, Wilson |

- `02:589F` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `1A:79BE` CALL
- `1A:79D2` CALL
- `1A:79E3` CALL
- `1A:7A50` JP

<a id="p002357"></a>
### `00:2357` · offset `$02357`

| Selector and name | Provenance |
|---|---|
| [`$441A CpyTo4FPST`](calls/44.md#s441A) | TI, TI SDK, Wilson |

- `03:6227` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6236` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:637A` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64DF` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:656C` CALL
- `03:657E` CALL
- `07:71CE` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `1C:5D44` CALL

<a id="p00235C"></a>
### `00:235C` · offset `$0235C`

| Selector and name | Provenance |
|---|---|
| [`$441D CpyTo3FPST`](calls/44.md#s441D) | TI, TI SDK, Wilson |

- ◆ `02:5031` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `04:57BE` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:7C2A` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `19:468D` CALL · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)

<a id="p002361"></a>
### `00:2361` · offset `$02361`

| Selector and name | Provenance |
|---|---|
| [`$4420 CpyTo2FPST`](calls/44.md#s4420) | TI, TI SDK, Wilson |

- `02:41BB` CALL
- ◆ `02:4622` CALL
- ◆ `02:468C` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:46BF` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:4E6E` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- ◆ `02:57B9` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:57D9` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:64A0` CALL
- `02:659C` CALL
- ◆ `02:69EE` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6AAB` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- `03:5FB1` CALL
- `03:60EA` CALL
- `03:610D` CALL
- `03:612E` CALL
- `03:620C` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:624B` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:649E` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64B9` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64D0` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6551` CALL
- ◆ `03:6F56` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `04:7557` CALL
- `04:7D28` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7E62` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7E6E` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `07:71E8` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:4EE6` CALL
- `18:57D3` CALL
- `18:5809` CALL
- ◆ `18:5E3C` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:7566` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- ◆ `1A:42FB` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:441D` CALL
- ◆ `1A:4429` CALL
- `1A:44D6` CALL
- `1A:4604` CALL
- `1A:4617` CALL
- `1A:469E` CALL
- `1A:48CA` CALL
- `1A:4CD8` CALL
- `1A:4CF3` CALL
- `1A:4D01` CALL
- `1A:5032` CALL
- ◆ `1A:551D` CALL
- `1A:5ECD` CALL
- `1A:6956` CALL
- `1A:6976` CALL
- `1A:6A06` CALL
- `1A:6CBF` CALL
- `1A:6CDD` CALL
- `1A:6E11` CALL
- `1A:6F7C` CALL
- `1A:6FA3` CALL
- `1A:7180` CALL
- `1A:7AB2` CALL
- ◆ `1B:6E5C` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6EBE` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1C:5D4A` CALL

<a id="p002366"></a>
### `00:2366` · offset `$02366`

| Selector and name | Provenance |
|---|---|
| [`$4423 CpyTo1FPST`](calls/44.md#s4423) | TI, TI SDK, Wilson |

- `02:45C2` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5422` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:605B` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:65E9` CALL
- `02:6772` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:68A1` CALL
- ◆ `02:6BF4` CALL · [`$4EAF ComplexPowerContinuation`](calls/4E.md#s4EAF)
- ◆ `03:5B08` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:626B` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `03:63CF` CALL · [`$47A7 POINT_STAT_HLP`](calls/47.md#s47A7)
- `03:66F7` CALL · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:6775` JP
- `04:5798` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57CA` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57D3` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5838` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:7C15` CALL · [`$48BB TanLnF`](calls/48.md#s48BB)
- `04:7EA5` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `05:4797` CALL
- ◆ `07:544C` CALL · [`$4A56 ConvLrToLc`](calls/4A.md#s4A56)
- ◆ `07:573D` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:692B` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:733C` CALL
- `18:4EFE` CALL
- `18:5FEA` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:617B` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:64FA` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6BC0` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:7106` CALL
- `19:50E6` CALL
- `19:6F8C` CALL · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:6FF2` CALL · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:7033` CALL · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:7401` CALL
- ◆ `19:7433` CALL
- ◆ `1A:4311` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:431C` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:44F9` CALL
- `1A:4581` CALL
- `1A:468E` CALL
- `1A:46DB` CALL
- `1A:4884` CALL
- `1A:48A9` CALL
- `1A:49D9` CALL
- `1A:4BF0` CALL
- `1A:4D4A` CALL
- `1A:4D56` CALL
- ◆ `1A:6785` CALL
- `1A:6C9E` CALL
- `1A:6CCB` CALL
- `1A:6E64` CALL
- `1A:719E` CALL
- `1A:71CB` CALL
- ◆ `1A:74B1` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- ◆ `1A:75E6` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76F0` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:77CB` CALL
- `1A:781C` CALL
- ◆ `1A:7835` CALL
- ◆ `1B:6E98` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1C:4953` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:5D03` CALL
- `1C:5D2C` CALL

<a id="p002369"></a>
### `00:2369` · offset `$02369`

| Selector and name | Provenance |
|---|---|
| [`$4426 CPYFPST`](calls/44.md#s4426) | Wilson |

- ◆ `00:2350` JR · [`$4414 CpyTo5FPST`](calls/44.md#s4414)
- ◆ `00:2355` JR · [`$4417 CpyTo6FPST`](calls/44.md#s4417)
- ◆ `00:235A` JR · [`$441A CpyTo4FPST`](calls/44.md#s441A)
- ◆ `00:235F` JR · [`$441D CpyTo3FPST`](calls/44.md#s441D)
- ◆ `00:2364` JR · [`$4420 CpyTo2FPST`](calls/44.md#s4420)
- ◆ `00:2366` fallthrough · [`$4423 CpyTo1FPST`](calls/44.md#s4423)
- ◆ `04:7E48` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `07:7228` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)

<a id="p00236E"></a>
### `00:236E` · offset `$0236E`

| Selector and name | Provenance |
|---|---|
| [`$4429 CpyStack`](calls/44.md#s4429) | TI, TI SDK, Wilson |

- ◆ `00:22C9` JP · [`$43D8 CpyTo1FPS11`](calls/43.md#s43D8)
- ◆ `00:22D9` JP · [`$43DB CpyTo2FPS5`](calls/43.md#s43DB), [`$43DE CpyTo1FPS5`](calls/43.md#s43DE), [`$43E1 CpyTo2FPS6`](calls/43.md#s43E1), [`$43E4 CpyTo1FPS6`](calls/43.md#s43E4)
- ◆ `00:22F8` JR · [`$43E7 CpyTo2FPS7`](calls/43.md#s43E7), [`$43EA CpyTo1FPS7`](calls/43.md#s43EA)
- ◆ `00:2307` JR · [`$43ED CpyTo1FPS8`](calls/43.md#s43ED), [`$43F0 CpyTo2FPS8`](calls/43.md#s43F0)
- ◆ `00:2311` JR · [`$43F3 CpyTo1FPS10`](calls/43.md#s43F3)
- ◆ `00:231B` JR · [`$43F6 CpyTo1FPS9`](calls/43.md#s43F6)
- ◆ `00:2325` JR · [`$43F9 CpyTo2FPS4`](calls/43.md#s43F9), [`$440E CpyTo1FPS4`](calls/44.md#s440E)
- ◆ `00:2341` JR · [`$440B CPYFPS3`](calls/44.md#s440B)
- ◆ `00:236C` fallthrough · [`$4426 CPYFPST`](calls/44.md#s4426), [`$46AE CPYTO4EST`](calls/46.md#s46AE), [`$46B1 CPYTO2EST`](calls/46.md#s46B1), [`$46B4 CPYTO1EST`](calls/46.md#s46B4)
- ◆ `00:2387` JR · [`$4435 CPYFPS1`](calls/44.md#s4435), [`$4681 CPYTO2ES1`](calls/46.md#s4681), [`$4684 CPYTO6ES1`](calls/46.md#s4684), [`$4687 CPYTO1ES1`](calls/46.md#s4687), [`$468A CPYTO3ES1`](calls/46.md#s468A)
- ◆ `00:2396` JR · [`$443E CPYFPS2`](calls/44.md#s443E), [`$468D CPYTO3ES2`](calls/46.md#s468D), [`$4690 CPYTO2ES2`](calls/46.md#s4690), [`$4693 CPYTO1ES2`](calls/46.md#s4693)
- ◆ `00:293D` JP · [`$4696 CPYTO2ES3`](calls/46.md#s4696), [`$4699 CPYTO1ES3`](calls/46.md#s4699), [`$469C CPYTO3ES4`](calls/46.md#s469C), [`$469F CPYTO6ES3`](calls/46.md#s469F), [`$46A2 CPYTO2ES4`](calls/46.md#s46A2), [`$46A5 CPYTO1ES4`](calls/46.md#s46A5), [`$46A8 CPYTO2ES5`](calls/46.md#s46A8), [`$46AB CPYTO1ES5`](calls/46.md#s46AB), [`$46B7 CPYTO2ES6`](calls/46.md#s46B7), [`$46BA CPYTO1ES6`](calls/46.md#s46BA), [`$46BD CPYTO2ES7`](calls/46.md#s46BD), [`$46C0 CPYTO1ES7`](calls/46.md#s46C0), [`$46C3 CPYTO2ES8`](calls/46.md#s46C3), [`$46C6 CPYTO1ES8`](calls/46.md#s46C6), [`$46C9 CPYTO1ES9`](calls/46.md#s46C9), [`$46CC CPYTO2ES9`](calls/46.md#s46CC), [`$46CF CPYTO2ES10`](calls/46.md#s46CF), [`$46D2 CPYTO1ES10`](calls/46.md#s46D2), [`$46D5 CPYTO2ES11`](calls/46.md#s46D5), [`$46D8 CPYTO1ES11`](calls/46.md#s46D8), [`$46DB CPYTO2ES12`](calls/46.md#s46DB), [`$46DE CPYTO1ES12`](calls/46.md#s46DE), [`$46E1 CPYTO2ES13`](calls/46.md#s46E1), [`$46E4 CPYTO1ES13`](calls/46.md#s46E4), [`$46E7 CPYTO1ES14`](calls/46.md#s46E7), [`$46EA CPYTO1ES16`](calls/46.md#s46EA), [`$46ED CPYTO1ES17`](calls/46.md#s46ED), [`$46F0 CPYTO1ES18`](calls/46.md#s46F0), [`$46F3 CPYTO1ES15`](calls/46.md#s46F3), [`$46F6 CPYTO2ES15`](calls/46.md#s46F6)

<a id="p002375"></a>
### `00:2375` · offset `$02375`

| Selector and name | Provenance |
|---|---|
| [`$442C CpyTo3FPS1`](calls/44.md#s442C) | TI, TI SDK, Wilson |

- ◆ `02:6900` CALL
- `03:6239` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6248` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6377` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:6B3E` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:71AC` CALL · [`$4897 YRES`](calls/48.md#s4897)

<a id="p00237A"></a>
### `00:237A` · offset `$0237A`

| Selector and name | Provenance |
|---|---|
| [`$442F CpyTo2FPS1`](calls/44.md#s442F) | TI, TI SDK, Wilson |

- ◆ `02:57A6` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `03:5EEF` CALL
- `03:5F92` CALL
- `03:61EE` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6569` CALL
- `03:66FD` CALL · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- ◆ `03:6F47` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `04:7EE7` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `07:694D` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:696F` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:722B` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:5811` CALL
- ◆ `19:467E` CALL · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- `1A:43EC` CALL
- `1A:43FB` CALL
- `1A:44B8` CALL
- `1A:44F2` CALL
- `1A:4502` CALL
- `1A:450C` CALL
- `1A:46AB` CALL
- `1A:47A9` CALL
- `1A:47CF` CALL
- `1A:48AF` CALL
- `1A:48D3` CALL
- `1A:4901` CALL
- `1A:4955` CALL
- `1A:4C55` CALL
- `1A:4CB7` CALL
- `1A:4D9B` CALL
- ◆ `1A:54FD` CALL
- `1A:5ED6` CALL
- `1A:69F6` CALL
- `1A:6B97` CALL
- `1A:6CB6` CALL
- `1A:6DFE` CALL
- `1A:6FC9` CALL
- `1A:75FA` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:77D7` CALL
- `1A:7928` CALL
- `1A:796D` CALL
- ◆ `1B:6E48` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6EA9` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p00237F"></a>
### `00:237F` · offset `$0237F`

| Selector and name | Provenance |
|---|---|
| [`$4432 CpyTo1FPS1`](calls/44.md#s4432) | TI, TI SDK, Wilson |

- `02:542B` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6670` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6698` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:66B2` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67A3` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6904` CALL
- ◆ `02:6910` CALL
- ◆ `02:694E` CALL
- ◆ `02:6C9B` CALL
- `03:5A8A` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `03:5AEC` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:60E7` CALL
- `03:6277` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:628E` CALL
- ◆ `03:63C3` CALL · [`$47A7 POINT_STAT_HLP`](calls/47.md#s47A7)
- `03:676D` JP
- ◆ `04:7C40` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7C76` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7E65` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7E71` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `07:5731` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- ◆ `07:575B` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- ◆ `07:67DA` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6909` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6C29` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `07:6C4E` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `07:6C5A` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:715C` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:71EB` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:4EF4` CALL
- ◆ `19:75AF` CALL
- ◆ `1A:4364` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4387` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4423` CALL
- `1A:44C4` CALL
- `1A:451C` CALL
- `1A:4549` CALL
- `1A:462E` CALL
- `1A:4649` CALL
- `1A:4683` CALL
- `1A:4840` CALL
- `1A:4939` CALL
- `1A:49A7` CALL
- `1A:49E6` CALL
- `1A:4B56` CALL
- `1A:4B8C` CALL
- `1A:4BE4` CALL
- `1A:4C01` CALL
- ◆ `1A:552A` CALL
- `1A:648B` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:696A` CALL
- `1A:6B4B` CALL
- `1A:6C98` CALL
- `1A:6CC5` CALL
- `1A:6CD1` CALL
- `1A:6CDA` CALL
- `1A:6E6C` CALL
- `1A:6F92` CALL
- ◆ `1A:747C` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:75C8` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7617` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76D2` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1B:6E31` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- ◆ `1B:6E85` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p002382"></a>
### `00:2382` · offset `$02382`

| Selector and name | Provenance |
|---|---|
| [`$4435 CPYFPS1`](calls/44.md#s4435) | Wilson |

- ◆ `00:2378` JR · [`$442C CpyTo3FPS1`](calls/44.md#s442C)
- ◆ `00:237D` JR · [`$442F CpyTo2FPS1`](calls/44.md#s442F)
- ◆ `00:237F` fallthrough · [`$4432 CpyTo1FPS1`](calls/44.md#s4432)
- `03:6EA0` CALL
- `04:5A41` CALL
- `04:7F8B` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)

<a id="p002389"></a>
### `00:2389` · offset `$02389`

| Selector and name | Provenance |
|---|---|
| [`$4438 CpyTo2FPS2`](calls/44.md#s4438) | TI, TI SDK, Wilson |

- ◆ `00:2336` CALL · [`$4405 CPYCTO1FPS3`](calls/44.md#s4405)
- ◆ `02:57BF` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:6A79` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6AC6` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `03:5B0B` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:5E9A` CALL
- `03:5FD0` CALL
- `03:61E6` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6709` CALL · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `04:71EF` CALL · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- ◆ `07:67CF` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:67EA` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `18:579F` CALL
- ◆ `19:75BC` CALL
- ◆ `1A:43A3` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:45A4` CALL
- `1A:4791` CALL
- `1A:48F8` CALL
- `1A:493F` CALL
- `1A:49FB` CALL
- `1A:4B46` CALL
- `1A:4B59` CALL
- `1A:4B92` CALL
- `1A:4BCC` CALL
- `1A:4BFA` CALL
- `1A:4C0A` CALL
- `1A:4C18` CALL
- `1A:4C70` CALL
- `1A:4CA0` JP
- `1A:4CB3` CALL
- `1A:4CE7` CALL
- `1A:4D17` CALL
- `1A:4D7D` CALL
- ◆ `1A:54F7` CALL
- ◆ `1A:6615` CALL
- `1A:69E9` CALL
- `1A:6DEB` CALL
- `1A:6E77` CALL
- ◆ `1A:75EC` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76E4` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p00238E"></a>
### `00:238E` · offset `$0238E`

| Selector and name | Provenance |
|---|---|
| [`$443B CpyTo1FPS2`](calls/44.md#s443B) | TI, TI SDK, Wilson |

- ◆ `02:66B8` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:66F1` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6701` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6723` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6780` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6784` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6A58` CALL · [`$4E8E CMult`](calls/4E.md#s4E8E)
- ◆ `02:6AB7` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- `03:60CA` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:623F` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:62A2` CALL
- `03:6700` CALL · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:6778` JP
- ◆ `04:5FE3` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:75B8` CALL
- ◆ `04:7C5B` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7D63` CALL · [`$48C1 DrawCmd`](calls/48.md#s48C1)
- `04:7ED3` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F72` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `07:6900` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:696C` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6C76` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:7176` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:7252` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:726D` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- ◆ `1A:438E` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43E6` CALL
- `1A:4490` CALL
- `1A:44B5` CALL
- `1A:45AB` CALL
- `1A:45C8` CALL
- `1A:4717` CALL
- `1A:4749` CALL
- `1A:4778` CALL
- `1A:47C7` CALL
- `1A:47EA` CALL
- `1A:48DC` CALL
- `1A:4B01` CALL
- `1A:4BD1` CALL
- `1A:4BEA` CALL
- `1A:5045` CALL
- `1A:6C69` CALL
- `1A:6C8C` CALL
- `1A:6CA4` CALL
- `1A:6CAD` CALL
- `1A:6CB3` CALL
- `1A:6CBC` CALL
- `1A:6E52` CALL
- `1A:765B` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7679` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7ABD` CALL

<a id="p002391"></a>
### `00:2391` · offset `$02391`

| Selector and name | Provenance |
|---|---|
| [`$443E CPYFPS2`](calls/44.md#s443E) | Wilson |

- ◆ `00:232F` JR · [`$43FF CpyTo6FPS2`](calls/43.md#s43FF)
- ◆ `00:234B` JR · [`$4411 CpyTo3FPS2`](calls/44.md#s4411)
- ◆ `00:238C` JR · [`$4438 CpyTo2FPS2`](calls/44.md#s4438)
- ◆ `00:238E` fallthrough · [`$443B CpyTo1FPS2`](calls/44.md#s443B)
- ◆ `04:7E18` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `04:7E42` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)

<a id="p002398"></a>
### `00:2398` · offset `$02398`

| Selector and name | Provenance |
|---|---|
| [`$4441 CpyO3ToFPST`](calls/44.md#s4441) | TI, TI SDK, Wilson |

- ◆ `02:462B` CALL

<a id="p00239D"></a>
### `00:239D` · offset `$0239D`

| Selector and name | Provenance |
|---|---|
| [`$4444 CpyO2ToFPST`](calls/44.md#s4444) | TI, TI SDK, Wilson |

- `02:45C5` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6C01` CALL · [`$4EAF ComplexPowerContinuation`](calls/4E.md#s4EAF)
- `03:6380` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:57C1` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:6C96` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:71B7` CALL · [`$4897 YRES`](calls/48.md#s4897)
- ◆ `04:7C18` CALL · [`$48BB TanLnF`](calls/48.md#s48BB)
- ◆ `04:7C2D` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7F9C` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)

<a id="p0023A2"></a>
### `00:23A2` · offset `$023A2`

| Selector and name | Provenance |
|---|---|
| [`$4447 CpyO6ToFPST`](calls/44.md#s4447) | TI, TI SDK, Wilson |

- `02:587E` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6829` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)

<a id="p0023A7"></a>
### `00:23A7` · offset `$023A7`

| Selector and name | Provenance |
|---|---|
| [`$444A CpyO1ToFPST`](calls/44.md#s444A) | TI, TI SDK, Wilson |

- ◆ `02:69FD` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- ◆ `02:6AB1` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- `03:5FBB` CALL
- `03:6110` CALL
- `03:6135` JP
- `03:6210` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64B3` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64FD` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:650F` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:5A4A` CALL
- ◆ `04:6938` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B20` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B47` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:7D6F` CALL · [`$48C1 DrawCmd`](calls/48.md#s48C1)
- ◆ `04:7E35` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `04:7E4C` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `07:5456` CALL · [`$4A56 ConvLrToLc`](calls/4A.md#s4A56)
- `07:71C1` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:71D2` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:4EE9` CALL
- ◆ `19:4690` CALL · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- ◆ `1A:4317` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:432C` CALL · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- ◆ `1A:4420` CALL
- `1A:4566` CALL
- `1A:4694` CALL
- `1A:4725` CALL
- `1A:4746` CALL
- `1A:47C4` CALL
- ◆ `1A:4984` CALL
- ◆ `1A:5527` CALL
- `1A:5EB3` CALL
- `1A:697A` CALL
- `1A:6A0A` CALL
- `1A:6B57` CALL
- `1A:6B74` CALL
- `1A:6BDB` CALL
- `1A:6C7F` CALL
- `1A:6D7B` CALL
- `1A:7050` CALL
- `1A:7933` CALL
- `1A:7961` CALL
- `1A:7978` CALL
- ◆ `1B:6E1F` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)
- `1C:5CE2` CALL

<a id="p0023AA"></a>
### `00:23AA` · offset `$023AA`

| Selector and name | Provenance |
|---|---|
| [`$444D CpyToFPST`](calls/44.md#s444D) | TI, TI SDK, Wilson |

- ◆ `00:239B` JR · [`$4441 CpyO3ToFPST`](calls/44.md#s4441)
- ◆ `00:23A0` JR · [`$4444 CpyO2ToFPST`](calls/44.md#s4444)
- ◆ `00:23A5` JR · [`$4447 CpyO6ToFPST`](calls/44.md#s4447)
- ◆ `00:23A7` fallthrough · [`$444A CpyO1ToFPST`](calls/44.md#s444A)
- ◆ `03:5BAC` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:6EAE` CALL

<a id="p0023AF"></a>
### `00:23AF` · offset `$023AF`

| Selector and name | Provenance |
|---|---|
| [`$4450 CpyToStack`](calls/44.md#s4450) | TI, TI SDK, Wilson |

- ◆ `00:23AD` fallthrough · [`$444D CpyToFPST`](calls/44.md#s444D), [`$46F9 CPYO1TOEST`](calls/46.md#s46F9)
- ◆ `00:23CE` JR · [`$445F CpyToFPS1`](calls/44.md#s445F)
- ◆ `00:23E7` JR · [`$446E CpyToFPS2`](calls/44.md#s446E)
- ◆ `00:23FB` JR · [`$447A CpyToFPS3`](calls/44.md#s447A)
- ◆ `00:240C` JR · [`$447D CpyO1ToFPS6`](calls/44.md#s447D), [`$4480 CpyO1ToFPS7`](calls/44.md#s4480)
- ◆ `00:2416` JR · [`$4483 CpyO1ToFPS5`](calls/44.md#s4483)
- ◆ `00:2425` JR · [`$4486 CpyO2ToFPS4`](calls/44.md#s4486), [`$4489 CpyO1ToFPS4`](calls/44.md#s4489)
- ◆ `00:2A1C` JP · [`$46FC CPYO1TOES1`](calls/46.md#s46FC), [`$46FF CPYO6TOES1`](calls/46.md#s46FF), [`$4702 CPYO6TOES3`](calls/47.md#s4702), [`$4705 CPYO1TOES2`](calls/47.md#s4705), [`$4708 CPYO2TOES2`](calls/47.md#s4708), [`$470B CPYO1TOES3`](calls/47.md#s470B), [`$470E CopyOP1ToES4`](calls/47.md#s470E), [`$4711 CPYO1TOES5`](calls/47.md#s4711), [`$4714 CPYO1TOES6`](calls/47.md#s4714), [`$4717 CPYO1TOES7`](calls/47.md#s4717), [`$471A CPYO2TOES4`](calls/47.md#s471A), [`$471D CPYO2TOES5`](calls/47.md#s471D), [`$4720 CPYO2TOES6`](calls/47.md#s4720), [`$4723 CPYO2TOES7`](calls/47.md#s4723), [`$4726 CPYO2TOES8`](calls/47.md#s4726), [`$4729 CPYO2TOES9`](calls/47.md#s4729), [`$472C CPYO1TOES8`](calls/47.md#s472C), [`$472F CPYO1TOES9`](calls/47.md#s472F), [`$4732 CPYO1TOES10`](calls/47.md#s4732), [`$4735 CPYO1TOES11`](calls/47.md#s4735), [`$4738 CPYO1TOES12`](calls/47.md#s4738), [`$473B CPYO1TOES13`](calls/47.md#s473B), [`$473E CPYO1TOES14`](calls/47.md#s473E)

<a id="p0023B7"></a>
### `00:23B7` · offset `$023B7`

| Selector and name | Provenance |
|---|---|
| [`$4453 CpyO3ToFPS1`](calls/44.md#s4453) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0023BC"></a>
### `00:23BC` · offset `$023BC`

| Selector and name | Provenance |
|---|---|
| [`$4456 CpyO5ToFPS1`](calls/44.md#s4456) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0023C1"></a>
### `00:23C1` · offset `$023C1`

| Selector and name | Provenance |
|---|---|
| [`$4459 CpyO2ToFPS1`](calls/44.md#s4459) | TI, TI SDK, Wilson |

- ◆ `1A:7840` CALL

<a id="p0023C6"></a>
### `00:23C6` · offset `$023C6`

| Selector and name | Provenance |
|---|---|
| [`$445C CpyO1ToFPS1`](calls/44.md#s445C) | TI, TI SDK, Wilson |

- ◆ `02:57AA` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `03:5EF9` JP
- `03:5F9C` CALL
- `03:61C9` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:62A5` CALL
- `03:637D` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64F4` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6EA8` CALL
- `04:5A51` CALL
- `04:6B07` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B56` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C93` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:71B4` CALL · [`$4897 YRES`](calls/48.md#s4897)
- ◆ `04:7E12` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `04:7E21` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F7E` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `04:7F93` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)
- ◆ `07:6850` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6C03` CALL
- ◆ `07:6C57` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `19:4681` CALL · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- `1A:44D0` CALL
- `1A:44F6` CALL
- `1A:46AF` CALL
- `1A:48EF` CALL
- `1A:4DA1` JP
- `1A:69FA` CALL
- `1A:6C57` CALL
- `1A:6D72` CALL
- `1A:6FCF` CALL
- `1A:703E` CALL
- ◆ `1B:6E16` CALL · [`$4C66 DrawCirc2`](calls/4C.md#s4C66)

<a id="p0023C9"></a>
### `00:23C9` · offset `$023C9`

| Selector and name | Provenance |
|---|---|
| [`$445F CpyToFPS1`](calls/44.md#s445F) | TI, TI SDK, Wilson |

- ◆ `00:23BA` JR · [`$4453 CpyO3ToFPS1`](calls/44.md#s4453)
- ◆ `00:23BF` JR · [`$4456 CpyO5ToFPS1`](calls/44.md#s4456)
- ◆ `00:23C4` JR · [`$4459 CpyO2ToFPS1`](calls/44.md#s4459)
- ◆ `00:23C6` fallthrough · [`$445C CpyO1ToFPS1`](calls/44.md#s445C)
- ◆ `03:5BA5` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)

<a id="p0023D0"></a>
### `00:23D0` · offset `$023D0`

| Selector and name | Provenance |
|---|---|
| [`$4462 CpyO2ToFPS2`](calls/44.md#s4462) | TI, TI SDK, Wilson |

- `07:7182` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:725B` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)

<a id="p0023D5"></a>
### `00:23D5` · offset `$023D5`

| Selector and name | Provenance |
|---|---|
| [`$4465 CpyO3ToFPS2`](calls/44.md#s4465) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0023DA"></a>
### `00:23DA` · offset `$023DA`

| Selector and name | Provenance |
|---|---|
| [`$4468 CpyO6ToFPS2`](calls/44.md#s4468) | TI, TI SDK, Wilson |

- `02:6117` CALL

<a id="p0023DF"></a>
### `00:23DF` · offset `$023DF`

| Selector and name | Provenance |
|---|---|
| [`$446B CpyO1ToFPS2`](calls/44.md#s446B) | TI, TI SDK, Wilson |

- ◆ `02:57C3` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:6ABD` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6ACA` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)
- `03:5EA5` CALL
- `03:5FDA` CALL
- ◆ `03:6036` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:60A8` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6251` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:627A` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6291` CALL
- `03:62AE` CALL
- `04:5FF2` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:75A6` JP
- `04:75C2` JP
- ◆ `04:7E53` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `07:67FD` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6C09` CALL
- `07:71D9` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `1A:44C1` CALL
- `1A:45B1` CALL
- `1A:48E3` CALL
- `1A:4D89` CALL
- ◆ `1A:6619` CALL
- `1A:69ED` CALL
- `1A:6D69` CALL
- `1A:7032` CALL

<a id="p0023E2"></a>
### `00:23E2` · offset `$023E2`

| Selector and name | Provenance |
|---|---|
| [`$446E CpyToFPS2`](calls/44.md#s446E) | TI, TI SDK, Wilson |

- ◆ `00:23D3` JR · [`$4462 CpyO2ToFPS2`](calls/44.md#s4462)
- ◆ `00:23D8` JR · [`$4465 CpyO3ToFPS2`](calls/44.md#s4465)
- ◆ `00:23DD` JR · [`$4468 CpyO6ToFPS2`](calls/44.md#s4468)
- ◆ `00:23DF` fallthrough · [`$446B CpyO1ToFPS2`](calls/44.md#s446B)
- ◆ `03:5B9B` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)

<a id="p0023E9"></a>
### `00:23E9` · offset `$023E9`

| Selector and name | Provenance |
|---|---|
| [`$4471 CpyO5ToFPS3`](calls/44.md#s4471) | TI, TI SDK, Wilson |

- `04:75B2` JP

<a id="p0023EE"></a>
### `00:23EE` · offset `$023EE`

| Selector and name | Provenance |
|---|---|
| [`$4474 CpyO2ToFPS3`](calls/44.md#s4474) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0023F3"></a>
### `00:23F3` · offset `$023F3`

| Selector and name | Provenance |
|---|---|
| [`$4477 CpyO1ToFPS3`](calls/44.md#s4477) | TI, TI SDK, Wilson |

- ◆ `02:57E3` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `03:5FFE` CALL
- ◆ `03:603D` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6091` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6197` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:5FFE` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:75A3` CALL
- ◆ `07:6C51` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `07:6C70` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:717F` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:7258` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `1A:44EC` CALL
- `1A:45BA` CALL
- `1A:4D98` JP
- `1A:69DD` CALL
- `1A:6B48` CALL
- `1A:6C36` CALL
- `1A:6D60` CALL
- `1A:7026` CALL
- `1A:76A7` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7712` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p0023F6"></a>
### `00:23F6` · offset `$023F6`

| Selector and name | Provenance |
|---|---|
| [`$447A CpyToFPS3`](calls/44.md#s447A) | TI, TI SDK, Wilson |

- ◆ `00:23EC` JR · [`$4471 CpyO5ToFPS3`](calls/44.md#s4471)
- ◆ `00:23F1` JR · [`$4474 CpyO2ToFPS3`](calls/44.md#s4474)
- ◆ `00:23F3` fallthrough · [`$4477 CpyO1ToFPS3`](calls/44.md#s4477)
- ◆ `03:5B94` CALL · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)

<a id="p0023FD"></a>
### `00:23FD` · offset `$023FD`

| Selector and name | Provenance |
|---|---|
| [`$447D CpyO1ToFPS6`](calls/44.md#s447D) | TI, TI SDK, Wilson |

- `1A:69C0` CALL
- `1A:6ADC` CALL
- `1A:75C5` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:75E3` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p002404"></a>
### `00:2404` · offset `$02404`

| Selector and name | Provenance |
|---|---|
| [`$4480 CpyO1ToFPS7`](calls/44.md#s4480) | TI, TI SDK, Wilson |

- `1A:69B6` CALL

<a id="p00240E"></a>
### `00:240E` · offset `$0240E`

| Selector and name | Provenance |
|---|---|
| [`$4483 CpyO1ToFPS5`](calls/44.md#s4483) | TI, TI SDK, Wilson |

- `1A:69AC` CALL
- `1A:7614` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:7643` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- ◆ `1A:76C8` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7740` JP · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p002418"></a>
### `00:2418` · offset `$02418`

| Selector and name | Provenance |
|---|---|
| [`$4486 CpyO2ToFPS4`](calls/44.md#s4486) | TI, TI SDK, Wilson |

- `1A:6C33` CALL

<a id="p00241D"></a>
### `00:241D` · offset `$0241D`

| Selector and name | Provenance |
|---|---|
| [`$4489 CpyO1ToFPS4`](calls/44.md#s4489) | TI, TI SDK, Wilson |

- `03:5ED1` CALL
- ◆ `03:602F` CALL · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:6274` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `1A:69CD` CALL
- `1A:6BF5` CALL
- `1A:701D` CALL
- `1A:706D` CALL
- `1A:7694` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:76ED` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:773A` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p002427"></a>
### `00:2427` · offset `$02427`

| Selector and name | Provenance |
|---|---|
| [`$448C ErrNotEnoughMem`](calls/44.md#s448C) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $448C, including Cramer's at `15:409F` (1×), PlySmlt2.8xk at `15:40D7` (1×).

- ◆ `00:1D91` CALL · [`$433F CHKDELA`](calls/43.md#s433F)
- ◆ `00:222C` CALL · [`$43A8 AllocFPS1`](calls/43.md#s43A8)
- ◆ `00:2255` CALL · [`$43BD PushReal`](calls/43.md#s43BD)
- ◆ `00:229C` CALL · [`$43CF PushMCplx`](calls/43.md#s43CF)
- ◆ `03:6CC9` CALL · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- `05:56C3` CALL
- `07:4DDF` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- `07:4E5E` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- `07:4EB4` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- ◆ `07:4F90` CALL · [`$4A2C InsertList`](calls/4A.md#s4A2C)
- ◆ `07:5312` CALL · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)
- ◆ `07:53FB` CALL · [`$4A56 ConvLrToLc`](calls/4A.md#s4A56)
- ◆ `07:57CD` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:582B` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- ◆ `18:661E` CALL · [`$4B0D CreatePair`](calls/4B.md#s4B0D)
- ◆ `18:7497` CALL · [`$4B5B PUSH2BOPER`](calls/4B.md#s4B5B)
- ◆ `18:74B0` CALL · [`$4B61 PUSHOPER`](calls/4B.md#s4B61)

<a id="p002436"></a>
### `00:2436` · offset `$02436`

| Selector and name | Provenance |
|---|---|
| [`$448F FPSMINUS9`](calls/44.md#s448F) | Wilson |

- `03:61CC` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `18:42A0` CALL · [`$4A8C ErrNonReal`](calls/4A.md#s4A8C)
- `18:6355` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:6CC6` CALL

<a id="p002439"></a>
### `00:2439` · offset `$02439`

| Selector and name | Provenance |
|---|---|
| [`$4492 HLMinus9`](calls/44.md#s4492) | WikiTI |

- ◆ `00:2436` fallthrough · [`$448F FPSMINUS9`](calls/44.md#s448F)
- ◆ `18:42A9` CALL · [`$4A8C ErrNonReal`](calls/4A.md#s4A8C)
- `19:73B2` CALL

<a id="p002472"></a>
### `00:2472` · offset `$02472`

| Selector and name | Provenance |
|---|---|
| [`$509E HLMinus5`](calls/50.md#s509E) | WikiTI |

- `19:690C` CALL
- ◆ `1C:4025` CALL · [`$4EC7 SendHeaderPacket`](calls/4E.md#s4EC7)
- `1C:7142` CALL

<a id="p002493"></a>
### `00:2493` · offset `$02493`

| Selector and name | Provenance |
|---|---|
| [`$4B67 FIND_E_UNDEF`](calls/4B.md#s4B67) | Wilson |

- ◆ `00:18F9` CALL · [`$42D6 FINDSYM_GET_SIZE`](calls/42.md#s42D6)
- `02:4D2D` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `06:5184` CALL
- `06:5B4F` CALL
- `06:5C98` CALL
- ◆ `06:5DB4` CALL · [`$49AB rclVarToEdit`](calls/49.md#s49AB)
- ◆ `07:4D7C` CALL · [`$4A23 ConvLcToLr`](calls/4A.md#s4A23)
- ◆ `07:4DC0` CALL · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- ◆ `07:50D9` CALL · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- ◆ `07:6AAD` CALL
- ◆ `18:6647` CALL · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `18:711A` CALL
- `18:751F` JP
- ◆ `18:7522` CALL · [`$4AF2 Find_Parse_Formula`](calls/4A.md#s4AF2)
- `18:766E` CALL
- `1A:62CA` CALL
- ◆ `1A:7414` CALL

<a id="p002499"></a>
### `00:2499` · offset `$02499`

| Selector and name | Provenance |
|---|---|
| [`$5020 SetupPagedPtr`](calls/50.md#s5020) | TI, TI SDK, Wilson |

- ◆ `06:42E8` CALL
- ◆ `1C:40D4` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F)

<a id="p0024A8"></a>
### `00:24A8` · offset `$024A8`

| Selector and name | Provenance |
|---|---|
| [`$5023 PagedGet`](calls/50.md#s5023) | TI, TI SDK, Wilson |

- ◆ `06:42EB` CALL
- ◆ `06:42EF` CALL
- `06:42F7` CALL
- `06:4304` CALL
- `06:4315` CALL
- `1C:4129` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- `1C:412C` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- `1C:4152` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F), [`$50A1 SendArcPacket`](calls/50.md#s50A1)

<a id="p002513"></a>
### `00:2513` · offset `$02513`

| Selector and name | Provenance |
|---|---|
| [`$50E0 NZIf83Plus`](calls/50.md#s50E0) | TI, TI SDK, WikiTI, Wilson |

- `00:00F5` CALL
- ◆ `00:0213` CALL
- ◆ `00:0288` CALL · [`$4C9C HandleLinkActivity`](calls/4C.md#s4C9C)
- ◆ `00:0982` CALL
- ◆ `00:0996` CALL
- ◆ `00:0B88` CALL · [`$50BF SetExSpeed`](calls/50.md#s50BF)
- ◆ `00:0B8E` CALL
- ◆ `00:0B9D` CALL
- ◆ `00:0BAD` CALL · [`$50BF SetExSpeed`](calls/50.md#s50BF)
- ◆ `00:19D2` CALL · [`$5011 FillBasePageTable`](calls/50.md#s5011)
- ◆ `00:2509` CALL
- ◆ `00:25D2` CALL · [`$4000 JErrorNo`](calls/40.md#s4000)
- ◆ `01:6654` CALL
- ◆ `06:4D2C` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `06:4D3A` CALL · [`$4978 LCD_DRIVERON`](calls/49.md#s4978)
- ◆ `07:57E7` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- ◆ `07:5802` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:73E3` CALL · [`$4F0F SrchVLstUp`](calls/4F.md#s4F0F), [`$4F12 SrchVLstDn`](calls/4F.md#s4F12)
- ◆ `07:767C` CALL · [`$50DD GetSysInfo`](calls/50.md#s50DD)
- `18:5BA3` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `19:41A5` CALL
- ◆ `1C:41C7` CALL · [`$4EE2 Send4Bytes`](calls/4E.md#s4EE2)
- ◆ `1C:4207` CALL · [`$4EE8 SendCByte`](calls/4E.md#s4EE8)
- ◆ `1C:439F` CALL · [`$4EFD Rec1stByteNC`](calls/4E.md#s4EFD)
- ◆ `1C:43D0` CALL · [`$4F00 ContinueGetByte`](calls/4F.md#s4F00)
- ◆ `1C:4483` CALL
- `1C:4B92` CALL
- `1C:4BA5` CALL
- `1C:4BBB` CALL
- `1C:4D81` CALL
- ◆ `1C:4EC9` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- ◆ `1C:5010` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5511` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:5A90` CALL
- `1C:5AEE` CALL
- `1C:5B89` CALL
- `1C:5E7A` CALL
- `1C:5E84` CALL
- `1C:6AAA` CALL · [`$4F39 SendOS`](calls/4F.md#s4F39)
- ◆ `1C:6B66` CALL · [`$4F4E CheckLinkLines`](calls/4F.md#s4F4E)
- ◆ `1C:6B89` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)
- `1C:6DC5` CALL
- `1C:6E97` CALL
- `1C:6EA8` CALL
- ◆ `1C:706C` CALL
- `1C:730C` CALL
- `1C:7354` CALL
- `1C:7378` CALL
- `1C:743F` CALL
- `1C:7476` CALL
- `1C:7972` CALL
- ◆ `1C:7E75` CALL
- `1C:7EA7` CALL
- `1C:7EB2` CALL
- `1C:7EBD` CALL
- `1C:7EC8` CALL
- `1C:7ED3` CALL
- `1C:7EDE` CALL
- `1C:7EE9` CALL
- ◆ `1C:7EF3` CALL
- `1C:7F03` CALL
- `1D:4123` CALL
- `1D:4178` CALL
- `1D:431C` CALL
- `1D:4543` CALL
- `1D:45EE` CALL
- `1D:47B2` CALL
- `1D:522F` CALL
- `1D:5BD8` CALL
- `1D:5E21` CALL
- `1D:6382` CALL
- `1D:6797` CALL
- ◆ `1D:680B` CALL
- `1D:6AD6` CALL
- ◆ `1D:6B61` CALL · [`$5017 FlashToRam`](calls/50.md#s5017)
- `1D:6CCB` CALL
- ◆ `1D:7484` CALL
- ◆ `1D:7491` CALL
- `1D:74E9` CALL
- ◆ `1D:74FB` CALL
- `1D:750D` CALL
- ◆ `1D:79A6` CALL · [`$50E3 LinkStatus`](calls/50.md#s50E3)
- `1D:7F23` CALL

<a id="p002527"></a>
### `00:2527` · offset `$02527`

| Selector and name | Provenance |
|---|---|
| [`$4495 ErrOverflow`](calls/44.md#s4495) | TI, TI SDK, Wilson |

- `00:0EA9` JP
- `00:162F` JP · [`$4252 OP1ExpToDec`](calls/42.md#s4252)
- `00:1664` JP · [`$426D INCEXP`](calls/42.md#s426D)
- `00:1685` JP · [`$4270 CkValidNum`](calls/42.md#s4270)
- `00:169E` JP · [`$4270 CkValidNum`](calls/42.md#s4270)
- `02:6B14` JP · [`$4E97 CAbs`](calls/4E.md#s4E97)
- `02:6EF4` JP · [`$40B4 EToX`](calls/40.md#s40B4), [`$40B7 TenX`](calls/40.md#s40B7)
- `04:49B0` JP · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:49BB` JP · [`$4816 COORDISP`](calls/48.md#s4816)
- ◆ `06:59AA` JP · [`$4999 FormReal`](calls/49.md#s4999)
- `18:5C95` JP
- `18:6791` JP · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)

<a id="p00252B"></a>
### `00:252B` · offset `$0252B`

| Selector and name | Provenance |
|---|---|
| [`$4498 ErrDivBy0`](calls/44.md#s4498) | TI, TI SDK, Wilson |

- ◆ `00:0ED7` JP · [`$4099 FPDiv`](calls/40.md#s4099)

<a id="p00252F"></a>
### `00:252F` · offset `$0252F`

| Selector and name | Provenance |
|---|---|
| [`$449B ErrSingularMat`](calls/44.md#s449B) | TI, TI SDK, Wilson |

- `02:43AF` JP
- `1A:6AB9` JP
- `1A:6AC5` JP

<a id="p002533"></a>
### `00:2533` · offset `$02533`

| Selector and name | Provenance |
|---|---|
| [`$449E ErrDomain`](calls/44.md#s449E) | TI, TI SDK, Wilson |

- ◆ `00:18E3` JP · [`$42C7 ErrD_OP1NotPos`](calls/42.md#s42C7), [`$42CA ErrD_OP1Not_R`](calls/42.md#s42CA), [`$42CD ErrD_OP1NotPosInt`](calls/42.md#s42CD), [`$42D3 ErrD_OP1_0`](calls/42.md#s42D3)
- `02:454A` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:4F56` JP
- `02:5574` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:60C9` JP
- `02:612B` JP · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:61B0` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:627C` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6601` JP
- `02:67E3` JP · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:69CD` JP · [`$4FFC EvaluateNumericalDerivative`](calls/4F.md#s4FFC)
- `02:6AD7` JP · [`$4E94 CDiv`](calls/4E.md#s4E94)
- ◆ `02:6C13` JP · [`$4EAC CXrootY`](calls/4E.md#s4EAC), [`$4EB2 CYtoX`](calls/4E.md#s4EB2)
- `02:6C1A` JP · [`$4EAC CXrootY`](calls/4E.md#s4EAC), [`$4EB2 CYtoX`](calls/4E.md#s4EB2)
- `02:6D9F` JP · [`$40AB LnX`](calls/40.md#s40AB)
- `02:7202` JP · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- `02:74BB` JP · [`$40BA SinCosRad`](calls/40.md#s40BA), [`$40BD Sin`](calls/40.md#s40BD), [`$40C0 Cos`](calls/40.md#s40C0), [`$40C3 Tan`](calls/40.md#s40C3)
- ◆ `02:757D` JP · [`$40DE ACos`](calls/40.md#s40DE)
- ◆ `02:7590` JP · [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:75AD` JP · [`$40D2 ACosRad`](calls/40.md#s40D2), [`$40DB ASinRad`](calls/40.md#s40DB), [`$40DE ACos`](calls/40.md#s40DE), [`$40E4 ASin`](calls/40.md#s40E4)
- ◆ `02:77A8` JP · [`$40EA ATanH`](calls/40.md#s40EA)
- `02:77FC` JP · [`$40EA ATanH`](calls/40.md#s40EA)
- `02:780F` JP · [`$40F0 ACosH`](calls/40.md#s40F0)
- `02:7A87` JP · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `02:7AA9` JP · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- ◆ `03:4DD5` JP · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:4DDA` JP · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:4DE4` JP · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:4DE8` JP · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- `03:5D6C` JP · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `04:4B37` JP · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5B67` JP
- `04:7C04` JP · [`$48B5 PixelTest`](calls/48.md#s48B5), [`$48B8 PixelCmd`](calls/48.md#s48B8), [`$48BB TanLnF`](calls/48.md#s48BB)
- ◆ `04:7DA8` JP
- ◆ `04:7DB0` JP · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `05:5F7C` JP
- `05:60CB` JP
- `05:6106` JP
- `05:6117` JP
- `05:611E` JP
- `05:618D` JP
- `07:7159` JP · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:7162` JP · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `18:4FE9` JP
- `18:5006` JP
- `18:6235` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:62E1` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:62F0` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `19:4176` JP · [`$4B85 Factorial`](calls/4B.md#s4B85)
- `19:7742` JP
- `19:7745` JP
- `1A:42EB` JP · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43D0` JP
- `1A:448D` JP
- `1A:4657` JP
- `1A:46D8` JP
- `1A:49C0` JP
- `1A:4A8B` JP
- `1A:4BB0` JP
- `1A:5EAB` JP
- `1A:63E7` JP · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6915` JP
- `1A:74DB` JP · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)

<a id="p002537"></a>
### `00:2537` · offset `$02537`

| Selector and name | Provenance |
|---|---|
| [`$44A1 ErrIncrement`](calls/44.md#s44A1) | TI, TI SDK, Wilson |

- `02:67D7` JP · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:685D` JP · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7B68` JP
- `18:5800` JP
- `18:5889` JP · [`$4A92 FORSEQINIT`](calls/4A.md#s4A92)

<a id="p00253B"></a>
### `00:253B` · offset `$0253B`

| Selector and name | Provenance |
|---|---|
| [`$44A4 ErrNon_Real`](calls/44.md#s44A4) | TI, TI SDK, Wilson |

- `00:12F0` JP
- `05:6183` JP
- `05:6188` JP

<a id="p00253F"></a>
### `00:253F` · offset `$0253F`

| Selector and name | Provenance |
|---|---|
| [`$44A7 ErrSyntax`](calls/44.md#s44A7) | TI, TI SDK, Wilson |

- `02:64FC` JP
- `07:572B` JP · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:586F` JP
- `07:587B` JP
- `07:5880` JP
- ◆ `18:40C5` JP · [`$4E82 ParsePrgmName`](calls/4E.md#s4E82)
- `18:4223` JP
- `18:457D` JP
- `18:57CF` JP
- `18:5A53` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5B45` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:5BE9` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AAD CKENDLINERR`](calls/4A.md#s4AAD), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5C75` JP
- `18:5CE2` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5D75` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFB CheckParserLineEnd`](calls/4A.md#s4AFB), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5F96` JP · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:5FBB` JP · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:633D` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6462` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6797` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:67D8` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6831` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:68B0` JP
- `18:6908` JP · [`$4B10 PUSHNUM`](calls/4B.md#s4B10)
- `18:6A38` JP
- `18:6A54` JP
- `18:6A62` JP
- `18:6DBF` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6DDB` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6ECD` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:6F4E` JP · [`$4B1C COMMAERR`](calls/4B.md#s4B1C), [`$4B28 STEQARG3`](calls/4B.md#s4B28)
- `18:6FD9` JP
- ◆ `18:7036` JP · [`$4B31 FETCHVARA`](calls/4B.md#s4B31), [`$4B34 FETCHVAR`](calls/4B.md#s4B34)
- `18:70F5` JP
- `1A:6320` JP · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)

<a id="p002547"></a>
### `00:2547` · offset `$02547`

| Selector and name | Provenance |
|---|---|
| [`$44AA ErrDataType`](calls/44.md#s44AA) | TI, TI SDK, Wilson |

- ◆ `00:16C8` JP · [`$4279 EOP1NotReal`](calls/42.md#s4279)
- `02:4DBF` JP · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:507E` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:50AB` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:529C` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:52A5` JP
- ◆ `02:52D8` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5530` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5603` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:584D` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5C2C` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5CB5` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5D9A` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5ECD` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F61` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:600F` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:60E7` JP · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:622F` JP · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:63D1` JP
- `02:6441` JP · [`$467B FourExec`](calls/46.md#s467B)
- `02:64AA` JP
- `02:666A` JP · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6713` JP · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6767` JP
- ◆ `03:6B1B` JP · [`$47CE StoGDB2`](calls/47.md#s47CE)
- ◆ `03:6C24` JP · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- `05:59CC` JP
- `05:6192` JP
- `05:6198` JP
- `07:67D7` JP · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `18:42B0` JP · [`$4A8C ErrNonReal`](calls/4A.md#s4A8C)
- `18:4EE3` JP
- `18:4F04` JP
- `18:4FF7` JP
- `18:51B6` JP
- `18:51F2` JP
- ◆ `18:5F71` JP · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:5FDB` JP · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:61C4` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6288` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:6615` JP · [`$4B0A ErrOnCertainDataTypes`](calls/4B.md#s4B0A)
- `18:6A14` JP
- `18:6B5B` JP · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6BA2` JP · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6D12` JP
- `18:6F2E` JP
- `18:7110` JP
- `18:755F` JP · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:769E` JP
- `19:4040` JP · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- `19:52F4` JP · [`$5065 DispMenuTitle`](calls/50.md#s5065)
- `19:5462` JP
- `1A:6327` JP · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:63CB` JP · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1C:4800` JP · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)

<a id="p00254F"></a>
### `00:254F` · offset `$0254F`

| Selector and name | Provenance |
|---|---|
| [`$44AD ErrArgument`](calls/44.md#s44AD) | TI, TI SDK, Wilson |

- ◆ `02:5255` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:5F99` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6318` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- ◆ `02:6363` JP · [`$467B FourExec`](calls/46.md#s467B)
- ◆ `02:64E4` JP · [`$467E FiveExec`](calls/46.md#s467E)
- `04:7B60` JP
- `04:7B66` JP
- `18:4EDD` JP
- `18:4F16` JP
- `18:4FCC` JP
- ◆ `18:4FE1` JP
- `18:519F` JP
- `18:534A` JP
- `18:578F` JP
- `18:6986` JP
- ◆ `18:69C9` JP
- `18:6ACF` JP
- `18:6C3C` JP · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6C87` JP
- `18:6CBB` JP
- ◆ `18:6F40` JP · [`$4B16 ERREND`](calls/4B.md#s4B16), [`$4B1C COMMAERR`](calls/4B.md#s4B1C), [`$4B28 STEQARG3`](calls/4B.md#s4B28)
- `19:731D` JP
- `19:7373` JP
- `19:7378` JP
- `1A:6411` JP · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6417` JP · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1B:56F8` JP · [`$4C12 CheckInclusiveBounds`](calls/4C.md#s4C12)

<a id="p002553"></a>
### `00:2553` · offset `$02553`

| Selector and name | Provenance |
|---|---|
| [`$44B0 ErrDimMismatch`](calls/44.md#s44B0) | TI, TI SDK, Wilson |

- `02:52E1` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:54C0` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:560C` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:567F` JP
- `02:5778` JP
- `02:63D7` JP
- `02:64F0` JP
- `03:6632` JP
- `18:6756` JP · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `1A:635D` JP · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:64C7` JP

<a id="p002557"></a>
### `00:2557` · offset `$02557`

| Selector and name | Provenance |
|---|---|
| [`$44B3 ErrDimension`](calls/44.md#s44B3) | TI, TI SDK, Wilson |

- ◆ `00:18AB` JP · [`$42C1 CHK_HL_999`](calls/42.md#s42C1)
- `02:42A3` JP
- `02:4558` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:55D9` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5959` JP
- `02:5993` JP · [`$466C SETMAT1`](calls/46.md#s466C)
- `02:5ED8` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F4D` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6094` JP · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:60F8` JP
- `02:61B6` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6282` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:62A5` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:62AF` JP · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:647C` JP
- `02:64BE` JP
- `02:688C` JP
- `03:668E` JP
- `06:5B67` JP
- `07:4F77` JP · [`$4A29 IncLstSize`](calls/4A.md#s4A29)
- `18:5D4E` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:61B1` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6592` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6713` JP · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `18:6A4D` JP
- `18:6A98` JP
- `18:6BAC` JP · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6C57` JP · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6CB3` JP
- `18:7124` JP
- `18:7190` JP
- ◆ `18:71F0` JP · [`$4AEF ConvOP1`](calls/4A.md#s4AEF), [`$4B46 ConvDim00`](calls/4B.md#s4B46)
- `1A:4558` JP
- `1A:68FB` JP

<a id="p00255B"></a>
### `00:255B` · offset `$0255B`

| Selector and name | Provenance |
|---|---|
| [`$44B6 ErrUndefined`](calls/44.md#s44B6) | TI, TI SDK, Wilson |

- `00:1763` JP
- ◆ `00:2494` JP · [`$4B67 FIND_E_UNDEF`](calls/4B.md#s4B67)
- `02:58BC` JP
- `02:5D46` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:67B8` JP · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `03:6C2C` JP · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- ◆ `07:6700` JP · [`$50B9 Arc_Unarc2`](calls/50.md#s50B9)
- ◆ `18:5ACB` JP
- `18:5EF0` JP · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:604A` JP · [`$4AB3 GETSTATPTR`](calls/4A.md#s4AB3)
- `18:6C33` JP · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `1C:524F` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p00255F"></a>
### `00:255F` · offset `$0255F`

| Selector and name | Provenance |
|---|---|
| [`$44B9 ErrMemory`](calls/44.md#s44B9) | TI, TI SDK, Wilson |

- ◆ `00:1C0C` JP · [`$430C CreateCplx`](calls/43.md#s430C), [`$430F CreateReal`](calls/43.md#s430F)
- `00:21A3` JP · [`$4369 DataSizeA`](calls/43.md#s4369), [`$436C DataSize`](calls/43.md#s436C)
- `00:21AA` JP · [`$4369 DataSizeA`](calls/43.md#s4369), [`$436C DataSize`](calls/43.md#s436C)
- ◆ `00:242B` JP · [`$448C ErrNotEnoughMem`](calls/44.md#s448C)
- `03:4E43` JP · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- ◆ `07:4EFC` JP
- `07:52E5` JP · [`$4A4D CREATETEMP`](calls/4A.md#s4A4D)
- `07:66CA` JP · [`$4FDE UnarchiveVar`](calls/4F.md#s4FDE)
- `07:6876` JP · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `18:74E2` JP
- `19:6B36` JP · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6DB1` JP · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1C:6842` JP · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F39 SendOS`](calls/4F.md#s4F39)
- `1D:7229` JP
- `1D:7756` JP
- `1D:7CE0` JP · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7F1B` JP

<a id="p002567"></a>
### `00:2567` · offset `$02567`

| Selector and name | Provenance |
|---|---|
| [`$44BC ErrInvalid`](calls/44.md#s44BC) | TI, TI SDK, Wilson |

- `00:16C5` JP · [`$4279 EOP1NotReal`](calls/42.md#s4279)
- `00:1786` JP
- ◆ `02:503B` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:504D` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:59E6` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5BDA` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5D4E` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:658C` JP
- `02:65CD` JP
- `02:65DC` JP
- `02:665D` JP
- `02:674C` JP
- `02:6753` JP
- `02:676E` JP · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6796` JP · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:68C0` JP
- `02:68C6` JP
- `02:68EC` JP
- `04:5B41` JP
- `04:6E5A` JP · [`$488E Regraph`](calls/48.md#s488E)
- `05:661D` JP
- `07:57B5` JP · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:57C9` JP · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:5826` JP · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:5893` JP · [`$4E7F ChkFindSymAsm`](calls/4E.md#s4E7F)
- `18:58E2` JP · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)
- `18:5E70` JP · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:5E7A` JP · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:5F1E` JP · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:6104` JP · [`$4ABF StoAns`](calls/4A.md#s4ABF)
- `18:6183` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6D97` JP
- `18:6E23` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:7368` JP
- `18:7691` JP
- `18:77FC` JP

<a id="p00257B"></a>
### `00:257B` · offset `$0257B`

| Selector and name | Provenance |
|---|---|
| [`$44BF ErrBreak`](calls/44.md#s44BF) | TI, TI SDK, Wilson |

- ◆ `00:178D` JP · [`$42A0 CHKERRBREAK`](calls/42.md#s42A0)
- `04:7076` JP
- `18:5359` JP
- `1A:6991` JP
- `1A:6AF4` JP
- `1A:6C08` JP
- `1A:6C21` JP
- `1A:6FE9` JP
- `1A:700C` JP
- `1A:70CA` JP

<a id="p00257F"></a>
### `00:257F` · offset `$0257F`

| Selector and name | Provenance |
|---|---|
| [`$44C2 ErrStat`](calls/44.md#s44C2) | TI, TI SDK, Wilson |

- `02:5799` JP · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `03:6170` JP · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6180` JP · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:618B` JP · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6209` JP · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:68CB` JP · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD)
- `1A:649E` JP · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- `1A:6F59` JP
- `1A:78E2` JP
- `1A:78FC` JP
- `1A:7996` JP

<a id="p002587"></a>
### `00:2587` · offset `$02587`

| Selector and name | Provenance |
|---|---|
| [`$44C5 ErrSignChange`](calls/44.md#s44C5) | TI, TI SDK, Wilson |

- `19:4946` JP · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C46` JP · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p00258B"></a>
### `00:258B` · offset `$0258B`

| Selector and name | Provenance |
|---|---|
| [`$44C8 ErrIterations`](calls/44.md#s44C8) | TI, TI SDK, Wilson |

- `1A:713F` JP

<a id="p00258F"></a>
### `00:258F` · offset `$0258F`

| Selector and name | Provenance |
|---|---|
| [`$44CB ErrBadGuess`](calls/44.md#s44CB) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p002593"></a>
### `00:2593` · offset `$02593`

| Selector and name | Provenance |
|---|---|
| [`$44CE ErrTolTooSmall`](calls/44.md#s44CE) | TI, TI SDK, Wilson |

- `07:6879` JP · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)

<a id="p002597"></a>
### `00:2597` · offset `$02597`

| Selector and name | Provenance |
|---|---|
| [`$44D1 ErrStatPlot`](calls/44.md#s44D1) | TI, TI SDK, Wilson |

- `03:667B` JP
- `03:6682` JP

<a id="p0025AF"></a>
### `00:25AF` · offset `$025AF`

| Selector and name | Provenance |
|---|---|
| [`$4D41 ErrCustom1`](calls/4D.md#s4D41) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p0025B3"></a>
### `00:25B3` · offset `$025B3`

| Selector and name | Provenance |
|---|---|
| [`$4D44 ErrCustom2`](calls/4D.md#s4D44) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p0025C7"></a>
### `00:25C7` · offset `$025C7`

| Selector and name | Provenance |
|---|---|
| [`$44D4 ErrLinkXmit`](calls/44.md#s44D4) | TI, TI SDK, Wilson |

- `1C:41E2` JP · [`$4EE2 Send4Bytes`](calls/4E.md#s4EE2)
- ◆ `1C:4288` JP · [`$4EEB GetSmallPacket`](calls/4E.md#s4EEB), [`$4F8A ReceiveShortVariableData`](calls/4F.md#s4F8A)
- `1C:43ED` JP · [`$4F00 ContinueGetByte`](calls/4F.md#s4F00)
- `1C:4437` JP · [`$4EE8 SendCByte`](calls/4E.md#s4EE8), [`$4F00 ContinueGetByte`](calls/4F.md#s4F00)
- `1C:444C` JP · [`$4EFD Rec1stByteNC`](calls/4E.md#s4EFD), [`$4F03 RecAByteIO`](calls/4F.md#s4F03)
- `1C:44AA` JP
- `1C:4C69` JP
- `1C:701C` JP

<a id="p0025C9"></a>
### `00:25C9` · offset `$025C9`

| Selector and name | Provenance |
|---|---|
| [`$44D7 JError`](calls/44.md#s44D7) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:2549` JR · [`$4495 ErrOverflow`](calls/44.md#s4495), [`$4498 ErrDivBy0`](calls/44.md#s4498), [`$449B ErrSingularMat`](calls/44.md#s449B), [`$449E ErrDomain`](calls/44.md#s449E), [`$44A1 ErrIncrement`](calls/44.md#s44A1), [`$44A4 ErrNon_Real`](calls/44.md#s44A4), [`$44A7 ErrSyntax`](calls/44.md#s44A7), [`$44AA ErrDataType`](calls/44.md#s44AA), [`$48C7 InvCmd`](calls/48.md#s48C7), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA), [`$50B9 Arc_Unarc2`](calls/50.md#s50B9)
- `00:254D` JR · [`$4AD4 StoOther`](calls/4A.md#s4AD4), [`$4C3C ExecuteNewPrgm`](calls/4C.md#s4C3C)
- ◆ `00:2551` JR · [`$44AD ErrArgument`](calls/44.md#s44AD)
- ◆ `00:2555` JR · [`$44B0 ErrDimMismatch`](calls/44.md#s44B0)
- ◆ `00:2559` JR · [`$44B3 ErrDimension`](calls/44.md#s44B3)
- ◆ `00:255D` JR · [`$44B6 ErrUndefined`](calls/44.md#s44B6)
- ◆ `00:2561` JR · [`$44B9 ErrMemory`](calls/44.md#s44B9)
- `00:2565` JR · [`$474D dispVarVal`](calls/47.md#s474D), [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- ◆ `00:2569` JR · [`$44BC ErrInvalid`](calls/44.md#s44BC)
- ◆ `00:256D` JR · [`$4741 CPYO1TOES15`](calls/47.md#s4741), [`$497B DFMIN2`](calls/49.md#s497B), [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `00:2575` JR · [`$4810 GRDECODA`](calls/48.md#s4810), [`$483A CPTDELY`](calls/48.md#s483A), [`$4BCD CKVALDELTA`](calls/4B.md#s4BCD), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `00:257D` JR · [`$44BF ErrBreak`](calls/44.md#s44BF)
- ◆ `00:2581` JR · [`$44C2 ErrStat`](calls/44.md#s44C2)
- ◆ `00:2589` JR · [`$44C5 ErrSignChange`](calls/44.md#s44C5)
- ◆ `00:258D` JR · [`$44C8 ErrIterations`](calls/44.md#s44C8)
- ◆ `00:2591` JR · [`$44CB ErrBadGuess`](calls/44.md#s44CB)
- ◆ `00:2595` JR · [`$44CE ErrTolTooSmall`](calls/44.md#s44CE)
- ◆ `00:2599` JR · [`$44D1 ErrStatPlot`](calls/44.md#s44D1)
- ◆ `00:25A5` JR · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F39 SendOS`](calls/4F.md#s4F39)
- ◆ `00:25B1` JR · [`$4D41 ErrCustom1`](calls/4D.md#s4D41)
- ◆ `00:25B5` JR · [`$4D44 ErrCustom2`](calls/4D.md#s4D44)
- ◆ `00:25B9` JR · [`$4351 DelVar`](calls/43.md#s4351), [`$4B67 FIND_E_UNDEF`](calls/4B.md#s4B67), [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `00:25BD` JR
- ◆ `00:25C7` fallthrough · [`$44D4 ErrLinkXmit`](calls/44.md#s44D4)
- ◆ `02:4008` JP · [`$4609 AdrMEle`](calls/46.md#s4609)
- `18:47B6` JP
- ◆ `19:4C16` JP · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1C:45B1` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:462A` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4648` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:494B` JP
- `1C:513E` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:518A` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:594F` JP
- `1C:596A` JP
- `1C:5973` JP
- `1C:685E` JP · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F39 SendOS`](calls/4F.md#s4F39)
- `1C:69D3` JP · [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- `1C:6A3F` JP · [`$4F36 SendOSPage`](calls/4F.md#s4F36)
- `1D:5F5A` JP
- `1D:5F64` JP

<a id="p0025CF"></a>
### `00:25CF` · offset `$025CF`

| Selector and name | Provenance |
|---|---|
| [`$4000 JErrorNo`](calls/40.md#s4000) | TI, TI SDK, WikiTI, Wilson |

- ◆ `00:25CC` fallthrough · [`$44D7 JError`](calls/44.md#s44D7)
- ◆ `02:6336` JP · [`$4678 RESTOREERRNO`](calls/46.md#s4678)
- ◆ `18:5902` JP
- `1C:418A` JP · [`$4ED9 ReceiveAck`](calls/4E.md#s4ED9)
- ◆ `1C:4233` JP · [`$4EE8 SendCByte`](calls/4E.md#s4EE8), [`$4EEE GetDataPacket`](calls/4E.md#s4EEE)
- `1C:42AA` JP · [`$5092 GetVariableData`](calls/50.md#s5092)
- `1C:437F` JP · [`$4EF7 Get3Bytes`](calls/4E.md#s4EF7)
- `1C:44F9` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4552` JP · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:466A` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4696` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:469C` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:46A8` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4716` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4BCA` JP
- `1C:4BD7` JP · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4BE3` JP
- `1C:4CC9` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4E38` JP
- `1C:4E73` JP · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- `1C:4EC6` JP · [`$4A17 SendScreenshot`](calls/4A.md#s4A17)
- `1C:4F41` JP · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- `1C:4F4F` JP · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- `1C:521B` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:52AB` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:52D6` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:53B4` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:53FF` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5447` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:54DF` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:54F0` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5520` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:557D` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5658` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5924` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5A62` JP · [`$4F15 SendVariable`](calls/4F.md#s4F15)
- `1C:5A72` JP · [`$4F15 SendVariable`](calls/4F.md#s4F15)
- `1C:5F51` JP
- `1C:62FA` JP · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:636C` JP
- `1C:64CE` JP
- `1C:650D` JP
- `1C:6517` JP
- `1C:6567` JP
- `1C:65B1` JP
- `1C:65FE` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:671C` JP · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:6769` JP · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:6791` JP · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:681E` JP
- `1C:68CB` JP · [`$4F30 SendApplication`](calls/4F.md#s4F30)
- `1C:6AD8` JP · [`$4F39 SendOS`](calls/4F.md#s4F39)
- `1C:6C60` JP
- `1C:6C73` JP
- `1C:6CBD` JP
- `1C:6D13` JP
- `1C:6D34` JP
- `1D:46BA` JP
- `1D:5814` JP
- `1D:5E57` JP
- `1D:71FF` JP
- `1D:728F` JP
- `1F:5A84` BJUMP `4000` · [`$807B GetByteOrBoot`](calls/80.md#s807B)

<a id="p00260B"></a>
### `00:260B` · offset `$0260B`

| Selector and name | Provenance |
|---|---|
| [`$44DA noErrorEntry`](calls/44.md#s44DA) | Wilson |

- ◆ `00:2608` fallthrough · [`$4000 JErrorNo`](calls/40.md#s4000)

<a id="p00260C"></a>
### `00:260C` · offset `$0260C`

| Selector and name | Provenance |
|---|---|
| [`$44DD pushErrorHandleR`](calls/44.md#s44DD) | Wilson |

- ◆ `00:03E7` CALL · [`$401E Mon`](calls/40.md#s401E)
- ◆ `00:07B8` CALL · [`$4048 monErrHand`](calls/40.md#s4048)
- ◆ `00:09E6` CALL · [`$404E Initialize`](calls/40.md#s404E)
- `02:4DA5` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:5D69` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:66AE` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:66FD` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67ED` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6916` CALL
- `02:7B8A` CALL
- ◆ `03:4664` CALL · [`$4753 createNumEditBuf`](calls/47.md#s4753)
- ◆ `03:4B82` CALL
- `03:4CA4` CALL · [`$4780 numError02`](calls/47.md#s4780)
- ◆ `03:4DF7` CALL · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- ◆ `03:6CC3` CALL · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- `03:6E67` CALL
- ◆ `03:6F08` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `04:49A5` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4D92` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4DDD` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4DEA` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:563F` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:58BD` CALL
- ◆ `04:5BBA` CALL · [`$481F YPIXSET`](calls/48.md#s481F)
- ◆ `04:5C0E` CALL · [`$4822 XPIXSET`](calls/48.md#s4822)
- ◆ `04:5FBB` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- ◆ `04:6037` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:6DB1` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F03` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:70D7` CALL
- `04:710E` CALL
- `05:5070` CALL
- `05:523A` CALL
- `05:569C` CALL
- `05:584F` CALL
- `05:5877` CALL
- ◆ `05:589E` CALL
- `05:59A6` CALL
- `05:5A1C` CALL
- ◆ `05:5BF8` CALL · [`$48DF DSPGRTBL`](calls/48.md#s48DF)
- ◆ `05:5C98` CALL
- `05:5F5E` CALL
- `05:5F93` CALL
- `05:5FAC` CALL
- `05:609F` CALL
- `05:60E2` CALL
- `05:6147` CALL
- `05:6E02` CALL
- ◆ `06:4DF7` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:581A` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- ◆ `07:55A7` CALL · [`$5041 DeleteTempPrograms`](calls/50.md#s5041)
- ◆ `07:57F9` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:5CE8` CALL
- ◆ `07:6841` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6C7C` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:71AB` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:7264` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- ◆ `18:58C2` CALL · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)
- ◆ `18:61DB` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:775D` CALL
- ◆ `19:46E2` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B03` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B9B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BC8` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4D12` CALL
- ◆ `1A:6446` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:7245` CALL
- ◆ `1A:72F1` CALL
- ◆ `1A:759C` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1B:5165` CALL · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B)
- `1B:5184` CALL · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B)
- `1C:4505` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:454A` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:45F7` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4700` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:471C` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4724` CALL
- `1C:47D8` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:48CD` CALL
- `1C:490E` CALL
- ◆ `1C:49E2` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4A33` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4AEC` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4BDD` CALL
- `1C:4C5B` CALL
- `1C:4D2A` CALL
- `1C:4D70` CALL
- `1C:4DD2` CALL
- `1C:4E8E` CALL
- `1C:4EAE` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:4EEF` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- ◆ `1C:4FA9` CALL · [`$4A14 SendVarCmd`](calls/4A.md#s4A14)
- ◆ `1C:4FC6` CALL · [`$4A17 SendScreenshot`](calls/4A.md#s4A17)
- `1C:505A` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5261` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:52F2` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5419` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:54D7` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:552A` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:55BB` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5639` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:57A4` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:58BE` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:593B` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5947` CALL
- `1C:5C33` CALL
- `1C:5E62` CALL
- `1C:5F87` CALL
- `1C:5FE9` CALL
- `1C:63EB` CALL
- ◆ `1C:6451` CALL · [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1C:65F4` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:6B98` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)
- ◆ `1C:6BFA` CALL · [`$4F48 SendGetKeyPress`](calls/4F.md#s4F48)
- `1C:708F` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:70C9` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1D:7176` CALL
- `1D:7215` CALL
- `1D:723F` CALL
- `1D:726C` CALL
- ◆ `1D:76D4` CALL · [`$50CB PrepareFlashOperation`](calls/50.md#s50CB)
- `1D:7D0A` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7D52` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p002632"></a>
### `00:2632` · offset `$02632`

| Selector and name | Provenance |
|---|---|
| [`$44E0 popErrorHandleR`](calls/44.md#s44E0) | Wilson |

- `00:0400` CALL · [`$401E Mon`](calls/40.md#s401E)
- `02:4DAB` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:5D6F` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:66C4` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6716` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:682C` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:695B` CALL
- `02:7C00` CALL
- ◆ `03:466D` CALL · [`$4753 createNumEditBuf`](calls/47.md#s4753)
- ◆ `03:4B88` CALL
- `03:4CA7` CALL · [`$4780 numError02`](calls/47.md#s4780)
- ◆ `03:4E46` CALL · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- ◆ `03:6CCC` CALL · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- `03:6E8B` CALL
- ◆ `03:6F6A` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `04:49CB` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4D9F` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4DF7` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5645` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:595D` CALL
- ◆ `04:5BC0` CALL · [`$481F YPIXSET`](calls/48.md#s481F)
- ◆ `04:5C14` CALL · [`$4822 XPIXSET`](calls/48.md#s4822)
- ◆ `04:601F` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- ◆ `04:608C` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:6DBA` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F09` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:70F7` CALL
- `04:7146` CALL
- `05:50A5` CALL
- `05:5247` CALL
- `05:56A5` CALL
- ◆ `05:58A4` CALL
- `05:59AC` CALL
- `05:5A29` CALL
- ◆ `05:5C05` CALL · [`$48DF DSPGRTBL`](calls/48.md#s48DF)
- ◆ `05:5CB7` CALL
- `05:5F7F` CALL
- `05:5FA2` CALL
- `05:5FB9` CALL
- `05:60CE` CALL
- `05:613D` CALL
- `05:6154` CALL
- `05:6165` CALL
- `05:6E32` CALL
- ◆ `06:50A3` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5825` CALL · [`$4996 FormDCplx`](calls/49.md#s4996)
- ◆ `07:55BF` CALL · [`$5041 DeleteTempPrograms`](calls/50.md#s5041)
- ◆ `07:57FF` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)
- `07:5CEE` CALL
- ◆ `07:69C2` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6C82` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:71BA` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `07:727F` CALL · [`$48CA STATSHADE`](calls/48.md#s48CA)
- ◆ `18:58C8` CALL · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)
- ◆ `18:61E8` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:7763` CALL
- ◆ `19:4B0F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BA1` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BCE` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4C8A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4D1B` CALL
- ◆ `1A:644C` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)
- ◆ `1A:7350` CALL
- ◆ `1A:7353` CALL
- ◆ `1A:7646` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1B:516B` CALL · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B)
- `1B:519E` CALL · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B)
- `1C:453B` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4544` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:45F1` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4617` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:463C` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4652` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:46AB` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:470B` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:477B` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:48E3` CALL
- `1C:492D` CALL
- `1C:4A60` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:4ADF` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4B12` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4C46` CALL
- `1C:4C61` CALL
- `1C:4CBB` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4D30` CALL
- `1C:4E55` CALL
- `1C:4E7E` CALL
- `1C:4E94` CALL
- `1C:4EB4` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:4F71` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11), [`$4A14 SendVarCmd`](calls/4A.md#s4A14)
- ◆ `1C:4FEF` CALL · [`$4A17 SendScreenshot`](calls/4A.md#s4A17)
- `1C:51DF` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5230` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:52C8` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:52CB` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5456` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5459` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5462` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5465` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5633` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5727` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5736` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:579E` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:58D9` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:58DC` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:58FA` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1C:5935` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5996` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:59BA` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5C3B` CALL
- `1C:5F66` CALL
- `1C:5FC5` CALL
- `1C:6021` CALL
- `1C:63F3` CALL
- `1C:683A` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F39 SendOS`](calls/4F.md#s4F39)
- `1C:69E7` CALL · [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- `1C:6BDA` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)
- ◆ `1C:6C09` CALL · [`$4F48 SendGetKeyPress`](calls/4F.md#s4F48)
- `1C:70A8` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:70AF` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:70B6` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:70C1` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:70FC` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:7103` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:710A` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:7111` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1C:7118` CALL · [`$50E9 KeyboardGetKey`](calls/50.md#s50E9)
- `1D:716C` CALL
- `1D:7184` CALL
- `1D:720B` CALL
- `1D:7223` CALL
- `1D:7235` CALL
- `1D:724D` CALL
- `1D:7262` CALL
- `1D:727A` CALL
- `1D:76E6` CALL · [`$50CB PrepareFlashOperation`](calls/50.md#s50CB)
- `1D:775F` CALL · [`$50CB PrepareFlashOperation`](calls/50.md#s50CB)
- `1D:7D3B` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7D65` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)
- `1D:7EBB` CALL · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p002642"></a>
### `00:2642` · offset `$02642`

| Selector and name | Provenance |
|---|---|
| [`$44E3 StrCopy`](calls/44.md#s44E3) | TI, TI SDK |

**[Application callers](applications.md#sitelist)** 3 sites for $44E3, including PlySmlt2.8xk at `15:4FD7` (4×), conicgrz.8xk at `14:4F7D` (7×), conicgrz.8xk at `14:5009` (4×).

- ◆ `00:19A0` CALL · [`$4C3C ExecuteNewPrgm`](calls/4C.md#s4C3C)
- ◆ `00:2648` JR
- ◆ `00:264C` JR · [`$44E6 StrCat`](calls/44.md#s44E6)
- ◆ `01:63CA` JP · [`$45B2 SETVARNAME`](calls/45.md#s45B2)
- `06:5609` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:572D` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:573B` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `07:6EFB` CALL · [`$49DE DispErrorScreen`](calls/49.md#s49DE)
- `1B:705B` CALL

<a id="p00264A"></a>
### `00:264A` · offset `$0264A`

| Selector and name | Provenance |
|---|---|
| [`$44E6 StrCat`](calls/44.md#s44E6) | WikiTI |

- ◆ `00:264F` JR
- `06:5629` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:5761` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:5C4D` JP

<a id="p002654"></a>
### `00:2654` · offset `$02654`

| Selector and name | Provenance |
|---|---|
| [`$44E9 isInSet`](calls/44.md#s44E9) | Wilson |

- ◆ `04:6327` CALL · [`$4873 FNDDB`](calls/48.md#s4873), [`$4876 AllEq`](calls/48.md#s4876), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- ◆ `04:63F6` CALL · [`$487C NEXTEQ`](calls/48.md#s487C), [`$487F PREVEQ`](calls/48.md#s487F)
- `04:6F51` CALL
- `18:6775` CALL · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)

<a id="p0028FD"></a>
### `00:28FD` · offset `$028FD`

| Selector and name | Provenance |
|---|---|
| [`$4681 CPYTO2ES1`](calls/46.md#s4681) | Wilson |

- `02:6850` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `19:48AC` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48C0` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48D0` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4912` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4935` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49D9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49F0` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:65C6` CALL
- `1A:6999` CALL
- `1A:6C73` CALL
- `1A:6DB8` CALL
- `1A:7083` CALL
- `1A:70E9` CALL
- `1A:71AD` CALL

<a id="p002902"></a>
### `00:2902` · offset `$02902`

| Selector and name | Provenance |
|---|---|
| [`$4684 CPYTO6ES1`](calls/46.md#s4684) | Wilson |

- ◆ `07:6A8B` CALL

<a id="p002907"></a>
### `00:2907` · offset `$02907`

| Selector and name | Provenance |
|---|---|
| [`$4687 CPYTO1ES1`](calls/46.md#s4687) | Wilson |

- `02:67BE` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7C0D` CALL
- `03:64A4` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64B6` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64D6` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `06:4DB4` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E43` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E5C` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E8D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F98` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:500D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5037` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `19:47D3` CALL
- `19:4922` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4995` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49A4` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:49FF` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C79` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DB3` CALL
- ◆ `1A:663D` CALL

<a id="p002910"></a>
### `00:2910` · offset `$02910`

| Selector and name | Provenance |
|---|---|
| [`$468A CPYTO3ES1`](calls/46.md#s468A) | Wilson |

- `03:657B` CALL

<a id="p002915"></a>
### `00:2915` · offset `$02915`

| Selector and name | Provenance |
|---|---|
| [`$468D CPYTO3ES2`](calls/46.md#s468D) | Wilson |

- `03:6495` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6571` CALL

<a id="p00291A"></a>
### `00:291A` · offset `$0291A`

| Selector and name | Provenance |
|---|---|
| [`$4690 CPYTO2ES2`](calls/46.md#s4690) | Wilson |

- `02:7BD7` CALL
- ◆ `06:4DD9` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E46` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E5F` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5029` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6862` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6AA1` CALL
- `19:4B40` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DB0` CALL
- `1A:6C45` CALL
- `1A:6C66` CALL
- `1A:6DA9` CALL
- `1A:7076` CALL
- `1A:70E3` CALL
- `1A:71A5` CALL

<a id="p00291F"></a>
### `00:291F` · offset `$0291F`

| Selector and name | Provenance |
|---|---|
| [`$4693 CPYTO1ES2`](calls/46.md#s4693) | Wilson |

- `02:67CE` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6860` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6926` CALL
- ◆ `02:697D` CALL
- `03:64C7` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64CD` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `06:4E91` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5004` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6853` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68BE` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:49F9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p00292D"></a>
### `00:292D` · offset `$0292D`

| Selector and name | Provenance |
|---|---|
| [`$4696 CPYTO2ES3`](calls/46.md#s4696) | Wilson |

- `02:6854` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6863` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7BEE` CALL
- ◆ `06:4E86` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6BB5` CALL
- ◆ `19:4833` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:485F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4878` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4918` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4940` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4967` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A58` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4E14` CALL
- ◆ `1A:67D5` CALL
- `1A:6C39` CALL
- `1A:6D9A` CALL

<a id="p002935"></a>
### `00:2935` · offset `$02935`

| Selector and name | Provenance |
|---|---|
| [`$4699 CPYTO1ES3`](calls/46.md#s4699) | Wilson |

- `02:67C7` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67DA` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:67F0` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:684D` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:686B` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `02:6983` CALL
- `03:64E5` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `06:5048` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6859` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:69DD` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:4813` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48D8` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A6D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BDE` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4CA6` CALL
- ◆ `19:4E04` CALL
- `1A:6C5A` CALL

<a id="p002940"></a>
### `00:2940` · offset `$02940`

| Selector and name | Provenance |
|---|---|
| [`$469C CPYTO3ES4`](calls/46.md#s469C) | Wilson |

- `03:64A7` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)

<a id="p002945"></a>
### `00:2945` · offset `$02945`

| Selector and name | Provenance |
|---|---|
| [`$469F CPYTO6ES3`](calls/46.md#s469F) | Wilson |

- ◆ `1A:65BD` CALL

<a id="p00294A"></a>
### `00:294A` · offset `$0294A`

| Selector and name | Provenance |
|---|---|
| [`$46A2 CPYTO2ES4`](calls/46.md#s46A2) | Wilson |

- `02:7BDF` CALL
- ◆ `06:4E68` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:502F` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5040` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A5E` CALL
- `19:482B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48B2` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48DB` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:49B5` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A70` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B09` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C54` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C7C` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4CA9` CALL
- ◆ `19:4D9F` CALL
- ◆ `19:4E07` CALL
- `19:4E3A` CALL
- ◆ `1A:65DE` CALL
- `1A:71BD` CALL

<a id="p00294F"></a>
### `00:294F` · offset `$0294F`

| Selector and name | Provenance |
|---|---|
| [`$46A5 CPYTO1ES4`](calls/46.md#s46A5) | Wilson |

- `02:6805` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7B96` CALL
- `02:7BD4` CALL
- `02:7BEB` CALL
- `02:7C23` CALL
- `03:6506` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `07:6999` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6A79` CALL
- ◆ `07:6A8E` CALL
- ◆ `07:6C06` CALL
- `19:47F9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4830` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:493D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4964` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A10` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AC9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AEE` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:682C` CALL

<a id="p002956"></a>
### `00:2956` · offset `$02956`

| Selector and name | Provenance |
|---|---|
| [`$46A8 CPYTO2ES5`](calls/46.md#s46A8) | Wilson |

- ◆ `06:4EAA` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A28` CALL
- `19:4819` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4895` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4977` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4980` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4BB6` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DAC` CALL
- ◆ `1A:659C` CALL
- `1A:6E1B` CALL

<a id="p00295B"></a>
### `00:295B` · offset `$0295B`

| Selector and name | Provenance |
|---|---|
| [`$46AB CPYTO1ES5`](calls/46.md#s46AB) | Wilson |

- `02:7B7D` CALL
- `02:7B9A` CALL
- `02:7C07` CALL
- `03:6492` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6500` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `06:4E77` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EB8` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5055` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A35` CALL
- `19:471D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:475D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4788` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:479F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4840` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4881` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48BD` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A5B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4A95` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BE4` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4BFF` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C39` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4E11` CALL
- `1A:6FED` CALL
- `1A:716D` CALL

<a id="p002962"></a>
### `00:2962` · offset `$02962`

| Selector and name | Provenance |
|---|---|
| [`$46AE CPYTO4EST`](calls/46.md#s46AE) | Wilson |

- `03:6574` CALL

<a id="p002967"></a>
### `00:2967` · offset `$02967`

| Selector and name | Provenance |
|---|---|
| [`$46B1 CPYTO2EST`](calls/46.md#s46B1) | Wilson |

- ◆ `02:692D` CALL
- ◆ `02:693B` CALL
- `03:64D9` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64E2` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `19:4AFD` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:6625` CALL
- ◆ `1A:676F` CALL
- `1A:6A13` CALL
- `1A:6C2A` CALL
- `1A:6DC7` CALL
- `1A:708B` CALL
- `1A:70EF` CALL
- `1A:71B5` CALL

<a id="p00296C"></a>
### `00:296C` · offset `$0296C`

| Selector and name | Provenance |
|---|---|
| [`$46B4 CPYTO1EST`](calls/46.md#s46B4) | Wilson |

- `02:6821` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7BC1` CALL
- `02:7C19` CALL
- ◆ `06:5071` CALL
- ◆ `06:50B2` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:68CB` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68EE` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6950` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6958` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:6978` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:49D0` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4E1A` CALL
- ◆ `1A:665A` CALL

<a id="p002975"></a>
### `00:2975` · offset `$02975`

| Selector and name | Provenance |
|---|---|
| [`$46B7 CPYTO2ES6`](calls/46.md#s46B7) | Wilson |

- ◆ `06:4FE9` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A48` CALL
- ◆ `07:6A7F` CALL
- `19:4714` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:473B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47FF` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48F8` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4925` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A61` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B82` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BD1` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4E4E` CALL
- ◆ `1A:67B4` CALL
- `1A:7013` CALL

<a id="p00297A"></a>
### `00:297A` · offset `$0297A`

| Selector and name | Provenance |
|---|---|
| [`$46BA CPYTO1ES6`](calls/46.md#s46BA) | Wilson |

- `02:7BA4` CALL
- `02:7C13` CALL
- `03:6512` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `06:4EB3` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:505F` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A6A` CALL
- ◆ `07:6A94` CALL
- ◆ `19:4757` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4763` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47B9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:484F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48E4` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A16` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AFA` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4BB3` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BEA` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4C9D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4D9C` CALL
- ◆ `19:4DA9` CALL
- ◆ `19:4DD6` CALL
- ◆ `1A:676C` CALL
- `1A:711A` CALL
- `1A:7151` CALL

<a id="p002981"></a>
### `00:2981` · offset `$02981`

| Selector and name | Provenance |
|---|---|
| [`$46BD CPYTO2ES7`](calls/46.md#s46BD) | Wilson |

- ◆ `06:4E7A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:69F3` CALL
- ◆ `07:6A70` CALL
- ◆ `19:4AD8` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B6C` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:65F1` CALL
- `1A:7019` CALL

<a id="p002986"></a>
### `00:2986` · offset `$02986`

| Selector and name | Provenance |
|---|---|
| [`$46C0 CPYTO1ES7`](calls/46.md#s46C0) | Wilson |

- ◆ `06:4FE6` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A1F` CALL
- `19:486F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49ED` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B37` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B4F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4B7D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1A:6E2D` CALL
- `1A:7111` CALL
- `1A:715C` CALL

<a id="p00298D"></a>
### `00:298D` · offset `$0298D`

| Selector and name | Provenance |
|---|---|
| [`$46C3 CPYTO2ES8`](calls/46.md#s46C3) | Wilson |

- ◆ `06:4EF5` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F0B` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A2F` CALL
- ◆ `07:6A3E` CALL
- `19:49D3` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AF1` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1A:702C` CALL
- `1A:7053` CALL

<a id="p002992"></a>
### `00:2992` · offset `$02992`

| Selector and name | Provenance |
|---|---|
| [`$46C6 CPYTO1ES8`](calls/46.md#s46C6) | Wilson |

- ◆ `06:4F3C` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F4B` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A4F` CALL
- ◆ `19:4E20` CALL
- `1A:7123` CALL
- ◆ `1A:7631` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p002999"></a>
### `00:2999` · offset `$02999`

| Selector and name | Provenance |
|---|---|
| [`$46C9 CPYTO1ES9`](calls/46.md#s46C9) | Wilson |

- ◆ `06:4F80` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4FA4` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:6887` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:4790` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4A32` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B8B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DCA` CALL
- ◆ `19:4DF8` CALL
- ◆ `1A:75D4` CALL · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p00299E"></a>
### `00:299E` · offset `$0299E`

| Selector and name | Provenance |
|---|---|
| [`$46CC CPYTO2ES9`](calls/46.md#s46CC) | Wilson |

- ◆ `06:4EDA` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:68F1` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:472E` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:474E` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47A7` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p0029AA"></a>
### `00:29AA` · offset `$029AA`

| Selector and name | Provenance |
|---|---|
| [`$46CF CPYTO2ES10`](calls/46.md#s46CF) | Wilson |

- ◆ `06:4F83` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `19:477B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DC0` CALL
- ◆ `19:4DEF` CALL
- `19:4E63` CALL
- `1A:7061` CALL
- `1A:7143` CALL

<a id="p0029AF"></a>
### `00:29AF` · offset `$029AF`

| Selector and name | Provenance |
|---|---|
| [`$46D2 CPYTO1ES10`](calls/46.md#s46D2) | Wilson |

- ◆ `06:4EF2` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F30` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:6937` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:69A3` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:4773` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4A40` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B8F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p0029B6"></a>
### `00:29B6` · offset `$029B6`

| Selector and name | Provenance |
|---|---|
| [`$46D5 CPYTO2ES11`](calls/46.md#s46D5) | Wilson |

- ◆ `06:4FA7` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:68C1` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6BD9` CALL

<a id="p0029BB"></a>
### `00:29BB` · offset `$029BB`

| Selector and name | Provenance |
|---|---|
| [`$46D8 CPYTO1ES11`](calls/46.md#s46D8) | Wilson |

- `06:4F08` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `19:4C57` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p0029C2"></a>
### `00:29C2` · offset `$029C2`

| Selector and name | Provenance |
|---|---|
| [`$46DB CPYTO2ES12`](calls/46.md#s46DB) | Wilson |

- `06:503A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)

<a id="p0029C7"></a>
### `00:29C7` · offset `$029C7`

| Selector and name | Provenance |
|---|---|
| [`$46DE CPYTO1ES12`](calls/46.md#s46DE) | Wilson |

- ◆ `06:4ECD` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EE6` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F36` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F45` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:69D1` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:4C62` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p0029CE"></a>
### `00:29CE` · offset `$029CE`

| Selector and name | Provenance |
|---|---|
| [`$46E1 CPYTO2ES13`](calls/46.md#s46E1) | Wilson |

- `06:4DB7` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E50` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E94` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EBF` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EC6` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F00` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F16` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F77` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F9B` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5022` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:504B` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:50D3` CALL

<a id="p0029D3"></a>
### `00:29D3` · offset `$029D3`

| Selector and name | Provenance |
|---|---|
| [`$46E4 CPYTO1ES13`](calls/46.md#s46E4) | Wilson |

- `06:4DBF` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E03` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E1E` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E83` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F54` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:50B8` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6BAE` CALL
- ◆ `19:4C0F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4C97` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p0029DA"></a>
### `00:29DA` · offset `$029DA`

| Selector and name | Provenance |
|---|---|
| [`$46E7 CPYTO1ES14`](calls/46.md#s46E7) | Wilson |

- ◆ `06:4EFD` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F1E` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F2A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6812` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:689C` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:46E9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:46EF` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4C91` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p0029E1"></a>
### `00:29E1` · offset `$029E1`

| Selector and name | Provenance |
|---|---|
| [`$46EA CPYTO1ES16`](calls/46.md#s46EA) | Wilson |

- ◆ `06:4DE6` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:5067` CALL
- ◆ `06:50AC` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6834` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:69C5` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6AAA` CALL

<a id="p0029E8"></a>
### `00:29E8` · offset `$029E8`

| Selector and name | Provenance |
|---|---|
| [`$46ED CPYTO1ES17`](calls/46.md#s46ED) | Wilson |

- ◆ `06:4E2D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:69D7` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `07:6AB6` CALL

<a id="p0029EF"></a>
### `00:29EF` · offset `$029EF`

| Selector and name | Provenance |
|---|---|
| [`$46F0 CPYTO1ES18`](calls/46.md#s46F0) | Wilson |

- ◆ `06:50A6` CALL · [`$497B DFMIN2`](calls/49.md#s497B)

<a id="p0029FA"></a>
### `00:29FA` · offset `$029FA`

| Selector and name | Provenance |
|---|---|
| [`$46F3 CPYTO1ES15`](calls/46.md#s46F3) | Wilson |

- `06:4F13` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F74` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:69FA` CALL
- ◆ `19:4D08` CALL

<a id="p002A01"></a>
### `00:2A01` · offset `$02A01`

| Selector and name | Provenance |
|---|---|
| [`$46F6 CPYTO2ES15`](calls/46.md#s46F6) | Wilson |

- `06:4F21` CALL · [`$497B DFMIN2`](calls/49.md#s497B)

<a id="p002A0B"></a>
### `00:2A0B` · offset `$02A0B`

| Selector and name | Provenance |
|---|---|
| [`$46F9 CPYO1TOEST`](calls/46.md#s46F9) | Wilson |

- ◆ `07:685F` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68FD` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:4DA5` CALL
- ◆ `1A:6588` CALL
- ◆ `1A:6629` CALL
- `1A:6A17` CALL
- `1A:6DD3` CALL
- `1A:70C4` CALL

<a id="p002A14"></a>
### `00:2A14` · offset `$02A14`

| Selector and name | Provenance |
|---|---|
| [`$46FC CPYO1TOES1`](calls/46.md#s46FC) | Wilson |

- ◆ `06:4D9F` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4EEF` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F59` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:682E` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:48A1` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4907` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4984` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49DC` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A7C` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CF6` CALL
- ◆ `1A:658B` CALL
- ◆ `1A:65CA` CALL
- `1A:6DC4` CALL
- `1A:70B7` CALL

<a id="p002A26"></a>
### `00:2A26` · offset `$02A26`

| Selector and name | Provenance |
|---|---|
| [`$46FF CPYO6TOES1`](calls/46.md#s46FF) | Wilson |

- ◆ `07:69EA` CALL

<a id="p002A2B"></a>
### `00:2A2B` · offset `$02A2B`

| Selector and name | Provenance |
|---|---|
| [`$4702 CPYO6TOES3`](calls/47.md#s4702) | Wilson |

- ◆ `1A:65B4` CALL

<a id="p002A32"></a>
### `00:2A32` · offset `$02A32`

| Selector and name | Provenance |
|---|---|
| [`$4705 CPYO1TOES2`](calls/47.md#s4705) | Wilson |

- `06:4EEB` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F5D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6AA5` CALL
- ◆ `19:49B2` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A6A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4B55` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `1A:6DB5` CALL
- `1A:70AE` CALL

<a id="p002A36"></a>
### `00:2A36` · offset `$02A36`

| Selector and name | Provenance |
|---|---|
| [`$4708 CPYO2TOES2`](calls/47.md#s4708) | Wilson |

- ◆ `06:4DA2` CALL · [`$497B DFMIN2`](calls/49.md#s497B)

<a id="p002A3D"></a>
### `00:2A3D` · offset `$02A3D`

| Selector and name | Provenance |
|---|---|
| [`$470B CPYO1TOES3`](calls/47.md#s470B) | Wilson |

- `02:6857` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- ◆ `06:4E4D` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6BB9` CALL
- ◆ `19:47AD` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47E9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47FC` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4828` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48A9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48CD` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:496A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A13` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C5F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4E23` CALL
- `19:4E43` CALL
- `1A:6DA6` CALL

<a id="p002A41"></a>
### `00:2A41` · offset `$02A41`

| Selector and name | Provenance |
|---|---|
| [`$470E CopyOP1ToES4`](calls/47.md#s470E) | Research |

- `02:7BE2` CALL
- ◆ `06:4E40` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A19` CALL
- ◆ `07:6A62` CALL
- ◆ `19:4781` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47E5` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:480E` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4816` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4875` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:490F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4932` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:49FC` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4C49` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p002A45"></a>
### `00:2A45` · offset `$02A45`

| Selector and name | Provenance |
|---|---|
| [`$4711 CPYO1TOES5`](calls/47.md#s4711) | Wilson |

- ◆ `06:4E3A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:69FE` CALL
- `19:470A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:472B` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4754` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47DC` CALL
- `19:481F` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:495E` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A19` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C65` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4E1D` CALL
- `19:4E49` CALL

<a id="p002A49"></a>
### `00:2A49` · offset `$02A49`

| Selector and name | Provenance |
|---|---|
| [`$4714 CPYO1TOES6`](calls/47.md#s4714) | Wilson |

- ◆ `06:4EA3` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:501F` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A0D` CALL
- ◆ `07:6A4C` CALL
- ◆ `07:6A76` CALL
- ◆ `07:6A88` CALL
- `19:4720` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4728` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47D8` CALL
- `19:4843` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4A02` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4BD5` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4CFB` CALL
- ◆ `19:4DB6` CALL
- `19:4E69` CALL
- `1A:7120` CALL

<a id="p002A4D"></a>
### `00:2A4D` · offset `$02A4D`

| Selector and name | Provenance |
|---|---|
| [`$4717 CPYO1TOES7`](calls/47.md#s4717) | Wilson |

- ◆ `06:4E1B` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4E9A` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6818` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68A2` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:4852` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49E5` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AAE` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `1A:657B` CALL
- ◆ `1A:65F5` CALL
- `1A:6E33` CALL
- `1A:7117` CALL

<a id="p002A59"></a>
### `00:2A59` · offset `$02A59`

| Selector and name | Provenance |
|---|---|
| [`$471A CPYO2TOES4`](calls/47.md#s471A) | Wilson |

- ◆ `07:6A82` CALL
- `19:496D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4DB9` CALL

<a id="p002A5D"></a>
### `00:2A5D` · offset `$02A5D`

| Selector and name | Provenance |
|---|---|
| [`$471D CPYO2TOES5`](calls/47.md#s471D) | Wilson |

- `19:4723` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47AA` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4802` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48AF` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:48D3` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p002A61"></a>
### `00:2A61` · offset `$02A61`

| Selector and name | Provenance |
|---|---|
| [`$4720 CPYO2TOES6`](calls/47.md#s4720) | Wilson |

- `19:470D` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:477E` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4915` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4938` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4961` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p002A65"></a>
### `00:2A65` · offset `$02A65`

| Selector and name | Provenance |
|---|---|
| [`$4723 CPYO2TOES7`](calls/47.md#s4723) | Wilson |

- ◆ `06:4FEC` CALL · [`$497B DFMIN2`](calls/49.md#s497B)

<a id="p002A69"></a>
### `00:2A69` · offset `$02A69`

| Selector and name | Provenance |
|---|---|
| [`$4726 CPYO2TOES8`](calls/47.md#s4726) | Wilson |

- ◆ `19:4DA2` CALL

<a id="p002A6D"></a>
### `00:2A6D` · offset `$02A6D`

| Selector and name | Provenance |
|---|---|
| [`$4729 CPYO2TOES9`](calls/47.md#s4729) | Wilson |

- ◆ `19:46D0` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AC3` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p002A79"></a>
### `00:2A79` · offset `$02A79`

| Selector and name | Provenance |
|---|---|
| [`$472C CPYO1TOES8`](calls/47.md#s472C) | Wilson |

- ◆ `06:4ED7` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6A25` CALL
- ◆ `07:6A32` CALL
- ◆ `07:6A42` CALL
- ◆ `07:6A6D` CALL
- `1A:7129` CALL

<a id="p002A7D"></a>
### `00:2A7D` · offset `$02A7D`

| Selector and name | Provenance |
|---|---|
| [`$472F CPYO1TOES9`](calls/47.md#s472F) | Wilson |

- ◆ `06:4E0F` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:681E` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:688D` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:47A2` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49AD` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4A9A` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p002A81"></a>
### `00:2A81` · offset `$02A81`

| Selector and name | Provenance |
|---|---|
| [`$4732 CPYO1TOES10`](calls/47.md#s4732) | Wilson |

- ◆ `06:4E12` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F3F` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:6931` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `19:46CD` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:47BC` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:49A9` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4A9E` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- ◆ `19:4AC6` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p002A85"></a>
### `00:2A85` · offset `$02A85`

| Selector and name | Provenance |
|---|---|
| [`$4735 CPYO1TOES11`](calls/47.md#s4735) | Wilson |

- ◆ `06:4E15` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F33` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:4F4E` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6BDD` CALL
- ◆ `19:4BE1` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p002A89"></a>
### `00:2A89` · offset `$02A89`

| Selector and name | Provenance |
|---|---|
| [`$4738 CPYO1TOES12`](calls/47.md#s4738) | Wilson |

- ◆ `06:4EC3` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- `06:5026` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `19:4BE7` CALL · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p002A91"></a>
### `00:2A91` · offset `$02A91`

| Selector and name | Provenance |
|---|---|
| [`$473B CPYO1TOES13`](calls/47.md#s473B) | Wilson |

- `06:4DAC` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4DDD` CALL · [`$497B DFMIN2`](calls/49.md#s497B)

<a id="p002A95"></a>
### `00:2A95` · offset `$02A95`

| Selector and name | Provenance |
|---|---|
| [`$473E CPYO1TOES14`](calls/47.md#s473E) | Wilson |

- ◆ `06:4DE0` CALL · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `06:4F39` CALL · [`$497B DFMIN2`](calls/49.md#s497B)

<a id="p002B71"></a>
### `00:2B71` · offset `$02B71`

| Selector and name | Provenance |
|---|---|
| [`$44F2 OffPageJump`](calls/44.md#s44F2) | WikiTI |

- `1B:772A` JP · [`$4003 FontHook`](calls/40.md#s4003), [`$4006 LocalizeHook`](calls/40.md#s4006), [`$4F57 cursorhook`](calls/4F.md#s4F57), [`$4F5A TryLibraryHook`](calls/4F.md#s4F5A), [`$4F5D TryRawKeyHook`](calls/4F.md#s4F5D), [`$4F78 getkeyhook`](calls/4F.md#s4F78), [`$4F81 TryLinkActivityHook`](calls/4F.md#s4F81), [`$4FF0 RunGraphingHook`](calls/4F.md#s4FF0), [`$4FF9 RunTracerHook`](calls/4F.md#s4FF9), [`$5059 TryCatalog2Hook`](calls/50.md#s5059), [`$505C RunCatalog1Hook`](calls/50.md#s505C)

<a id="p002B9E"></a>
### `00:2B9E` · offset `$02B9E`

| Selector and name | Provenance |
|---|---|
| [`$44F5 sUnderScr`](calls/44.md#s44F5) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p002BA6"></a>
### `00:2BA6` · offset `$02BA6`

| Selector and name | Provenance |
|---|---|
| [`$44F8 sFAIL`](calls/44.md#s44F8) | Wilson |

- `1B:5441` JP · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B), [`$4C1E DialogStartGetKey`](calls/4C.md#s4C1E), [`$4C21 StartDialog_Override`](calls/4C.md#s4C21), [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E)
- ◆ `1B:56A9` JP · [`$4C24 CallDialogCallback`](calls/4C.md#s4C24)
- `1B:766D` JP · [`$4C51 ExecuteApp`](calls/4C.md#s4C51)

<a id="p002BBD"></a>
### `00:2BBD` · offset `$02BBD`

| Selector and name | Provenance |
|---|---|
| [`$44FB sName`](calls/44.md#s44FB) | Wilson |

- ◆ `1C:72CA` CALL
- ◆ `1C:7C38` CALL

<a id="p0155BC"></a>
### `01:55BC` · offset `$055BC`

| Selector and name | Provenance |
|---|---|
| [`$44FE sOK`](calls/44.md#s44FE) | Wilson |

- `00:3C8B` FARCALL
- ◆ `01:5DD4` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5E1E` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- ◆ `01:5E2B` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- `04:4246` CALL via gate `00:3C8B` · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)

<a id="p0155F4"></a>
### `01:55F4` · offset `$055F4`

| Selector and name | Provenance |
|---|---|
| [`$4501 PutMap`](calls/45.md#s4501) | TI, TI SDK, WikiTI, Wilson |

- `00:3C91` FARCALL
- ◆ `01:56C0` CALL · [`$4504 PutC`](calls/45.md#s4504)
- ◆ `01:5785` CALL · [`$4507 DispHL`](calls/45.md#s4507)
- `01:57C2` CALL · [`$450D PutPSB`](calls/45.md#s450D)
- `01:581B` CALL · [`$4519 putbuf1`](calls/45.md#s4519)
- `01:593E` CALL · [`$451C wputc`](calls/45.md#s451C)
- ◆ `01:5C75` CALL · [`$4552 EraseEOL`](calls/45.md#s4552)
- ◆ `01:602E` CALL · [`$4579 rstrShadow`](calls/45.md#s4579), [`$457F rstrCurRow`](calls/45.md#s457F)
- ◆ `01:607F` CALL · [`$4582 rstrUnderMenu`](calls/45.md#s4582), [`$4585 rstrbotrow`](calls/45.md#s4585)
- `01:6218` CALL · [`$459A PUTBPATBUF2`](calls/45.md#s459A), [`$45A0 putbPAT`](calls/45.md#s45A0)
- ◆ `01:6260` CALL · [`$459A PUTBPATBUF2`](calls/45.md#s459A), [`$45A0 putbPAT`](calls/45.md#s45A0)
- `01:62E2` CALL · [`$45A6 DispEOL`](calls/45.md#s45A6)
- `01:6341` CALL · [`$45A9 fdispEOL`](calls/45.md#s45A9)
- `05:7A0F` CALL via gate `00:3C91` · [`$45C1 hideCursor`](calls/45.md#s45C1)
- `05:7B12` CALL via gate `00:3C91` · [`$45C7 showCursor`](calls/45.md#s45C7)
- `06:4BE8` CALL via gate `00:3C91` · [`$4972 GetKey`](calls/49.md#s4972)
- `06:4CE8` CALL via gate `00:3C91`
- `06:5BF6` CALL via gate `00:3C91` · [`$499C formScrollUp`](calls/49.md#s499C)
- `06:5C6F` CALL via gate `00:3C91`
- `06:6280` CALL via gate `00:3C91`
- `06:6FE8` CALL via gate `00:3C91` · [`$49C9 AutoSelect`](calls/49.md#s49C9)
- `06:7089` CALL via gate `00:3C91` · [`$49C9 AutoSelect`](calls/49.md#s49C9)
- `07:60CA` CALL via gate `00:3C91` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `18:7CAE` CALL via gate `00:3C91`
- `18:7CCC` CALL via gate `00:3C91`
- `1B:532E` CALL via gate `00:3C91`
- `1C:620C` CALL via gate `00:3C91`
- `1C:6236` CALL via gate `00:3C91`
- `1C:62D5` CALL via gate `00:3C91`

<a id="p0156A8"></a>
### `01:56A8` · offset `$056A8`

| Selector and name | Provenance |
|---|---|
| [`$4504 PutC`](calls/45.md#s4504) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 13 sites for $4504, including EEA at `15:49B1` (95×), dan83f.8xk at `15:5718` (5×), dut83f.8xk at `15:596B` (10×).

- `00:3FBB` FARCALL
- `01:5739` CALL
- ◆ `01:578B` CALL · [`$4507 DispHL`](calls/45.md#s4507)
- ◆ `01:57A1` CALL · [`$450A PutS`](calls/45.md#s450A)
- ◆ `01:57C8` CALL · [`$450D PutPSB`](calls/45.md#s450D)
- ◆ `01:57D6` CALL · [`$4510 PutPS`](calls/45.md#s4510)
- ◆ `01:5905` CALL · [`$451C wputc`](calls/45.md#s451C)
- ◆ `01:5C70` CALL · [`$4552 EraseEOL`](calls/45.md#s4552)
- ◆ `01:6028` CALL · [`$4579 rstrShadow`](calls/45.md#s4579), [`$457F rstrCurRow`](calls/45.md#s457F)
- ◆ `01:6079` CALL · [`$4582 rstrUnderMenu`](calls/45.md#s4582), [`$4585 rstrbotrow`](calls/45.md#s4585)
- ◆ `01:62DA` CALL · [`$45A6 DispEOL`](calls/45.md#s45A6)
- ◆ `01:631B` CALL · [`$45A9 fdispEOL`](calls/45.md#s45A9)
- ◆ `01:63F8` CALL · [`$45B8 finishoutput`](calls/45.md#s45B8)
- `03:4540` CALL via gate `00:3FBB` · [`$474A setTitlE`](calls/47.md#s474A)
- `03:456E` CALL via gate `00:3FBB` · [`$474A setTitlE`](calls/47.md#s474A)
- `03:478D` CALL via gate `00:3FBB`
- `03:4A63` CALL via gate `00:3FBB` · [`$476B FinsDisp02`](calls/47.md#s476B)
- `03:4D55` CALL via gate `00:3FBB`
- `05:4655` CALL via gate `00:3FBB`
- `05:46B8` CALL via gate `00:3FBB`
- `05:554A` CALL via gate `00:3FBB`
- `05:55E2` CALL via gate `00:3FBB`
- `05:55F7` CALL via gate `00:3FBB`
- `05:5B07` CALL via gate `00:3FBB` · [`$48D9 PutSM`](calls/48.md#s48D9)
- `05:6394` CALL via gate `00:3FBB` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:6399` CALL via gate `00:3FBB` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:63DF` CALL via gate `00:3FBB` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:650A` CALL via gate `00:3FBB`
- `05:74DE` CALL via gate `00:3FBB`
- `06:472A` CALL via gate `00:3FBB` · [`$4951 FDISPBOL1`](calls/49.md#s4951), [`$4954 FDISPBOL`](calls/49.md#s4954)
- `06:5C08` CALL via gate `00:3FBB`
- `06:729F` CALL via gate `00:3FBB`
- `06:72B8` CALL via gate `00:3FBB` · [`$49D8 DispYPrompt2`](calls/49.md#s49D8)
- `06:72BD` CALL via gate `00:3FBB` · [`$49D8 DispYPrompt2`](calls/49.md#s49D8)
- `06:72C2` CALL via gate `00:3FBB` · [`$49D8 DispYPrompt2`](calls/49.md#s49D8)
- `06:72DE` CALL via gate `00:3FBB` · [`$49D8 DispYPrompt2`](calls/49.md#s49D8)
- `06:7816` CALL via gate `00:3FBB` · [`$49F9 itemName`](calls/49.md#s49F9)
- `06:7D1F` CALL via gate `00:3FBB`
- `07:5D42` CALL via gate `00:3FBB`
- `07:5F73` CALL via gate `00:3FBB`
- `07:60E5` CALL via gate `00:3FBB` · [`$4A80 QUAD`](calls/4A.md#s4A80)
- `07:76A5` CALL via gate `00:3FBB`
- `07:76AA` CALL via gate `00:3FBB`
- `07:76DD` CALL via gate `00:3FBB`
- `07:7777` CALL via gate `00:3FBB`
- `07:77C5` CALL via gate `00:3FBB`
- `18:7BD7` CALL via gate `00:3FBB`
- `18:7BE1` CALL via gate `00:3FBB`
- `18:7D06` CALL via gate `00:3FBB`
- `19:43FD` CALL via gate `00:3FBB`
- `19:5386` CALL via gate `00:3FBB` · [`$5065 DispMenuTitle`](calls/50.md#s5065)
- `19:5420` CALL via gate `00:3FBB`
- `19:5448` CALL via gate `00:3FBB`
- `19:6864` CALL via gate `00:3FBB` · [`$45FD dispListName`](calls/45.md#s45FD)
- `19:6914` CALL via gate `00:3FBB`
- `19:6965` CALL via gate `00:3FBB`
- `19:6974` CALL via gate `00:3FBB`
- `19:6A8A` CALL via gate `00:3FBB` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:703F` CALL via gate `00:3FBB` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `1A:7BBA` CALL via gate `00:3FBB`
- `1B:5267` CALL via gate `00:3FBB`
- `1B:526C` CALL via gate `00:3FBB`
- `1B:5624` CALL via gate `00:3FBB`
- `1D:7064` CALL via gate `00:3FBB`

<a id="p015752"></a>
### `01:5752` · offset `$05752`

| Selector and name | Provenance |
|---|---|
| [`$4507 DispHL`](calls/45.md#s4507) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p015795"></a>
### `01:5795` · offset `$05795`

| Selector and name | Provenance |
|---|---|
| [`$450A PutS`](calls/45.md#s450A) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $450A, including conicgrz.8xk at `14:5017` (9×).

- `00:3CA9` FARCALL
- ◆ `01:63E4` CALL · [`$45B5 DispDone`](calls/45.md#s45B5)
- `03:43D6` CALL via gate `00:3CA9` · [`$4747 GetK`](calls/47.md#s4747)
- `04:4FE5` CALL via gate `00:3CA9`
- `05:5527` CALL via gate `00:3CA9`
- `05:6661` CALL via gate `00:3CA9` · [`$48EB DispTblTop`](calls/48.md#s48EB)
- `05:70C2` CALL via gate `00:3CA9` · [`$48F7 dispListNameY`](calls/48.md#s48F7)
- `06:4780` CALL via gate `00:3CA9`
- `06:50FE` CALL via gate `00:3CA9` · [`$497E FormDisp`](calls/49.md#s497E)
- `06:511A` CALL via gate `00:3CA9` · [`$497E FormDisp`](calls/49.md#s497E)
- `06:6196` CALL via gate `00:3CA9`
- `07:59E0` CALL via gate `00:3CA9`
- `07:5D36` CALL via gate `00:3CA9`
- `07:5E28` CALL via gate `00:3CA9`
- `07:6D3B` CALL via gate `00:3CA9`
- `07:6D47` CALL via gate `00:3CA9`
- `07:6D59` CALL via gate `00:3CA9`
- `07:6ED2` CALL via gate `00:3CA9` · [`$49DE DispErrorScreen`](calls/49.md#s49DE)
- `07:6F01` CALL via gate `00:3CA9` · [`$49DE DispErrorScreen`](calls/49.md#s49DE)
- `07:777D` CALL via gate `00:3CA9`
- `18:7D78` CALL via gate `00:3CA9`
- `19:4591` CALL via gate `00:3CA9`
- `19:45C8` CALL via gate `00:3CA9`
- `19:5308` CALL via gate `00:3CA9` · [`$5065 DispMenuTitle`](calls/50.md#s5065)
- `19:5472` CALL via gate `00:3CA9`
- `19:60E0` CALL via gate `00:3CA9`
- `19:6A75` CALL via gate `00:3CA9` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:7009` CALL via gate `00:3CA9` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:701B` CALL via gate `00:3CA9` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:702D` CALL via gate `00:3CA9` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:70C1` CALL via gate `00:3CA9` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `1A:7B3A` CALL via gate `00:3CA9` · [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC)
- `1C:4892` CALL via gate `00:3CA9`
- `1C:56BE` CALL via gate `00:3CA9` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:57BB` CALL via gate `00:3CA9` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:57CC` CALL via gate `00:3CA9` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:583F` CALL via gate `00:3CA9` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:601B` CALL via gate `00:3CA9`
- `1C:615E` CALL via gate `00:3CA9`
- `1C:661F` CALL via gate `00:3CA9`
- `1C:7E66` CALL via gate `00:3CA9`

<a id="p0157AE"></a>
### `01:57AE` · offset `$057AE`

| Selector and name | Provenance |
|---|---|
| [`$450D PutPSB`](calls/45.md#s450D) | TI, TI SDK |

- `00:3CAF` FARCALL
- `07:5F93` CALL via gate `00:3CAF`
- `19:54A7` CALL via gate `00:3CAF`
- `1B:523A` CALL via gate `00:3CAF`
- `1B:5287` CALL via gate `00:3CAF`
- `1B:52A6` CALL via gate `00:3CAF`
- `1B:5308` CALL via gate `00:3CAF`
- `1B:5643` CALL via gate `00:3CAF`

<a id="p0157CF"></a>
### `01:57CF` · offset `$057CF`

| Selector and name | Provenance |
|---|---|
| [`$4510 PutPS`](calls/45.md#s4510) | TI, TI SDK, Wilson |

- `00:3CB5` FARCALL
- ◆ `01:5861` CALL · [`$4519 putbuf1`](calls/45.md#s4519)
- ◆ `01:62A7` CALL · [`$45A3 putcCheckScrolL`](calls/45.md#s45A3)
- `01:62AB` CALL · [`$45A3 putcCheckScrolL`](calls/45.md#s45A3)
- ◆ `01:62B3` CALL · [`$45A3 putcCheckScrolL`](calls/45.md#s45A3)
- ◆ `01:6AE3` CALL
- `06:47F0` CALL via gate `00:3CB5` · [`$4960 PutTokString`](calls/49.md#s4960)
- `06:7210` CALL via gate `00:3CB5` · [`$49D5 DispForward`](calls/49.md#s49D5)
- `06:72AE` CALL via gate `00:3CB5` · [`$49D8 DispYPrompt2`](calls/49.md#s49D8)
- `07:76FF` CALL via gate `00:3CB5`
- `18:7D01` CALL via gate `00:3CB5`
- `1C:6662` CALL via gate `00:3CB5`
- `1C:6695` CALL via gate `00:3CB5`

<a id="p0157E5"></a>
### `01:57E5` · offset `$057E5`

| Selector and name | Provenance |
|---|---|
| [`$4513 wputps`](calls/45.md#s4513) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0157F3"></a>
### `01:57F3` · offset `$057F3`

| Selector and name | Provenance |
|---|---|
| [`$4516 putbuf`](calls/45.md#s4516) | Wilson |

- `00:3CC1` FARCALL
- `03:48D5` CALL via gate `00:3CC1` · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:49ED` CALL via gate `00:3CC1` · [`$4768 finsDisp`](calls/47.md#s4768)
- `03:49F6` CALL via gate `00:3CC1` · [`$4768 finsDisp`](calls/47.md#s4768)
- `03:4A80` CALL via gate `00:3CC1` · [`$4780 numError02`](calls/47.md#s4780)
- `03:4B77` CALL via gate `00:3CC1`

<a id="p0157F4"></a>
### `01:57F4` · offset `$057F4`

| Selector and name | Provenance |
|---|---|
| [`$4519 putbuf1`](calls/45.md#s4519) | Wilson |

- ◆ `01:57F3` fallthrough · [`$4516 putbuf`](calls/45.md#s4516)

<a id="p015897"></a>
### `01:5897` · offset `$05897`

| Selector and name | Provenance |
|---|---|
| [`$451C wputc`](calls/45.md#s451C) | Wilson |

- ◆ `01:57EC` CALL · [`$4513 wputps`](calls/45.md#s4513)
- ◆ `01:594C` CALL · [`$451F wputs`](calls/45.md#s451F)
- ◆ `01:5960` CALL · [`$4522 WPutSEOL`](calls/45.md#s4522)
- ◆ `01:5985` CALL · [`$4525 wdispEOL`](calls/45.md#s4525)

<a id="p015943"></a>
### `01:5943` · offset `$05943`

| Selector and name | Provenance |
|---|---|
| [`$451F wputs`](calls/45.md#s451F) | Wilson |

- `00:3CD3` FARCALL
- `05:5624` CALL via gate `00:3CD3`
- `06:5271` CALL via gate `00:3CD3` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:532E` CALL via gate `00:3CD3` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:533C` CALL via gate `00:3CD3` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:53CB` CALL via gate `00:3CD3` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5477` CALL via gate `00:3CD3` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5505` CALL via gate `00:3CD3` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)

<a id="p015957"></a>
### `01:5957` · offset `$05957`

| Selector and name | Provenance |
|---|---|
| [`$4522 WPutSEOL`](calls/45.md#s4522) | WikiTI |

- `00:3CD9` FARCALL
- `03:458F` CALL via gate `00:3CD9` · [`$474A setTitlE`](calls/47.md#s474A), [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `05:55C6` CALL via gate `00:3CD9` · [`$48E8 dispTblBot`](calls/48.md#s48E8)

<a id="p015974"></a>
### `01:5974` · offset `$05974`

| Selector and name | Provenance |
|---|---|
| [`$4525 wdispEOL`](calls/45.md#s4525) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p015999"></a>
### `01:5999` · offset `$05999`

| Selector and name | Provenance |
|---|---|
| [`$4528 whomeup`](calls/45.md#s4528) | Wilson |

- `00:3CE5` FARCALL
- ◆ `01:59AC` CALL · [`$452B setNumWindow`](calls/45.md#s452B)
- `06:531B` CALL via gate `00:3CE5` · [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5C7A` CALL via gate `00:3CE5`
- `06:5CB3` CALL via gate `00:3CE5`

<a id="p0159AC"></a>
### `01:59AC` · offset `$059AC`

| Selector and name | Provenance |
|---|---|
| [`$452B setNumWindow`](calls/45.md#s452B) | Wilson |

- `00:3CEB` FARCALL
- `03:4571` CALL via gate `00:3CEB` · [`$474A setTitlE`](calls/47.md#s474A)
- `03:45A2` CALL via gate `00:3CEB` · [`$474A setTitlE`](calls/47.md#s474A), [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `03:45B1` CALL via gate `00:3CEB` · [`$474A setTitlE`](calls/47.md#s474A), [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `03:4AFD` CALL via gate `00:3CEB` · [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `04:4F97` CALL via gate `00:3CEB` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `05:5645` CALL via gate `00:3CEB`
- `05:639C` CALL via gate `00:3CEB` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:63E2` CALL via gate `00:3CEB` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:642F` CALL via gate `00:3CEB` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:647A` CALL via gate `00:3CEB` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:6FDB` CALL via gate `00:3CEB` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `06:6F76` CALL via gate `00:3CEB`
- `06:7189` CALL via gate `00:3CEB` · [`$49CC DISPYEOS`](calls/49.md#s49CC)
- `07:5D3C` CALL via gate `00:3CEB`

<a id="p0159E7"></a>
### `01:59E7` · offset `$059E7`

| Selector and name | Provenance |
|---|---|
| [`$452E NewLine`](calls/45.md#s452E) | TI, TI SDK, WikiTI |

- `00:3CF7` FARCALL
- ◆ `01:56B1` CALL · [`$4504 PutC`](calls/45.md#s4504)
- ◆ `01:56CE` CALL · [`$4504 PutC`](calls/45.md#s4504)
- ◆ `01:5C93` CALL · [`$4555 EraseEOW`](calls/45.md#s4555)
- `06:5C77` CALL via gate `00:3CF7`
- `06:5CAE` CALL via gate `00:3CF7`
- `06:6B31` CALL via gate `00:3CF7` · [`$4FD5 JForceYEqu`](calls/4F.md#s4FD5)
- `06:6C05` CALL via gate `00:3CF7`
- `06:6C29` CALL via gate `00:3CF7`
- `06:6D36` CALL via gate `00:3CF7`
- `06:7147` CALL via gate `00:3CF7` · [`$49CC DISPYEOS`](calls/49.md#s49CC)
- `06:7152` CALL via gate `00:3CF7` · [`$49CC DISPYEOS`](calls/49.md#s49CC)
- `06:71AE` CALL via gate `00:3CF7` · [`$49CF dispNumEOS`](calls/49.md#s49CF)
- `06:71D8` CALL via gate `00:3CF7` · [`$49CF dispNumEOS`](calls/49.md#s49CF)
- `07:5FB5` CALL via gate `00:3CF7`
- `18:7875` CALL via gate `00:3CF7`
- `18:7BB8` CALL via gate `00:3CF7`
- `19:4332` CALL via gate `00:3CF7`
- `19:4335` CALL via gate `00:3CF7`
- `19:4352` CALL via gate `00:3CF7`
- `19:435B` CALL via gate `00:3CF7`
- `19:4364` CALL via gate `00:3CF7`
- `19:436D` CALL via gate `00:3CF7`
- `19:5E50` CALL via gate `00:3CF7`
- `19:6A90` CALL via gate `00:3CF7` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:700C` CALL via gate `00:3CF7` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:701E` CALL via gate `00:3CF7` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:7030` CALL via gate `00:3CF7` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `1C:568A` CALL via gate `00:3CF7` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:57BE` CALL via gate `00:3CF7` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:6010` CALL via gate `00:3CF7`
- `1C:625B` CALL via gate `00:3CF7`
- `1C:6615` CALL via gate `00:3CF7`
- `1C:7E45` CALL via gate `00:3CF7`
- `1D:4949` CALL via gate `00:3CF7`
- `1D:495B` CALL via gate `00:3CF7`
- `1D:4B46` CALL via gate `00:3CF7`
- `1D:4BC1` CALL via gate `00:3CF7`
- `1D:4C5B` CALL via gate `00:3CF7`
- `1D:7340` CALL via gate `00:3CF7`

<a id="p015A63"></a>
### `01:5A63` · offset `$05A63`

| Selector and name | Provenance |
|---|---|
| [`$4531 moveDown`](calls/45.md#s4531) | Wilson |

- `00:3CFD` FARCALL
- `07:5EE6` CALL via gate `00:3CFD` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `18:7CCF` CALL via gate `00:3CFD`
- `19:709A` CALL via gate `00:3CFD` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `1C:4B71` CALL via gate `00:3CFD` · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4CE4` CALL via gate `00:3CFD` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C), [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F39 SendOS`](calls/4F.md#s4F39), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- `1C:4D7B` CALL via gate `00:3CFD`
- `1C:61FD` CALL via gate `00:3CFD`

<a id="p015A71"></a>
### `01:5A71` · offset `$05A71`

| Selector and name | Provenance |
|---|---|
| [`$4534 scrollUp`](calls/45.md#s4534) | Wilson |

- `01:5A6B` JR · [`$4531 moveDown`](calls/45.md#s4531)
- ◆ `01:5ABC` CALL · [`$4537 shrinkWindow`](calls/45.md#s4537)
- `01:5ADE` CALL

<a id="p015AAF"></a>
### `01:5AAF` · offset `$05AAF`

| Selector and name | Provenance |
|---|---|
| [`$4537 shrinkWindow`](calls/45.md#s4537) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p015AC3"></a>
### `01:5AC3` · offset `$05AC3`

| Selector and name | Provenance |
|---|---|
| [`$453A moveUp`](calls/45.md#s453A) | Wilson |

- `00:3D15` FARCALL
- `07:5ECD` CALL via gate `00:3D15` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `18:7CB1` CALL via gate `00:3D15`
- `1C:4CEA` CALL via gate `00:3D15` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C), [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F39 SendOS`](calls/4F.md#s4F39), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- `1C:4CED` CALL via gate `00:3D15` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C), [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F39 SendOS`](calls/4F.md#s4F39), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- `1C:61B1` CALL via gate `00:3D15`

<a id="p015AF6"></a>
### `01:5AF6` · offset `$05AF6`

| Selector and name | Provenance |
|---|---|
| [`$453D scrollDown`](calls/45.md#s453D) | Wilson |

- `01:5A59` CALL
- ◆ `01:5ACB` JP · [`$453A moveUp`](calls/45.md#s453A)
- `01:5AEE` CALL

<a id="p015B76"></a>
### `01:5B76` · offset `$05B76`

| Selector and name | Provenance |
|---|---|
| [`$4540 ClrLCDFull`](calls/45.md#s4540) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 23 sites for $4540, including Omnicalc at `15:40C8` (1×), NoteFlio.8xk at `15:79B6` (1×), PlySmlt2.8xk at `15:418B` (1×).

- `00:17E5` CALL via gate `00:3E65` · [`$42AC REGCLRCHNG`](calls/42.md#s42AC)
- `00:3E65` FARCALL
- ◆ `01:5BEE` CALL · [`$4546 ClrScrnFull`](calls/45.md#s4546)
- `19:51DE` CALL via gate `00:3E65`
- `19:5216` CALL via gate `00:3E65` · [`$5062 PrepareMenuRows`](calls/50.md#s5062)
- `19:523F` CALL via gate `00:3E65` · [`$505F RedrawMenuAtCursor`](calls/50.md#s505F)
- `19:561D` CALL via gate `00:3E65`
- `19:5915` CALL via gate `00:3E65`
- `19:593A` CALL via gate `00:3E65`
- `19:598E` CALL via gate `00:3E65`
- `19:5A56` CALL via gate `00:3E65`
- `19:5ADD` CALL via gate `00:3E65`

<a id="p015B87"></a>
### `01:5B87` · offset `$05B87`

| Selector and name | Provenance |
|---|---|
| [`$4543 ClrLCD`](calls/45.md#s4543) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 5 sites for $4543, including chihelp.8xk at `15:40A7` (1×), chihelp.8xk at `15:5A81` (1×), ctlghelp.8xk at `15:40C0` (1×).

- `00:3D21` FARCALL
- ◆ `01:5BF3` CALL · [`$4549 ClrScrn`](calls/45.md#s4549)
- `04:6830` CALL via gate `00:3D21` · [`$488E Regraph`](calls/48.md#s488E)
- `19:432C` CALL via gate `00:3D21`
- `1D:61EE` CALL via gate `00:3D21`

<a id="p015BEE"></a>
### `01:5BEE` · offset `$05BEE`

| Selector and name | Provenance |
|---|---|
| [`$4546 ClrScrnFull`](calls/45.md#s4546) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4546, including Omnicalc at `15:417C` (2×), Omnicalc at `15:420F` (1×), ctlghelp.8xk at `15:5B07` (1×).

- `00:3D2D` FARCALL
- `06:7453` CALL via gate `00:3D2D`
- `06:74E5` CALL via gate `00:3D2D`
- `06:75F9` CALL via gate `00:3D2D`
- `19:4585` CALL via gate `00:3D2D`
- `1D:5B09` CALL via gate `00:3D2D`

<a id="p015BF3"></a>
### `01:5BF3` · offset `$05BF3`

| Selector and name | Provenance |
|---|---|
| [`$4549 ClrScrn`](calls/45.md#s4549) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 4 sites for $4549, including Cramer's at `15:4106` (1×), NoteFlio.8xk at `15:40B5` (1×), conicgrz.8xk at `15:448A` (1×).

- `00:08C5` CALL via gate `00:3EA7` · [`$5008 PowerOff`](calls/50.md#s5008)
- `00:0A2B` CALL via gate `00:3EA7`
- `00:3EA7` FARCALL
- `05:58C2` CALL via gate `00:3EA7`
- `05:5B98` CALL via gate `00:3EA7` · [`$48DC DspCurTbl`](calls/48.md#s48DC)
- `05:5BC0` CALL via gate `00:3EA7` · [`$48DF DSPGRTBL`](calls/48.md#s48DF)
- `18:7B2C` CALL via gate `00:3EA7`
- `19:42A2` CALL via gate `00:3EA7`
- `19:42D6` CALL via gate `00:3EA7`
- `19:45B6` CALL via gate `00:3EA7`
- `19:6A60` CALL via gate `00:3EA7` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6E0D` CALL via gate `00:3EA7`
- `19:6FCD` CALL via gate `00:3EA7` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:70AB` CALL via gate `00:3EA7` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `1B:7084` CALL via gate `00:3EA7`
- `1C:4B69` CALL via gate `00:3EA7` · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4CD3` CALL via gate `00:3EA7` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4D38` CALL via gate `00:3EA7`
- `1C:572A` CALL via gate `00:3EA7` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5739` CALL via gate `00:3EA7` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:58E5` CALL via gate `00:3EA7` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5B51` CALL via gate `00:3EA7` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5BF8` CALL via gate `00:3EA7`
- `1C:5FD1` CALL via gate `00:3EA7`
- `1D:6369` CALL via gate `00:3EA7`

<a id="p015BFB"></a>
### `01:5BFB` · offset `$05BFB`

| Selector and name | Provenance |
|---|---|
| [`$454C ClrTxtShd`](calls/45.md#s454C) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $454C, including guescoef019.8xk at `15:40A1` (1×).

- ◆ `01:5BFA` fallthrough · [`$4546 ClrScrnFull`](calls/45.md#s4546), [`$4549 ClrScrn`](calls/45.md#s4549)

<a id="p015C09"></a>
### `01:5C09` · offset `$05C09`

| Selector and name | Provenance |
|---|---|
| [`$454F ClrWindow`](calls/45.md#s454F) | WikiTI, Wilson |

- `00:3D39` FARCALL
- `05:488C` CALL via gate `00:3D39`
- `05:61E6` CALL via gate `00:3D39`
- `06:6AC9` CALL via gate `00:3D39`
- `18:77AC` CALL via gate `00:3D39`
- `18:79E7` CALL via gate `00:3D39`
- `18:7F29` CALL via gate `00:3D39`
- `19:4376` CALL via gate `00:3D39`
- `1C:451B` CALL via gate `00:3D39` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4791` CALL via gate `00:3D39` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:605A` CALL via gate `00:3D39`

<a id="p015C51"></a>
### `01:5C51` · offset `$05C51`

| Selector and name | Provenance |
|---|---|
| [`$4552 EraseEOL`](calls/45.md#s4552) | TI, TI SDK, Wilson |

- `00:3D3F` FARCALL
- ◆ `01:56AE` CALL · [`$4504 PutC`](calls/45.md#s4504)
- ◆ `01:596C` CALL · [`$4522 WPutSEOL`](calls/45.md#s4522)
- ◆ `01:5991` CALL · [`$4525 wdispEOL`](calls/45.md#s4525)
- ◆ `01:5C8D` CALL · [`$4555 EraseEOW`](calls/45.md#s4555)
- ◆ `01:62E8` CALL · [`$45A6 DispEOL`](calls/45.md#s45A6)
- ◆ `01:6349` CALL · [`$45A9 fdispEOL`](calls/45.md#s45A9)
- `03:43D9` CALL via gate `00:3D3F` · [`$4747 GetK`](calls/47.md#s4747)
- `03:49D2` CALL via gate `00:3D3F` · [`$4762 fDel`](calls/47.md#s4762)
- `04:4FE8` CALL via gate `00:3D3F`
- `05:465F` CALL via gate `00:3D3F`
- `05:46BB` CALL via gate `00:3D3F`
- `05:51F2` CALL via gate `00:3D3F`
- `05:5510` CALL via gate `00:3D3F`
- `05:5516` CALL via gate `00:3D3F`
- `05:5BE2` CALL via gate `00:3D3F` · [`$48DF DSPGRTBL`](calls/48.md#s48DF)
- `05:61F5` CALL via gate `00:3D3F`
- `05:63A6` CALL via gate `00:3D3F` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:6407` CALL via gate `00:3D3F` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:6BF2` CALL via gate `00:3D3F`
- `05:6EEB` CALL via gate `00:3D3F` · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- `05:70D1` CALL via gate `00:3D3F` · [`$48F7 dispListNameY`](calls/48.md#s48F7)
- `06:7221` CALL via gate `00:3D3F` · [`$49D5 DispForward`](calls/49.md#s49D5)
- `07:59E3` CALL via gate `00:3D3F`
- `07:5A66` CALL via gate `00:3D3F` · [`$50C2 RestorePromptDisplayState`](calls/50.md#s50C2)
- `07:5B36` CALL via gate `00:3D3F`
- `07:5E2B` CALL via gate `00:3D3F`
- `07:5F96` CALL via gate `00:3D3F`
- `07:7702` CALL via gate `00:3D3F`
- `07:7780` CALL via gate `00:3D3F`
- `19:5252` CALL via gate `00:3D3F` · [`$505F RedrawMenuAtCursor`](calls/50.md#s505F), [`$5062 PrepareMenuRows`](calls/50.md#s5062)
- `19:54C2` CALL via gate `00:3D3F`
- `19:54CE` CALL via gate `00:3D3F`
- `19:5F30` CALL via gate `00:3D3F` · [`$45F4 RstrSomeFlags`](calls/45.md#s45F4)
- `19:6869` CALL via gate `00:3D3F` · [`$45FD dispListName`](calls/45.md#s45FD)
- `1A:7AED` CALL via gate `00:3D3F` · [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC)
- `1A:7B67` CALL via gate `00:3D3F` · [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC)
- `1A:7B91` CALL via gate `00:3D3F` · [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC)
- `1A:7E34` CALL via gate `00:3D3F` · [`$4BAF ANOVA_SPEC`](calls/4B.md#s4BAF)
- `1B:527E` CALL via gate `00:3D3F`
- `1B:5362` CALL via gate `00:3D3F`
- `1C:56C1` CALL via gate `00:3D3F` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1D:75D7` CALL via gate `00:3D3F`

<a id="p015C80"></a>
### `01:5C80` · offset `$05C80`

| Selector and name | Provenance |
|---|---|
| [`$4555 EraseEOW`](calls/45.md#s4555) | WikiTI, Wilson |

- `00:3D4B` FARCALL
- `03:441B` CALL via gate `00:3D4B`
- `06:47C4` CALL via gate `00:3D4B` · [`$4957 DispEOW`](calls/49.md#s4957)
- `06:6229` CALL via gate `00:3D4B`
- `06:7175` CALL via gate `00:3D4B` · [`$49CC DISPYEOS`](calls/49.md#s49CC)
- `06:71E3` CALL via gate `00:3D4B` · [`$49CF dispNumEOS`](calls/49.md#s49CF)
- `07:5FBD` CALL via gate `00:3D4B`
- `18:79F3` CALL via gate `00:3D4B`
- `18:7A30` CALL via gate `00:3D4B`
- `18:7F16` CALL via gate `00:3D4B` · [`$4E5E ReadProgramString`](calls/4E.md#s4E5E), [`$4E61 ReadProgramExpression`](calls/4E.md#s4E61)
- `19:4382` CALL via gate `00:3D4B`
- `19:605E` CALL via gate `00:3D4B` · [`$45DF MenCatRet`](calls/45.md#s45DF)
- `19:6C4A` CALL via gate `00:3D4B`
- `1B:5225` CALL via gate `00:3D4B`
- `1C:6268` CALL via gate `00:3D4B`

<a id="p015C9F"></a>
### `01:5C9F` · offset `$05C9F`

| Selector and name | Provenance |
|---|---|
| [`$4558 HomeUp`](calls/45.md#s4558) | WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4558, including Cramer's at `15:4103` (1×).

- `00:3D51` FARCALL
- ◆ `01:5C09` CALL · [`$454F ClrWindow`](calls/45.md#s454F)
- `06:6DF4` CALL via gate `00:3D51`
- `07:60B9` CALL via gate `00:3D51` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `18:7777` CALL via gate `00:3D51`
- `18:7BAB` CALL via gate `00:3D51`
- `18:7D3B` CALL via gate `00:3D51`
- `19:432F` CALL via gate `00:3D51`
- `19:43CA` CALL via gate `00:3D51`
- `19:45CF` CALL via gate `00:3D51`
- `1B:520A` CALL via gate `00:3D51`
- `1B:7087` CALL via gate `00:3D51`
- `1C:47A4` CALL via gate `00:3D51` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4B6C` CALL via gate `00:3D51` · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4CD6` CALL via gate `00:3D51` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4D3B` CALL via gate `00:3D51`
- `1C:5705` CALL via gate `00:3D51` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5714` CALL via gate `00:3D51` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5760` CALL via gate `00:3D51`
- `1C:58E2` CALL via gate `00:3D51` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:592A` CALL via gate `00:3D51` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:624B` CALL via gate `00:3D51`
- `1C:62CC` CALL via gate `00:3D51`
- `1D:5B0C` CALL via gate `00:3D51`
- `1D:7179` CALL via gate `00:3D51`
- `1D:7218` CALL via gate `00:3D51`
- `1D:7242` CALL via gate `00:3D51`
- `1D:726F` CALL via gate `00:3D51`

<a id="p015CAA"></a>
### `01:5CAA` · offset `$05CAA`

| Selector and name | Provenance |
|---|---|
| [`$455B getcurloc`](calls/45.md#s455B) | Wilson |

- `00:3D57` FARCALL
- ◆ `01:5605` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- ◆ `01:605D` CALL · [`$457F rstrCurRow`](calls/45.md#s457F)
- ◆ `01:6074` CALL · [`$4582 rstrUnderMenu`](calls/45.md#s4582)
- `03:4A15` CALL via gate `00:3D57`
- `05:7AB7` CALL via gate `00:3D57` · [`$45C7 showCursor`](calls/45.md#s45C7)
- `06:6266` CALL via gate `00:3D57`

<a id="p015CC0"></a>
### `01:5CC0` · offset `$05CC0`

| Selector and name | Provenance |
|---|---|
| [`$4C42 VPutMapRec`](calls/4C.md#s4C42) | WikiTI |

**[Application callers](applications.md#sitelist)** 1 site for $4C42, including learnchk.8xk at `14:5DAC` (1×).

- `00:3D5D` FARCALL
- `05:7AAD` CALL via gate `00:3D5D` · [`$45C7 showCursor`](calls/45.md#s45C7)
- `1B:5BC3` CALL via gate `00:3D5D`
- `1B:650A` CALL via gate `00:3D5D`
- `1B:6D24` CALL via gate `00:3D5D`

<a id="p015CE2"></a>
### `01:5CE2` · offset `$05CE2`

| Selector and name | Provenance |
|---|---|
| [`$4CB1 LoadPattern`](calls/4C.md#s4CB1) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4CB1, including easydata.8xk at `12:41F5` (23×), studycrd.8xk at `15:478B` (16×), timespan.8xk at `15:467E` (35×).

- `00:3D63` FARCALL
- ◆ `01:5D16` CALL · [`$455E VPutMap`](calls/45.md#s455E)
- `06:4562` CALL via gate `00:3D63` · [`$4942 cursorRight`](calls/49.md#s4942)
- `1B:5C4A` CALL via gate `00:3D63`
- `1B:5C7A` CALL via gate `00:3D63` · [`$4CCC RenderEditorTail`](calls/4C.md#s4CCC)
- `1B:5DD4` CALL via gate `00:3D63` · [`$4CB4 SStringLength`](calls/4C.md#s4CB4)
- `1B:5E3F` CALL via gate `00:3D63` · [`$4CD5 MeasureEditorToken`](calls/4C.md#s4CD5), [`$4CF9 DrawEditorTokenBackward`](calls/4C.md#s4CF9)
- `1B:6020` CALL via gate `00:3D63` · [`$4D0B RedrawAfterInsert`](calls/4D.md#s4D0B)
- `1B:6079` CALL via gate `00:3D63` · [`$4D11 HandleEditorCharacter`](calls/4D.md#s4D11)

<a id="p015D0E"></a>
### `01:5D0E` · offset `$05D0E`

| Selector and name | Provenance |
|---|---|
| [`$455E VPutMap`](calls/45.md#s455E) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 17 sites for $455E, including Symbolic at `15:422F` (177×), Omnicalc at `15:470A` (238×), Omnicalc at `15:4555` (2×).

- `00:3D69` FARCALL
- ◆ `01:5EA5` CALL · [`$4561 VPutS`](calls/45.md#s4561)
- ◆ `01:5EB5` CALL · [`$4564 VPutSN`](calls/45.md#s4564)
- `01:5F00` CALL · [`$4567 vputsnG`](calls/45.md#s4567)
- ◆ `01:5F21` CALL · [`$4567 vputsnG`](calls/45.md#s4567)
- ◆ `01:5F45` CALL · [`$456A vputsnT`](calls/45.md#s456A)
- ◆ `01:5F50` CALL · [`$456A vputsnT`](calls/45.md#s456A)
- `03:6812` CALL via gate `00:3D69` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- `03:681C` CALL via gate `00:3D69` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- `03:683F` CALL via gate `00:3D69` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- `03:6861` CALL via gate `00:3D69` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- `04:7690` CALL via gate `00:3D69` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7695` CALL via gate `00:3D69` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:76BA` CALL via gate `00:3D69` · [`$4816 COORDISP`](calls/48.md#s4816), [`$489D PutXY`](calls/48.md#s489D)
- `04:76BF` CALL via gate `00:3D69` · [`$4816 COORDISP`](calls/48.md#s4816), [`$489D PutXY`](calls/48.md#s489D)
- `04:77B1` CALL via gate `00:3D69`
- `04:77E9` CALL via gate `00:3D69` · [`$4BF1 TAN_EQU_DISP`](calls/4B.md#s4BF1)
- `04:780F` CALL via gate `00:3D69` · [`$4BF1 TAN_EQU_DISP`](calls/4B.md#s4BF1)
- `04:7895` CALL via gate `00:3D69` · [`$48A0 PUTEQUNO`](calls/48.md#s48A0)
- `04:79B7` CALL via gate `00:3D69` · [`$4BF7 DispOP1A`](calls/4B.md#s4BF7)
- `04:7A2F` CALL via gate `00:3D69`
- `05:45A4` CALL via gate `00:3D69` · [`$48CD dspmattable`](calls/48.md#s48CD)
- `05:45C3` CALL via gate `00:3D69` · [`$48CD dspmattable`](calls/48.md#s48CD)
- `05:4751` CALL via gate `00:3D69`
- `05:47F2` CALL via gate `00:3D69`
- `05:51B3` CALL via gate `00:3D69`
- `05:5219` CALL via gate `00:3D69`
- `05:521D` CALL via gate `00:3D69`
- `05:54FA` CALL via gate `00:3D69`
- `05:5505` CALL via gate `00:3D69`
- `05:55A0` CALL via gate `00:3D69`
- `05:64A1` CALL via gate `00:3D69`
- `05:67CD` CALL via gate `00:3D69` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:6804` CALL via gate `00:3D69`
- `05:6BA2` CALL via gate `00:3D69`
- `05:6BA9` CALL via gate `00:3D69` · [`$48F1 VPUTBLANK`](calls/48.md#s48F1)
- `05:6FEF` CALL via gate `00:3D69` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:752C` CALL via gate `00:3D69`
- `05:76C4` CALL via gate `00:3D69`
- `05:7A06` CALL via gate `00:3D69` · [`$45C1 hideCursor`](calls/45.md#s45C1)
- `06:5FFA` CALL via gate `00:3D69` · [`$49BD DisplstName`](calls/49.md#s49BD)
- `1B:5B6F` CALL via gate `00:3D69` · [`$4CCF BlankToEditorEdge`](calls/4C.md#s4CCF)
- `1B:5C89` CALL via gate `00:3D69` · [`$4CCC RenderEditorTail`](calls/4C.md#s4CCC)
- `1B:5D62` CALL via gate `00:3D69` · [`$4CF6 InitializeEditorWithMode`](calls/4C.md#s4CF6)
- `1B:5E62` CALL via gate `00:3D69` · [`$4CD5 MeasureEditorToken`](calls/4C.md#s4CD5), [`$4CF9 DrawEditorTokenBackward`](calls/4C.md#s4CF9)
- `1B:6092` CALL via gate `00:3D69` · [`$4D11 HandleEditorCharacter`](calls/4D.md#s4D11)
- `1D:5D07` CALL via gate `00:3D69`
- `1D:5D17` CALL via gate `00:3D69`
- `1D:6282` CALL via gate `00:3D69`
- `1D:628C` CALL via gate `00:3D69`
- `1D:62BC` CALL via gate `00:3D69`
- `1D:62C2` CALL via gate `00:3D69`

<a id="p015E9C"></a>
### `01:5E9C` · offset `$05E9C`

| Selector and name | Provenance |
|---|---|
| [`$4561 VPutS`](calls/45.md#s4561) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 20 sites for $4561, including Graph3 at `15:452F` (5×), NoteFlio.8xk at `15:7CAE` (1×), PlySmlt2.8xk at `15:4FC9` (4×).

- `00:3D6F` FARCALL
- ◆ `01:641F` JP
- `05:474C` CALL via gate `00:3D6F`
- `05:53CA` CALL via gate `00:3D6F`
- `05:54F0` CALL via gate `00:3D6F`
- `05:667B` CALL via gate `00:3D6F`
- `05:6810` CALL via gate `00:3D6F`
- `06:601C` CALL via gate `00:3D6F` · [`$49C0 dispSLstNameHL`](calls/49.md#s49C0)
- `06:6030` CALL via gate `00:3D6F` · [`$49C0 dispSLstNameHL`](calls/49.md#s49C0)
- `06:6CB3` CALL via gate `00:3D6F`
- `07:7398` CALL via gate `00:3D6F`
- `1D:59D7` CALL via gate `00:3D6F`
- `1D:621B` CALL via gate `00:3D6F`
- `1D:62E7` CALL via gate `00:3D6F`
- `1D:7126` CALL via gate `00:3D6F`

<a id="p015EAF"></a>
### `01:5EAF` · offset `$05EAF`

| Selector and name | Provenance |
|---|---|
| [`$4564 VPutSN`](calls/45.md#s4564) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4564, including cabrijr200.8xk at `14:41A9` (2×).

- `00:3D75` FARCALL
- `05:6671` CALL via gate `00:3D75`
- `1B:589C` CALL via gate `00:3D75`
- `1B:6C90` CALL via gate `00:3D75`

<a id="p015EC1"></a>
### `01:5EC1` · offset `$05EC1`

| Selector and name | Provenance |
|---|---|
| [`$4567 vputsnG`](calls/45.md#s4567) | Wilson |

- `00:3D7B` FARCALL
- `04:47B4` CALL via gate `00:3D7B`
- `04:77DB` CALL via gate `00:3D7B`

<a id="p015F2E"></a>
### `01:5F2E` · offset `$05F2E`

| Selector and name | Provenance |
|---|---|
| [`$456A vputsnT`](calls/45.md#s456A) | Wilson |

- ◆ `01:5F55` DJNZ

<a id="p015F59"></a>
### `01:5F59` · offset `$05F59`

| Selector and name | Provenance |
|---|---|
| [`$456D RunIndicOn`](calls/45.md#s456D) | TI, TI SDK, WikiTI, Wilson |

- `00:0436` CALL via gate `00:3F49` · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:17E8` CALL via gate `00:3F49` · [`$42AC REGCLRCHNG`](calls/42.md#s42AC)
- `00:3F49` FARCALL
- ◆ `01:5B28` CALL · [`$453D scrollDown`](calls/45.md#s453D)
- `04:678C` CALL via gate `00:3F49` · [`$488E Regraph`](calls/48.md#s488E)
- `19:5E08` CALL via gate `00:3F49`
- `1B:6185` CALL via gate `00:3F49` · [`$4D1D ScrollEditorUpOrDown`](calls/4D.md#s4D1D)
- `1C:71A4` CALL via gate `00:3F49`
- `1D:6A8F` CALL via gate `00:3F49`

<a id="p015F72"></a>
### `01:5F72` · offset `$05F72`

| Selector and name | Provenance |
|---|---|
| [`$4570 RunIndicOff`](calls/45.md#s4570) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 12 sites for $4570, including Graph3 at `15:44BE` (1×), NoteFlio.8xk at `15:40A9` (1×), PlySmlt2.8xk at `15:4090` (1×).

- `00:03CF` CALL via gate `00:3F25` · [`$401E Mon`](calls/40.md#s401E)
- `00:17FD` CALL via gate `00:3F25` · [`$42AC REGCLRCHNG`](calls/42.md#s42AC)
- `00:3F25` FARCALL
- ◆ `01:5AFC` CALL · [`$453D scrollDown`](calls/45.md#s453D)
- `1B:517B` CALL via gate `00:3F25` · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B)
- `1B:614A` CALL via gate `00:3F25` · [`$4D1D ScrollEditorUpOrDown`](calls/4D.md#s4D1D)
- `1B:7189` CALL via gate `00:3F25` · [`$4D56 InitializeMouseState`](calls/4D.md#s4D56)
- `1D:6302` CALL via gate `00:3F25`

<a id="p015FA8"></a>
### `01:5FA8` · offset `$05FA8`

| Selector and name | Provenance |
|---|---|
| [`$4573 saveCmdShadow`](calls/45.md#s4573) | Wilson |

- `00:3D87` FARCALL
- `06:7559` CALL via gate `00:3D87`
- `18:7A59` CALL via gate `00:3D87`
- `1B:708A` CALL via gate `00:3D87`

<a id="p015FBD"></a>
### `01:5FBD` · offset `$05FBD`

| Selector and name | Provenance |
|---|---|
| [`$4576 saveShadow`](calls/45.md#s4576) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4576, including Cramer's at `15:41E0` (1×).

- `00:3D8D` FARJUMP
- `00:3D93` FARCALL
- ◆ `01:5FA8` CALL · [`$4573 saveCmdShadow`](calls/45.md#s4573)
- `03:4B7C` JP via gate `00:3D8D` · [`$477A numPPutAway`](calls/47.md#s477A)
- `04:5CCC` CALL via gate `00:3D93` · [`$4BC7 GRPPutAway`](calls/4B.md#s4BC7)
- `04:5CD3` CALL via gate `00:3D93` · [`$4BC7 GRPPutAway`](calls/4B.md#s4BC7)
- `06:6F19` JP via gate `00:3D8D`
- `06:7481` CALL via gate `00:3D93` · [`$49E7 SaveScreen`](calls/49.md#s49E7)
- `07:5DA8` CALL via gate `00:3D93` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `18:7F4A` CALL via gate `00:3D93` · [`$4F45 Disp`](calls/4F.md#s4F45)
- `19:4FF7` CALL via gate `00:3D93` · [`$45CD PullDownChk`](calls/45.md#s45CD), [`$45DC LoadMenuNumL`](calls/45.md#s45DC)
- `1B:5A40` CALL via gate `00:3D93` · [`$4CC3 SaveEditorDisplay`](calls/4C.md#s4CC3), [`$4CE7 SaveEditorDisplay`](calls/4C.md#s4CE7)
- `1C:630C` CALL via gate `00:3D93` · [`$507D SaveLinkDisplayState`](calls/50.md#s507D)
- `1C:7253` CALL via gate `00:3D93`
- `1C:7F33` CALL via gate `00:3D93`

<a id="p015FF2"></a>
### `01:5FF2` · offset `$05FF2`

| Selector and name | Provenance |
|---|---|
| [`$4579 rstrShadow`](calls/45.md#s4579) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4579, including Cramer's at `15:41E4` (1×).

- `00:3D99` FARJUMP
- `00:3D9F` FARCALL
- `03:4C83` JP via gate `00:3D99` · [`$477D numRedisp`](calls/47.md#s477D)
- `06:74B2` CALL via gate `00:3D9F` · [`$49EA RETSCREEN`](calls/49.md#s49EA)
- `18:7757` CALL via gate `00:3D9F`
- `18:7D5E` CALL via gate `00:3D9F`
- `18:7F4D` CALL via gate `00:3D9F` · [`$4F45 Disp`](calls/4F.md#s4F45)
- `19:59C3` CALL via gate `00:3D9F`
- `19:5A01` CALL via gate `00:3D9F`
- `19:5A28` CALL via gate `00:3D9F`
- `19:5B58` CALL via gate `00:3D9F`
- `19:5BB8` CALL via gate `00:3D9F`
- `19:60BD` CALL via gate `00:3D9F`
- `19:7267` CALL via gate `00:3D9F`
- `1C:62E4` CALL via gate `00:3D9F`
- `1C:71F5` CALL via gate `00:3D9F`
- `1C:7261` CALL via gate `00:3D9F`
- `1C:7F3F` CALL via gate `00:3D9F`

<a id="p016031"></a>
### `01:6031` · offset `$06031`

| Selector and name | Provenance |
|---|---|
| [`$4D6B RestoreTextState`](calls/4D.md#s4D6B) | Research |

- `01:602E` fallthrough · [`$4579 rstrShadow`](calls/45.md#s4579), [`$457F rstrCurRow`](calls/45.md#s457F)
- ◆ `01:6053` JR · [`$457C rstrpartial`](calls/45.md#s457C)

<a id="p016048"></a>
### `01:6048` · offset `$06048`

| Selector and name | Provenance |
|---|---|
| [`$457C rstrpartial`](calls/45.md#s457C) | Wilson |

- `00:0B7A` CALL via gate `00:3F0D`
- `00:3F0D` FARCALL
- `06:74DC` CALL via gate `00:3F0D` · [`$49ED RetScreenErr`](calls/49.md#s49ED)
- `19:5029` CALL via gate `00:3F0D` · [`$45CD PullDownChk`](calls/45.md#s45CD), [`$45DC LoadMenuNumL`](calls/45.md#s45DC), [`$45DF MenCatRet`](calls/45.md#s45DF)
- `19:51E7` CALL via gate `00:3F0D`
- `19:5299` CALL via gate `00:3F0D` · [`$505F RedrawMenuAtCursor`](calls/50.md#s505F), [`$5062 PrepareMenuRows`](calls/50.md#s5062)
- `19:5906` CALL via gate `00:3F0D`
- `19:591E` CALL via gate `00:3F0D`
- `19:5A49` CALL via gate `00:3F0D`
- `19:5B12` CALL via gate `00:3F0D`
- `19:5B8D` CALL via gate `00:3F0D`

<a id="p016055"></a>
### `01:6055` · offset `$06055`

| Selector and name | Provenance |
|---|---|
| [`$457F rstrCurRow`](calls/45.md#s457F) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p016064"></a>
### `01:6064` · offset `$06064`

| Selector and name | Provenance |
|---|---|
| [`$4582 rstrUnderMenu`](calls/45.md#s4582) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p016087"></a>
### `01:6087` · offset `$06087`

| Selector and name | Provenance |
|---|---|
| [`$4585 rstrbotrow`](calls/45.md#s4585) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p016096"></a>
### `01:6096` · offset `$06096`

| Selector and name | Provenance |
|---|---|
| [`$4588 saveTR`](calls/45.md#s4588) | Wilson |

- `00:3DBD` FARCALL
- `06:4BBC` CALL via gate `00:3DBD` · [`$4972 GetKey`](calls/49.md#s4972)
- `06:4CC8` CALL via gate `00:3DBD`

<a id="p0160D3"></a>
### `01:60D3` · offset `$060D3`

| Selector and name | Provenance |
|---|---|
| [`$458B restoreTR`](calls/45.md#s458B) | Wilson |

- `00:3DC3` FARCALL
- `06:4B6C` CALL via gate `00:3DC3` · [`$4972 GetKey`](calls/49.md#s4972)
- `06:4C12` CALL via gate `00:3DC3` · [`$4972 GetKey`](calls/49.md#s4972)
- `06:4C5C` CALL via gate `00:3DC3` · [`$4972 GetKey`](calls/49.md#s4972)
- `06:4CA5` CALL via gate `00:3DC3` · [`$4975 canIndic`](calls/49.md#s4975)
- `06:4CB8` CALL via gate `00:3DC3`
- `18:7F82` CALL via gate `00:3DC3` · [`$4E64 WaitAfterResult`](calls/4E.md#s4E64)
- `19:4F9F` CALL via gate `00:3DC3` · [`$45CD PullDownChk`](calls/45.md#s45CD)
- `19:58A2` CALL via gate `00:3DC3`
- `19:611F` CALL via gate `00:3DC3` · [`$45FA SaveOScreen`](calls/45.md#s45FA)
- `1C:5B76` CALL via gate `00:3DC3`

<a id="p01610D"></a>
### `01:610D` · offset `$0610D`

| Selector and name | Provenance |
|---|---|
| [`$458E GetKeyPress`](calls/45.md#s458E) | Wilson |

- `00:3DC9` FARCALL
- `07:44D0` CALL via gate `00:3DC9` · [`$4A0B TokToKey`](calls/4A.md#s4A0B)

<a id="p016113"></a>
### `01:6113` · offset `$06113`

| Selector and name | Provenance |
|---|---|
| [`$4591 GetTokLen`](calls/45.md#s4591) | TI, TI SDK, Wilson |

- `00:3DCF` FARCALL
- `03:4876` CALL via gate `00:3DCF` · [`$475C CommonKeys`](calls/47.md#s475C)
- `03:48AA` CALL via gate `00:3DCF` · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:48DB` CALL via gate `00:3DCF` · [`$4759 CallCommon`](calls/47.md#s4759)
- `04:47AB` CALL via gate `00:3DCF`
- `04:77D2` CALL via gate `00:3DCF`
- `05:666C` CALL via gate `00:3DCF`
- `05:6FFE` CALL via gate `00:3DCF` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `06:72EF` CALL via gate `00:3DCF` · [`$49DB stringwidth`](calls/49.md#s49DB)
- `18:7EBE` CALL via gate `00:3DCF`

<a id="p016118"></a>
### `01:6118` · offset `$06118`

| Selector and name | Provenance |
|---|---|
| [`$4594 Get_Tok_Strng`](calls/45.md#s4594) | TI, TI SDK, WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p016130"></a>
### `01:6130` · offset `$06130`

| Selector and name | Provenance |
|---|---|
| [`$4597 GETTOKSTRING`](calls/45.md#s4597) | Wilson |

- `00:3DDB` FARCALL
- ◆ `01:5825` CALL · [`$4519 putbuf1`](calls/45.md#s4519)
- ◆ `01:610D` CALL · [`$458E GetKeyPress`](calls/45.md#s458E)
- ◆ `01:6113` CALL · [`$4591 GetTokLen`](calls/45.md#s4591)
- ◆ `01:611C` CALL · [`$4594 Get_Tok_Strng`](calls/45.md#s4594)
- ◆ `01:61DA` CALL · [`$4CAE SGetTokString`](calls/4C.md#s4CAE)
- ◆ `01:61FC` CALL · [`$459A PUTBPATBUF2`](calls/45.md#s459A), [`$45A0 putbPAT`](calls/45.md#s45A0)
- ◆ `01:628B` CALL · [`$45A3 putcCheckScrolL`](calls/45.md#s45A3)
- ◆ `01:62CD` CALL · [`$45A6 DispEOL`](calls/45.md#s45A6)
- ◆ `01:630D` CALL · [`$45A9 fdispEOL`](calls/45.md#s45A9)
- ◆ `01:63BB` CALL · [`$45B2 SETVARNAME`](calls/45.md#s45B2)
- ◆ `01:63F2` CALL · [`$45B8 finishoutput`](calls/45.md#s45B8)
- ◆ `01:6691` CALL · [`$45CA KeyToString`](calls/45.md#s45CA)
- `05:6BD8` CALL via gate `00:3DDB`
- `06:47ED` CALL via gate `00:3DDB` · [`$4960 PutTokString`](calls/49.md#s4960)
- `06:720D` CALL via gate `00:3DDB` · [`$49D5 DispForward`](calls/49.md#s49D5)
- `06:72AB` CALL via gate `00:3DDB` · [`$49D8 DispYPrompt2`](calls/49.md#s49D8)
- `07:76FC` CALL via gate `00:3DDB`
- `18:7CFE` CALL via gate `00:3DDB`

<a id="p0161DA"></a>
### `01:61DA` · offset `$061DA`

| Selector and name | Provenance |
|---|---|
| [`$4CAE SGetTokString`](calls/4C.md#s4CAE) | Wilson |

- `00:3DE1` FARCALL
- `06:455D` CALL via gate `00:3DE1` · [`$4942 cursorRight`](calls/49.md#s4942)
- `1B:5C05` CALL via gate `00:3DE1`
- `1B:5C3D` CALL via gate `00:3DE1`
- `1B:5C44` CALL via gate `00:3DE1`
- `1B:5C6D` CALL via gate `00:3DE1` · [`$4CCC RenderEditorTail`](calls/4C.md#s4CCC)
- `1B:5DA2` CALL via gate `00:3DE1` · [`$4CF6 InitializeEditorWithMode`](calls/4C.md#s4CF6)
- `1B:5DF1` CALL via gate `00:3DE1` · [`$4CD5 MeasureEditorToken`](calls/4C.md#s4CD5), [`$4CF9 DrawEditorTokenBackward`](calls/4C.md#s4CF9)
- `1B:6005` CALL via gate `00:3DE1` · [`$4D08 RenderSmallTokenString`](calls/4D.md#s4D08)
- `1B:6017` CALL via gate `00:3DE1` · [`$4D0B RedrawAfterInsert`](calls/4D.md#s4D0B)
- `1B:6034` CALL via gate `00:3DE1` · [`$4D0B RedrawAfterInsert`](calls/4D.md#s4D0B)

<a id="p0161E9"></a>
### `01:61E9` · offset `$061E9`

| Selector and name | Provenance |
|---|---|
| [`$459A PUTBPATBUF2`](calls/45.md#s459A) | Wilson |

- `00:3DE7` FARCALL
- `06:4720` CALL via gate `00:3DE7` · [`$4951 FDISPBOL1`](calls/49.md#s4951), [`$4954 FDISPBOL`](calls/49.md#s4954)

<a id="p0161F1"></a>
### `01:61F1` · offset `$061F1`

| Selector and name | Provenance |
|---|---|
| [`$459D PUTBPATBUF`](calls/45.md#s459D) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0161F4"></a>
### `01:61F4` · offset `$061F4`

| Selector and name | Provenance |
|---|---|
| [`$45A0 putbPAT`](calls/45.md#s45A0) | Wilson |

- `00:3DF3` FARCALL
- `01:61F1` fallthrough · [`$459D PUTBPATBUF`](calls/45.md#s459D)
- `06:452E` CALL via gate `00:3DF3` · [`$493F CursorLeft`](calls/49.md#s493F)
- `06:47D5` CALL via gate `00:3DF3` · [`$495A DispHead`](calls/49.md#s495A)

<a id="p016286"></a>
### `01:6286` · offset `$06286`

| Selector and name | Provenance |
|---|---|
| [`$45A3 putcCheckScrolL`](calls/45.md#s45A3) | Wilson |

- `00:3DF9` FARCALL
- `06:46C4` CALL via gate `00:3DF9` · [`$494E InsDisp`](calls/49.md#s494E)

<a id="p0162BF"></a>
### `01:62BF` · offset `$062BF`

| Selector and name | Provenance |
|---|---|
| [`$45A6 DispEOL`](calls/45.md#s45A6) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0162F0"></a>
### `01:62F0` · offset `$062F0`

| Selector and name | Provenance |
|---|---|
| [`$45A9 fdispEOL`](calls/45.md#s45A9) | Wilson |

- `00:3E05` FARCALL
- `01:5850` CALL · [`$4519 putbuf1`](calls/45.md#s4519)
- ◆ `01:5864` CALL · [`$4519 putbuf1`](calls/45.md#s4519)
- `03:4621` CALL via gate `00:3E05` · [`$474D dispVarVal`](calls/47.md#s474D)
- `03:4642` CALL via gate `00:3E05`
- `03:4854` CALL via gate `00:3E05` · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:488B` CALL via gate `00:3E05` · [`$4759 CallCommon`](calls/47.md#s4759), [`$475C CommonKeys`](calls/47.md#s475C)
- `03:493F` CALL via gate `00:3E05` · [`$475F Leftmore`](calls/47.md#s475F)
- `03:4A87` CALL via gate `00:3E05` · [`$4780 numError02`](calls/47.md#s4780)
- `03:4B6F` CALL via gate `00:3E05`
- `03:4CB9` CALL via gate `00:3E05` · [`$4780 numError02`](calls/47.md#s4780)
- `1B:55AE` CALL via gate `00:3E05`

<a id="p016354"></a>
### `01:6354` · offset `$06354`

| Selector and name | Provenance |
|---|---|
| [`$4CED ClearRow`](calls/4C.md#s4CED) | TI, TI SDK, WikiTI, Wilson |

- `01:5A0D` CALL · [`$452E NewLine`](calls/45.md#s452E)
- ◆ `01:5A7F` CALL · [`$4534 scrollUp`](calls/45.md#s4534)
- ◆ `01:5B24` CALL · [`$453D scrollDown`](calls/45.md#s453D)
- ◆ `01:5BAE` CALL · [`$4540 ClrLCDFull`](calls/45.md#s4540), [`$4543 ClrLCD`](calls/45.md#s4543)
- ◆ `01:5C1B` CALL · [`$454F ClrWindow`](calls/45.md#s454F)

<a id="p016376"></a>
### `01:6376` · offset `$06376`

| Selector and name | Provenance |
|---|---|
| [`$45AC MAKEROWCMD`](calls/45.md#s45AC) | Wilson |

- ◆ `01:5621` CALL · [`$4501 PutMap`](calls/45.md#s4501)
- `01:5B14` CALL · [`$453D scrollDown`](calls/45.md#s453D)
- ◆ `01:5C10` CALL · [`$454F ClrWindow`](calls/45.md#s454F)
- ◆ `01:5C17` CALL · [`$454F ClrWindow`](calls/45.md#s454F)

<a id="p01637C"></a>
### `01:637C` · offset `$0637C`

| Selector and name | Provenance |
|---|---|
| [`$45AF TOTOSTRP`](calls/45.md#s45AF) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p016390"></a>
### `01:6390` · offset `$06390`

| Selector and name | Provenance |
|---|---|
| [`$45B2 SETVARNAME`](calls/45.md#s45B2) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0163D0"></a>
### `01:63D0` · offset `$063D0`

| Selector and name | Provenance |
|---|---|
| [`$45B5 DispDone`](calls/45.md#s45B5) | TI, TI SDK, WikiTI, Wilson |

- `00:3E1D` FARCALL
- `06:517A` CALL via gate `00:3E1D` · [`$497E FormDisp`](calls/49.md#s497E)
- `18:7959` CALL via gate `00:3E1D`
- `19:709D` CALL via gate `00:3E1D` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `1C:4CE7` CALL via gate `00:3E1D` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C), [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F39 SendOS`](calls/4F.md#s4F39), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)

<a id="p0163E8"></a>
### `01:63E8` · offset `$063E8`

| Selector and name | Provenance |
|---|---|
| [`$45B8 finishoutput`](calls/45.md#s45B8) | Wilson |

- `00:3E23` FARCALL
- ◆ `01:6404` JR
- `03:4E54` CALL via gate `00:3E23` · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)

<a id="p01663C"></a>
### `01:663C` · offset `$0663C`

| Selector and name | Provenance |
|---|---|
| [`$5002 JForceGraphNoKey`](calls/50.md#s5002) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p01663E"></a>
### `01:663E` · offset `$0663E`

| Selector and name | Provenance |
|---|---|
| [`$5005 JForceGraphKey`](calls/50.md#s5005) | TI, TI SDK, Wilson |

- ◆ `01:663C` fallthrough · [`$5002 JForceGraphNoKey`](calls/50.md#s5002)

<a id="p016666"></a>
### `01:6666` · offset `$06666`

| Selector and name | Provenance |
|---|---|
| [`$45CA KeyToString`](calls/45.md#s45CA) | TI, TI SDK, Wilson |

- `00:3BE3` FARCALL
- `07:5F90` CALL via gate `00:3BE3`
- `19:54A4` CALL via gate `00:3BE3`

<a id="p024000"></a>
### `02:4000` · offset `$08000`

| Selector and name | Provenance |
|---|---|
| [`$4606 AdrMRow`](calls/46.md#s4606) | TI, TI SDK, Wilson |

- `02:4155` CALL
- `02:415E` CALL

<a id="p024002"></a>
### `02:4002` · offset `$08002`

| Selector and name | Provenance |
|---|---|
| [`$4609 AdrMEle`](calls/46.md#s4609) | TI, TI SDK, Wilson |

- `00:3B89` FARCALL
- ◆ `02:4000` fallthrough · [`$4606 AdrMRow`](calls/46.md#s4606)
- ◆ `02:4044` CALL · [`$4615 GetMToOP1`](calls/46.md#s4615)
- ◆ `02:4051` CALL
- ◆ `02:406C` CALL · [`$461E PutToMat`](calls/46.md#s461E)
- `02:4231` CALL
- `02:423F` CALL
- `06:54D4` CALL via gate `00:3B89` · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `07:4E0E` CALL via gate `00:3B89` · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- `07:4E6D` CALL via gate `00:3B89` · [`$4A26 RedimMat`](calls/4A.md#s4A26)
- `18:6CE6` CALL via gate `00:3B89`
- `18:6D49` CALL via gate `00:3B89`
- `1C:5595` CALL via gate `00:3B89` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p02402C"></a>
### `02:402C` · offset `$0802C`

| Selector and name | Provenance |
|---|---|
| [`$460C GETMATOP1A`](calls/46.md#s460C) | Wilson |

- `02:418A` CALL
- `02:41A5` CALL

<a id="p02403C"></a>
### `02:403C` · offset `$0803C`

| Selector and name | Provenance |
|---|---|
| [`$460F GETM1TOOP1`](calls/46.md#s460F) | Wilson |

- `00:3B95` FARCALL
- ◆ `02:4091` CALL · [`$4621 MAT_EL_DIV`](calls/46.md#s4621)
- `02:40C9` CALL
- `02:4128` CALL
- ◆ `02:41C9` CALL
- ◆ `02:41E0` CALL
- `02:41ED` CALL
- `02:42AA` CALL
- `02:43F2` CALL
- `02:442F` CALL
- `02:445F` CALL
- `02:447E` CALL
- ◆ `02:4492` CALL · [`$4624 CMATFUN`](calls/46.md#s4624)
- ◆ `02:4615` CALL
- ◆ `02:46B2` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- `02:54C7` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:571A` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `1A:67F3` CALL via gate `00:3B95`
- `1A:689A` CALL via gate `00:3B95`
- `1A:718A` CALL via gate `00:3B95`

<a id="p024040"></a>
### `02:4040` · offset `$08040`

| Selector and name | Provenance |
|---|---|
| [`$4612 GETM1TOP1A`](calls/46.md#s4612) | Wilson |

- `00:3B9B` FARCALL
- ◆ `02:403C` fallthrough · [`$460F GETM1TOOP1`](calls/46.md#s460F)
- `02:427E` CALL
- `02:44F9` CALL
- ◆ `02:4727` CALL
- ◆ `02:4733` CALL
- ◆ `02:4741` CALL
- `02:4766` CALL
- `1A:6766` CALL via gate `00:3B9B`
- `1A:67A3` CALL via gate `00:3B9B`
- `1A:67D2` CALL via gate `00:3B9B`
- `1A:67FD` CALL via gate `00:3B9B`
- `1A:6840` CALL via gate `00:3B9B`
- `1A:6861` CALL via gate `00:3B9B`
- `1A:686C` CALL via gate `00:3B9B`
- `1A:6878` CALL via gate `00:3B9B`
- `1A:6A8E` CALL via gate `00:3B9B`
- `1A:6A9D` CALL via gate `00:3B9B`
- `1A:6ABF` CALL via gate `00:3B9B`
- `1A:6D5D` CALL via gate `00:3B9B`
- `1A:6D66` CALL via gate `00:3B9B`
- `1A:6D6F` CALL via gate `00:3B9B`
- `1A:6D78` CALL via gate `00:3B9B`
- `1A:6D8B` CALL via gate `00:3B9B`
- `1A:6DA0` CALL via gate `00:3B9B`
- `1A:6DAF` CALL via gate `00:3B9B`
- `1A:6DBE` CALL via gate `00:3B9B`
- `1A:6DCD` CALL via gate `00:3B9B`
- `1A:6DD9` CALL via gate `00:3B9B`
- `1A:6DE8` CALL via gate `00:3B9B`
- `1A:6DFB` CALL via gate `00:3B9B`
- `1A:6E0E` CALL via gate `00:3B9B`
- `1A:70AB` CALL via gate `00:3B9B`
- `1A:70B4` CALL via gate `00:3B9B`
- `1A:70C1` CALL via gate `00:3B9B`
- `1A:70D4` CALL via gate `00:3B9B`

<a id="p024044"></a>
### `02:4044` · offset `$08044`

| Selector and name | Provenance |
|---|---|
| [`$4615 GetMToOP1`](calls/46.md#s4615) | TI, TI SDK, Wilson |

- `00:3BA1` FARCALL
- ◆ `02:4030` JR · [`$460C GETMATOP1A`](calls/46.md#s460C)
- `02:403A` JR
- ◆ `02:4040` fallthrough · [`$4612 GETM1TOP1A`](calls/46.md#s4612)
- ◆ `02:46BC` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- `02:54D6` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `05:479F` CALL via gate `00:3BA1`
- `18:6C8D` CALL via gate `00:3BA1`
- `1A:6693` CALL via gate `00:3BA1`
- `1A:6716` CALL via gate `00:3BA1`
- `1A:6730` CALL via gate `00:3BA1`
- `1A:673D` CALL via gate `00:3BA1`

<a id="p02405E"></a>
### `02:405E` · offset `$0805E`

| Selector and name | Provenance |
|---|---|
| [`$4618 PUTTOM1A`](calls/46.md#s4618) | Wilson |

- `00:3BA7` FARCALL
- `02:469F` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:46C7` CALL · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- ◆ `02:4749` CALL
- `1A:67DA` CALL via gate `00:3BA7`
- `1A:67EB` CALL via gate `00:3BA7`
- `1A:6803` CALL via gate `00:3BA7`
- `1A:684A` CALL via gate `00:3BA7`
- `1A:687D` CALL via gate `00:3BA7`

<a id="p024068"></a>
### `02:4068` · offset `$08068`

| Selector and name | Provenance |
|---|---|
| [`$461B PUTTOMA1`](calls/46.md#s461B) | Wilson |

- ◆ `02:407B` CALL
- `02:4130` CALL
- `02:41AA` CALL
- `02:476B` CALL

<a id="p02406C"></a>
### `02:406C` · offset `$0806C`

| Selector and name | Provenance |
|---|---|
| [`$461E PutToMat`](calls/46.md#s461E) | TI, TI SDK, Wilson |

- `00:3BB3` FARCALL
- ◆ `02:4062` JR · [`$4618 PUTTOM1A`](calls/46.md#s4618)
- ◆ `02:4068` fallthrough · [`$461B PUTTOMA1`](calls/46.md#s461B)
- `1A:664B` CALL via gate `00:3BB3`
- `1A:6657` CALL via gate `00:3BB3`
- `1A:666A` CALL via gate `00:3BB3`
- `1A:6749` CALL via gate `00:3BB3`
- `1A:675A` CALL via gate `00:3BB3`

<a id="p024090"></a>
### `02:4090` · offset `$08090`

| Selector and name | Provenance |
|---|---|
| [`$4621 MAT_EL_DIV`](calls/46.md#s4621) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p02448F"></a>
### `02:448F` · offset `$0848F`

| Selector and name | Provenance |
|---|---|
| [`$4624 CMATFUN`](calls/46.md#s4624) | Wilson |

- `02:448D` JR
- `02:5B91` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p024639"></a>
### `02:4639` · offset `$08639`

| Selector and name | Provenance |
|---|---|
| [`$4627 ROWECH_POLY`](calls/46.md#s4627) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p02464F"></a>
### `02:464F` · offset `$0864F`

| Selector and name | Provenance |
|---|---|
| [`$462A ROWECHELON`](calls/46.md#s462A) | Wilson |

- `02:5EE0` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p024785"></a>
### `02:4785` · offset `$08785`

| Selector and name | Provenance |
|---|---|
| [`$462D AdrLEle`](calls/46.md#s462D) | TI, TI SDK, Wilson |

- `00:3B0B` FARCALL
- ◆ `02:47A2` CALL · [`$4636 GetLToOP1`](calls/46.md#s4636)
- ◆ `02:47B5` CALL · [`$463C GETL1TOP2A`](calls/46.md#s463C)
- `02:47CD` CALL
- ◆ `02:47DC` CALL · [`$4645 PutToL`](calls/46.md#s4645)
- `02:6843` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:7BCA` CALL
- `07:4F9A` CALL via gate `00:3B0B` · [`$4A2C InsertList`](calls/4A.md#s4A2C)
- `07:4FCB` CALL via gate `00:3B0B` · [`$4A2F DelListEl`](calls/4A.md#s4A2F)
- `18:6D33` CALL via gate `00:3B0B`
- `1A:45E1` CALL via gate `00:3B0B`
- `1C:5565` CALL via gate `00:3B0B` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:6CED` CALL via gate `00:3B0B`
- `1D:5699` CALL via gate `00:3B0B`

<a id="p02479B"></a>
### `02:479B` · offset `$0879B`

| Selector and name | Provenance |
|---|---|
| [`$4630 GETL1TOOP1`](calls/46.md#s4630) | Wilson |

- `00:3B11` FARCALL
- ◆ `02:4972` CALL · [`$4651 LSUM`](calls/46.md#s4651)
- `02:52FE` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:57AD` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:6031` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `1A:6594` CALL via gate `00:3B11`
- `1A:6604` CALL via gate `00:3B11`
- `1A:6F03` CALL via gate `00:3B11`

<a id="p02479E"></a>
### `02:479E` · offset `$0879E`

| Selector and name | Provenance |
|---|---|
| [`$4633 GETL1TOP1A`](calls/46.md#s4633) | Wilson |

- `00:192B` CALL via gate `00:3E8F` · [`$42E2 GET_X_INDIRECT`](calls/42.md#s42E2)
- `00:3E8F` FARCALL
- ◆ `02:479B` fallthrough · [`$4630 GETL1TOOP1`](calls/46.md#s4630)
- ◆ `02:4904` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- ◆ `02:4923` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- ◆ `02:495B` JP · [`$464B LLOW`](calls/46.md#s464B), [`$464E LHIGH`](calls/46.md#s464E)
- ◆ `02:4990` CALL · [`$4654 CUMSUM`](calls/46.md#s4654)
- ◆ `02:49A8` CALL · [`$4654 CUMSUM`](calls/46.md#s4654)
- `02:49E6` CALL
- `02:4A0C` CALL
- `02:4A16` CALL
- `03:6A6D` CALL via gate `00:3E8F` · [`$47CB HEAP_SORT`](calls/47.md#s47CB)
- `1A:6952` CALL via gate `00:3E8F`
- `1A:6996` CALL via gate `00:3E8F`
- `1A:6B94` CALL via gate `00:3E8F`
- `1A:6F6A` CALL via gate `00:3E8F`
- `1A:6F79` CALL via gate `00:3E8F`
- `1A:6FAD` CALL via gate `00:3E8F`
- `1A:6FB5` CALL via gate `00:3E8F`
- `1A:7010` CALL via gate `00:3E8F`
- `1A:7038` CALL via gate `00:3E8F`

<a id="p0247A2"></a>
### `02:47A2` · offset `$087A2`

| Selector and name | Provenance |
|---|---|
| [`$4636 GetLToOP1`](calls/46.md#s4636) | TI, TI SDK, Wilson |

- `00:3B17` FARCALL
- ◆ `02:4799` JR
- ◆ `02:479E` fallthrough · [`$4633 GETL1TOP1A`](calls/46.md#s4633)
- ◆ `02:47C4` JR · [`$463F GETL2TOP1A`](calls/46.md#s463F)
- `02:5793` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:66F7` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:678A` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `03:61E3` CALL via gate `00:3B17` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6203` CALL via gate `00:3B17` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6341` CALL via gate `00:3B17` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:634A` CALL via gate `00:3B17` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:679B` CALL via gate `00:3B17` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:67A6` CALL via gate `00:3B17` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:6AEC` CALL via gate `00:3B17`
- `05:565A` CALL via gate `00:3B17`
- `05:619E` CALL via gate `00:3B17`
- `18:65C4` CALL via gate `00:3B17` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6786` CALL via gate `00:3B17` · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)
- `18:6C9C` CALL via gate `00:3B17`
- `1A:6EC3` CALL via gate `00:3B17`
- `1A:7313` CALL via gate `00:3B17`
- `1A:7328` CALL via gate `00:3B17`

<a id="p0247AE"></a>
### `02:47AE` · offset `$087AE`

| Selector and name | Provenance |
|---|---|
| [`$4639 GETL1TOOP2`](calls/46.md#s4639) | Wilson |

- `00:3B1D` FARCALL
- `1A:7479` CALL via gate `00:3B1D` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)

<a id="p0247B1"></a>
### `02:47B1` · offset `$087B1`

| Selector and name | Provenance |
|---|---|
| [`$463C GETL1TOP2A`](calls/46.md#s463C) | Wilson |

- `00:3B23` FARCALL
- ◆ `02:47AE` fallthrough · [`$4639 GETL1TOOP2`](calls/46.md#s4639)
- `03:6A62` CALL via gate `00:3B23` · [`$47CB HEAP_SORT`](calls/47.md#s47CB)
- `03:6A86` CALL via gate `00:3B23` · [`$47CB HEAP_SORT`](calls/47.md#s47CB)
- `1A:6C79` CALL via gate `00:3B23`

<a id="p0247C0"></a>
### `02:47C0` · offset `$087C0`

| Selector and name | Provenance |
|---|---|
| [`$463F GETL2TOP1A`](calls/46.md#s463F) | Wilson |

- `00:3B2F` FARCALL
- `1A:65D3` CALL via gate `00:3B2F`
- `1A:65FB` CALL via gate `00:3B2F`
- `1A:6C26` CALL via gate `00:3B2F`
- `1A:705E` CALL via gate `00:3B2F`

<a id="p0247D8"></a>
### `02:47D8` · offset `$087D8`

| Selector and name | Provenance |
|---|---|
| [`$4642 PUTTOLA1`](calls/46.md#s4642) | Wilson |

- ◆ `02:4995` CALL · [`$4654 CUMSUM`](calls/46.md#s4654)
- `02:49B5` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:49F6` CALL
- `02:4A1F` CALL
- `02:536B` CALL
- `02:5E56` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5E60` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0247DC"></a>
### `02:47DC` · offset `$087DC`

| Selector and name | Provenance |
|---|---|
| [`$4645 PutToL`](calls/46.md#s4645) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $4645, including datamin1.8xk at `15:530A` (1×), datamin2.8xk at `15:530A` (1×).

- `00:3B3B` FARCALL
- ◆ `02:47D8` fallthrough · [`$4642 PUTTOLA1`](calls/46.md#s4642)
- `02:6107` CALL
- `02:68AC` CALL
- `18:6C1C` CALL via gate `00:3B3B` · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `1A:733B` CALL via gate `00:3B3B`
- `1A:774E` CALL via gate `00:3B3B`

<a id="p0248F8"></a>
### `02:48F8` · offset `$088F8`

| Selector and name | Provenance |
|---|---|
| [`$4648 MAXMINLST`](calls/46.md#s4648) | Wilson |

- ◆ `02:4958` CALL · [`$464B LLOW`](calls/46.md#s464B), [`$464E LHIGH`](calls/46.md#s464E)

<a id="p024950"></a>
### `02:4950` · offset `$08950`

| Selector and name | Provenance |
|---|---|
| [`$464B LLOW`](calls/46.md#s464B) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p02495E"></a>
### `02:495E` · offset `$0895E`

| Selector and name | Provenance |
|---|---|
| [`$464E LHIGH`](calls/46.md#s464E) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p024969"></a>
### `02:4969` · offset `$08969`

| Selector and name | Provenance |
|---|---|
| [`$4651 LSUM`](calls/46.md#s4651) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p02498C"></a>
### `02:498C` · offset `$0898C`

| Selector and name | Provenance |
|---|---|
| [`$4654 CUMSUM`](calls/46.md#s4654) | Wilson |

- `02:5EFE` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p024B39"></a>
### `02:4B39` · offset `$08B39`

| Selector and name | Provenance |
|---|---|
| [`$4657 ToFrac`](calls/46.md#s4657) | TI, TI SDK, Wilson |

- `00:3AC9` FARCALL
- `02:5CC7` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `03:5D9D` CALL via gate `00:3AC9` · [`$479E XRootY`](calls/47.md#s479E), [`$47A1 YToX`](calls/47.md#s47A1)
- `06:55E1` CALL via gate `00:3AC9` · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)

<a id="p024CDB"></a>
### `02:4CDB` · offset `$08CDB`

| Selector and name | Provenance |
|---|---|
| [`$465A SEQSET`](calls/46.md#s465A) | Wilson |

- `02:67F3` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)

<a id="p024D13"></a>
### `02:4D13` · offset `$08D13`

| Selector and name | Provenance |
|---|---|
| [`$465D SEQSOLVE`](calls/46.md#s465D) | Wilson |

- `02:686E` CALL · [`$4741 CPYO1TOES15`](calls/47.md#s4741)

<a id="p024EB6"></a>
### `02:4EB6` · offset `$08EB6`

| Selector and name | Provenance |
|---|---|
| [`$4660 CMP_NUM_INIT`](calls/46.md#s4660) | Wilson |

- `00:3AE7` FARCALL
- `02:4CD1` CALL
- `02:4D42` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4E37` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4E46` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4E55` CALL · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:6635` CALL
- `03:4462` CALL via gate `00:3AE7` · [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `03:462F` CALL via gate `00:3AE7`
- `06:5D89` CALL via gate `00:3AE7` · [`$49A8 MinToEdit`](calls/49.md#s49A8)
- `18:6566` CALL via gate `00:3AE7` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:6680` CALL via gate `00:3AE7` · [`$4AE3 RclVarSym`](calls/4A.md#s4AE3)

<a id="p024F82"></a>
### `02:4F82` · offset `$08F82`

| Selector and name | Provenance |
|---|---|
| [`$40F3 PToR`](calls/40.md#s40F3) | TI, TI SDK |

No incoming transfer resolved in the static ROM walk.


<a id="p024FA0"></a>
### `02:4FA0` · offset `$08FA0`

| Selector and name | Provenance |
|---|---|
| [`$40F6 RToP`](calls/40.md#s40F6) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p025028"></a>
### `02:5028` · offset `$09028`

| Selector and name | Provenance |
|---|---|
| [`$4663 BinOPExec`](calls/46.md#s4663) | TI, TI SDK, Wilson |

- `00:39B5` FARCALL
- `18:69E5` CALL via gate `00:39B5`

<a id="p025030"></a>
### `02:5030` · offset `$09030`

| Selector and name | Provenance |
|---|---|
| [`$507A BinaryOperandDispatch`](calls/50.md#s507A) | Research |

- ◆ `02:4977` CALL · [`$4651 LSUM`](calls/46.md#s4651)
- ◆ `02:49AD` CALL · [`$4654 CUMSUM`](calls/46.md#s4654)
- `02:4A1B` CALL
- ◆ `02:502E` fallthrough · [`$4663 BinOPExec`](calls/46.md#s4663)
- `02:5312` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:544F` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p02577C"></a>
### `02:577C` · offset `$0977C`

| Selector and name | Provenance |
|---|---|
| [`$4666 EXMEAN1`](calls/46.md#s4666) | Wilson |

- `00:39BB` FARCALL
- `02:5815` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5EB4` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `1A:6529` CALL via gate `00:39BB`
- `1A:693D` CALL via gate `00:39BB`
- `1A:7451` CALL via gate `00:39BB` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)

<a id="p02593E"></a>
### `02:593E` · offset `$0993E`

| Selector and name | Provenance |
|---|---|
| [`$4669 SET2MVLPTRS`](calls/46.md#s4669) | Wilson |

- `00:39C1` FARCALL
- `02:54BD` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:54F7` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:55ED` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5606` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5688` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5775` CALL
- `02:61D0` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:63D4` CALL
- `02:64EA` CALL
- `1A:635A` CALL via gate `00:39C1` · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)

<a id="p025985"></a>
### `02:5985` · offset `$09985`

| Selector and name | Provenance |
|---|---|
| [`$466C SETMAT1`](calls/46.md#s466C) | Wilson |

- `00:39C7` FARCALL
- `02:50B4` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:53E7` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:55D3` CALL
- `02:5630` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5647` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5965` CALL
- `02:5C56` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5CA4` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5E44` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F47` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5FBE` CALL
- `02:6073` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:60A7` CALL · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:629C` CALL · [`$4675 ThreeExec`](calls/46.md#s4675)
- `1A:6436` CALL via gate `00:39C7` · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)

<a id="p0259AF"></a>
### `02:59AF` · offset `$099AF`

| Selector and name | Provenance |
|---|---|
| [`$466F CREATETLIST`](calls/46.md#s466F) | Wilson |

- `02:52EF` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5413` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:55F8` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:59C7` CALL
- `02:5E4B` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5F50` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0259D8"></a>
### `02:59D8` · offset `$099D8`

| Selector and name | Provenance |
|---|---|
| [`$4672 UnOPExec`](calls/46.md#s4672) | TI, TI SDK, Wilson |

- `00:39D3` FARCALL
- `18:69E0` CALL via gate `00:39D3`

<a id="p0259E0"></a>
### `02:59E0` · offset `$099E0`

| Selector and name | Provenance |
|---|---|
| [`$5077 UnaryOperandDispatch`](calls/50.md#s5077) | Research |

- `02:5305` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:59DD` fallthrough · [`$4672 UnOPExec`](calls/46.md#s4672)

<a id="p025FD9"></a>
### `02:5FD9` · offset `$09FD9`

| Selector and name | Provenance |
|---|---|
| [`$4675 ThreeExec`](calls/46.md#s4675) | TI, TI SDK, Wilson |

- ◆ `02:69C7` CALL · [`$4FFC EvaluateNumericalDerivative`](calls/4F.md#s4FFC)

<a id="p026333"></a>
### `02:6333` · offset `$0A333`

| Selector and name | Provenance |
|---|---|
| [`$4678 RESTOREERRNO`](calls/46.md#s4678) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p02639C"></a>
### `02:639C` · offset `$0A39C`

| Selector and name | Provenance |
|---|---|
| [`$467B FourExec`](calls/46.md#s467B) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0264C6"></a>
### `02:64C6` · offset `$0A4C6`

| Selector and name | Provenance |
|---|---|
| [`$467E FiveExec`](calls/46.md#s467E) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p026542"></a>
### `02:6542` · offset `$0A542`

| Selector and name | Provenance |
|---|---|
| [`$4102 Angle`](calls/41.md#s4102) | TI, TI SDK, Wilson |

- `02:5D07` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026561"></a>
### `02:6561` · offset `$0A561`

| Selector and name | Provenance |
|---|---|
| [`$409F RndGuard`](calls/40.md#s409F) | TI, TI SDK, WikiTI, Wilson |

- `00:3E59` FARCALL
- `02:44C4` CALL
- `02:54CA` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:54D9` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5D88` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `04:432E` CALL via gate `00:3E59` · [`$47E9 ProcessSlot`](calls/47.md#s47E9)
- `04:440A` CALL via gate `00:3E59` · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:5916` CALL via gate `00:3E59`
- `04:5DAA` CALL via gate `00:3E59`
- `04:5DBC` CALL via gate `00:3E59`
- `04:5FEC` CALL via gate `00:3E59` · [`$485B ZmFit`](calls/48.md#s485B)
- `04:5FF8` CALL via gate `00:3E59` · [`$485B ZmFit`](calls/48.md#s485B)
- `04:6004` CALL via gate `00:3E59` · [`$485B ZmFit`](calls/48.md#s485B)
- `04:6010` CALL via gate `00:3E59` · [`$485B ZmFit`](calls/48.md#s485B)
- `04:7271` CALL via gate `00:3E59` · [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2)
- `04:7521` CALL via gate `00:3E59`
- `04:7530` CALL via gate `00:3E59`
- `04:755B` CALL via gate `00:3E59`
- `04:7EA8` CALL via gate `00:3E59` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7ED6` CALL via gate `00:3E59` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `05:5CAA` CALL via gate `00:3E59`
- `05:6E17` CALL via gate `00:3E59`
- `18:620F` CALL via gate `00:3E59` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:622A` CALL via gate `00:3E59` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:62DB` CALL via gate `00:3E59` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `18:62EA` CALL via gate `00:3E59` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `19:4139` CALL via gate `00:3E59` · [`$4B85 Factorial`](calls/4B.md#s4B85)

<a id="p02657B"></a>
### `02:657B` · offset `$0A57B`

| Selector and name | Provenance |
|---|---|
| [`$40A2 RnFx`](calls/40.md#s40A2) | TI, TI SDK, WikiTI, Wilson |

- `00:39F1` FARCALL
- `04:79A5` CALL via gate `00:39F1` · [`$4BF7 DispOP1A`](calls/4B.md#s4BF7)
- `04:7C37` CALL via gate `00:39F1` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7C43` CALL via gate `00:39F1` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7C5E` CALL via gate `00:39F1` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7C79` CALL via gate `00:39F1` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `1A:742A` CALL via gate `00:39F1`

<a id="p026590"></a>
### `02:6590` · offset `$0A590`

| Selector and name | Provenance |
|---|---|
| [`$4741 CPYO1TOES15`](calls/47.md#s4741) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0269C1"></a>
### `02:69C1` · offset `$0A9C1`

| Selector and name | Provenance |
|---|---|
| [`$4FFC EvaluateNumericalDerivative`](calls/4F.md#s4FFC) | Research |

- ◆ `02:69B1` JR
- ◆ `02:69B9` JR

<a id="p0269D1"></a>
### `02:69D1` · offset `$0A9D1`

| Selector and name | Provenance |
|---|---|
| [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF) | Research |

- `00:38EF` FARCALL
- `04:4B4C` CALL via gate `00:38EF` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:7CF7` CALL via gate `00:38EF` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)

<a id="p026A40"></a>
### `02:6A40` · offset `$0AA40`

| Selector and name | Provenance |
|---|---|
| [`$4E85 CSub`](calls/4E.md#s4E85) | TI, TI SDK |

- `02:54B1` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:56CA` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)

<a id="p026A43"></a>
### `02:6A43` · offset `$0AA43`

| Selector and name | Provenance |
|---|---|
| [`$4E88 CAdd`](calls/4E.md#s4E88) | TI, TI SDK |

- `02:56C7` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6A40` fallthrough · [`$4E85 CSub`](calls/4E.md#s4E85)

<a id="p026A52"></a>
### `02:6A52` · offset `$0AA52`

| Selector and name | Provenance |
|---|---|
| [`$4E8B CSquare`](calls/4E.md#s4E8B) | TI, TI SDK |

- `02:5B55` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026A55"></a>
### `02:6A55` · offset `$0AA55`

| Selector and name | Provenance |
|---|---|
| [`$4E8E CMult`](calls/4E.md#s4E8E) | TI, TI SDK |

- `02:5743` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6A52` fallthrough · [`$4E8B CSquare`](calls/4E.md#s4E8B)
- ◆ `02:6C26` CALL · [`$4EB2 CYtoX`](calls/4E.md#s4EB2)

<a id="p026A8E"></a>
### `02:6A8E` · offset `$0AA8E`

| Selector and name | Provenance |
|---|---|
| [`$4E91 CRecip`](calls/4E.md#s4E91) | TI, TI SDK |

- `02:5AD7` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6BEB` CALL · [`$4EAC CXrootY`](calls/4E.md#s4EAC)

<a id="p026A9B"></a>
### `02:6A9B` · offset `$0AA9B`

| Selector and name | Provenance |
|---|---|
| [`$4E94 CDiv`](calls/4E.md#s4E94) | TI, TI SDK |

- `02:5746` JP · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6A98` fallthrough · [`$4E91 CRecip`](calls/4E.md#s4E91)

<a id="p026AEF"></a>
### `02:6AEF` · offset `$0AAEF`

| Selector and name | Provenance |
|---|---|
| [`$4E97 CAbs`](calls/4E.md#s4E97) | TI, TI SDK |

- `02:53B5` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:53BE` CALL · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5C1F` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6B32` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:6B78` CALL · [`$4EA0 CLN`](calls/4E.md#s4EA0)
- ◆ `02:6B95` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)

<a id="p026B19"></a>
### `02:6B19` · offset `$0AB19`

| Selector and name | Provenance |
|---|---|
| [`$4E9A SquaredMagnitude`](calls/4E.md#s4E9A) | Research |

- `02:490A` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- `02:4929` CALL · [`$4648 MAXMINLST`](calls/46.md#s4648)
- ◆ `02:6AF3` CALL · [`$4E97 CAbs`](calls/4E.md#s4E97)

<a id="p026B2C"></a>
### `02:6B2C` · offset `$0AB2C`

| Selector and name | Provenance |
|---|---|
| [`$4E9D CSqRoot`](calls/4E.md#s4E9D) | TI, TI SDK |

- `02:5B47` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026B72"></a>
### `02:6B72` · offset `$0AB72`

| Selector and name | Provenance |
|---|---|
| [`$4EA0 CLN`](calls/4E.md#s4EA0) | TI, TI SDK |

- `02:5A22` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6C23` CALL · [`$4EB2 CYtoX`](calls/4E.md#s4EB2)
- `02:6DAA` JP

<a id="p026B8F"></a>
### `02:6B8F` · offset `$0AB8F`

| Selector and name | Provenance |
|---|---|
| [`$4EA3 CLog`](calls/4E.md#s4EA3) | TI, TI SDK |

- `02:59FC` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6DC4` CALL · [`$40AB LnX`](calls/40.md#s40AB), [`$40AE LogX`](calls/40.md#s40AE)

<a id="p026BB0"></a>
### `02:6BB0` · offset `$0ABB0`

| Selector and name | Provenance |
|---|---|
| [`$4EA6 CTenX`](calls/4E.md#s4EA6) | TI, TI SDK |

- `02:5A0F` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026BC5"></a>
### `02:6BC5` · offset `$0ABC5`

| Selector and name | Provenance |
|---|---|
| [`$4EA9 CEtoX`](calls/4E.md#s4EA9) | TI, TI SDK |

- `02:5A35` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:6BC2` fallthrough · [`$4EA6 CTenX`](calls/4E.md#s4EA6)
- ◆ `02:6C29` JR · [`$4EB2 CYtoX`](calls/4E.md#s4EB2)

<a id="p026BE3"></a>
### `02:6BE3` · offset `$0ABE3`

| Selector and name | Provenance |
|---|---|
| [`$4EAC CXrootY`](calls/4E.md#s4EAC) | TI, TI SDK |

- `02:5E2F` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026BF0"></a>
### `02:6BF0` · offset `$0ABF0`

| Selector and name | Provenance |
|---|---|
| [`$4EAF ComplexPowerContinuation`](calls/4E.md#s4EAF) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p026C04"></a>
### `02:6C04` · offset `$0AC04`

| Selector and name | Provenance |
|---|---|
| [`$4EB2 CYtoX`](calls/4E.md#s4EB2) | TI, TI SDK |

- `02:5E02` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6BEE` JR · [`$4EAC CXrootY`](calls/4E.md#s4EAC)
- `02:6C01` fallthrough · [`$4EAF ComplexPowerContinuation`](calls/4E.md#s4EAF)

<a id="p026C37"></a>
### `02:6C37` · offset `$0AC37`

| Selector and name | Provenance |
|---|---|
| [`$4EB5 Conj`](calls/4E.md#s4EB5) | TI, TI SDK |

- `02:5BE6` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026C3C"></a>
### `02:6C3C` · offset `$0AC3C`

| Selector and name | Provenance |
|---|---|
| [`$4EB8 CMltByReal`](calls/4E.md#s4EB8) | TI, TI SDK |

No incoming transfer resolved in the static ROM walk.


<a id="p026C54"></a>
### `02:6C54` · offset `$0AC54`

| Selector and name | Provenance |
|---|---|
| [`$4EBB CDivByReal`](calls/4E.md#s4EBB) | TI, TI SDK |

- ◆ `02:6AEA` CALL · [`$4E94 CDiv`](calls/4E.md#s4E94)

<a id="p026C65"></a>
### `02:6C65` · offset `$0AC65`

| Selector and name | Provenance |
|---|---|
| [`$4EBE CTrunc`](calls/4E.md#s4EBE) | TI, TI SDK |

- `02:5BA4` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026C77"></a>
### `02:6C77` · offset `$0AC77`

| Selector and name | Provenance |
|---|---|
| [`$4EC1 CFrac`](calls/4E.md#s4EC1) | TI, TI SDK |

- `02:5BB5` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026C85"></a>
### `02:6C85` · offset `$0AC85`

| Selector and name | Provenance |
|---|---|
| [`$4EC4 CIntgr`](calls/4E.md#s4EC4) | TI, TI SDK |

- `02:5BC6` JP · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p026CD3"></a>
### `02:6CD3` · offset `$0ACD3`

| Selector and name | Provenance |
|---|---|
| [`$409C SqRoot`](calls/40.md#s409C) | TI, TI SDK, WikiTI, Wilson |

- `00:3A27` FARCALL
- ◆ `02:4FB6` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- `02:50F7` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `02:6AF6` CALL · [`$4E97 CAbs`](calls/4E.md#s4E97)
- ◆ `02:6B40` CALL · [`$4E9D CSqRoot`](calls/4E.md#s4E9D)
- ◆ `02:783C` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)
- `03:6F63` CALL via gate `00:3A27` · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `1A:4FFF` CALL via gate `00:3A27`
- `1A:53C8` CALL via gate `00:3A27`
- `1A:53F4` CALL via gate `00:3A27`
- `1A:6781` CALL via gate `00:3A27`
- `1A:68C9` CALL via gate `00:3A27`
- `1A:6E5C` CALL via gate `00:3A27`
- `1A:70F9` CALL via gate `00:3A27`
- `1A:74A3` CALL via gate `00:3A27` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)
- `1A:74CF` CALL via gate `00:3A27` · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)

<a id="p026D98"></a>
### `02:6D98` · offset `$0AD98`

| Selector and name | Provenance |
|---|---|
| [`$40AB LnX`](calls/40.md#s40AB) | TI, TI SDK, WikiTI, Wilson |

- `02:57B6` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- `02:57D6` CALL · [`$4666 EXMEAN1`](calls/46.md#s4666)
- ◆ `02:6B7B` CALL · [`$4EA0 CLN`](calls/4E.md#s4EA0)
- `02:77D9` CALL · [`$40EA ATanH`](calls/40.md#s40EA)
- ◆ `02:7852` CALL · [`$40ED ASinH`](calls/40.md#s40ED), [`$40F0 ACosH`](calls/40.md#s40F0)

<a id="p026DB1"></a>
### `02:6DB1` · offset `$0ADB1`

| Selector and name | Provenance |
|---|---|
| [`$40AE LogX`](calls/40.md#s40AE) | TI, TI SDK, WikiTI, Wilson |

- `00:38C5` FARCALL
- ◆ `02:6B98` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)
- `03:5E79` CALL via gate `00:38C5`
- `1A:4370` CALL via gate `00:38C5` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:438A` CALL via gate `00:38C5` · [`$4BA0 LogGamma`](calls/4B.md#s4BA0)
- `1A:43E9` CALL via gate `00:38C5`
- `1A:44BE` CALL via gate `00:38C5`
- `1A:44C7` CALL via gate `00:38C5`
- `1A:45A1` CALL via gate `00:38C5`
- `1A:45AE` CALL via gate `00:38C5`
- `1A:46A4` CALL via gate `00:38C5`
- `1A:478E` CALL via gate `00:38C5`
- `1A:47A6` CALL via gate `00:38C5`
- `1A:493C` CALL via gate `00:38C5`
- `1A:49D3` CALL via gate `00:38C5`
- `1A:4B50` CALL via gate `00:38C5`
- `1A:4B8F` CALL via gate `00:38C5`
- `1A:4BF7` CALL via gate `00:38C5`
- `1A:4C07` CALL via gate `00:38C5`

<a id="p026EF7"></a>
### `02:6EF7` · offset `$0AEF7`

| Selector and name | Provenance |
|---|---|
| [`$40B4 EToX`](calls/40.md#s40B4) | TI, TI SDK, Wilson |

- `00:3955` FARCALL
- `02:5A2D` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:6BC8` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)
- ◆ `02:7505` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- ◆ `02:751B` CALL · [`$40C6 SinHCosH`](calls/40.md#s40C6), [`$40C9 TanH`](calls/40.md#s40C9), [`$40CC CosH`](calls/40.md#s40CC), [`$40CF SinH`](calls/40.md#s40CF)
- `19:7443` CALL via gate `00:3955`
- `1A:444C` CALL via gate `00:3955`
- `1A:68AA` CALL via gate `00:3955`
- `1A:68B0` CALL via gate `00:3955`
- `1A:7165` CALL via gate `00:3955`

<a id="p026F01"></a>
### `02:6F01` · offset `$0AF01`

| Selector and name | Provenance |
|---|---|
| [`$40B7 TenX`](calls/40.md#s40B7) | TI, TI SDK, WikiTI, Wilson |

- ◆ `02:5A07` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0271D9"></a>
### `02:71D9` · offset `$0B1D9`

| Selector and name | Provenance |
|---|---|
| [`$40BA SinCosRad`](calls/40.md#s40BA) | TI, TI SDK, Wilson |

- ◆ `02:6BCE` CALL · [`$4EA9 CEtoX`](calls/4E.md#s4EA9)

<a id="p0271DD"></a>
### `02:71DD` · offset `$0B1DD`

| Selector and name | Provenance |
|---|---|
| [`$40BD Sin`](calls/40.md#s40BD) | TI, TI SDK, Wilson |

- ◆ `02:4F88` CALL · [`$40F3 PToR`](calls/40.md#s40F3)
- ◆ `02:5A4B` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- ◆ `02:69E5` CALL · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)

<a id="p0271E1"></a>
### `02:71E1` · offset `$0B1E1`

| Selector and name | Provenance |
|---|---|
| [`$40C0 Cos`](calls/40.md#s40C0) | TI, TI SDK, WikiTI |

- ◆ `02:5A63` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0271E5"></a>
### `02:71E5` · offset `$0B1E5`

| Selector and name | Provenance |
|---|---|
| [`$40C3 Tan`](calls/40.md#s40C3) | TI, TI SDK, Wilson |

- `02:5A79` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0274C1"></a>
### `02:74C1` · offset `$0B4C1`

| Selector and name | Provenance |
|---|---|
| [`$40C6 SinHCosH`](calls/40.md#s40C6) | TI, TI SDK, Wilson |

- `00:388F` FARCALL
- `19:7428` CALL via gate `00:388F`

<a id="p0274C5"></a>
### `02:74C5` · offset `$0B4C5`

| Selector and name | Provenance |
|---|---|
| [`$40C9 TanH`](calls/40.md#s40C9) | TI, TI SDK, Wilson |

- `02:5ABE` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0274C9"></a>
### `02:74C9` · offset `$0B4C9`

| Selector and name | Provenance |
|---|---|
| [`$40CC CosH`](calls/40.md#s40CC) | TI, TI SDK |

- `02:5AA8` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0274CD"></a>
### `02:74CD` · offset `$0B4CD`

| Selector and name | Provenance |
|---|---|
| [`$40CF SinH`](calls/40.md#s40CF) | TI, TI SDK, Wilson |

- `02:5A8F` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p027564"></a>
### `02:7564` · offset `$0B564`

| Selector and name | Provenance |
|---|---|
| [`$40D2 ACosRad`](calls/40.md#s40D2) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p02756A"></a>
### `02:756A` · offset `$0B56A`

| Selector and name | Provenance |
|---|---|
| [`$40D5 ATanRad`](calls/40.md#s40D5) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p02756F"></a>
### `02:756F` · offset `$0B56F`

| Selector and name | Provenance |
|---|---|
| [`$40D8 ATan2Rad`](calls/40.md#s40D8) | TI, TI SDK, WikiTI, Wilson |

- ◆ `02:6B86` CALL · [`$4EA0 CLN`](calls/4E.md#s4EA0)
- ◆ `02:6BA3` CALL · [`$4EA3 CLog`](calls/4E.md#s4EA3)
- ◆ `02:756D` fallthrough · [`$40D5 ATanRad`](calls/40.md#s40D5)

<a id="p027575"></a>
### `02:7575` · offset `$0B575`

| Selector and name | Provenance |
|---|---|
| [`$40DB ASinRad`](calls/40.md#s40DB) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p02757A"></a>
### `02:757A` · offset `$0B57A`

| Selector and name | Provenance |
|---|---|
| [`$40DE ACos`](calls/40.md#s40DE) | TI, TI SDK, Wilson |

- `02:5A6E` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p027584"></a>
### `02:7584` · offset `$0B584`

| Selector and name | Provenance |
|---|---|
| [`$40E1 ATan`](calls/40.md#s40E1) | TI, TI SDK, Wilson |

- `02:5A84` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p02758C"></a>
### `02:758C` · offset `$0B58C`

| Selector and name | Provenance |
|---|---|
| [`$40E4 ASin`](calls/40.md#s40E4) | TI, TI SDK, Wilson |

- `02:5A56` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0275E4"></a>
### `02:75E4` · offset `$0B5E4`

| Selector and name | Provenance |
|---|---|
| [`$40E7 ATan2`](calls/40.md#s40E7) | TI, TI SDK, Wilson |

- ◆ `02:4FC4` CALL · [`$40F6 RToP`](calls/40.md#s40F6)
- ◆ `02:6547` CALL · [`$4102 Angle`](calls/41.md#s4102)
- ◆ `02:7589` JP · [`$40E1 ATan`](calls/40.md#s40E1)

<a id="p0277A4"></a>
### `02:77A4` · offset `$0B7A4`

| Selector and name | Provenance |
|---|---|
| [`$40EA ATanH`](calls/40.md#s40EA) | TI, TI SDK, Wilson |

- `00:3967` FARCALL
- `02:5AC9` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `19:73E6` CALL via gate `00:3967`
- `1A:6F9B` CALL via gate `00:3967`

<a id="p0277F1"></a>
### `02:77F1` · offset `$0B7F1`

| Selector and name | Provenance |
|---|---|
| [`$40ED ASinH`](calls/40.md#s40ED) | TI, TI SDK, Wilson |

- `02:5A9D` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p0277FF"></a>
### `02:77FF` · offset `$0B7FF`

| Selector and name | Provenance |
|---|---|
| [`$40F0 ACosH`](calls/40.md#s40F0) | TI, TI SDK, Wilson |

- `02:5AB3` CALL · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p027A58"></a>
### `02:7A58` · offset `$0BA58`

| Selector and name | Provenance |
|---|---|
| [`$4B88 YONOFF`](calls/4B.md#s4B88) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p027B1C"></a>
### `02:7B1C` · offset `$0BB1C`

| Selector and name | Provenance |
|---|---|
| [`$4B8B EQSELUNSEL`](calls/4B.md#s4B8B) | Wilson |

- `00:38B9` FARCALL
- `02:7B0C` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `02:7B14` CALL · [`$4B88 YONOFF`](calls/4B.md#s4B88)
- `06:70D8` CALL via gate `00:38B9`
- `06:70E6` CALL via gate `00:38B9`
- `06:70F1` CALL via gate `00:38B9`

<a id="p034315"></a>
### `03:4315` · offset `$0C315`

| Selector and name | Provenance |
|---|---|
| [`$4744 EVALF3A`](calls/47.md#s4744) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0343C1"></a>
### `03:43C1` · offset `$0C3C1`

| Selector and name | Provenance |
|---|---|
| [`$4747 GetK`](calls/47.md#s4747) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0344F5"></a>
### `03:44F5` · offset `$0C4F5`

| Selector and name | Provenance |
|---|---|
| [`$474A setTitlE`](calls/47.md#s474A) | Wilson |

- ◆ `03:440D` CALL
- `03:4705` CALL
- `03:47D6` CALL

<a id="p034616"></a>
### `03:4616` · offset `$0C616`

| Selector and name | Provenance |
|---|---|
| [`$474D dispVarVal`](calls/47.md#s474D) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p03464A"></a>
### `03:464A` · offset `$0C64A`

| Selector and name | Provenance |
|---|---|
| [`$4750 RecallEd`](calls/47.md#s4750) | Wilson |

- ◆ `03:45E6` CALL
- `03:4629` CALL

<a id="p03465E"></a>
### `03:465E` · offset `$0C65E`

| Selector and name | Provenance |
|---|---|
| [`$4753 createNumEditBuf`](calls/47.md#s4753) | Wilson |

- `00:3781` FARCALL
- ◆ `03:4654` CALL · [`$4750 RecallEd`](calls/47.md#s4750)
- `04:4F9A` CALL via gate `00:3781` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `1B:5860` CALL via gate `00:3781`

<a id="p034671"></a>
### `03:4671` · offset `$0C671`

| Selector and name | Provenance |
|---|---|
| [`$4756 CallCommonPreserveAF`](calls/47.md#s4756) | Research |

- `00:3787` FARCALL
- `1B:515E` CALL via gate `00:3787` · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B)
- `1B:5A23` CALL via gate `00:3787` · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)

<a id="p03481D"></a>
### `03:481D` · offset `$0C81D`

| Selector and name | Provenance |
|---|---|
| [`$4759 CallCommon`](calls/47.md#s4759) | Wilson |

- ◆ `03:4672` CALL · [`$4756 CallCommonPreserveAF`](calls/47.md#s4756)
- `03:4818` JR

<a id="p034866"></a>
### `03:4866` · offset `$0C866`

| Selector and name | Provenance |
|---|---|
| [`$475C CommonKeys`](calls/47.md#s475C) | Wilson |

- `03:4863` fallthrough · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:4924` CALL · [`$4759 CallCommon`](calls/47.md#s4759)

<a id="p034933"></a>
### `03:4933` · offset `$0C933`

| Selector and name | Provenance |
|---|---|
| [`$475F Leftmore`](calls/47.md#s475F) | Wilson |

- `03:4930` fallthrough · [`$4759 CallCommon`](calls/47.md#s4759)

<a id="p0349C9"></a>
### `03:49C9` · offset `$0C9C9`

| Selector and name | Provenance |
|---|---|
| [`$4762 fDel`](calls/47.md#s4762) | Wilson |

- `03:482B` JP · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:497A` CALL · [`$4759 CallCommon`](calls/47.md#s4759)

<a id="p0349DE"></a>
### `03:49DE` · offset `$0C9DE`

| Selector and name | Provenance |
|---|---|
| [`$4765 fClear`](calls/47.md#s4765) | Wilson |

- `03:4980` JP · [`$4759 CallCommon`](calls/47.md#s4759)

<a id="p0349E1"></a>
### `03:49E1` · offset `$0C9E1`

| Selector and name | Provenance |
|---|---|
| [`$4768 finsDisp`](calls/47.md#s4768) | Wilson |

- `03:49DE` fallthrough · [`$4765 fClear`](calls/47.md#s4765)

<a id="p034A51"></a>
### `03:4A51` · offset `$0CA51`

| Selector and name | Provenance |
|---|---|
| [`$476B FinsDisp02`](calls/47.md#s476B) | Wilson |

- `03:4A3E` JR
- `03:4A4A` JR

<a id="p034A8B"></a>
### `03:4A8B` · offset `$0CA8B`

| Selector and name | Provenance |
|---|---|
| [`$476E CloseEditBufNoR`](calls/47.md#s476E) | TI, TI SDK |

- `00:37ED` FARCALL
- `03:4764` CALL
- `03:4AA1` CALL · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- ◆ `03:4AAF` CALL · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- `05:58C6` CALL via gate `00:37ED` · [`$48D6 parseEditBuf`](calls/48.md#s48D6)
- `05:59B0` CALL via gate `00:37ED`
- `1B:590B` CALL via gate `00:37ED` · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- `1B:5A5E` CALL via gate `00:37ED` · [`$4CA2 ReleaseSedit`](calls/4C.md#s4CA2)

<a id="p034A97"></a>
### `03:4A97` · offset `$0CA97`

| Selector and name | Provenance |
|---|---|
| [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD) | Research |

- `03:46C6` CALL
- `03:4727` CALL
- `03:47A4` CALL
- ◆ `03:4B85` CALL

<a id="p034AF2"></a>
### `03:4AF2` · offset `$0CAF2`

| Selector and name | Provenance |
|---|---|
| [`$4771 ReleaseBuffer`](calls/47.md#s4771) | TI, TI SDK |

- `00:37F3` FARCALL
- ◆ `03:4618` CALL · [`$474D dispVarVal`](calls/47.md#s474D)
- `03:4639` CALL
- ◆ `03:465E` CALL · [`$4753 createNumEditBuf`](calls/47.md#s4753)
- ◆ `03:4AEC` JR · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- `04:45F9` CALL via gate `00:37F3` · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `05:568D` CALL via gate `00:37F3` · [`$48D3 CloseEditBuf`](calls/48.md#s48D3)
- `05:588E` CALL via gate `00:37F3`
- `1B:51A1` CALL via gate `00:37F3` · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B)
- `1B:5A61` CALL via gate `00:37F3` · [`$4CA2 ReleaseSedit`](calls/4C.md#s4CA2)

<a id="p034AFA"></a>
### `03:4AFA` · offset `$0CAFA`

| Selector and name | Provenance |
|---|---|
| [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0) | Research |

- `03:46C9` CALL
- `03:472E` CALL
- `03:47A7` CALL

<a id="p034B1C"></a>
### `03:4B1C` · offset `$0CB1C`

| Selector and name | Provenance |
|---|---|
| [`$4774 varnameToOP1hl`](calls/47.md#s4774) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p034B4D"></a>
### `03:4B4D` · offset `$0CB4D`

| Selector and name | Provenance |
|---|---|
| [`$4777 nameToOP1`](calls/47.md#s4777) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p034B7C"></a>
### `03:4B7C` · offset `$0CB7C`

| Selector and name | Provenance |
|---|---|
| [`$477A numPPutAway`](calls/47.md#s477A) | Wilson |

- `00:3811` FARCALL

<a id="p034C83"></a>
### `03:4C83` · offset `$0CC83`

| Selector and name | Provenance |
|---|---|
| [`$477D numRedisp`](calls/47.md#s477D) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p034C95"></a>
### `03:4C95` · offset `$0CC95`

| Selector and name | Provenance |
|---|---|
| [`$4780 numError02`](calls/47.md#s4780) | Wilson |

- `00:3829` FARCALL
- `1B:5A83` CALL via gate `00:3829` · [`$4CC6 EnterSmallEditor`](calls/4C.md#s4CC6)

<a id="p034D6B"></a>
### `03:4D6B` · offset `$0CD6B`

| Selector and name | Provenance |
|---|---|
| [`$4783 Load_SFont`](calls/47.md#s4783) | TI, TI SDK, Wilson |

- `00:3C0D` FARCALL
- `01:5D0A` CALL via gate `00:3C0D` · [`$4CB1 LoadPattern`](calls/4C.md#s4CB1)

<a id="p034D99"></a>
### `03:4D99` · offset `$0CD99`

| Selector and name | Provenance |
|---|---|
| [`$4786 SFont_Len`](calls/47.md#s4786) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4786, including NoteFlio.8xk at `15:7C7C` (13×), cabrijr200.8xk at `15:6DE4` (396×), scitools.8xk at `15:5825` (25×).

- `00:3C2B` FARCALL
- `01:5ED5` CALL via gate `00:3C2B` · [`$4567 vputsnG`](calls/45.md#s4567)
- `01:5F37` CALL via gate `00:3C2B` · [`$456A vputsnT`](calls/45.md#s456A)

<a id="p034DCE"></a>
### `03:4DCE` · offset `$0CDCE`

| Selector and name | Provenance |
|---|---|
| [`$4BB2 OutputExpr`](calls/4B.md#s4BB2) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p03571C"></a>
### `03:571C` · offset `$0D71C`

| Selector and name | Provenance |
|---|---|
| [`$4FC3 InitializeWindowContext`](calls/4F.md#s4FC3) | Research |

- ◆ `03:570F` JR

<a id="p0357E3"></a>
### `03:57E3` · offset `$0D7E3`

| Selector and name | Provenance |
|---|---|
| [`$4789 InitNumVec`](calls/47.md#s4789) | Wilson |

- `03:57B2` CALL

<a id="p035991"></a>
### `03:5991` · offset `$0D991`

| Selector and name | Provenance |
|---|---|
| [`$478C SetXXOP1`](calls/47.md#s478C) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 9 sites for $478C, including datamin1.8xk at `15:5631` (1×), datamin1.8xk at `15:563B` (1×), datamin1.8xk at `15:5303` (1×).

- `00:3583` FARCALL
- `03:62BD` CALL
- `04:5F2F` CALL via gate `00:3583` · [`$484F ZmDecml`](calls/48.md#s484F)
- `04:5F3C` CALL via gate `00:3583` · [`$484F ZmDecml`](calls/48.md#s484F)
- `04:60A8` CALL via gate `00:3583` · [`$4861 ZmTrig`](calls/48.md#s4861)

<a id="p035996"></a>
### `03:5996` · offset `$0D996`

| Selector and name | Provenance |
|---|---|
| [`$478F SetXXOP2`](calls/47.md#s478F) | TI, TI SDK, Wilson |

- `00:3589` FARCALL
- `03:6185` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `04:58D7` CALL via gate `00:3589`
- `04:5EB1` CALL via gate `00:3589` · [`$484C ZmInt`](calls/48.md#s484C)
- `04:5EBB` CALL via gate `00:3589` · [`$484C ZmInt`](calls/48.md#s484C)
- `04:5EE0` CALL via gate `00:3589` · [`$484C ZmInt`](calls/48.md#s484C)
- `04:5EEA` CALL via gate `00:3589` · [`$484C ZmInt`](calls/48.md#s484C)
- `04:6063` CALL via gate `00:3589` · [`$485E ZmSquare`](calls/48.md#s485E)
- `04:6169` CALL via gate `00:3589` · [`$4867 ZooDefault`](calls/48.md#s4867)
- `1A:70FE` CALL via gate `00:3589`

<a id="p0359B1"></a>
### `03:59B1` · offset `$0D9B1`

| Selector and name | Provenance |
|---|---|
| [`$4792 SetXXXXOP2`](calls/47.md#s4792) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4792, including easydata.8xk at `15:4478` (1×), easydata.8xk at `15:4C4D` (3×), easydata.8xk at `14:6120` (1×).

- `00:3B77` FARCALL
- `02:42C7` CALL via gate `00:3B77`
- `02:4665` CALL via gate `00:3B77` · [`$4627 ROWECH_POLY`](calls/46.md#s4627), [`$462A ROWECHELON`](calls/46.md#s462A)
- `02:4D6C` CALL via gate `00:3B77` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:5DE1` CALL via gate `00:3B77` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:5E85` CALL via gate `00:3B77`
- `02:620D` CALL via gate `00:3B77` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- ◆ `03:432A` CALL · [`$4744 EVALF3A`](calls/47.md#s4744)
- `03:5E5D` CALL
- `03:65B5` CALL
- `03:6AB8` CALL
- `03:6AC8` CALL
- `04:43EF` CALL via gate `00:3B77` · [`$47FE Xitof`](calls/47.md#s47FE)
- `04:5905` CALL via gate `00:3B77`
- `04:5DE5` CALL via gate `00:3B77` · [`$483A CPTDELY`](calls/48.md#s483A)
- `04:7551` CALL via gate `00:3B77`
- `05:6F92` CALL via gate `00:3B77`
- `07:68D7` CALL via gate `00:3B77` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `07:68E0` CALL via gate `00:3B77` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `18:6259` CALL via gate `00:3B77` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- `1A:65AD` CALL via gate `00:3B77`
- `1A:6A35` CALL via gate `00:3B77`
- `1A:6B16` CALL via gate `00:3B77`
- `1A:6B27` CALL via gate `00:3B77`
- `1A:6B5C` CALL via gate `00:3B77`
- `1A:6D25` CALL via gate `00:3B77`

<a id="p035A23"></a>
### `03:5A23` · offset `$0DA23`

| Selector and name | Provenance |
|---|---|
| [`$4795 UCLineS`](calls/47.md#s4795) | TI, TI SDK, Wilson |

- `00:358F` FARCALL
- `04:7B55` CALL via gate `00:358F` · [`$48AF UnLineCmd`](calls/48.md#s48AF)

<a id="p035A3B"></a>
### `03:5A3B` · offset `$0DA3B`

| Selector and name | Provenance |
|---|---|
| [`$4798 CLine`](calls/47.md#s4798) | TI, TI SDK, Wilson |

- `00:3595` FARCALL
- `03:61B7` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6233` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6242` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6254` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:638A` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:649B` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64AA` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:64EB` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6577` CALL
- `03:6EB1` CALL
- `04:5863` CALL via gate `00:3595`
- `04:6E18` CALL via gate `00:3595` · [`$488E Regraph`](calls/48.md#s488E)
- `04:7207` CALL via gate `00:3595` · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `04:721B` CALL via gate `00:3595` · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `07:6C91` CALL via gate `00:3595` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:722E` CALL via gate `00:3595` · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `1B:6F2A` CALL via gate `00:3595`
- `1B:6F41` CALL via gate `00:3595`

<a id="p035A47"></a>
### `03:5A47` · offset `$0DA47`

| Selector and name | Provenance |
|---|---|
| [`$479B CLineS`](calls/47.md#s479B) | TI, TI SDK, Wilson |

- `00:359B` FARCALL
- `03:5A44` fallthrough · [`$4798 CLine`](calls/47.md#s4798)
- `04:7B43` CALL via gate `00:359B` · [`$48AC LineCmd`](calls/48.md#s48AC)

<a id="p035A56"></a>
### `03:5A56` · offset `$0DA56`

| Selector and name | Provenance |
|---|---|
| [`$503E WindowCoordinateCalculation`](calls/50.md#s503E) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p035D41"></a>
### `03:5D41` · offset `$0DD41`

| Selector and name | Provenance |
|---|---|
| [`$479E XRootY`](calls/47.md#s479E) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p035D53"></a>
### `03:5D53` · offset `$0DD53`

| Selector and name | Provenance |
|---|---|
| [`$47A1 YToX`](calls/47.md#s47A1) | TI, TI SDK, Wilson |

- `00:3937` FARCALL
- `02:5537` CALL via gate `00:3937` · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `1A:4477` CALL via gate `00:3937`
- `1A:470A` CALL via gate `00:3937`
- `1A:65B7` CALL via gate `00:3937`

<a id="p036006"></a>
### `03:6006` · offset `$0E006`

| Selector and name | Provenance |
|---|---|
| [`$47A4 ZmStats`](calls/47.md#s47A4) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0363AF"></a>
### `03:63AF` · offset `$0E3AF`

| Selector and name | Provenance |
|---|---|
| [`$47A7 POINT_STAT_HLP`](calls/47.md#s47A7) | Wilson |

- `03:634E` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6557` CALL

<a id="p036400"></a>
### `03:6400` · offset `$0E400`

| Selector and name | Provenance |
|---|---|
| [`$47AA DRAWSPLOT`](calls/47.md#s47AA) | Wilson |

- `00:35A7` FARCALL
- `04:68AE` CALL via gate `00:35A7` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68B4` CALL via gate `00:35A7` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68BA` CALL via gate `00:35A7` · [`$488E Regraph`](calls/48.md#s488E)

<a id="p0366A0"></a>
### `03:66A0` · offset `$0E6A0`

| Selector and name | Provenance |
|---|---|
| [`$47AD INITNEWTRACEP`](calls/47.md#s47AD) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0367FF"></a>
### `03:67FF` · offset `$0E7FF`

| Selector and name | Provenance |
|---|---|
| [`$47B0 SPLOTCOORD`](calls/47.md#s47B0) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p03687F"></a>
### `03:687F` · offset `$0E87F`

| Selector and name | Provenance |
|---|---|
| [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0368D6"></a>
### `03:68D6` · offset `$0E8D6`

| Selector and name | Provenance |
|---|---|
| [`$47B6 SPLOTLEFT`](calls/47.md#s47B6) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p036933"></a>
### `03:6933` · offset `$0E933`

| Selector and name | Provenance |
|---|---|
| [`$47B9 CMPBOXINFO`](calls/47.md#s47B9) | Wilson |

- `00:35D1` FARCALL
- `04:5099` CALL via gate `00:35D1` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:67E9` CALL via gate `00:35D1` · [`$488E Regraph`](calls/48.md#s488E)

<a id="p036980"></a>
### `03:6980` · offset `$0E980`

| Selector and name | Provenance |
|---|---|
| [`$47BC NEXTPLOT`](calls/47.md#s47BC) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p036991"></a>
### `03:6991` · offset `$0E991`

| Selector and name | Provenance |
|---|---|
| [`$47BF PREVPLOT`](calls/47.md#s47BF) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0369A0"></a>
### `03:69A0` · offset `$0E9A0`

| Selector and name | Provenance |
|---|---|
| [`$47C2 CLRPREVPLOT`](calls/47.md#s47C2) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0369C6"></a>
### `03:69C6` · offset `$0E9C6`

| Selector and name | Provenance |
|---|---|
| [`$47C5 PUT_INDEX_LST`](calls/47.md#s47C5) | Wilson |

- `00:35EF` FARCALL
- `03:6463` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `1A:789A` CALL via gate `00:35EF`

<a id="p0369DA"></a>
### `03:69DA` · offset `$0E9DA`

| Selector and name | Provenance |
|---|---|
| [`$47C8 GET_INDEX_LST`](calls/47.md#s47C8) | Wilson |

- `00:1928` CALL via gate `00:3E89` · [`$42E2 GET_X_INDIRECT`](calls/42.md#s42E2)
- `00:3E89` FARCALL
- `1A:6EB3` CALL via gate `00:3E89`
- `1A:7747` CALL via gate `00:3E89`

<a id="p0369F7"></a>
### `03:69F7` · offset `$0E9F7`

| Selector and name | Provenance |
|---|---|
| [`$47CB HEAP_SORT`](calls/47.md#s47CB) | Wilson |

- `00:35F5` FARCALL
- `03:646C` CALL · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `1A:7549` CALL via gate `00:35F5` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)
- `1A:7906` CALL via gate `00:35F5`
- `1A:79BB` CALL via gate `00:35F5`
- `1A:79CF` CALL via gate `00:35F5`
- `1A:79E0` CALL via gate `00:35F5`

<a id="p036B0C"></a>
### `03:6B0C` · offset `$0EB0C`

| Selector and name | Provenance |
|---|---|
| [`$47CE StoGDB2`](calls/47.md#s47CE) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p036C1F"></a>
### `03:6C1F` · offset `$0EC1F`

| Selector and name | Provenance |
|---|---|
| [`$47D1 RclGDB2`](calls/47.md#s47D1) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p036E1E"></a>
### `03:6E1E` · offset `$0EE1E`

| Selector and name | Provenance |
|---|---|
| [`$47D4 CircCmd`](calls/47.md#s47D4) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p036EDD"></a>
### `03:6EDD` · offset `$0EEDD`

| Selector and name | Provenance |
|---|---|
| [`$47D7 GrphCirc`](calls/47.md#s47D7) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p036F8B"></a>
### `03:6F8B` · offset `$0EF8B`

| Selector and name | Provenance |
|---|---|
| [`$47DA Mov18B`](calls/47.md#s47DA) | TI, TI SDK, Wilson |

- ◆ `03:6EF0` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6EF6` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6EFC` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F76` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F7C` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F82` CALL · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- ◆ `03:6F88` fallthrough · [`$47D7 GrphCirc`](calls/47.md#s47D7)

<a id="p036FFF"></a>
### `03:6FFF` · offset `$0EFFF`

| Selector and name | Provenance |
|---|---|
| [`$4837 ZOOMXYCMD`](calls/48.md#s4837) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p044008"></a>
### `04:4008` · offset `$10008`

| Selector and name | Provenance |
|---|---|
| [`$4E67 HorizontalLine`](calls/4E.md#s4E67) | WikiTI |

- `04:4E19` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:6437` CALL

<a id="p04401B"></a>
### `04:401B` · offset `$1001B`

| Selector and name | Provenance |
|---|---|
| [`$4D95 VerticalLine`](calls/4D.md#s4D95) | WikiTI |

- ◆ `04:61E6` CALL · [`$486D DRAWSPLITLINE`](calls/48.md#s486D)

<a id="p044025"></a>
### `04:4025` · offset `$10025`

| Selector and name | Provenance |
|---|---|
| [`$47DD DarkLine`](calls/47.md#s47DD) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 66 sites for $47DD, including Omnicalc at `15:443A` (1×), Omnicalc at `15:4443` (1×), Omnicalc at `15:444C` (1×).

- `00:3439` FARCALL
- ◆ `04:4015` JR · [`$4E67 HorizontalLine`](calls/4E.md#s4E67)
- ◆ `04:4023` fallthrough · [`$4D95 VerticalLine`](calls/4D.md#s4D95)
- `04:4DC2` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:61FD` CALL · [`$486D DRAWSPLITLINE`](calls/48.md#s486D)
- ◆ `04:73FF` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)
- `05:5442` CALL via gate `00:3439`
- `05:5457` CALL via gate `00:3439`

<a id="p044029"></a>
### `04:4029` · offset `$10029`

| Selector and name | Provenance |
|---|---|
| [`$47E0 ILine`](calls/47.md#s47E0) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $47E0, including Omnicalc at `15:4579` (2×), conicgrz.8xk at `15:4AE1` (4×).

- `00:34BD` FARCALL
- `03:5BE2` CALL via gate `00:34BD` · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- ◆ `04:4027` JR · [`$47DD DarkLine`](calls/47.md#s47DD)
- `04:646F` CALL
- `04:6479` CALL
- `04:647F` CALL
- `04:6488` CALL
- `1B:6530` CALL via gate `00:34BD` · [`$4D7D DrawRectBorder`](calls/4D.md#s4D7D), [`$4D86 EraseRectBorder`](calls/4D.md#s4D86)
- `1B:6536` CALL via gate `00:34BD` · [`$4D7D DrawRectBorder`](calls/4D.md#s4D7D), [`$4D86 EraseRectBorder`](calls/4D.md#s4D86)
- `1B:653C` CALL via gate `00:34BD` · [`$4D7D DrawRectBorder`](calls/4D.md#s4D7D), [`$4D86 EraseRectBorder`](calls/4D.md#s4D86)
- `1B:6541` CALL via gate `00:34BD` · [`$4D7D DrawRectBorder`](calls/4D.md#s4D7D), [`$4D86 EraseRectBorder`](calls/4D.md#s4D86)

<a id="p044037"></a>
### `04:4037` · offset `$10037`

| Selector and name | Provenance |
|---|---|
| [`$503B ILineNoHook`](calls/50.md#s503B) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p0440AD"></a>
### `04:40AD` · offset `$100AD`

| Selector and name | Provenance |
|---|---|
| [`$4D92 StyledPointStep`](calls/4D.md#s4D92) | Research |

- `04:4182` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)

<a id="p044155"></a>
### `04:4155` · offset `$10155`

| Selector and name | Provenance |
|---|---|
| [`$4C39 PointOn`](calls/4C.md#s4C39) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 22 sites for $4C39, including NoteFlio.8xk at `15:79DB` (358×), PlySmlt2.8xk at `15:41A8` (359×), dan83f.8xk at `15:408D` (358×).

- `04:489C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:747A` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)
- ◆ `04:7507` CALL

<a id="p044157"></a>
### `04:4157` · offset `$10157`

| Selector and name | Provenance |
|---|---|
| [`$47E3 IPoint`](calls/47.md#s47E3) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $47E3, including chihelp.8xk at `15:7FF1` (1176×), ctlghelp.8xk at `15:6013` (1173×).

- ◆ `04:4078` CALL · [`$47E0 ILine`](calls/47.md#s47E0), [`$503B ILineNoHook`](calls/50.md#s503B)
- ◆ `04:4155` fallthrough · [`$4C39 PointOn`](calls/4C.md#s4C39)
- ◆ `04:43A9` CALL · [`$47F5 CPointS`](calls/47.md#s47F5)
- `04:4E4A` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:65C6` CALL · [`$4882 BLINKGCUR`](calls/48.md#s4882), [`$4885 NBCURSOR`](calls/48.md#s4885)
- ◆ `04:7BE7` CALL · [`$48B5 PixelTest`](calls/48.md#s48B5), [`$48B8 PixelCmd`](calls/48.md#s48B8)

<a id="p044165"></a>
### `04:4165` · offset `$10165`

| Selector and name | Provenance |
|---|---|
| [`$5038 PointWithoutHook`](calls/50.md#s5038) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p0442B3"></a>
### `04:42B3` · offset `$102B3`

| Selector and name | Provenance |
|---|---|
| [`$4C63 IOffset`](calls/4C.md#s4C63) | TI, TI SDK, Wilson |

- ◆ `04:4210` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)
- `04:5869` CALL
- `04:5993` CALL

<a id="p0442EA"></a>
### `04:42EA` · offset `$102EA`

| Selector and name | Provenance |
|---|---|
| [`$4C60 IBounds`](calls/4C.md#s4C60) | TI, TI SDK, Wilson |

- ◆ `04:420A` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)
- ◆ `04:485A` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)

<a id="p044304"></a>
### `04:4304` · offset `$10304`

| Selector and name | Provenance |
|---|---|
| [`$4D98 IBoundsFull`](calls/4D.md#s4D98) | TI, TI SDK, Wilson |

- ◆ `04:4205` CALL · [`$47E3 IPoint`](calls/47.md#s47E3), [`$5038 PointWithoutHook`](calls/50.md#s5038)

<a id="p04431B"></a>
### `04:431B` · offset `$1031B`

| Selector and name | Provenance |
|---|---|
| [`$47E6 ProcessSlotPair`](calls/47.md#s47E6) | Research |

- `00:34B1` FARCALL
- `03:5A6A` CALL via gate `00:34B1` · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:5A73` CALL via gate `00:34B1` · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:63B2` CALL via gate `00:34B1` · [`$47A7 POINT_STAT_HLP`](calls/47.md#s47A7)
- ◆ `04:4395` CALL · [`$47F5 CPointS`](calls/47.md#s47F5)
- `04:7225` CALL

<a id="p044329"></a>
### `04:4329` · offset `$10329`

| Selector and name | Provenance |
|---|---|
| [`$47E9 ProcessSlot`](calls/47.md#s47E9) | Research |

- `00:34CF` FARCALL
- `03:5CEB` CALL via gate `00:34CF`
- ◆ `04:4320` CALL · [`$47E6 ProcessSlotPair`](calls/47.md#s47E6)
- ◆ `04:4328` fallthrough · [`$47E6 ProcessSlotPair`](calls/47.md#s47E6)
- ◆ `04:5BC9` CALL · [`$481F YPIXSET`](calls/48.md#s481F)
- ◆ `04:5C1D` CALL · [`$4822 XPIXSET`](calls/48.md#s4822)
- `04:7E90` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `07:720D` CALL via gate `00:34CF` · [`$48CA STATSHADE`](calls/48.md#s48CA)

<a id="p044343"></a>
### `04:4343` · offset `$10343`

| Selector and name | Provenance |
|---|---|
| [`$47EC CheckTOP`](calls/47.md#s47EC) | Wilson |

- ◆ `04:439A` CALL · [`$47F5 CPointS`](calls/47.md#s47F5)
- `04:722A` CALL

<a id="p04434D"></a>
### `04:434D` · offset `$1034D`

| Selector and name | Provenance |
|---|---|
| [`$47EF CheckXY`](calls/47.md#s47EF) | Wilson |

- `00:357D` FARCALL
- `03:7087` CALL via gate `00:357D`
- ◆ `04:434C` fallthrough · [`$47EC CheckTOP`](calls/47.md#s47EC)
- ◆ `04:7367` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)

<a id="p04438A"></a>
### `04:438A` · offset `$1038A`

| Selector and name | Provenance |
|---|---|
| [`$47F2 DarkPnt`](calls/47.md#s47F2) | TI, TI SDK, Wilson |

- `04:71D7` JP · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `04:7218` JP · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)

<a id="p04438C"></a>
### `04:438C` · offset `$1038C`

| Selector and name | Provenance |
|---|---|
| [`$4DC8 CPoint`](calls/4D.md#s4DC8) | TI, TI SDK, Wilson |

- ◆ `04:438A` fallthrough · [`$47F2 DarkPnt`](calls/47.md#s47F2)
- `04:7F08` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)

<a id="p044391"></a>
### `04:4391` · offset `$10391`

| Selector and name | Provenance |
|---|---|
| [`$47F5 CPointS`](calls/47.md#s47F5) | TI, TI SDK, Wilson |

- ◆ `04:4390` fallthrough · [`$4DC8 CPoint`](calls/4D.md#s4DC8)
- ◆ `04:7B91` JP · [`$48B2 PointCmd`](calls/48.md#s48B2)

<a id="p0443B3"></a>
### `04:43B3` · offset `$103B3`

| Selector and name | Provenance |
|---|---|
| [`$47F8 WTOV`](calls/47.md#s47F8) | Wilson |

- `00:34A5` FARCALL
- `03:5A1F` CALL via gate `00:34A5`
- ◆ `04:43A1` CALL · [`$47F5 CPointS`](calls/47.md#s47F5)
- `04:7231` CALL

<a id="p0443BF"></a>
### `04:43BF` · offset `$103BF`

| Selector and name | Provenance |
|---|---|
| [`$47FB VtoWHLDE`](calls/47.md#s47FB) | TI, TI SDK, Wilson |

- `00:3559` FARCALL
- `03:6F39` CALL via gate `00:3559` · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `03:6F44` CALL via gate `00:3559` · [`$47D7 GrphCirc`](calls/47.md#s47D7)
- `04:4EA4` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)

<a id="p0443CD"></a>
### `04:43CD` · offset `$103CD`

| Selector and name | Provenance |
|---|---|
| [`$47FE Xitof`](calls/47.md#s47FE) | TI, TI SDK, Wilson |

- `00:3433` FARCALL
- ◆ `04:43CC` fallthrough · [`$47FB VtoWHLDE`](calls/47.md#s47FB)
- `04:5324` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5A35` CALL
- ◆ `04:696D` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6A42` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6DF6` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:7D8A` CALL · [`$48C1 DrawCmd`](calls/48.md#s48C1)
- ◆ `04:7F1B` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `07:6C6D` CALL via gate `00:3433` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:723F` CALL via gate `00:3433` · [`$48CA STATSHADE`](calls/48.md#s48CA)

<a id="p04441F"></a>
### `04:441F` · offset `$1041F`

| Selector and name | Provenance |
|---|---|
| [`$4801 YftoI`](calls/48.md#s4801) | TI, TI SDK, Wilson |

- `00:34F3` FARCALL
- `03:63D5` CALL via gate `00:34F3` · [`$47A7 POINT_STAT_HLP`](calls/47.md#s47A7)
- ◆ `04:43B9` CALL · [`$47F8 WTOV`](calls/47.md#s47F8)
- ◆ `04:5BF0` CALL · [`$481F YPIXSET`](calls/48.md#s481F)
- ◆ `04:73DE` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)
- ◆ `04:74FF` CALL
- `04:7ECD` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)

<a id="p04442B"></a>
### `04:442B` · offset `$1042B`

| Selector and name | Provenance |
|---|---|
| [`$4804 XftoI`](calls/48.md#s4804) | TI, TI SDK, Wilson |

- `00:34B7` FARCALL
- `03:5A84` CALL via gate `00:34B7` · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:5A90` CALL via gate `00:34B7` · [`$4795 UCLineS`](calls/47.md#s4795), [`$479B CLineS`](calls/47.md#s479B), [`$503E WindowCoordinateCalculation`](calls/50.md#s503E)
- `03:63C9` CALL via gate `00:34B7` · [`$47A7 POINT_STAT_HLP`](calls/47.md#s47A7)
- ◆ `04:43B4` CALL · [`$47F8 WTOV`](calls/47.md#s47F8)
- `04:46C6` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:5C42` CALL · [`$4822 XPIXSET`](calls/48.md#s4822)
- `04:6616` CALL
- ◆ `04:73A5` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)
- ◆ `04:7467` CALL · [`$4BE5 DispAxes`](calls/4B.md#s4BE5)

<a id="p0444E4"></a>
### `04:44E4` · offset `$104E4`

| Selector and name | Provenance |
|---|---|
| [`$4807 TraceOff`](calls/48.md#s4807) | Wilson |

- `00:34ED` FARCALL
- `03:6E26` CALL via gate `00:34ED` · [`$47D4 CircCmd`](calls/47.md#s47D4)
- `04:44C6` JR
- `04:44CF` JR
- ◆ `04:44DB` JR
- `04:4DA2` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:67C6` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:69B0` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:7C8E` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7CB3` JP · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- ◆ `04:7D9F` JP · [`$4BFD ENDDRAW`](calls/4B.md#s4BFD)
- ◆ `04:7FC9` JP
- `1C:65D6` CALL via gate `00:34ED`

<a id="p0444EB"></a>
### `04:44EB` · offset `$104EB`

| Selector and name | Provenance |
|---|---|
| [`$4BB5 CentCursor`](calls/4B.md#s4BB5) | WikiTI, Wilson |

- `04:4DA5` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:67C9` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:69B3` CALL · [`$488E Regraph`](calls/48.md#s488E)

<a id="p04452C"></a>
### `04:452C` · offset `$1052C`

| Selector and name | Provenance |
|---|---|
| [`$50A7 ImmediateReturn`](calls/50.md#s50A7) | Research |

- `04:44E1` CALL

<a id="p044543"></a>
### `04:4543` · offset `$10543`

| Selector and name | Provenance |
|---|---|
| [`$480A GrRedisp`](calls/48.md#s480A) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0445A5"></a>
### `04:45A5` · offset `$105A5`

| Selector and name | Provenance |
|---|---|
| [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4) | WikiTI |

- `04:4658` CALL
- `04:4DAD` JP · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4EB2` JP · [`$4810 GRDECODA`](calls/48.md#s4810)

<a id="p04475B"></a>
### `04:475B` · offset `$1075B`

| Selector and name | Provenance |
|---|---|
| [`$4BB8 TEXT`](calls/4B.md#s4BB8) | Wilson |

- `04:4757` fallthrough · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)

<a id="p044764"></a>
### `04:4764` · offset `$10764`

| Selector and name | Provenance |
|---|---|
| [`$480D GDISPTOKEN`](calls/48.md#s480D) | Wilson |

- ◆ `04:475E` CALL · [`$4BB8 TEXT`](calls/4B.md#s4BB8)
- ◆ `04:677E` JP

<a id="p0447BC"></a>
### `04:47BC` · offset `$107BC`

| Selector and name | Provenance |
|---|---|
| [`$4810 GRDECODA`](calls/48.md#s4810) | Wilson |

- ◆ `04:4708` JP · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)

<a id="p0448BB"></a>
### `04:48BB` · offset `$108BB`

| Selector and name | Provenance |
|---|---|
| [`$4813 LABCOOR`](calls/48.md#s4813) | Wilson |

- `00:350B` FARCALL
- `03:6716` CALL via gate `00:350B` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- ◆ `04:4558` CALL · [`$480A GrRedisp`](calls/48.md#s480A)
- ◆ `04:48B8` fallthrough · [`$4810 GRDECODA`](calls/48.md#s4810), [`$4BB8 TEXT`](calls/4B.md#s4BB8), [`$4BBE TRCYFUNC`](calls/4B.md#s4BBE), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:4A79` JP · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4B02` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4B9F` JP · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4C47` JP · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4C80` JP · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4CB4` JP · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:523F` JP · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:53D3` JP · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5578` JP · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:571F` JP · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)

<a id="p0448BE"></a>
### `04:48BE` · offset `$108BE`

| Selector and name | Provenance |
|---|---|
| [`$4816 COORDISP`](calls/48.md#s4816) | Wilson |

- `00:03CC` CALL via gate `00:3F1F` · [`$401B coorMon`](calls/40.md#s401B)
- `00:3F1F` FARCALL
- `04:48BB` fallthrough · [`$4813 LABCOOR`](calls/48.md#s4813)
- ◆ `04:6518` CALL · [`$4885 NBCURSOR`](calls/48.md#s4885)

<a id="p044A40"></a>
### `04:4A40` · offset `$10A40`

| Selector and name | Provenance |
|---|---|
| [`$4BBB FINISHSPEC`](calls/4B.md#s4BBB) | Wilson |

- `04:4977` JP · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:497D` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:49ED` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4A3F` fallthrough · [`$4816 COORDISP`](calls/48.md#s4816)

<a id="p044D37"></a>
### `04:4D37` · offset `$10D37`

| Selector and name | Provenance |
|---|---|
| [`$4819 TMPEQUNOSRC`](calls/48.md#s4819) | Wilson |

- ◆ `04:7C51` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)

<a id="p045332"></a>
### `04:5332` · offset `$11332`

| Selector and name | Provenance |
|---|---|
| [`$4BBE TRCYFUNC`](calls/4B.md#s4BBE) | Wilson |

- `04:532F` fallthrough · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:561D` JP · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5651` JP · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5699` JP · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)

<a id="p04569C"></a>
### `04:569C` · offset `$1169C`

| Selector and name | Provenance |
|---|---|
| [`$4BC1 RCL_SEQ_X`](calls/4B.md#s4BC1) | Wilson |

- `04:5669` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:6E8E` CALL · [`$488E Regraph`](calls/48.md#s488E)

<a id="p045729"></a>
### `04:5729` · offset `$11729`

| Selector and name | Provenance |
|---|---|
| [`$4BC4 RCLSEQ2`](calls/4B.md#s4BC4) | Wilson |

- `04:6EB4` CALL · [`$488E Regraph`](calls/48.md#s488E)

<a id="p045B9D"></a>
### `04:5B9D` · offset `$11B9D`

| Selector and name | Provenance |
|---|---|
| [`$481C GRLABELS`](calls/48.md#s481C) | Wilson |

- `00:33EB` FARCALL
- ◆ `04:48BB` CALL · [`$4813 LABCOOR`](calls/48.md#s4813)
- ◆ `04:4A43` CALL · [`$4BBB FINISHSPEC`](calls/4B.md#s4BBB)
- `04:4ABD` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4F78` CALL
- `04:5079` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5195` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:641F` CALL
- ◆ `04:7B00` CALL · [`$48A3 PDspGrph`](calls/48.md#s48A3)
- `05:79BB` CALL via gate `00:33EB` · [`$45BE CursorOff`](calls/45.md#s45BE)

<a id="p045BB7"></a>
### `04:5BB7` · offset `$11BB7`

| Selector and name | Provenance |
|---|---|
| [`$481F YPIXSET`](calls/48.md#s481F) | Wilson |

- `00:34FF` FARCALL
- `03:66FA` CALL via gate `00:34FF` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:6730` CALL via gate `00:34FF` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:67A9` CALL via gate `00:34FF` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `04:576C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57AA` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57CD` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)

<a id="p045C0B"></a>
### `04:5C0B` · offset `$11C0B`

| Selector and name | Provenance |
|---|---|
| [`$4822 XPIXSET`](calls/48.md#s4822) | Wilson |

- `00:3505` FARCALL
- `03:670D` CALL via gate `00:3505` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:6792` CALL via gate `00:3505` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `03:679E` CALL via gate `00:3505` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD), [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3), [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `04:57D6` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `07:6C5D` CALL via gate `00:3505` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:6C64` CALL via gate `00:3505` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)

<a id="p045C59"></a>
### `04:5C59` · offset `$11C59`

| Selector and name | Provenance |
|---|---|
| [`$4825 COPYRNG`](calls/48.md#s4825) | Wilson |

- `00:3571` FARCALL
- `03:6006` CALL via gate `00:3571` · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:7033` CALL via gate `00:3571` · [`$4837 ZOOMXYCMD`](calls/48.md#s4837)
- `04:4EA7` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:4ED4` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:5E9F` CALL · [`$484C ZmInt`](calls/48.md#s484C)
- ◆ `04:5F18` CALL · [`$484F ZmDecml`](calls/48.md#s484F)
- ◆ `04:5F57` CALL · [`$4852 ZmPrev`](calls/48.md#s4852)
- ◆ `04:5F61` CALL · [`$4855 ZmUsr`](calls/48.md#s4855)
- ◆ `04:5FBE` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- `04:607E` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- ◆ `04:60A3` CALL · [`$4861 ZmTrig`](calls/48.md#s4861)

<a id="p045C69"></a>
### `04:5C69` · offset `$11C69`

| Selector and name | Provenance |
|---|---|
| [`$4828 VALCUR`](calls/48.md#s4828) | Wilson |

- `00:34F9` FARCALL
- `03:66A4` CALL via gate `00:34F9` · [`$47AD INITNEWTRACEP`](calls/47.md#s47AD)
- `03:6882` CALL via gate `00:34F9` · [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3)
- `03:68D9` CALL via gate `00:34F9` · [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- ◆ `04:48AE` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$4BB8 TEXT`](calls/4B.md#s4BB8)
- `04:4D14` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D73` CALL
- `04:5312` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5608` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5625` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5666` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5754` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)

<a id="p045CAD"></a>
### `04:5CAD` · offset `$11CAD`

| Selector and name | Provenance |
|---|---|
| [`$482B GRPUTAWAY`](calls/48.md#s482B) | Wilson |

- `00:064A` CALL via gate `00:3F67` · [`$4033 NewContext0`](calls/40.md#s4033)
- `00:3F67` FARCALL

<a id="p045CC8"></a>
### `04:5CC8` · offset `$11CC8`

| Selector and name | Provenance |
|---|---|
| [`$4BC7 GRPPutAway`](calls/4B.md#s4BC7) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p045CDA"></a>
### `04:5CDA` · offset `$11CDA`

| Selector and name | Provenance |
|---|---|
| [`$482E RSTGFLAGS`](calls/48.md#s482E) | Wilson |

- `00:33F1` FARCALL
- ◆ `04:5CC6` JR · [`$482B GRPUTAWAY`](calls/48.md#s482B)
- ◆ `04:5CD9` fallthrough · [`$4BC7 GRPPutAway`](calls/4B.md#s4BC7)
- `07:6CF7` CALL via gate `00:33F1`

<a id="p045D0E"></a>
### `04:5D0E` · offset `$11D0E`

| Selector and name | Provenance |
|---|---|
| [`$4831 GRReset`](calls/48.md#s4831) | Wilson |

- `00:33F7` FARCALL
- `19:4276` CALL via gate `00:33F7`
- `19:465F` CALL via gate `00:33F7`

<a id="p045D71"></a>
### `04:5D71` · offset `$11D71`

| Selector and name | Provenance |
|---|---|
| [`$4834 XYCENT`](calls/48.md#s4834) | Wilson |

- ◆ `04:674C` JP

<a id="p045DC2"></a>
### `04:5DC2` · offset `$11DC2`

| Selector and name | Provenance |
|---|---|
| [`$483A CPTDELY`](calls/48.md#s483A) | Wilson |

- `00:33FD` FARCALL
- ◆ `04:6031` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- ◆ `04:6115` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- ◆ `04:67EC` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:7F3C` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `18:61E1` CALL via gate `00:33FD` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)

<a id="p045E1F"></a>
### `04:5E1F` · offset `$11E1F`

| Selector and name | Provenance |
|---|---|
| [`$483D CPTDELX`](calls/48.md#s483D) | Wilson |

- `00:3403` FARCALL
- ◆ `04:602E` CALL · [`$485E ZmSquare`](calls/48.md#s485E)
- ◆ `04:6112` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)
- ◆ `04:67EF` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `18:61E5` CALL via gate `00:3403` · [`$4AD4 StoOther`](calls/4A.md#s4AD4)

<a id="p045E2E"></a>
### `04:5E2E` · offset `$11E2E`

| Selector and name | Provenance |
|---|---|
| [`$4BCA CKVALDELX`](calls/4B.md#s4BCA) | Wilson |

- `04:5957` CALL
- `04:5E2B` fallthrough · [`$483D CPTDELX`](calls/48.md#s483D)

<a id="p045E34"></a>
### `04:5E34` · offset `$11E34`

| Selector and name | Provenance |
|---|---|
| [`$4BCD CKVALDELTA`](calls/4B.md#s4BCD) | Wilson |

- ◆ `04:5E31` fallthrough · [`$4BCA CKVALDELX`](calls/4B.md#s4BCA)
- `04:7143` CALL
- ◆ `04:7F45` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)

<a id="p045E6A"></a>
### `04:5E6A` · offset `$11E6A`

| Selector and name | Provenance |
|---|---|
| [`$4840 SetFuncM`](calls/48.md#s4840) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4840, including datamin1.8xk at `15:4286` (1×), datamin2.8xk at `15:4286` (1×), easydata.8xk at `15:4435` (1×).

- `00:3865` FARCALL
- `03:6CD6` CALL via gate `00:3865` · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- `06:773D` CALL via gate `00:3865`

<a id="p045E78"></a>
### `04:5E78` · offset `$11E78`

| Selector and name | Provenance |
|---|---|
| [`$4843 SetSeqM`](calls/48.md#s4843) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p045E85"></a>
### `04:5E85` · offset `$11E85`

| Selector and name | Provenance |
|---|---|
| [`$4846 SetPolM`](calls/48.md#s4846) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4846, including conicgrz.8xk at `15:4ED2` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p045E92"></a>
### `04:5E92` · offset `$11E92`

| Selector and name | Provenance |
|---|---|
| [`$4849 SetParM`](calls/48.md#s4849) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4849, including conicgrz.8xk at `15:4ECA` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p045E9F"></a>
### `04:5E9F` · offset `$11E9F`

| Selector and name | Provenance |
|---|---|
| [`$484C ZmInt`](calls/48.md#s484C) | TI, TI SDK, Wilson |

- `04:4E60` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:6765` JP

<a id="p045F18"></a>
### `04:5F18` · offset `$11F18`

| Selector and name | Provenance |
|---|---|
| [`$484F ZmDecml`](calls/48.md#s484F) | TI, TI SDK, Wilson |

- `04:4F04` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:676F` JP

<a id="p045F45"></a>
### `04:5F45` · offset `$11F45`

| Selector and name | Provenance |
|---|---|
| [`$4852 ZmPrev`](calls/48.md#s4852) | TI, TI SDK, Wilson |

- `04:4EF2` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:676A` JP

<a id="p045F61"></a>
### `04:5F61` · offset `$11F61`

| Selector and name | Provenance |
|---|---|
| [`$4855 ZmUsr`](calls/48.md#s4855) | TI, TI SDK, Wilson |

- `04:4EE9` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:6774` JP

<a id="p045FB5"></a>
### `04:5FB5` · offset `$11FB5`

| Selector and name | Provenance |
|---|---|
| [`$4858 SETUZM`](calls/48.md#s4858) | Wilson |

- `04:4F0D` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:6779` JP

<a id="p045FB8"></a>
### `04:5FB8` · offset `$11FB8`

| Selector and name | Provenance |
|---|---|
| [`$485B ZmFit`](calls/48.md#s485B) | TI, TI SDK, Wilson |

- `04:4EE0` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:6751` JP

<a id="p04602B"></a>
### `04:602B` · offset `$1202B`

| Selector and name | Provenance |
|---|---|
| [`$485E ZmSquare`](calls/48.md#s485E) | TI, TI SDK, Wilson |

- `04:4EFB` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:602A` fallthrough · [`$485B ZmFit`](calls/48.md#s485B)
- `04:6760` JP

<a id="p0460A3"></a>
### `04:60A3` · offset `$120A3`

| Selector and name | Provenance |
|---|---|
| [`$4861 ZmTrig`](calls/48.md#s4861) | TI, TI SDK, Wilson |

- `04:4F3A` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:675B` JP

<a id="p0460DB"></a>
### `04:60DB` · offset `$120DB`

| Selector and name | Provenance |
|---|---|
| [`$4864 SetXMinMax`](calls/48.md#s4864) | Wilson |

- ◆ `04:60C3` CALL · [`$4861 ZmTrig`](calls/48.md#s4861)
- ◆ `04:610F` CALL · [`$4867 ZooDefault`](calls/48.md#s4867)

<a id="p0460F4"></a>
### `04:60F4` · offset `$120F4`

| Selector and name | Provenance |
|---|---|
| [`$4867 ZooDefault`](calls/48.md#s4867) | TI, TI SDK, Wilson |

- ◆ `04:4ED7` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:5D34` CALL · [`$4831 GRReset`](calls/48.md#s4831)
- `04:6756` JP

<a id="p046173"></a>
### `04:6173` · offset `$12173`

| Selector and name | Provenance |
|---|---|
| [`$4BD0 GrBufClr`](calls/4B.md#s4BD0) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 10 sites for $4BD0, including Omnicalc at `15:417F` (2×), Omnicalc at `15:420C` (1×), areaform.8xk at `15:7ED9` (1×).

- ◆ `04:682D` CALL · [`$488E Regraph`](calls/48.md#s488E)

<a id="p046176"></a>
### `04:6176` · offset `$12176`

| Selector and name | Provenance |
|---|---|
| [`$5074 BufClr`](calls/50.md#s5074) | TI, TI SDK, Wilson |

- ◆ `04:6173` fallthrough · [`$4BD0 GrBufClr`](calls/4B.md#s4BD0)

<a id="p046181"></a>
### `04:6181` · offset `$12181`

| Selector and name | Provenance |
|---|---|
| [`$4BD3 GRBUFCPY_V`](calls/4B.md#s4BD3) | Wilson |

- ◆ `04:4555` CALL · [`$480A GrRedisp`](calls/48.md#s480A)
- `04:45E2` CALL · [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:4F4C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:4F5C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5076` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5192` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:56F6` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:6823` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:7AFD` CALL · [`$48A3 PDspGrph`](calls/48.md#s48A3)

<a id="p0461A2"></a>
### `04:61A2` · offset `$121A2`

| Selector and name | Provenance |
|---|---|
| [`$486A GrBufCpy`](calls/48.md#s486A) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 6 sites for $486A, including Symbolic at `15:40C9` (1×), areaform.8xk at `15:40E2` (1×), areaform.8xk at `15:40EE` (1×).

- `00:1805` CALL via gate `00:3E77`
- `00:3E77` FARCALL
- `04:4B9C` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4F75` CALL
- `04:59A8` CALL
- ◆ `04:6188` JR · [`$4BD3 GRBUFCPY_V`](calls/4B.md#s4BD3)
- `04:61A1` fallthrough · [`$4BD3 GRBUFCPY_V`](calls/4B.md#s4BD3)
- `04:690F` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6992` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6A64` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6AF3` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6BA8` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C67` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6CF6` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `05:79B8` CALL via gate `00:3E77` · [`$45BE CursorOff`](calls/45.md#s45BE)
- `06:74AF` CALL via gate `00:3E77` · [`$49EA RETSCREEN`](calls/49.md#s49EA)
- `06:74D9` CALL via gate `00:3E77` · [`$49ED RetScreenErr`](calls/49.md#s49ED)
- `19:51E1` CALL via gate `00:3E77`
- `19:5918` CALL via gate `00:3E77`
- `19:593D` CALL via gate `00:3E77`
- `19:5CCA` CALL via gate `00:3E77` · [`$45F1 SetMenuFlags`](calls/45.md#s45F1), [`$5068 ConditionalGraphRestore`](calls/50.md#s5068)

<a id="p0461A5"></a>
### `04:61A5` · offset `$121A5`

| Selector and name | Provenance |
|---|---|
| [`$5071 BufCpy`](calls/50.md#s5071) | TI, TI SDK, Wilson |

- ◆ `04:61A2` fallthrough · [`$486A GrBufCpy`](calls/48.md#s486A)

<a id="p0461D7"></a>
### `04:61D7` · offset `$121D7`

| Selector and name | Provenance |
|---|---|
| [`$486D DRAWSPLITLINE`](calls/48.md#s486D) | Wilson |

- ◆ `04:61D6` fallthrough · [`$5071 BufCpy`](calls/50.md#s5071)
- ◆ `04:6849` CALL · [`$488E Regraph`](calls/48.md#s488E)

<a id="p046202"></a>
### `04:6202` · offset `$12202`

| Selector and name | Provenance |
|---|---|
| [`$4870 RestoreDisp`](calls/48.md#s4870) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4870, including Graph3 at `15:4500` (1×).

- `00:3415` FARCALL
- ◆ `04:61CF` CALL · [`$5071 BufCpy`](calls/50.md#s5071)
- `19:60FF` CALL via gate `00:3415` · [`$45F7 RstrOScreen`](calls/45.md#s45F7)
- `1B:5A92` CALL via gate `00:3415` · [`$4CBA RestoreEditorDisplay`](calls/4C.md#s4CBA), [`$4CDE RestoreEditorDisplay`](calls/4C.md#s4CDE)

<a id="p046251"></a>
### `04:6251` · offset `$12251`

| Selector and name | Provenance |
|---|---|
| [`$4873 FNDDB`](calls/48.md#s4873) | Wilson |

- `00:3535` FARCALL
- `03:6B1E` CALL via gate `00:3535` · [`$47CE StoGDB2`](calls/47.md#s47CE)
- `03:6C9E` CALL via gate `00:3535` · [`$47D1 RclGDB2`](calls/47.md#s47D1)

<a id="p04625E"></a>
### `04:625E` · offset `$1225E`

| Selector and name | Provenance |
|---|---|
| [`$4876 AllEq`](calls/48.md#s4876) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 5 sites for $4876, including conicgrz.8xk at `15:4ECF` (1×), conicgrz.8xk at `15:4ED7` (1×), datamin1.8xk at `15:429C` (1×).

- `00:3547` FARCALL
- `03:6CF1` CALL via gate `00:3547` · [`$47D1 RclGDB2`](calls/47.md#s47D1)
- ◆ `04:69A1` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `19:464B` CALL via gate `00:3547`

<a id="p046263"></a>
### `04:6263` · offset `$12263`

| Selector and name | Provenance |
|---|---|
| [`$4879 fndallseleq`](calls/48.md#s4879) | Wilson |

- `00:341B` FARCALL
- `05:655D` CALL via gate `00:341B`
- `05:65B4` CALL via gate `00:341B`
- `05:667F` CALL via gate `00:341B`
- `05:6F77` CALL via gate `00:341B` · [`$48F4 TBLTRACE`](calls/48.md#s48F4)

<a id="p046267"></a>
### `04:6267` · offset `$12267`

| Selector and name | Provenance |
|---|---|
| [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6) | Wilson |

- `04:50A4` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:5AD8` CALL
- ◆ `04:6883` CALL · [`$488E Regraph`](calls/48.md#s488E)

<a id="p0463D4"></a>
### `04:63D4` · offset `$123D4`

| Selector and name | Provenance |
|---|---|
| [`$487C NEXTEQ`](calls/48.md#s487C) | Wilson |

- `00:353B` FARCALL
- `03:6BB7` CALL via gate `00:353B` · [`$47CE StoGDB2`](calls/47.md#s47CE)
- `04:449B` CALL
- `04:5232` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5276` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5280` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:52B3` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:5ADC` CALL
- ◆ `04:7244` CALL
- `05:5F18` CALL via gate `00:353B`
- `05:64D4` CALL via gate `00:353B` · [`$48EB DispTblTop`](calls/48.md#s48EB)
- `05:65C4` CALL via gate `00:353B`
- `05:6621` CALL via gate `00:353B`
- `05:668A` CALL via gate `00:353B`

<a id="p0463D8"></a>
### `04:63D8` · offset `$123D8`

| Selector and name | Provenance |
|---|---|
| [`$487F PREVEQ`](calls/48.md#s487F) | Wilson |

- `04:5569` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:55B4` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:55C2` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:55F1` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)

<a id="p046490"></a>
### `04:6490` · offset `$12490`

| Selector and name | Provenance |
|---|---|
| [`$4882 BLINKGCUR`](calls/48.md#s4882) | Wilson |

- `00:042B` CALL via gate `00:3F43` · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:3F43` FARCALL
- `05:79D6` CALL via gate `00:3F43` · [`$45C1 hideCursor`](calls/45.md#s45C1)
- `05:7A67` CALL via gate `00:3F43` · [`$45C7 showCursor`](calls/45.md#s45C7)

<a id="p0464B9"></a>
### `04:64B9` · offset `$124B9`

| Selector and name | Provenance |
|---|---|
| [`$4885 NBCURSOR`](calls/48.md#s4885) | Wilson |

- `00:3427` FARCALL
- `05:7A4D` CALL via gate `00:3427` · [`$45C4 CursorOn`](calls/45.md#s45C4)

<a id="p0465E2"></a>
### `04:65E2` · offset `$125E2`

| Selector and name | Provenance |
|---|---|
| [`$4888 STATMARK`](calls/48.md#s4888) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p046683"></a>
### `04:6683` · offset `$12683`

| Selector and name | Provenance |
|---|---|
| [`$488B CHKTEXTCURS`](calls/48.md#s488B) | Wilson |

- `04:487B` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:6747` JP

<a id="p0466A1"></a>
### `04:66A1` · offset `$126A1`

| Selector and name | Provenance |
|---|---|
| [`$4BD9 CLRGRAPHXY`](calls/4B.md#s4BD9) | Wilson |

- `04:496B` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:49E7` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4A35` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7922` CALL · [`$4816 COORDISP`](calls/48.md#s4816)

<a id="p04678B"></a>
### `04:678B` · offset `$1278B`

| Selector and name | Provenance |
|---|---|
| [`$488E Regraph`](calls/48.md#s488E) | TI, TI SDK, Wilson |

- `00:17F6` CALL via gate `00:3E71` · [`$42AC REGCLRCHNG`](calls/42.md#s42AC)
- `00:3E71` FARCALL
- `04:44DE` CALL
- `04:4E00` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:4F48` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- ◆ `04:4F57` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- ◆ `04:5FDC` CALL · [`$485B ZmFit`](calls/48.md#s485B)
- ◆ `04:7ADD` CALL · [`$48A3 PDspGrph`](calls/48.md#s48A3)

<a id="p0469D3"></a>
### `04:69D3` · offset `$129D3`

| Selector and name | Provenance |
|---|---|
| [`$4891 DOREFFLAGS02`](calls/48.md#s4891) | Wilson |

- `00:3325` FARCALL
- `05:5FD0` CALL via gate `00:3325`
- `05:615E` CALL via gate `00:3325`

<a id="p046F87"></a>
### `04:6F87` · offset `$12F87`

| Selector and name | Provenance |
|---|---|
| [`$4BDC NEDXT_Y_STYLE`](calls/4B.md#s4BDC) | Wilson |

- `04:5A54` CALL
- ◆ `04:6916` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6A84` CALL · [`$488E Regraph`](calls/48.md#s488E)

<a id="p04717D"></a>
### `04:717D` · offset `$1317D`

| Selector and name | Provenance |
|---|---|
| [`$4894 INITNSEQ`](calls/48.md#s4894) | Wilson |

- `04:5A3B` CALL
- ◆ `04:6925` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6A91` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B27` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6BE9` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6DBD` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6ECA` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:7D76` CALL · [`$48C1 DrawCmd`](calls/48.md#s48C1)
- ◆ `04:7E3C` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F85` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)

<a id="p0471A7"></a>
### `04:71A7` · offset `$131A7`

| Selector and name | Provenance |
|---|---|
| [`$4897 YRES`](calls/48.md#s4897) | Wilson |

- ◆ `04:6943` CALL · [`$488E Regraph`](calls/48.md#s488E)
- ◆ `04:7D79` CALL · [`$48C1 DrawCmd`](calls/48.md#s48C1)

<a id="p0471BA"></a>
### `04:71BA` · offset `$131BA`

| Selector and name | Provenance |
|---|---|
| [`$4BDF PLOTPT`](calls/4B.md#s4BDF) | Wilson |

- `04:5A5F` CALL
- `04:6AAC` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6B5D` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6C18` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6D45` CALL · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F7F` CALL
- `04:71B7` fallthrough · [`$4897 YRES`](calls/48.md#s4897)
- ◆ `04:7E28` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `04:7E56` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F9F` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)

<a id="p04725F"></a>
### `04:725F` · offset `$1325F`

| Selector and name | Provenance |
|---|---|
| [`$4BE2 NEWINDEP`](calls/4B.md#s4BE2) | Wilson |

- `04:512E` CALL
- `04:54FE` CALL · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)

<a id="p047332"></a>
### `04:7332` · offset `$13332`

| Selector and name | Provenance |
|---|---|
| [`$4BE5 DispAxes`](calls/4B.md#s4BE5) | WikiTI |

- `04:59C4` CALL
- ◆ `04:6846` CALL · [`$488E Regraph`](calls/48.md#s488E)

<a id="p04756B"></a>
### `04:756B` · offset `$1356B`

| Selector and name | Provenance |
|---|---|
| [`$489A Ceiling`](calls/48.md#s489A) | Wilson |

- `00:34DB` FARCALL
- `03:617A` CALL via gate `00:34DB` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- ◆ `04:7524` CALL
- `1A:75E9` CALL via gate `00:34DB` · [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9)

<a id="p0475E8"></a>
### `04:75E8` · offset `$135E8`

| Selector and name | Provenance |
|---|---|
| [`$4BE8 setPenX`](calls/4B.md#s4BE8) | Wilson |

- `04:4ACF` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:7636` CALL
- ◆ `04:7663` CALL
- ◆ `04:78A0` CALL · [`$4BF4 PutAns`](calls/4B.md#s4BF4)
- `04:794E` CALL · [`$4816 COORDISP`](calls/48.md#s4816)

<a id="p047604"></a>
### `04:7604` · offset `$13604`

| Selector and name | Provenance |
|---|---|
| [`$4BEB setPenY`](calls/4B.md#s4BEB) | Wilson |

- `04:7649` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- ◆ `04:7674` CALL · [`$489D PutXY`](calls/48.md#s489D)
- `04:78B3` CALL · [`$4BF4 PutAns`](calls/4B.md#s4BF4)

<a id="p04761B"></a>
### `04:761B` · offset `$1361B`

| Selector and name | Provenance |
|---|---|
| [`$4BEE setPenT`](calls/4B.md#s4BEE) | Wilson |

- `04:7641` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7651` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:765E` CALL
- `04:7684` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7939` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7953` CALL

<a id="p047671"></a>
### `04:7671` · offset `$13671`

| Selector and name | Provenance |
|---|---|
| [`$489D PutXY`](calls/48.md#s489D) | WikiTI, Wilson |

- `00:3523` FARJUMP
- `03:686D` JP via gate `00:3523` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- `03:6872` JP via gate `00:3523` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- `04:48D4` JP · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:497A` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- ◆ `04:4A0A` JP · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4A38` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:766E` fallthrough · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7682` JR · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7925` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:799A` JP · [`$4816 COORDISP`](calls/48.md#s4816)

<a id="p0477FC"></a>
### `04:77FC` · offset `$137FC`

| Selector and name | Provenance |
|---|---|
| [`$4BF1 TAN_EQU_DISP`](calls/4B.md#s4BF1) | Wilson |

- `04:4AB2` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)

<a id="p047821"></a>
### `04:7821` · offset `$13821`

| Selector and name | Provenance |
|---|---|
| [`$48A0 PUTEQUNO`](calls/48.md#s48A0) | Wilson |

- `00:3517` FARCALL
- `03:6817` CALL via gate `00:3517` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- `03:6865` CALL via gate `00:3517` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- `04:456B` CALL · [`$480A GrRedisp`](calls/48.md#s480A)
- `04:48FB` CALL · [`$4816 COORDISP`](calls/48.md#s4816)
- ◆ `04:4A49` CALL · [`$4BBB FINISHSPEC`](calls/4B.md#s4BBB)
- `04:4F94` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)

<a id="p0478A0"></a>
### `04:78A0` · offset `$138A0`

| Selector and name | Provenance |
|---|---|
| [`$4BF4 PutAns`](calls/4B.md#s4BF4) | Wilson |

- `04:642A` JP

<a id="p0479A0"></a>
### `04:79A0` · offset `$139A0`

| Selector and name | Provenance |
|---|---|
| [`$4BF7 DispOP1A`](calls/4B.md#s4BF7) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p047AD5"></a>
### `04:7AD5` · offset `$13AD5`

| Selector and name | Provenance |
|---|---|
| [`$48A3 PDspGrph`](calls/48.md#s48A3) | TI, TI SDK, Wilson |

- `00:354D` FARCALL
- `03:6E1E` CALL via gate `00:354D` · [`$47D4 CircCmd`](calls/47.md#s47D4)
- ◆ `04:7B3B` CALL · [`$48AC LineCmd`](calls/48.md#s48AC)
- ◆ `04:7B4D` CALL · [`$48AF UnLineCmd`](calls/48.md#s48AF)
- ◆ `04:7B85` CALL · [`$48B2 PointCmd`](calls/48.md#s48B2)
- ◆ `04:7BBE` CALL · [`$48B8 PixelCmd`](calls/48.md#s48B8)
- ◆ `04:7D37` CALL · [`$48BE DRAWCMD_INIT`](calls/48.md#s48BE)
- ◆ `04:7DCC` CALL · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- ◆ `04:7F48` CALL · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `05:5B9B` CALL via gate `00:354D` · [`$48DC DspCurTbl`](calls/48.md#s48DC)
- `07:7165` CALL via gate `00:354D` · [`$48CA STATSHADE`](calls/48.md#s48CA)

<a id="p047B0F"></a>
### `04:7B0F` · offset `$13B0F`

| Selector and name | Provenance |
|---|---|
| [`$48A6 HorizCmd`](calls/48.md#s48A6) | TI, TI SDK, Wilson |

- `04:7FEB` JP

<a id="p047B26"></a>
### `04:7B26` · offset `$13B26`

| Selector and name | Provenance |
|---|---|
| [`$48A9 VertCmd`](calls/48.md#s48A9) | TI, TI SDK, Wilson |

- `04:7CE6` CALL · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7FD7` JP

<a id="p047B3B"></a>
### `04:7B3B` · offset `$13B3B`

| Selector and name | Provenance |
|---|---|
| [`$48AC LineCmd`](calls/48.md#s48AC) | TI, TI SDK, Wilson |

- ◆ `04:7B24` JR · [`$48A6 HorizCmd`](calls/48.md#s48A6)
- `04:7B38` fallthrough · [`$48A9 VertCmd`](calls/48.md#s48A9)
- `04:7FCD` JP

<a id="p047B4D"></a>
### `04:7B4D` · offset `$13B4D`

| Selector and name | Provenance |
|---|---|
| [`$48AF UnLineCmd`](calls/48.md#s48AF) | TI, TI SDK, Wilson |

- `04:7FD2` JP

<a id="p047B83"></a>
### `04:7B83` · offset `$13B83`

| Selector and name | Provenance |
|---|---|
| [`$48B2 PointCmd`](calls/48.md#s48B2) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p047BB8"></a>
### `04:7BB8` · offset `$13BB8`

| Selector and name | Provenance |
|---|---|
| [`$48B5 PixelTest`](calls/48.md#s48B5) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p047BBD"></a>
### `04:7BBD` · offset `$13BBD`

| Selector and name | Provenance |
|---|---|
| [`$48B8 PixelCmd`](calls/48.md#s48B8) | Wilson |

- `04:7FE1` JP

<a id="p047C07"></a>
### `04:7C07` · offset `$13C07`

| Selector and name | Provenance |
|---|---|
| [`$4BFA MATHTANLN`](calls/4B.md#s4BFA) | Wilson |

- `04:4A8E` CALL · [`$4810 GRDECODA`](calls/48.md#s4810)

<a id="p047C14"></a>
### `04:7C14` · offset `$13C14`

| Selector and name | Provenance |
|---|---|
| [`$48BB TanLnF`](calls/48.md#s48BB) | TI, TI SDK, Wilson |

- `04:7C11` fallthrough · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7FF0` JP

<a id="p047D37"></a>
### `04:7D37` · offset `$13D37`

| Selector and name | Provenance |
|---|---|
| [`$48BE DRAWCMD_INIT`](calls/48.md#s48BE) | Wilson |

- ◆ `04:7D5C` CALL · [`$48C1 DrawCmd`](calls/48.md#s48C1)

<a id="p047D5C"></a>
### `04:7D5C` · offset `$13D5C`

| Selector and name | Provenance |
|---|---|
| [`$48C1 DrawCmd`](calls/48.md#s48C1) | TI, TI SDK, Wilson |

- ◆ `04:7C94` CALL · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7FFA` JP

<a id="p047D94"></a>
### `04:7D94` · offset `$13D94`

| Selector and name | Provenance |
|---|---|
| [`$4BFD ENDDRAW`](calls/4B.md#s4BFD) | Wilson |

- ◆ `04:7D85` JR · [`$48C1 DrawCmd`](calls/48.md#s48C1)
- ◆ `04:7F27` JP · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7FB0` JP · [`$48C7 InvCmd`](calls/48.md#s48C7)

<a id="p047DB9"></a>
### `04:7DB9` · offset `$13DB9`

| Selector and name | Provenance |
|---|---|
| [`$48C4 SHADECMD`](calls/48.md#s48C4) | Wilson |

- ◆ `04:7FE6` JP

<a id="p047F36"></a>
### `04:7F36` · offset `$13F36`

| Selector and name | Provenance |
|---|---|
| [`$48C7 InvCmd`](calls/48.md#s48C7) | TI, TI SDK, Wilson |

- `04:7FF5` JP

<a id="p05456A"></a>
### `05:456A` · offset `$1456A`

| Selector and name | Provenance |
|---|---|
| [`$48CD dspmattable`](calls/48.md#s48CD) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0546C1"></a>
### `05:46C1` · offset `$146C1`

| Selector and name | Provenance |
|---|---|
| [`$4FA5 EmitDecimalByte`](calls/4F.md#s4FA5) | Research |

- `05:4687` CALL

<a id="p055285"></a>
### `05:5285` · offset `$15285`

| Selector and name | Provenance |
|---|---|
| [`$48D0 dsplsts`](calls/48.md#s48D0) | Wilson |

- ◆ `05:4898` CALL
- `05:56E7` JP

<a id="p055687"></a>
### `05:5687` · offset `$15687`

| Selector and name | Provenance |
|---|---|
| [`$48D3 CloseEditBuf`](calls/48.md#s48D3) | TI, TI SDK |

- `00:333D` FARCALL
- `04:4593` CALL via gate `00:333D`
- `04:5CAD` CALL via gate `00:333D` · [`$482B GRPUTAWAY`](calls/48.md#s482B)
- `05:5123` CALL
- `05:514A` CALL
- ◆ `05:58A1` CALL
- `05:5982` CALL

<a id="p0558C6"></a>
### `05:58C6` · offset `$158C6`

| Selector and name | Provenance |
|---|---|
| [`$48D6 parseEditBuf`](calls/48.md#s48D6) | Wilson |

- `05:56AC` CALL

<a id="p055AFB"></a>
### `05:5AFB` · offset `$15AFB`

| Selector and name | Provenance |
|---|---|
| [`$48D9 PutSM`](calls/48.md#s48D9) | WikiTI |

- ◆ `05:70CE` CALL · [`$48F7 dispListNameY`](calls/48.md#s48F7)
- `05:74FB` CALL
- ◆ `05:755C` JP

<a id="p055B77"></a>
### `05:5B77` · offset `$15B77`

| Selector and name | Provenance |
|---|---|
| [`$48DC DspCurTbl`](calls/48.md#s48DC) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p055BB1"></a>
### `05:5BB1` · offset `$15BB1`

| Selector and name | Provenance |
|---|---|
| [`$48DF DSPGRTBL`](calls/48.md#s48DF) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p055C3C"></a>
### `05:5C3C` · offset `$15C3C`

| Selector and name | Provenance |
|---|---|
| [`$48E2 zeroTemplate`](calls/48.md#s48E2) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p056214"></a>
### `05:6214` · offset `$16214`

| Selector and name | Provenance |
|---|---|
| [`$48E5 settblrefs`](calls/48.md#s48E5) | Wilson |

- `05:6E97` JP · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- `05:6F3F` CALL · [`$48F4 TBLTRACE`](calls/48.md#s48F4)

<a id="p056368"></a>
### `05:6368` · offset `$16368`

| Selector and name | Provenance |
|---|---|
| [`$48E8 dispTblBot`](calls/48.md#s48E8) | Wilson |

- ◆ `05:61DA` CALL

<a id="p0564A5"></a>
### `05:64A5` · offset `$164A5`

| Selector and name | Provenance |
|---|---|
| [`$48EB DispTblTop`](calls/48.md#s48EB) | Wilson |

- ◆ `05:61D1` CALL

<a id="p0566EA"></a>
### `05:66EA` · offset `$166EA`

| Selector and name | Provenance |
|---|---|
| [`$48EE dispTblbody`](calls/48.md#s48EE) | Wilson |

- ◆ `05:61D7` CALL

<a id="p056BA7"></a>
### `05:6BA7` · offset `$16BA7`

| Selector and name | Provenance |
|---|---|
| [`$48F1 VPUTBLANK`](calls/48.md#s48F1) | Wilson |

- `00:351D` FARCALL
- `03:685C` CALL via gate `00:351D` · [`$47B0 SPLOTCOORD`](calls/47.md#s47B0)
- ◆ `05:4324` JP
- ◆ `05:6339` JP
- `05:6350` JP
- `05:6B93` JR
- `1B:5B33` CALL via gate `00:351D` · [`$4CD2 RenderBeforeCursor`](calls/4C.md#s4CD2), [`$4CF0 LocatePreviousEditorToken`](calls/4C.md#s4CF0)
- `1B:5B77` CALL via gate `00:351D` · [`$4CCF BlankToEditorEdge`](calls/4C.md#s4CCF)
- `1B:5BAB` CALL via gate `00:351D`
- `1B:5BAE` CALL via gate `00:351D`
- `1B:5BB1` CALL via gate `00:351D`
- `1B:5CC7` CALL via gate `00:351D` · [`$4CCC RenderEditorTail`](calls/4C.md#s4CCC)

<a id="p056E39"></a>
### `05:6E39` · offset `$16E39`

| Selector and name | Provenance |
|---|---|
| [`$48F4 TBLTRACE`](calls/48.md#s48F4) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0570A9"></a>
### `05:70A9` · offset `$170A9`

| Selector and name | Provenance |
|---|---|
| [`$48F7 dispListNameY`](calls/48.md#s48F7) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0571EE"></a>
### `05:71EE` · offset `$171EE`

| Selector and name | Provenance |
|---|---|
| [`$4FA2 ComparePlotType2`](calls/4F.md#s4FA2) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p057403"></a>
### `05:7403` · offset `$17403`

| Selector and name | Provenance |
|---|---|
| [`$48FA CurNameLength`](calls/48.md#s48FA) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p057450"></a>
### `05:7450` · offset `$17450`

| Selector and name | Provenance |
|---|---|
| [`$4F9F CompareMasked92C5`](calls/4F.md#s4F9F) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p057482"></a>
### `05:7482` · offset `$17482`

| Selector and name | Provenance |
|---|---|
| [`$48FD NameToBuf`](calls/48.md#s48FD) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p057970"></a>
### `05:7970` · offset `$17970`

| Selector and name | Provenance |
|---|---|
| [`$508C ReadIXPlusBC`](calls/50.md#s508C) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p05797A"></a>
### `05:797A` · offset `$1797A`

| Selector and name | Provenance |
|---|---|
| [`$45BB curBlink`](calls/45.md#s45BB) | Wilson |

- `00:00E3` CALL via gate `00:3FAF`
- `00:3FAF` FARCALL

<a id="p057994"></a>
### `05:7994` · offset `$17994`

| Selector and name | Provenance |
|---|---|
| [`$45BE CursorOff`](calls/45.md#s45BE) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 4 sites for $45BE, including NoteFlio.8xk at `15:40B2` (1×), easydata.8xk at `15:43DB` (1×), startup.8xk at `15:5374` (1×).

- `00:03C9` CALL via gate `00:3F19` · [`$401B coorMon`](calls/40.md#s401B)
- `00:0433` CALL via gate `00:3F19` · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:3F19` FARCALL
- `03:687F` CALL via gate `00:3F19` · [`$47B3 SPLOTRIGHT`](calls/47.md#s47B3)
- `03:68D6` CALL via gate `00:3F19` · [`$47B6 SPLOTLEFT`](calls/47.md#s47B6)
- `04:4811` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4A40` CALL via gate `00:3F19` · [`$4BBB FINISHSPEC`](calls/4B.md#s4BBB)
- `04:4A5D` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4F29` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5248` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:52E5` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:53A4` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$4BBE TRCYFUNC`](calls/4B.md#s4BBE), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5445` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:54B8` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5581` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5762` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57A1` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57C4` CALL via gate `00:3F19` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5CB3` CALL via gate `00:3F19` · [`$482B GRPUTAWAY`](calls/48.md#s482B)
- `04:5CD6` CALL via gate `00:3F19` · [`$4BC7 GRPPutAway`](calls/4B.md#s4BC7)
- `04:7928` CALL via gate `00:3F19` · [`$4816 COORDISP`](calls/48.md#s4816)
- `1B:5433` CALL via gate `00:3F19` · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B), [`$4C1E DialogStartGetKey`](calls/4C.md#s4C1E), [`$4C21 StartDialog_Override`](calls/4C.md#s4C21), [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E)
- `1B:5825` CALL via gate `00:3F19`
- `1B:69FA` CALL via gate `00:3F19` · [`$4E25 ResolveCellNeighbor`](calls/4E.md#s4E25)
- `1B:7186` CALL via gate `00:3F19` · [`$4D56 InitializeMouseState`](calls/4D.md#s4D56)
- `1C:65D9` CALL via gate `00:3F19`

<a id="p0579C3"></a>
### `05:79C3` · offset `$179C3`

| Selector and name | Provenance |
|---|---|
| [`$45C1 hideCursor`](calls/45.md#s45C1) | Wilson |

- `00:0895` CALL via gate `00:3E95` · [`$5008 PowerOff`](calls/50.md#s5008)
- `00:3E95` FARCALL
- ◆ `05:7992` JR · [`$45BB curBlink`](calls/45.md#s45BB)
- ◆ `05:799C` JR · [`$45BE CursorOff`](calls/45.md#s45BE)
- ◆ `05:79BF` fallthrough · [`$45BE CursorOff`](calls/45.md#s45BE)

<a id="p057A44"></a>
### `05:7A44` · offset `$17A44`

| Selector and name | Provenance |
|---|---|
| [`$45C4 CursorOn`](calls/45.md#s45C4) | TI, TI SDK, WikiTI, Wilson |

- `00:03D2` CALL via gate `00:3F2B` · [`$401E Mon`](calls/40.md#s401E)
- `00:3F2B` FARCALL
- `19:43CD` CALL via gate `00:3F2B`
- `19:45D2` CALL via gate `00:3F2B`
- `1B:5429` CALL via gate `00:3F2B` · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B), [`$4C1E DialogStartGetKey`](calls/4C.md#s4C1E), [`$4C21 StartDialog_Override`](calls/4C.md#s4C21), [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E)
- `1B:69E8` CALL via gate `00:3F2B` · [`$4DE6 PrepareCellCursor`](calls/4D.md#s4DE6)

<a id="p057A54"></a>
### `05:7A54` · offset `$17A54`

| Selector and name | Provenance |
|---|---|
| [`$45C7 showCursor`](calls/45.md#s45C7) | Wilson |

- `00:313F` FARCALL
- `05:798F` JP · [`$45BB curBlink`](calls/45.md#s45BB)
- ◆ `05:7A50` fallthrough · [`$45C4 CursorOn`](calls/45.md#s45C4)
- `06:49D1` CALL via gate `00:313F` · [`$4972 GetKey`](calls/49.md#s4972)
- `1C:4395` CALL via gate `00:313F` · [`$4EFA Rec1stByte`](calls/4E.md#s4EFA)

<a id="p064344"></a>
### `06:4344` · offset `$18344`

| Selector and name | Provenance |
|---|---|
| [`$4903 BufLeft`](calls/49.md#s4903) | Wilson |

- ◆ `06:4504` CALL · [`$493F CursorLeft`](calls/49.md#s493F)
- ◆ `06:47D1` CALL · [`$495A DispHead`](calls/49.md#s495A)

<a id="p064378"></a>
### `06:4378` · offset `$18378`

| Selector and name | Provenance |
|---|---|
| [`$4906 BufRight`](calls/49.md#s4906) | Wilson |

- `00:36C1` FARCALL
- `03:48B2` CALL via gate `00:36C1` · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:48C8` CALL via gate `00:36C1` · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:48D1` CALL via gate `00:36C1` · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:4A7A` CALL via gate `00:36C1` · [`$4780 numError02`](calls/47.md#s4780)
- `03:4B73` CALL via gate `00:36C1`
- ◆ `06:4542` CALL · [`$4942 cursorRight`](calls/49.md#s4942)
- ◆ `06:464A` CALL · [`$4CD8 SeekErrorOffset`](calls/4C.md#s4CD8)
- ◆ `06:47DA` CALL · [`$495D DispTail`](calls/49.md#s495D)
- `1B:59AD` CALL via gate `00:36C1` · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- `1B:59D8` CALL via gate `00:36C1` · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- `1B:59E1` CALL via gate `00:36C1` · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)

<a id="p0643A1"></a>
### `06:43A1` · offset `$183A1`

| Selector and name | Provenance |
|---|---|
| [`$4909 bufInsert`](calls/49.md#s4909) | Wilson |

- `00:36EB` FARCALL
- `03:49F1` CALL via gate `00:36EB` · [`$4768 finsDisp`](calls/47.md#s4768)
- `06:46D4` CALL · [`$494E InsDisp`](calls/49.md#s494E)
- ◆ `06:5EED` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `18:77D9` CALL via gate `00:36EB`
- `18:77E1` CALL via gate `00:36EB`
- `18:7814` CALL via gate `00:36EB`
- `18:7822` CALL via gate `00:36EB`
- `18:782D` CALL via gate `00:36EB`

<a id="p0643BE"></a>
### `06:43BE` · offset `$183BE`

| Selector and name | Provenance |
|---|---|
| [`$490C bufQueueChar`](calls/49.md#s490C) | Wilson |

- ◆ `06:5D76` CALL · [`$49A8 MinToEdit`](calls/49.md#s49A8)
- ◆ `06:5D92` CALL · [`$49A8 MinToEdit`](calls/49.md#s49A8)
- ◆ `06:5DA5` CALL · [`$49A8 MinToEdit`](calls/49.md#s49A8)
- ◆ `06:5E19` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E2D` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E3F` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E49` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E60` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E72` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5E99` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5EAF` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5F1C` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5F29` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5F36` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `06:5F93` CALL

<a id="p0643F4"></a>
### `06:43F4` · offset `$183F4`

| Selector and name | Provenance |
|---|---|
| [`$490F BufReplace`](calls/49.md#s490F) | Wilson |

- `00:36E5` FARCALL
- `03:49E8` CALL via gate `00:36E5` · [`$4768 finsDisp`](calls/47.md#s4768)
- ◆ `06:4695` CALL · [`$494E InsDisp`](calls/49.md#s494E)

<a id="p064443"></a>
### `06:4443` · offset `$18443`

| Selector and name | Provenance |
|---|---|
| [`$4912 BufDelete`](calls/49.md#s4912) | Wilson |

- `00:36CD` FARCALL
- `03:4937` CALL via gate `00:36CD` · [`$475F Leftmore`](calls/47.md#s475F)
- `06:443D` CALL · [`$490F BufReplace`](calls/49.md#s490F)
- `06:48A7` CALL · [`$4900 jpromptcursor`](calls/49.md#s4900)
- `06:6E33` CALL
- `18:79D7` CALL via gate `00:36CD`

<a id="p06445C"></a>
### `06:445C` · offset `$1845C`

| Selector and name | Provenance |
|---|---|
| [`$4915 BUFPEEK`](calls/49.md#s4915) | Wilson |

- `00:36BB` FARCALL
- `03:48A6` CALL via gate `00:36BB` · [`$4759 CallCommon`](calls/47.md#s4759)
- ◆ `06:4403` CALL · [`$490F BufReplace`](calls/49.md#s490F)
- ◆ `06:4443` CALL · [`$4912 BufDelete`](calls/49.md#s4912)
- ◆ `06:44F2` CALL · [`$493C JcursorLast`](calls/49.md#s493C)
- `06:4558` CALL · [`$4942 cursorRight`](calls/49.md#s4942)
- ◆ `06:4688` CALL · [`$494E InsDisp`](calls/49.md#s494E)
- `1B:599F` CALL via gate `00:36BB` · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- `1B:5BD7` CALL via gate `00:36BB` · [`$4CF3 PrepareEditorCursor`](calls/4C.md#s4CF3)
- `1B:5C02` CALL via gate `00:36BB`
- `1B:5D36` CALL via gate `00:36BB` · [`$4CF6 InitializeEditorWithMode`](calls/4C.md#s4CF6)

<a id="p06445F"></a>
### `06:445F` · offset `$1845F`

| Selector and name | Provenance |
|---|---|
| [`$4918 BUFPEEK1`](calls/49.md#s4918) | Wilson |

- `00:3C55` FARCALL
- `01:62C6` CALL via gate `00:3C55` · [`$45A6 DispEOL`](calls/45.md#s45A6)
- `01:6306` CALL via gate `00:3C55` · [`$45A9 fdispEOL`](calls/45.md#s45A9)
- ◆ `06:445C` fallthrough · [`$4915 BUFPEEK`](calls/49.md#s4915)
- ◆ `06:47AE` CALL · [`$4957 DispEOW`](calls/49.md#s4957)
- `1B:5C66` CALL via gate `00:3C55` · [`$4CCC RenderEditorTail`](calls/4C.md#s4CCC)
- `1B:5FD9` CALL via gate `00:3C55` · [`$4D05 RedrawFollowingText`](calls/4D.md#s4D05)

<a id="p064463"></a>
### `06:4463` · offset `$18463`

| Selector and name | Provenance |
|---|---|
| [`$491B BUFPEEK2`](calls/49.md#s491B) | Wilson |

- `00:3187` FARCALL
- `05:6BD1` CALL via gate `00:3187`
- `05:6FF7` CALL via gate `00:3187` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- ◆ `06:445F` fallthrough · [`$4918 BUFPEEK1`](calls/49.md#s4918)
- ◆ `06:7206` CALL · [`$49D5 DispForward`](calls/49.md#s49D5)
- ◆ `06:72E8` CALL · [`$49DB stringwidth`](calls/49.md#s49DB)
- `1B:6222` CALL via gate `00:3187` · [`$4D20 RenderTailToBottom`](calls/4D.md#s4D20)

<a id="p064467"></a>
### `06:4467` · offset `$18467`

| Selector and name | Provenance |
|---|---|
| [`$491E BUFPEEK3`](calls/49.md#s491E) | Wilson |

- `00:3C31` FARCALL
- `01:6119` CALL via gate `00:3C31` · [`$4594 Get_Tok_Strng`](calls/45.md#s4594)
- `01:63ED` CALL via gate `00:3C31` · [`$45B8 finishoutput`](calls/45.md#s45B8)
- `03:4873` CALL via gate `00:3C31` · [`$475C CommonKeys`](calls/47.md#s475C)
- ◆ `06:4466` fallthrough · [`$491B BUFPEEK2`](calls/49.md#s491B)
- `06:51A8` CALL
- ◆ `06:5EE3` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- `18:50B8` CALL via gate `00:3C31` · [`$4A8F DisplayEquSmall`](calls/4A.md#s4A8F)
- `18:7EB5` CALL via gate `00:3C31`
- `1B:5945` CALL via gate `00:3C31` · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)

<a id="p064477"></a>
### `06:4477` · offset `$18477`

| Selector and name | Provenance |
|---|---|
| [`$4921 BufToBtm`](calls/49.md#s4921) | Wilson |

- ◆ `06:4849` CALL · [`$496C CloseEditEqu`](calls/49.md#s496C)

<a id="p064492"></a>
### `06:4492` · offset `$18492`

| Selector and name | Provenance |
|---|---|
| [`$4924 setupEditEqu`](calls/49.md#s4924) | Wilson |

- `00:3727` FARCALL
- `03:4C9E` CALL via gate `00:3727` · [`$4780 numError02`](calls/47.md#s4780)
- `1B:63E1` CALL via gate `00:3727` · [`$4CEA InitializeEquationEditor`](calls/4C.md#s4CEA)

<a id="p06449C"></a>
### `06:449C` · offset `$1849C`

| Selector and name | Provenance |
|---|---|
| [`$4927 BufToTop`](calls/49.md#s4927) | Wilson |

- `00:366D` FARCALL
- `03:461E` CALL via gate `00:366D` · [`$474D dispVarVal`](calls/47.md#s474D)
- `03:463F` CALL via gate `00:366D`
- `03:4841` CALL via gate `00:366D` · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:4851` CALL via gate `00:366D` · [`$4759 CallCommon`](calls/47.md#s4759)
- `03:4B69` CALL via gate `00:366D`
- `03:4CAA` CALL via gate `00:366D` · [`$4780 numError02`](calls/47.md#s4780)
- `06:4499` fallthrough · [`$4924 setupEditEqu`](calls/49.md#s4924)
- ◆ `06:4635` CALL · [`$4CD8 SeekErrorOffset`](calls/4C.md#s4CD8)
- ◆ `06:4840` CALL
- `06:6ED6` CALL
- `18:7827` CALL via gate `00:366D`
- `18:7A24` CALL via gate `00:366D`
- `1B:55AB` CALL via gate `00:366D`
- `1B:5869` CALL via gate `00:366D`
- `1B:587C` CALL via gate `00:366D`

<a id="p0644BE"></a>
### `06:44BE` · offset `$184BE`

| Selector and name | Provenance |
|---|---|
| [`$492A isEditFull`](calls/49.md#s492A) | Wilson |

- `00:3139` FARCALL
- `05:7AD1` CALL via gate `00:3139` · [`$45C7 showCursor`](calls/45.md#s45C7)
- ◆ `06:43A2` CALL · [`$4909 bufInsert`](calls/49.md#s4909)
- ◆ `06:4427` CALL · [`$490F BufReplace`](calls/49.md#s490F)

<a id="p0644C8"></a>
### `06:44C8` · offset `$184C8`

| Selector and name | Provenance |
|---|---|
| [`$4936 BufClear`](calls/49.md#s4936) | Wilson |

- `00:36DF` FARCALL
- `03:49CC` CALL via gate `00:36DF` · [`$4762 fDel`](calls/47.md#s4762)
- ◆ `06:5D29` CALL · [`$49A5 OP1toEdit`](calls/49.md#s49A5)
- ◆ `06:5D61` CALL · [`$49A8 MinToEdit`](calls/49.md#s49A8)
- ◆ `06:5DB9` CALL · [`$4D3B ResetAndQueueEditorText`](calls/4D.md#s4D3B)
- `06:6E7C` CALL
- `07:5B39` CALL via gate `00:36DF`
- `18:79F6` CALL via gate `00:36DF`
- `18:7A2D` CALL via gate `00:36DF`
- `19:4385` CALL via gate `00:36DF`

<a id="p0644D5"></a>
### `06:44D5` · offset `$184D5`

| Selector and name | Provenance |
|---|---|
| [`$4939 JcursorFirst`](calls/49.md#s4939) | Wilson |

- `06:6E14` JP

<a id="p0644EB"></a>
### `06:44EB` · offset `$184EB`

| Selector and name | Provenance |
|---|---|
| [`$493C JcursorLast`](calls/49.md#s493C) | Wilson |

- `06:6E19` JP

<a id="p0644FD"></a>
### `06:44FD` · offset `$184FD`

| Selector and name | Provenance |
|---|---|
| [`$493F CursorLeft`](calls/49.md#s493F) | Wilson |

- `00:3283` FARCALL
- ◆ `06:44D9` CALL · [`$4939 JcursorFirst`](calls/49.md#s4939)
- ◆ `06:45B7` CALL · [`$4945 cursorUp`](calls/49.md#s4945)
- ◆ `06:4881` JP · [`$4900 jpromptcursor`](calls/49.md#s4900)
- `06:48B2` CALL · [`$4900 jpromptcursor`](calls/49.md#s4900)
- `06:6D56` CALL
- `06:6E25` CALL
- `18:79C4` CALL via gate `00:3283`
- `1B:5ED8` CALL via gate `00:3283` · [`$4CFC SeekEditorStart`](calls/4C.md#s4CFC)

<a id="p06453B"></a>
### `06:453B` · offset `$1853B`

| Selector and name | Provenance |
|---|---|
| [`$4942 cursorRight`](calls/49.md#s4942) | Wilson |

- `00:3115` FARCALL
- ◆ `06:44EF` CALL · [`$493C JcursorLast`](calls/49.md#s493C)
- ◆ `06:4602` CALL · [`$4948 CursorDown`](calls/49.md#s4948)
- ◆ `06:4886` JP · [`$4900 jpromptcursor`](calls/49.md#s4900)
- `06:6D6F` CALL
- `1B:5F23` CALL via gate `00:3115` · [`$4CFF SeekEditorEnd`](calls/4C.md#s4CFF)

<a id="p0645A8"></a>
### `06:45A8` · offset `$185A8`

| Selector and name | Provenance |
|---|---|
| [`$4945 cursorUp`](calls/49.md#s4945) | Wilson |

- `06:488F` JP · [`$4900 jpromptcursor`](calls/49.md#s4900)
- `06:6D7B` JP
- `06:6E55` CALL
- `06:6EC7` CALL

<a id="p0645F4"></a>
### `06:45F4` · offset `$185F4`

| Selector and name | Provenance |
|---|---|
| [`$4948 CursorDown`](calls/49.md#s4948) | Wilson |

- `06:4898` JP · [`$4900 jpromptcursor`](calls/49.md#s4900)
- `06:6D02` CALL

<a id="p064635"></a>
### `06:4635` · offset `$18635`

| Selector and name | Provenance |
|---|---|
| [`$4CD8 SeekErrorOffset`](calls/4C.md#s4CD8) | Research |

- ◆ `06:4656` CALL · [`$494B cursorToOffset`](calls/49.md#s494B)
- `06:6B7A` CALL · [`$4FD5 JForceYEqu`](calls/4F.md#s4FD5)

<a id="p064656"></a>
### `06:4656` · offset `$18656`

| Selector and name | Provenance |
|---|---|
| [`$494B cursorToOffset`](calls/49.md#s494B) | Wilson |

- `00:30F7` FARCALL
- `18:7780` CALL via gate `00:30F7`
- `18:783A` CALL via gate `00:30F7`
- `1B:63E4` CALL via gate `00:30F7` · [`$4CEA InitializeEquationEditor`](calls/4C.md#s4CEA)

<a id="p064671"></a>
### `06:4671` · offset `$18671`

| Selector and name | Provenance |
|---|---|
| [`$494E InsDisp`](calls/49.md#s494E) | Wilson |

- `00:30FD` FARJUMP
- `06:492A` JP · [`$4900 jpromptcursor`](calls/49.md#s4900)
- `06:4956` CALL
- ◆ `06:6F04` CALL
- `18:7A56` JP via gate `00:30FD`

<a id="p0646DE"></a>
### `06:46DE` · offset `$186DE`

| Selector and name | Provenance |
|---|---|
| [`$4951 FDISPBOL1`](calls/49.md#s4951) | Wilson |

- `00:3C01` FARCALL
- `01:588F` CALL via gate `00:3C01` · [`$4519 putbuf1`](calls/45.md#s4519)

<a id="p0646FC"></a>
### `06:46FC` · offset `$186FC`

| Selector and name | Provenance |
|---|---|
| [`$4954 FDISPBOL`](calls/49.md#s4954) | Wilson |

- ◆ `06:46E1` JR · [`$4951 FDISPBOL1`](calls/49.md#s4951)

<a id="p064795"></a>
### `06:4795` · offset `$18795`

| Selector and name | Provenance |
|---|---|
| [`$4957 DispEOW`](calls/49.md#s4957) | WikiTI, Wilson |

- `00:3C4F` FARCALL
- `01:62BB` CALL via gate `00:3C4F` · [`$45A3 putcCheckScrolL`](calls/45.md#s45A3)
- ◆ `06:4659` JP · [`$494B cursorToOffset`](calls/49.md#s494B)
- ◆ `06:46CF` JP · [`$494E InsDisp`](calls/49.md#s494E)
- `18:79DA` CALL via gate `00:3C4F`
- `18:7ADB` CALL via gate `00:3C4F`

<a id="p0647D1"></a>
### `06:47D1` · offset `$187D1`

| Selector and name | Provenance |
|---|---|
| [`$495A DispHead`](calls/49.md#s495A) | WikiTI, Wilson |

- ◆ `06:47D8` JR

<a id="p0647DA"></a>
### `06:47DA` · offset `$187DA`

| Selector and name | Provenance |
|---|---|
| [`$495D DispTail`](calls/49.md#s495D) | WikiTI, Wilson |

- `00:30D3` FARCALL
- ◆ `06:47E1` JR
- `06:6BFB` CALL
- `06:6D18` CALL
- `18:786B` CALL via gate `00:30D3`
- `18:7A27` CALL via gate `00:30D3`

<a id="p0647E3"></a>
### `06:47E3` · offset `$187E3`

| Selector and name | Provenance |
|---|---|
| [`$4960 PutTokString`](calls/49.md#s4960) | TI, TI SDK, Wilson |

- ◆ `06:454F` CALL · [`$4942 cursorRight`](calls/49.md#s4942)
- ◆ `06:4650` CALL · [`$4CD8 SeekErrorOffset`](calls/4C.md#s4CD8)
- ◆ `06:47B5` CALL · [`$4957 DispEOW`](calls/49.md#s4957)
- ◆ `06:47DE` CALL · [`$495D DispTail`](calls/49.md#s495D)

<a id="p0647F4"></a>
### `06:47F4` · offset `$187F4`

| Selector and name | Provenance |
|---|---|
| [`$4963 setupEditCmd`](calls/49.md#s4963) | Wilson |

- `00:30D9` FARCALL
- `18:776B` CALL via gate `00:30D9`

<a id="p064825"></a>
### `06:4825` · offset `$18825`

| Selector and name | Provenance |
|---|---|
| [`$4966 setEmptyEditEqu`](calls/49.md#s4966) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p064826"></a>
### `06:4826` · offset `$18826`

| Selector and name | Provenance |
|---|---|
| [`$4969 SetEmptyEditPtr`](calls/49.md#s4969) | Wilson |

- `00:3679` FARCALL
- `03:465A` CALL via gate `00:3679` · [`$4750 RecallEd`](calls/47.md#s4750)
- `04:4FA0` CALL via gate `00:3679` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `06:4825` fallthrough · [`$4966 setEmptyEditEqu`](calls/49.md#s4966)
- `18:78F2` CALL via gate `00:3679`
- `18:7B11` CALL via gate `00:3679`
- `18:7D72` CALL via gate `00:3679`
- `1B:5866` CALL via gate `00:3679`

<a id="p064844"></a>
### `06:4844` · offset `$18844`

| Selector and name | Provenance |
|---|---|
| [`$496C CloseEditEqu`](calls/49.md#s496C) | TI, TI SDK, Wilson |

- `00:36F7` FARCALL
- `03:4A93` CALL via gate `00:36F7` · [`$476E CloseEditBufNoR`](calls/47.md#s476E)
- `05:568A` CALL via gate `00:36F7` · [`$48D3 CloseEditBuf`](calls/48.md#s48D3)
- ◆ `06:6F7D` CALL · [`$49C6 closeEquField`](calls/49.md#s49C6)
- `18:7879` CALL via gate `00:36F7`
- `18:78F5` CALL via gate `00:36F7`
- `18:78FA` CALL via gate `00:36F7`
- `18:7A6F` CALL via gate `00:36F7`
- `1B:51B4` CALL via gate `00:36F7`

<a id="p064871"></a>
### `06:4871` · offset `$18871`

| Selector and name | Provenance |
|---|---|
| [`$496F GetPrevTok`](calls/49.md#s496F) | Wilson |

- `00:3C3D` FARCALL
- `01:61F1` CALL via gate `00:3C3D` · [`$459D PUTBPATBUF`](calls/45.md#s459D)
- `01:6236` CALL via gate `00:3C3D` · [`$459A PUTBPATBUF2`](calls/45.md#s459A), [`$45A0 putbPAT`](calls/45.md#s45A0)
- ◆ `06:44E0` CALL · [`$4939 JcursorFirst`](calls/49.md#s4939)
- `06:45DF` CALL · [`$4945 cursorUp`](calls/49.md#s4945)
- ◆ `06:471B` CALL · [`$4951 FDISPBOL1`](calls/49.md#s4951), [`$4954 FDISPBOL`](calls/49.md#s4954)
- `1B:5AFD` CALL via gate `00:3C3D` · [`$4CD2 RenderBeforeCursor`](calls/4C.md#s4CD2), [`$4CF0 LocatePreviousEditorToken`](calls/4C.md#s4CF0)
- `1B:5DE1` CALL via gate `00:3C3D`
- `1B:5E22` CALL via gate `00:3C3D` · [`$4CD5 MeasureEditorToken`](calls/4C.md#s4CD5), [`$4CF9 DrawEditorTokenBackward`](calls/4C.md#s4CF9)
- `1B:5F00` CALL via gate `00:3C3D` · [`$4CFC SeekEditorStart`](calls/4C.md#s4CFC)
- `1B:6011` CALL via gate `00:3C3D` · [`$4D0B RedrawAfterInsert`](calls/4D.md#s4D0B)
- `1B:6014` CALL via gate `00:3C3D` · [`$4D0B RedrawAfterInsert`](calls/4D.md#s4D0B)

<a id="p06487F"></a>
### `06:487F` · offset `$1887F`

| Selector and name | Provenance |
|---|---|
| [`$4900 jpromptcursor`](calls/49.md#s4900) | Wilson |

- `00:31E1` FARJUMP
- `18:799E` JP via gate `00:31E1`
- `18:79A3` JP via gate `00:31E1`
- `18:79A8` JP via gate `00:31E1`
- `18:79AD` JP via gate `00:31E1`
- `18:79CC` JP via gate `00:31E1`

<a id="p064987"></a>
### `06:4987` · offset `$18987`

| Selector and name | Provenance |
|---|---|
| [`$500B GetKeyRetOff`](calls/50.md#s500B) | WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p06498B"></a>
### `06:498B` · offset `$1898B`

| Selector and name | Provenance |
|---|---|
| [`$4972 GetKey`](calls/49.md#s4972) | TI, TI SDK, WikiTI |

**[Application callers](applications.md#sitelist)** 29 sites for $4972, including Omnicalc at `15:41C7` (2×), Omnicalc at `15:4271` (1×), Graph3 at `15:44C1` (1×).

- `00:040F` CALL via gate `00:3F3D` · [`$401E Mon`](calls/40.md#s401E)
- `00:0A28` CALL via gate `00:3F3D`
- `00:3F3D` FARCALL
- ◆ `06:4987` fallthrough · [`$500B GetKeyRetOff`](calls/50.md#s500B)
- `18:7F6C` CALL via gate `00:3F3D`
- `18:7F9E` CALL via gate `00:3F3D` · [`$4E64 WaitAfterResult`](calls/4E.md#s4E64)
- `19:501E` CALL via gate `00:3F3D` · [`$45CD PullDownChk`](calls/45.md#s45CD), [`$45DC LoadMenuNumL`](calls/45.md#s45DC), [`$45DF MenCatRet`](calls/45.md#s45DF)
- `1B:542C` CALL via gate `00:3F3D` · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B), [`$4C1E DialogStartGetKey`](calls/4C.md#s4C1E), [`$4C21 StartDialog_Override`](calls/4C.md#s4C21), [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E)
- `1B:69F3` CALL via gate `00:3F3D` · [`$4DE3 startnewcell`](calls/4D.md#s4DE3)
- `1C:45CF` CALL via gate `00:3F3D` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:48B3` CALL via gate `00:3F3D`
- `1C:58DF` CALL via gate `00:3F3D` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5988` CALL via gate `00:3F3D` · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:71AC` CALL via gate `00:3F3D`
- `1D:62D6` CALL via gate `00:3F3D`

<a id="p064CA0"></a>
### `06:4CA0` · offset `$18CA0`

| Selector and name | Provenance |
|---|---|
| [`$4975 canIndic`](calls/49.md#s4975) | Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $4975, including chihelp.8xk at `15:5A7A` (1×), ctlghelp.8xk at `15:5B00` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p064D0E"></a>
### `06:4D0E` · offset `$18D0E`

| Selector and name | Provenance |
|---|---|
| [`$4978 LCD_DRIVERON`](calls/49.md#s4978) | TI, Wilson |

- `00:0AD9` CALL via gate `00:3F07`
- `00:0B59` CALL via gate `00:3F07`
- `00:3F07` FARCALL
- `19:41AF` CALL via gate `00:3F07`
- `19:4290` CALL via gate `00:3F07`
- `1C:7E36` CALL via gate `00:3F07`
- `1C:7E54` CALL via gate `00:3F07`

<a id="p064D7B"></a>
### `06:4D7B` · offset `$18D7B`

| Selector and name | Provenance |
|---|---|
| [`$497B DFMIN2`](calls/49.md#s497B) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0650E5"></a>
### `06:50E5` · offset `$190E5`

| Selector and name | Provenance |
|---|---|
| [`$497E FormDisp`](calls/49.md#s497E) | WikiTI |

- `00:302B` FARCALL
- `18:7949` CALL via gate `00:302B`
- `18:7F96` CALL via gate `00:302B` · [`$4E64 WaitAfterResult`](calls/4E.md#s4E64)

<a id="p0652C2"></a>
### `06:52C2` · offset `$192C2`

| Selector and name | Provenance |
|---|---|
| [`$4981 formMatrix`](calls/49.md#s4981) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0652E1"></a>
### `06:52E1` · offset `$192E1`

| Selector and name | Provenance |
|---|---|
| [`$4984 wscrollLeft`](calls/49.md#s4984) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0652EF"></a>
### `06:52EF` · offset `$192EF`

| Selector and name | Provenance |
|---|---|
| [`$4987 wscrollUp`](calls/49.md#s4987) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0652FD"></a>
### `06:52FD` · offset `$192FD`

| Selector and name | Provenance |
|---|---|
| [`$498A wscrollDown`](calls/49.md#s498A) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p06530B"></a>
### `06:530B` · offset `$1930B`

| Selector and name | Provenance |
|---|---|
| [`$498D wscrollRight`](calls/49.md#s498D) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p065572"></a>
### `06:5572` · offset `$19572`

| Selector and name | Provenance |
|---|---|
| [`$4990 FormEReal`](calls/49.md#s4990) | TI, TI SDK, Wilson |

- `00:3661` FARCALL
- `03:4589` CALL via gate `00:3661` · [`$474A setTitlE`](calls/47.md#s474A), [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `04:79A9` CALL via gate `00:3661` · [`$4BF7 DispOP1A`](calls/4B.md#s4BF7)
- `05:5678` CALL via gate `00:3661`
- `1B:528F` CALL via gate `00:3661`

<a id="p06558E"></a>
### `06:558E` · offset `$1958E`

| Selector and name | Provenance |
|---|---|
| [`$4993 formERealTOK`](calls/49.md#s4993) | Wilson |

- `00:32CB` FARCALL
- `04:7C3C` CALL via gate `00:32CB` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7C48` CALL via gate `00:32CB` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7C63` CALL via gate `00:32CB` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7C7E` CALL via gate `00:32CB` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `1A:742F` CALL via gate `00:32CB`

<a id="p06559F"></a>
### `06:559F` · offset `$1959F`

| Selector and name | Provenance |
|---|---|
| [`$50AA FormBase`](calls/50.md#s50AA) | TI, TI SDK, Wilson |

- ◆ `06:50F0` CALL · [`$497E FormDisp`](calls/49.md#s497E)
- ◆ `06:5C44` CALL
- ◆ `06:5F3C` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)
- ◆ `06:5FAC` CALL · [`$49BA DISP_INTERVAL`](calls/49.md#s49BA)
- ◆ `06:5FBC` CALL · [`$49BA DISP_INTERVAL`](calls/49.md#s49BA)

<a id="p0655C5"></a>
### `06:55C5` · offset `$195C5`

| Selector and name | Provenance |
|---|---|
| [`$50AD FormatBaseContinuation`](calls/50.md#s50AD) | Research |

- `06:55C2` fallthrough · [`$50AA FormBase`](calls/50.md#s50AA)
- `06:55D7` JR
- `06:5789` JP

<a id="p065636"></a>
### `06:5636` · offset `$19636`

| Selector and name | Provenance |
|---|---|
| [`$4C3F StrLength`](calls/4C.md#s4C3F) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $4C3F, including PlySmlt2.8xk at `15:4FDB` (4×), conicgrz.8xk at `14:4FA3` (2×).

- ◆ `06:5634` fallthrough · [`$4996 FormDCplx`](calls/49.md#s4996), [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)

<a id="p0657EE"></a>
### `06:57EE` · offset `$197EE`

| Selector and name | Provenance |
|---|---|
| [`$4996 FormDCplx`](calls/49.md#s4996) | TI, TI SDK, Wilson |

- `06:510C` CALL · [`$497E FormDisp`](calls/49.md#s497E)
- `06:52A1` CALL
- `06:5408` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5424` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5471` CALL · [`$497E FormDisp`](calls/49.md#s497E), [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)

<a id="p0658EA"></a>
### `06:58EA` · offset `$198EA`

| Selector and name | Provenance |
|---|---|
| [`$4999 FormReal`](calls/49.md#s4999) | TI, TI SDK, Wilson |

- `00:3295` FARCALL
- `05:476D` CALL via gate `00:3295`
- ◆ `06:5579` CALL · [`$4990 FormEReal`](calls/49.md#s4990)
- ◆ `06:5592` CALL · [`$4993 formERealTOK`](calls/49.md#s4993)
- ◆ `06:55CE` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `06:55FF` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `06:5614` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:56DA` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- ◆ `06:574D` CALL · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `18:7D28` CALL via gate `00:3295`
- `1A:7B34` CALL via gate `00:3295` · [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC)

<a id="p065BC2"></a>
### `06:5BC2` · offset `$19BC2`

| Selector and name | Provenance |
|---|---|
| [`$499C formScrollUp`](calls/49.md#s499C) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p065C88"></a>
### `06:5C88` · offset `$19C88`

| Selector and name | Provenance |
|---|---|
| [`$499F setwinabove`](calls/49.md#s499F) | Wilson |

- `00:3C07` FARCALL
- `01:59B2` CALL via gate `00:3C07` · [`$452B setNumWindow`](calls/45.md#s452B)
- `06:5CC1` JR

<a id="p065D04"></a>
### `06:5D04` · offset `$19D04`

| Selector and name | Provenance |
|---|---|
| [`$49A2 disarmScroll`](calls/49.md#s49A2) | Wilson |

- `00:3055` FARCALL
- `18:787C` CALL via gate `00:3055`
- `18:78FD` CALL via gate `00:3055`
- `18:7A72` CALL via gate `00:3055`
- `18:7FCE` CALL via gate `00:3055` · [`$4E64 WaitAfterResult`](calls/4E.md#s4E64)

<a id="p065D29"></a>
### `06:5D29` · offset `$19D29`

| Selector and name | Provenance |
|---|---|
| [`$49A5 OP1toEdit`](calls/49.md#s49A5) | WikiTI, Wilson |

- `00:3667` FARCALL
- `03:4613` CALL via gate `00:3667`
- `1B:55A8` CALL via gate `00:3667`

<a id="p065D61"></a>
### `06:5D61` · offset `$19D61`

| Selector and name | Provenance |
|---|---|
| [`$49A8 MinToEdit`](calls/49.md#s49A8) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p065DB4"></a>
### `06:5DB4` · offset `$19DB4`

| Selector and name | Provenance |
|---|---|
| [`$49AB rclVarToEdit`](calls/49.md#s49AB) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p065DB7"></a>
### `06:5DB7` · offset `$19DB7`

| Selector and name | Provenance |
|---|---|
| [`$49AE rclVarToEditPtR`](calls/49.md#s49AE) | Wilson |

- `06:5DB4` fallthrough · [`$49AB rclVarToEdit`](calls/49.md#s49AB)

<a id="p065DB8"></a>
### `06:5DB8` · offset `$19DB8`

| Selector and name | Provenance |
|---|---|
| [`$4D3B ResetAndQueueEditorText`](calls/4D.md#s4D3B) | Research |

- `00:3061` FARCALL
- ◆ `06:5DB7` fallthrough · [`$49AE rclVarToEditPtR`](calls/49.md#s49AE)
- ◆ `06:5DD2` JR · [`$49B1 RCLENTRYTOEDIT`](calls/49.md#s49B1)
- `1B:5879` CALL via gate `00:3061`

<a id="p065DD0"></a>
### `06:5DD0` · offset `$19DD0`

| Selector and name | Provenance |
|---|---|
| [`$49B1 RCLENTRYTOEDIT`](calls/49.md#s49B1) | Wilson |

- `06:6ECF` CALL

<a id="p065DEE"></a>
### `06:5DEE` · offset `$19DEE`

| Selector and name | Provenance |
|---|---|
| [`$49B4 rclToQueue`](calls/49.md#s49B4) | Wilson |

- `00:3733` FARCALL
- `03:4E40` CALL via gate `00:3733` · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- ◆ `06:5DC1` CALL · [`$4D3B ResetAndQueueEditorText`](calls/4D.md#s4D3B)
- `06:78D7` CALL
- `07:5C6C` CALL via gate `00:3733` · [`$4A6E RCLREGEQ_CALL`](calls/4A.md#s4A6E), [`$4A71 RclRegEq`](calls/4A.md#s4A71), [`$4A74 initNamePrompt`](calls/4A.md#s4A74)

<a id="p065F49"></a>
### `06:5F49` · offset `$19F49`

| Selector and name | Provenance |
|---|---|
| [`$49B7 FORMTOTOK`](calls/49.md#s49B7) | Wilson |

- ◆ `06:5595` CALL · [`$4993 formERealTOK`](calls/49.md#s4993)
- ◆ `06:5F3F` CALL · [`$49B4 rclToQueue`](calls/49.md#s49B4)

<a id="p065F9D"></a>
### `06:5F9D` · offset `$19F9D`

| Selector and name | Provenance |
|---|---|
| [`$49BA DISP_INTERVAL`](calls/49.md#s49BA) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p065FCA"></a>
### `06:5FCA` · offset `$19FCA`

| Selector and name | Provenance |
|---|---|
| [`$49BD DisplstName`](calls/49.md#s49BD) | Wilson |

- `00:320B` FARCALL
- `05:5191` CALL via gate `00:320B`
- `05:51FA` CALL via gate `00:320B`

<a id="p065FFF"></a>
### `06:5FFF` · offset `$19FFF`

| Selector and name | Provenance |
|---|---|
| [`$49C0 dispSLstNameHL`](calls/49.md#s49C0) | Wilson |

- ◆ `06:5FD6` CALL · [`$49BD DisplstName`](calls/49.md#s49BD)

<a id="p066ABA"></a>
### `06:6ABA` · offset `$1AABA`

| Selector and name | Provenance |
|---|---|
| [`$4FD5 JForceYEqu`](calls/4F.md#s4FD5) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p066F50"></a>
### `06:6F50` · offset `$1AF50`

| Selector and name | Provenance |
|---|---|
| [`$49C3 EditEqu`](calls/49.md#s49C3) | Wilson |

- ◆ `06:6F67` CALL

<a id="p066F7A"></a>
### `06:6F7A` · offset `$1AF7A`

| Selector and name | Provenance |
|---|---|
| [`$49C6 closeEquField`](calls/49.md#s49C6) | Wilson |

- `06:6BFE` CALL
- `06:6D1B` CALL
- `06:6D87` CALL
- ◆ `06:6F35` CALL

<a id="p066F81"></a>
### `06:6F81` · offset `$1AF81`

| Selector and name | Provenance |
|---|---|
| [`$49C9 AutoSelect`](calls/49.md#s49C9) | Wilson |

- `06:6E41` JP
- ◆ `06:6E8C` JP
- `06:6EE9` JP
- ◆ `06:6F13` CALL
- `06:7311` CALL

<a id="p067122"></a>
### `06:7122` · offset `$1B122`

| Selector and name | Provenance |
|---|---|
| [`$49CC DISPYEOS`](calls/49.md#s49CC) | Wilson |

- ◆ `06:6B40` CALL · [`$4FD5 JForceYEqu`](calls/4F.md#s4FD5)
- `06:6DFD` CALL
- `06:6E3A` CALL
- `06:6E7F` CALL
- `06:6EE4` CALL

<a id="p067191"></a>
### `06:7191` · offset `$1B191`

| Selector and name | Provenance |
|---|---|
| [`$49CF dispNumEOS`](calls/49.md#s49CF) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0671EC"></a>
### `06:71EC` · offset `$1B1EC`

| Selector and name | Provenance |
|---|---|
| [`$49D2 GetEndVar`](calls/49.md#s49D2) | WikiTI |

- ◆ `06:716D` CALL · [`$49CC DISPYEOS`](calls/49.md#s49CC)
- `06:71C9` CALL · [`$49CF dispNumEOS`](calls/49.md#s49CF)

<a id="p0671FC"></a>
### `06:71FC` · offset `$1B1FC`

| Selector and name | Provenance |
|---|---|
| [`$49D5 DispForward`](calls/49.md#s49D5) | WikiTI, Wilson |

- ◆ `06:7170` CALL · [`$49CC DISPYEOS`](calls/49.md#s49CC)
- `06:71CC` CALL · [`$49CF dispNumEOS`](calls/49.md#s49CF)

<a id="p0672A7"></a>
### `06:72A7` · offset `$1B2A7`

| Selector and name | Provenance |
|---|---|
| [`$49D8 DispYPrompt2`](calls/49.md#s49D8) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0672E3"></a>
### `06:72E3` · offset `$1B2E3`

| Selector and name | Provenance |
|---|---|
| [`$49DB stringwidth`](calls/49.md#s49DB) | Wilson |

- `06:7041` CALL · [`$49C9 AutoSelect`](calls/49.md#s49C9)
- ◆ `06:70FD` CALL

<a id="p067481"></a>
### `06:7481` · offset `$1B481`

| Selector and name | Provenance |
|---|---|
| [`$49E7 SaveScreen`](calls/49.md#s49E7) | Wilson |

- `00:317B` FARCALL
- `05:5B7E` CALL via gate `00:317B` · [`$48DC DspCurTbl`](calls/48.md#s48DC)
- `06:744A` CALL
- `06:75F0` CALL

<a id="p067499"></a>
### `06:7499` · offset `$1B499`

| Selector and name | Provenance |
|---|---|
| [`$49EA RETSCREEN`](calls/49.md#s49EA) | Wilson |

- `06:7708` CALL
- `06:7795` CALL

<a id="p0674C3"></a>
### `06:74C3` · offset `$1B4C3`

| Selector and name | Provenance |
|---|---|
| [`$49ED RetScreenErr`](calls/49.md#s49ED) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p06762A"></a>
### `06:762A` · offset `$1B62A`

| Selector and name | Provenance |
|---|---|
| [`$49F3 SolveRedisp`](calls/49.md#s49F3) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p06763C"></a>
### `06:763C` · offset `$1B63C`

| Selector and name | Provenance |
|---|---|
| [`$49F6 SolveDisp`](calls/49.md#s49F6) | Wilson |

- ◆ `06:762E` CALL · [`$49F3 SolveRedisp`](calls/49.md#s49F3)

<a id="p0677E7"></a>
### `06:77E7` · offset `$1B7E7`

| Selector and name | Provenance |
|---|---|
| [`$49F9 itemName`](calls/49.md#s49F9) | Wilson |

- `00:312D` FARCALL
- `05:7A31` CALL via gate `00:312D`
- ◆ `06:7478` CALL · [`$49F6 SolveDisp`](calls/49.md#s49F6)

<a id="p067E59"></a>
### `06:7E59` · offset `$1BE59`

| Selector and name | Provenance |
|---|---|
| [`$49FC SetNorm_Vals`](calls/49.md#s49FC) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 18 sites for $49FC, including PlySmlt2.8xk at `15:4F21` (1×), chihelp.8xk at `15:5EAF` (1×), dan83f.8xk at `15:4297` (1×).

- `00:33C7` FARCALL
- `04:61DD` CALL via gate `00:33C7` · [`$486D DRAWSPLITLINE`](calls/48.md#s486D)
- `05:5A79` CALL via gate `00:33C7`
- `05:5AB4` CALL via gate `00:33C7`
- `06:7516` CALL
- `06:7546` CALL
- `19:4662` CALL via gate `00:33C7`
- `19:6936` CALL via gate `00:33C7` · [`$508F ForceFullScreen`](calls/50.md#s508F)

<a id="p067E5E"></a>
### `06:7E5E` · offset `$1BE5E`

| Selector and name | Provenance |
|---|---|
| [`$49FF SetYOffset`](calls/49.md#s49FF) | WikiTI |

- `00:33CD` FARCALL
- `04:61ED` CALL via gate `00:33CD` · [`$486D DRAWSPLITLINE`](calls/48.md#s486D)
- `05:5AB0` CALL via gate `00:33CD`
- `06:7503` CALL

<a id="p067E67"></a>
### `06:7E67` · offset `$1BE67`

| Selector and name | Provenance |
|---|---|
| [`$5089 GetBCOffsetIX`](calls/50.md#s5089) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p074474"></a>
### `07:4474` · offset `$1C474`

| Selector and name | Provenance |
|---|---|
| [`$4A02 ConvKeyToTok`](calls/4A.md#s4A02) | WikiTI, Wilson |

- `00:3BDD` FARCALL
- `01:6687` CALL via gate `00:3BDD` · [`$45CA KeyToString`](calls/45.md#s45CA)
- `03:49DE` CALL via gate `00:3BDD` · [`$4765 fClear`](calls/47.md#s4765)
- `04:475B` CALL via gate `00:3BDD` · [`$4BB8 TEXT`](calls/4B.md#s4BB8)
- `06:4671` CALL via gate `00:3BDD` · [`$494E InsDisp`](calls/49.md#s494E)
- `06:48BC` CALL via gate `00:3BDD` · [`$4900 jpromptcursor`](calls/49.md#s4900)
- `06:76F1` CALL via gate `00:3BDD`
- `06:78B8` CALL via gate `00:3BDD`
- `19:68ED` CALL via gate `00:3BDD`

<a id="p0744AF"></a>
### `07:44AF` · offset `$1C4AF`

| Selector and name | Provenance |
|---|---|
| [`$4A05 KeyFCIndexToToken`](calls/4A.md#s4A05) | Research |

- ◆ `07:449A` JR
- ◆ `07:44AC` fallthrough · [`$4A02 ConvKeyToTok`](calls/4A.md#s4A02)

<a id="p0744B7"></a>
### `07:44B7` · offset `$1C4B7`

| Selector and name | Provenance |
|---|---|
| [`$4A08 KeyFEIndexToToken`](calls/4A.md#s4A08) | Research |

- ◆ `07:4495` JR
- ◆ `07:44B4` fallthrough · [`$4A02 ConvKeyToTok`](calls/4A.md#s4A02)

<a id="p0744CF"></a>
### `07:44CF` · offset `$1C4CF`

| Selector and name | Provenance |
|---|---|
| [`$4A0B TokToKey`](calls/4A.md#s4A0B) | WikiTI, Wilson |

- `00:04C9` CALL via gate `00:3F61` · [`$4021 MonForceKey`](calls/40.md#s4021), [`$4024 SendKPress`](calls/40.md#s4024)
- `00:0580` CALL via gate `00:3F61` · [`$4021 MonForceKey`](calls/40.md#s4021), [`$4024 SendKPress`](calls/40.md#s4024)
- `00:3F61` FARCALL

<a id="p074D7C"></a>
### `07:4D7C` · offset `$1CD7C`

| Selector and name | Provenance |
|---|---|
| [`$4A23 ConvLcToLr`](calls/4A.md#s4A23) | TI, TI SDK, WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p074DB8"></a>
### `07:4DB8` · offset `$1CDB8`

| Selector and name | Provenance |
|---|---|
| [`$4A26 RedimMat`](calls/4A.md#s4A26) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p074F6B"></a>
### `07:4F6B` · offset `$1CF6B`

| Selector and name | Provenance |
|---|---|
| [`$4A29 IncLstSize`](calls/4A.md#s4A29) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p074F7E"></a>
### `07:4F7E` · offset `$1CF7E`

| Selector and name | Provenance |
|---|---|
| [`$4A2C InsertList`](calls/4A.md#s4A2C) | TI, TI SDK, Wilson |

- ◆ `07:4F7D` fallthrough · [`$4A29 IncLstSize`](calls/4A.md#s4A29)

<a id="p074FBA"></a>
### `07:4FBA` · offset `$1CFBA`

| Selector and name | Provenance |
|---|---|
| [`$4A2F DelListEl`](calls/4A.md#s4A2F) | TI, TI SDK |

No incoming transfer resolved in the static ROM walk.


<a id="p074FE2"></a>
### `07:4FE2` · offset `$1CFE2`

| Selector and name | Provenance |
|---|---|
| [`$4A32 EditProg`](calls/4A.md#s4A32) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4A32, including Symbolic at `15:483E` (1×).

- `00:30BB` FARCALL
- `06:4815` CALL via gate `00:30BB`

<a id="p075027"></a>
### `07:5027` · offset `$1D027`

| Selector and name | Provenance |
|---|---|
| [`$4A35 CloseProg`](calls/4A.md#s4A35) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4A35, including Symbolic at `15:48EF` (1×).

- `00:30C1` FARCALL
- `06:4860` CALL via gate `00:30C1` · [`$496C CloseEditEqu`](calls/49.md#s496C)

<a id="p07504B"></a>
### `07:504B` · offset `$1D04B`

| Selector and name | Provenance |
|---|---|
| [`$4A38 ClrGraphRef`](calls/4A.md#s4A38) | TI, TI SDK, Wilson |

- `00:3319` FARCALL
- `04:6852` CALL via gate `00:3319` · [`$488E Regraph`](calls/48.md#s488E)
- `18:759B` CALL via gate `00:3319`

<a id="p07505F"></a>
### `07:505F` · offset `$1D05F`

| Selector and name | Provenance |
|---|---|
| [`$4A3B FixTempCnt`](calls/4A.md#s4A3B) | TI, TI SDK, Wilson |

- `07:6D12` CALL

<a id="p075092"></a>
### `07:5092` · offset `$1D092`

| Selector and name | Provenance |
|---|---|
| [`$4A3E SAVEDATA`](calls/4A.md#s4A3E) | Wilson |

- `00:38FB` FARCALL
- `02:6695` CALL via gate `00:38FB` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:690D` CALL via gate `00:38FB`
- `02:7B80` CALL via gate `00:38FB`
- `06:4DE9` CALL via gate `00:38FB` · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:6837` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:46EC` CALL via gate `00:38FB` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p0750F3"></a>
### `07:50F3` · offset `$1D0F3`

| Selector and name | Provenance |
|---|---|
| [`$4A41 RESTOREDATA`](calls/4A.md#s4A41) | Wilson |

- `00:3997` FARCALL
- `02:6324` CALL via gate `00:3997`
- `02:6333` CALL via gate `00:3997` · [`$4678 RESTOREERRNO`](calls/46.md#s4678)
- `02:7C0A` CALL via gate `00:3997`
- `06:50AF` CALL via gate `00:3997` · [`$497B DFMIN2`](calls/49.md#s497B)
- ◆ `07:69C8` CALL · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- `19:4C94` CALL via gate `00:3997` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p075128"></a>
### `07:5128` · offset `$1D128`

| Selector and name | Provenance |
|---|---|
| [`$4A44 FindAlphaUp`](calls/4A.md#s4A44) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 6 sites for $4A44, including cabrijr200.8xk at `12:51D9` (1×), easydata.8xk at `14:5DFF` (2×), startup.8xk at `15:40E2` (1×).

- `00:3AFF` FARCALL
- ◆ `07:55B0` CALL · [`$5041 DeleteTempPrograms`](calls/50.md#s5041)
- ◆ `07:7406` CALL · [`$4F0F SrchVLstUp`](calls/4F.md#s4F0F)
- `18:77F9` CALL via gate `00:3AFF`
- `19:5D94` CALL via gate `00:3AFF`

<a id="p07512B"></a>
### `07:512B` · offset `$1D12B`

| Selector and name | Provenance |
|---|---|
| [`$4A47 FindAlphaDn`](calls/4A.md#s4A47) | TI, TI SDK, Wilson |

- ◆ `07:7537` CALL · [`$4F12 SrchVLstDn`](calls/4F.md#s4F12)

<a id="p075231"></a>
### `07:5231` · offset `$1D231`

| Selector and name | Provenance |
|---|---|
| [`$4A4A CmpSyms`](calls/4A.md#s4A4A) | TI, TI SDK, Wilson |

- `00:174E` CALL via gate `00:3E5F`
- `00:3E5F` FARCALL
- `1D:61AA` CALL via gate `00:3E5F`

<a id="p0752DA"></a>
### `07:52DA` · offset `$1D2DA`

| Selector and name | Provenance |
|---|---|
| [`$4A4D CREATETEMP`](calls/4A.md#s4A4D) | Wilson |

- `00:1CAA` CALL via gate `00:3E41` · [`$4312 CreateTempRList`](calls/43.md#s4312)
- `00:1CD9` CALL via gate `00:3E41` · [`$4318 CreateTempCList`](calls/43.md#s4318)
- `00:1CE5` CALL via gate `00:3E41` · [`$431E CreateTempRMat`](calls/43.md#s431E)
- `00:1CF3` CALL via gate `00:3E41` · [`$4324 CreateTempString`](calls/43.md#s4324)
- `00:1D0C` CALL via gate `00:3E41` · [`$432D CreateTempEqu`](calls/43.md#s432D)
- `00:3E41` FARCALL

<a id="p07534B"></a>
### `07:534B` · offset `$1D34B`

| Selector and name | Provenance |
|---|---|
| [`$4A50 CleanAll`](calls/4A.md#s4A50) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $4A50, including cabrijr200.8xk at `14:4040` (1×), easydata.8xk at `15:4B25` (1×).

- `00:3703` FARCALL
- `03:4AE9` CALL via gate `00:3703` · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- `05:5792` CALL via gate `00:3703`
- `05:58B1` CALL via gate `00:3703`
- `05:59D5` CALL via gate `00:3703`
- `05:59ED` CALL via gate `00:3703`
- `05:61A1` CALL via gate `00:3703`
- ◆ `07:5061` JP · [`$4A3B FixTempCnt`](calls/4A.md#s4A3B)
- ◆ `07:6D1A` CALL
- `18:7708` CALL via gate `00:3703`
- `18:7920` CALL via gate `00:3703`
- `18:7A7A` CALL via gate `00:3703`

<a id="p0753C8"></a>
### `07:53C8` · offset `$1D3C8`

| Selector and name | Provenance |
|---|---|
| [`$4A53 MoveToNextSym`](calls/4A.md#s4A53) | WikiTI, Wilson |

- `00:33D3` FARCALL
- `04:634B` CALL via gate `00:33D3` · [`$4873 FNDDB`](calls/48.md#s4873), [`$4876 AllEq`](calls/48.md#s4876), [`$4879 fndallseleq`](calls/48.md#s4879), [`$4BD6 FNDSELEQ`](calls/4B.md#s4BD6)
- ◆ `07:505A` CALL · [`$4A38 ClrGraphRef`](calls/4A.md#s4A38)
- `1C:7156` CALL via gate `00:33D3`

<a id="p0753E4"></a>
### `07:53E4` · offset `$1D3E4`

| Selector and name | Provenance |
|---|---|
| [`$4A56 ConvLrToLc`](calls/4A.md#s4A56) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p07545B"></a>
### `07:545B` · offset `$1D45B`

| Selector and name | Provenance |
|---|---|
| [`$4A59 TblScreenDn`](calls/4A.md#s4A59) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p07546C"></a>
### `07:546C` · offset `$1D46C`

| Selector and name | Provenance |
|---|---|
| [`$4A5C TblScreenUp`](calls/4A.md#s4A5C) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p075491"></a>
### `07:5491` · offset `$1D491`

| Selector and name | Provenance |
|---|---|
| [`$4A5F SCREENUP`](calls/4A.md#s4A5F) | Wilson |

- `00:3C13` FARCALL
- `01:5A09` CALL via gate `00:3C13` · [`$452E NewLine`](calls/45.md#s452E)
- `01:5A7B` CALL via gate `00:3C13` · [`$4534 scrollUp`](calls/45.md#s4534)

<a id="p0754AB"></a>
### `07:54AB` · offset `$1D4AB`

| Selector and name | Provenance |
|---|---|
| [`$4D26 AppScreenUpDown`](calls/4D.md#s4D26) | Wilson |

- `00:2FCB` FARCALL
- `1B:6109` CALL via gate `00:2FCB` · [`$4D17 PrepareEditorScroll`](calls/4D.md#s4D17)
- `1B:6170` CALL via gate `00:2FCB` · [`$4D1D ScrollEditorUpOrDown`](calls/4D.md#s4D1D)

<a id="p0754BA"></a>
### `07:54BA` · offset `$1D4BA`

| Selector and name | Provenance |
|---|---|
| [`$4D29 AppScreenUpDown1`](calls/4D.md#s4D29) | Wilson |

- ◆ `07:54B9` fallthrough · [`$4D26 AppScreenUpDown`](calls/4D.md#s4D26)

<a id="p0754BD"></a>
### `07:54BD` · offset `$1D4BD`

| Selector and name | Provenance |
|---|---|
| [`$4A62 ScreenUpDown`](calls/4A.md#s4A62) | Wilson |

- `00:3C19` FARCALL
- `01:5B20` CALL via gate `00:3C19` · [`$453D scrollDown`](calls/45.md#s453D)
- ◆ `07:549E` JR · [`$4A5F SCREENUP`](calls/4A.md#s4A5F)

<a id="p075595"></a>
### `07:5595` · offset `$1D595`

| Selector and name | Provenance |
|---|---|
| [`$5041 DeleteTempPrograms`](calls/50.md#s5041) | WikiTI |

- `00:2FD7` FARCALL
- `18:770B` CALL via gate `00:2FD7`
- `18:7923` CALL via gate `00:2FD7`
- `18:7A81` CALL via gate `00:2FD7`

<a id="p07570C"></a>
### `07:570C` · offset `$1D70C`

| Selector and name | Provenance |
|---|---|
| [`$4E73 AsmComp`](calls/4E.md#s4E73) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p075769"></a>
### `07:5769` · offset `$1D769`

| Selector and name | Provenance |
|---|---|
| [`$4E76 GetAsmSize`](calls/4E.md#s4E76) | WikiTI |

- ◆ `07:5734` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:581D` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)

<a id="p075786"></a>
### `07:5786` · offset `$1D786`

| Selector and name | Provenance |
|---|---|
| [`$4E79 SquishPrgm`](calls/4E.md#s4E79) | WikiTI |

- ◆ `07:575F` CALL · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:5840` CALL · [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C)

<a id="p0757AA"></a>
### `07:57AA` · offset `$1D7AA`

| Selector and name | Provenance |
|---|---|
| [`$4E7C ExecutePrgm`](calls/4E.md#s4E7C) | WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p075886"></a>
### `07:5886` · offset `$1D886`

| Selector and name | Provenance |
|---|---|
| [`$4E7F ChkFindSymAsm`](calls/4E.md#s4E7F) | WikiTI |

- ◆ `07:5769` CALL · [`$4E76 GetAsmSize`](calls/4E.md#s4E76)
- ◆ `07:5787` CALL · [`$4E79 SquishPrgm`](calls/4E.md#s4E79)

<a id="p07597E"></a>
### `07:597E` · offset `$1D97E`

| Selector and name | Provenance |
|---|---|
| [`$50BC GetAppBasePage`](calls/50.md#s50BC) | WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p07598E"></a>
### `07:598E` · offset `$1D98E`

| Selector and name | Provenance |
|---|---|
| [`$4A65 ZIfRclHandler`](calls/4A.md#s4A65) | WikiTI |

- `00:3487` FARCALL
- ◆ `07:5999` CALL · [`$4A68 ZIfRclkApp`](calls/4A.md#s4A68)
- `07:5D9D` CALL · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `19:4FE5` CALL via gate `00:3487` · [`$45CD PullDownChk`](calls/45.md#s45CD)
- `19:5C51` CALL via gate `00:3487` · [`$45F1 SetMenuFlags`](calls/45.md#s45F1), [`$5068 ConditionalGraphRestore`](calls/50.md#s5068)
- `19:5C7A` CALL via gate `00:3487` · [`$45F1 SetMenuFlags`](calls/45.md#s45F1)
- `19:5CEE` CALL via gate `00:3487` · [`$45F1 SetMenuFlags`](calls/45.md#s45F1), [`$5068 ConditionalGraphRestore`](calls/50.md#s5068)
- `1B:5A9F` CALL via gate `00:3487` · [`$4CBA RestoreEditorDisplay`](calls/4C.md#s4CBA), [`$4CDE RestoreEditorDisplay`](calls/4C.md#s4CDE)

<a id="p075998"></a>
### `07:5998` · offset `$1D998`

| Selector and name | Provenance |
|---|---|
| [`$4A68 ZIfRclkApp`](calls/4A.md#s4A68) | WikiTI |

- `00:2F7D` FARCALL
- `19:583F` CALL via gate `00:2F7D` · [`$45DF MenCatRet`](calls/45.md#s45DF), [`$45E5 MenuEdKey`](calls/45.md#s45E5)

<a id="p075A51"></a>
### `07:5A51` · offset `$1DA51`

| Selector and name | Provenance |
|---|---|
| [`$50C2 RestorePromptDisplayState`](calls/50.md#s50C2) | Research |

- `07:5C2E` JP · [`$4A6E RCLREGEQ_CALL`](calls/4A.md#s4A6E)
- `07:5C31` CALL · [`$4A6E RCLREGEQ_CALL`](calls/4A.md#s4A6E)

<a id="p075BD7"></a>
### `07:5BD7` · offset `$1DBD7`

| Selector and name | Provenance |
|---|---|
| [`$4A6B RclKey`](calls/4A.md#s4A6B) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p075BDB"></a>
### `07:5BDB` · offset `$1DBDB`

| Selector and name | Provenance |
|---|---|
| [`$4A6E RCLREGEQ_CALL`](calls/4A.md#s4A6E) | Wilson |

- ◆ `07:5BD7` CALL · [`$4A6B RclKey`](calls/4A.md#s4A6B)

<a id="p075C80"></a>
### `07:5C80` · offset `$1DC80`

| Selector and name | Provenance |
|---|---|
| [`$4A71 RclRegEq`](calls/4A.md#s4A71) | WikiTI |
| [`$4A74 initNamePrompt`](calls/4A.md#s4A74) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p075D13"></a>
### `07:5D13` · offset `$1DD13`

| Selector and name | Provenance |
|---|---|
| [`$4A77 NamePrompt2`](calls/4A.md#s4A77) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p075D16"></a>
### `07:5D16` · offset `$1DD16`

| Selector and name | Provenance |
|---|---|
| [`$4A7A CATALOGCHK`](calls/4A.md#s4A7A) | Wilson |

- `07:5D13` fallthrough · [`$4A77 NamePrompt2`](calls/4A.md#s4A77)

<a id="p075D4E"></a>
### `07:5D4E` · offset `$1DD4E`

| Selector and name | Provenance |
|---|---|
| [`$4A7D CatalogChk`](calls/4A.md#s4A7D) | WikiTI |

- `00:049D` CALL via gate `00:3F5B` · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:3F5B` FARCALL
- `1C:65CF` CALL via gate `00:3F5B`

<a id="p075E2F"></a>
### `07:5E2F` · offset `$1DE2F`

| Selector and name | Provenance |
|---|---|
| [`$5056 ReadCatalogWord`](calls/50.md#s5056) | Research |

- `07:5E6C` CALL · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)

<a id="p075FD2"></a>
### `07:5FD2` · offset `$1DFD2`

| Selector and name | Provenance |
|---|---|
| [`$5050 DisplayCatalogEnd`](calls/50.md#s5050) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p0760CF"></a>
### `07:60CF` · offset `$1E0CF`

| Selector and name | Provenance |
|---|---|
| [`$4A80 QUAD`](calls/4A.md#s4A80) | Wilson |

- `00:31E7` FARCALL
- `05:4F76` CALL via gate `00:31E7`
- `05:4FD2` CALL via gate `00:31E7`

<a id="p0765B6"></a>
### `07:65B6` · offset `$1E5B6`

| Selector and name | Provenance |
|---|---|
| [`$4FDB ArchiveVar`](calls/4F.md#s4FDB) | WikiTI |

- ◆ `07:671A` CALL · [`$50B9 Arc_Unarc2`](calls/50.md#s50B9)

<a id="p076695"></a>
### `07:6695` · offset `$1E695`

| Selector and name | Provenance |
|---|---|
| [`$4FDE UnarchiveVar`](calls/4F.md#s4FDE) | WikiTI |

- ◆ `07:6712` CALL · [`$50B9 Arc_Unarc2`](calls/50.md#s50B9)

<a id="p0766F0"></a>
### `07:66F0` · offset `$1E6F0`

| Selector and name | Provenance |
|---|---|
| [`$4FD8 Arc_Unarc`](calls/4F.md#s4FD8) | TI, TI SDK, WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0766F4"></a>
### `07:66F4` · offset `$1E6F4`

| Selector and name | Provenance |
|---|---|
| [`$50B9 Arc_Unarc2`](calls/50.md#s50B9) | WikiTI |

- ◆ `07:66F0` fallthrough · [`$4FD8 Arc_Unarc`](calls/4F.md#s4FD8)

<a id="p0767C7"></a>
### `07:67C7` · offset `$1E7C7`

| Selector and name | Provenance |
|---|---|
| [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83) | Wilson |

- `00:39A9` FARCALL
- `02:640B` CALL via gate `00:39A9` · [`$467B FourExec`](calls/46.md#s467B)
- `02:64D5` CALL via gate `00:39A9` · [`$467E FiveExec`](calls/46.md#s467E)
- ◆ `07:6C44` CALL · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)

<a id="p076C23"></a>
### `07:6C23` · offset `$1EC23`

| Selector and name | Provenance |
|---|---|
| [`$4A86 BC2NOREAL`](calls/4A.md#s4A86) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p076EB8"></a>
### `07:6EB8` · offset `$1EEB8`

| Selector and name | Provenance |
|---|---|
| [`$49DE DispErrorScreen`](calls/49.md#s49DE) | WikiTI |

- `00:2E7B` FARCALL
- `19:525A` CALL via gate `00:2E7B` · [`$505F RedrawMenuAtCursor`](calls/50.md#s505F), [`$5062 PrepareMenuRows`](calls/50.md#s5062)

<a id="p07710D"></a>
### `07:710D` · offset `$1F10D`

| Selector and name | Provenance |
|---|---|
| [`$49E1 POPCX`](calls/49.md#s49E1) | Wilson |

- `00:06B0` CALL via gate `00:3F79` · [`$4033 NewContext0`](calls/40.md#s4033)
- `00:3F79` FARCALL
- `03:56E5` CALL via gate `00:3F79`
- `03:5711` CALL via gate `00:3F79`
- `06:770B` CALL via gate `00:3F79`
- `06:7798` CALL via gate `00:3F79`
- `07:5D87` CALL · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `19:4FD5` CALL via gate `00:3F79` · [`$45CD PullDownChk`](calls/45.md#s45CD)
- `19:51EA` CALL via gate `00:3F79`
- `19:6878` CALL via gate `00:3F79` · [`$4600 PrevContext`](calls/46.md#s4600)

<a id="p077133"></a>
### `07:7133` · offset `$1F133`

| Selector and name | Provenance |
|---|---|
| [`$49E4 loadnoeentry`](calls/49.md#s49E4) | Wilson |

- `00:17EF` CALL via gate `00:3E6B` · [`$42AC REGCLRCHNG`](calls/42.md#s42AC)
- `00:3E6B` FARCALL

<a id="p07713A"></a>
### `07:713A` · offset `$1F13A`

| Selector and name | Provenance |
|---|---|
| [`$48CA STATSHADE`](calls/48.md#s48CA) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p0773AF"></a>
### `07:73AF` · offset `$1F3AF`

| Selector and name | Provenance |
|---|---|
| [`$4F0F SrchVLstUp`](calls/4F.md#s4F0F) | TI, TI SDK, Wilson |

- `07:742A` JR
- `07:7435` JP

<a id="p077507"></a>
### `07:7507` · offset `$1F507`

| Selector and name | Provenance |
|---|---|
| [`$4F12 SrchVLstDn`](calls/4F.md#s4F12) | TI, TI SDK, Wilson |

- `07:755D` JR
- `07:7568` JR
- `07:757B` JP

<a id="p077625"></a>
### `07:7625` · offset `$1F625`

| Selector and name | Provenance |
|---|---|
| [`$4A20 DelRes`](calls/4A.md#s4A20) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4A20, including easydata.8xk at `15:43E1` (1×), probsi83.8xk at `15:4121` (1×), startup.8xk at `15:5362` (1×).

- `00:1860` CALL via gate `00:3E7D`
- `00:3E7D` FARCALL
- `1A:5D18` CALL via gate `00:3E7D` · [`$4B9A ExTest_INT`](calls/4B.md#s4B9A)
- `1A:71E8` CALL via gate `00:3E7D`
- `1C:4986` CALL via gate `00:3E7D` · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)

<a id="p07766F"></a>
### `07:766F` · offset `$1F66F`

| Selector and name | Provenance |
|---|---|
| [`$50DD GetSysInfo`](calls/50.md#s50DD) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $50DD, including cabrijr200.8xk at `13:6148` (1×), conicgrz.8xk at `15:4107` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1840C0"></a>
### `18:40C0` · offset `$600C0`

| Selector and name | Provenance |
|---|---|
| [`$4E82 ParsePrgmName`](calls/4E.md#s4E82) | WikiTI |

- `00:2F95` FARCALL
- `07:570C` CALL via gate `00:2F95` · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:5718` CALL via gate `00:2F95` · [`$4E73 AsmComp`](calls/4E.md#s4E73)

<a id="p18429E"></a>
### `18:429E` · offset `$6029E`

| Selector and name | Provenance |
|---|---|
| [`$4A89 RequireTwoRealStackValues`](calls/4A.md#s4A89) | Research |

- `00:398B` FARCALL
- `02:5FE8` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6001` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:60DE` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6125` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:619A` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6246` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6255` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:6264` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:63AC` CALL via gate `00:398B` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$467B FourExec`](calls/46.md#s467B)
- `18:4FD4` CALL

<a id="p1842A0"></a>
### `18:42A0` · offset `$602A0`

| Selector and name | Provenance |
|---|---|
| [`$4A8C ErrNonReal`](calls/4A.md#s4A8C) | TI, TI SDK, Wilson |

- `00:39A3` FARCALL
- `02:63E4` CALL via gate `00:39A3` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$467B FourExec`](calls/46.md#s467B), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `04:7B7C` CALL via gate `00:39A3`
- ◆ `18:429E` fallthrough · [`$4A89 RequireTwoRealStackValues`](calls/4A.md#s4A89)
- ◆ `18:4F3D` CALL
- `18:516E` CALL
- `18:5180` CALL
- `18:51A5` CALL

<a id="p184893"></a>
### `18:4893` · offset `$60893`

| Selector and name | Provenance |
|---|---|
| [`$4FCC SetAllPlots`](calls/4F.md#s4FCC) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 4 sites for $4FCC, including conicgrz.8xk at `15:40CF` (1×), datamin1.8xk at `15:4297` (1×), datamin2.8xk at `15:4297` (1×).

- `00:2E1B` FARCALL
- `19:4659` CALL via gate `00:2E1B`

<a id="p1850B3"></a>
### `18:50B3` · offset `$610B3`

| Selector and name | Provenance |
|---|---|
| [`$4A8F DisplayEquSmall`](calls/4A.md#s4A8F) | WikiTI |

- `00:3511` FARCALL
- `03:67F1` CALL via gate `00:3511`
- `04:77F0` CALL via gate `00:3511` · [`$4BF1 TAN_EQU_DISP`](calls/4B.md#s4BF1)
- ◆ `18:50CA` JR

<a id="p185883"></a>
### `18:5883` · offset `$61883`

| Selector and name | Provenance |
|---|---|
| [`$4A92 FORSEQINIT`](calls/4A.md#s4A92) | Wilson |

- `00:3853` FARCALL
- `02:7B55` CALL via gate `00:3853`
- `18:5796` CALL

<a id="p1858A2"></a>
### `18:58A2` · offset `$618A2`

| Selector and name | Provenance |
|---|---|
| [`$4A95 GRPHPARS`](calls/4A.md#s4A95) | Wilson |

- `00:3397` FARCALL
- `04:532F` CALL via gate `00:3397` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:560B` CALL via gate `00:3397` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5628` CALL via gate `00:3397` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5A38` CALL via gate `00:3397`
- `04:5B8E` CALL via gate `00:3397`
- `04:75D2` CALL via gate `00:3397`

<a id="p1858A8"></a>
### `18:58A8` · offset `$618A8`

| Selector and name | Provenance |
|---|---|
| [`$4A98 PLOTPARS`](calls/4A.md#s4A98) | Wilson |

- `00:33A3` FARCALL
- `04:561A` CALL via gate `00:33A3` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:6B17` CALL via gate `00:33A3` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6BDF` CALL via gate `00:33A3` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6DB4` CALL via gate `00:33A3` · [`$488E Regraph`](calls/48.md#s488E)
- `04:7D66` CALL via gate `00:33A3` · [`$48C1 DrawCmd`](calls/48.md#s48C1)
- `04:7E0B` CALL via gate `00:33A3` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7E2E` CALL via gate `00:33A3` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F75` CALL via gate `00:33A3` · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `18:58A5` fallthrough · [`$4A95 GRPHPARS`](calls/4A.md#s4A95)

<a id="p185920"></a>
### `18:5920` · offset `$61920`

| Selector and name | Provenance |
|---|---|
| [`$4B01 InitializeThenParse`](calls/4B.md#s4B01) | Research |

- `18:5370` CALL
- ◆ `18:58C5` CALL · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)
- `18:5FA3` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:5FAC` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)

<a id="p185923"></a>
### `18:5923` · offset `$61923`

| Selector and name | Provenance |
|---|---|
| [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04) | Research |

- `18:5920` fallthrough · [`$4B01 InitializeThenParse`](calls/4B.md#s4B01)
- `18:5F33` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:7549` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)

<a id="p18592F"></a>
### `18:592F` · offset `$6192F`

| Selector and name | Provenance |
|---|---|
| [`$4B07 EvaluateScratchProgram`](calls/4B.md#s4B07) | Research |

- ◆ `18:7919` CALL

<a id="p185932"></a>
### `18:5932` · offset `$61932`

| Selector and name | Provenance |
|---|---|
| [`$4A9B ParseInp`](calls/4A.md#s4A9B) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $4A9B, including Cramer's at `15:411B` (1×), Cramer's at `15:42D2` (1×).

- `00:36FD` FARCALL
- `03:4ABB` CALL via gate `00:36FD` · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- `05:58CF` CALL via gate `00:36FD` · [`$48D6 parseEditBuf`](calls/48.md#s48D6)
- `05:59B9` CALL via gate `00:36FD`
- `18:592F` fallthrough · [`$4B07 EvaluateScratchProgram`](calls/4B.md#s4B07)
- `1A:731C` CALL via gate `00:36FD`
- `1B:51BA` CALL via gate `00:36FD`
- `1B:5916` CALL via gate `00:36FD` · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)

<a id="p18593D"></a>
### `18:593D` · offset `$6193D`

| Selector and name | Provenance |
|---|---|
| [`$4A9E PARSEOFF`](calls/4A.md#s4A9E) | Wilson |

- `00:3A09` FARCALL
- `02:4DA8` CALL via gate `00:3A09` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:5D6C` CALL via gate `00:3A09` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)
- `02:66BB` CALL via gate `00:3A09` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:670A` CALL via gate `00:3A09` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6986` CALL via gate `00:3A09`
- `02:7BAB` CALL via gate `00:3A09`
- `06:5078` CALL via gate `00:3A09`
- `07:6ABD` CALL via gate `00:3A09`
- `07:6C7F` CALL via gate `00:3A09` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- ◆ `18:5939` fallthrough · [`$4A9B ParseInp`](calls/4A.md#s4A9B)
- `19:4D15` CALL via gate `00:3A09`

<a id="p185A7A"></a>
### `18:5A7A` · offset `$61A7A`

| Selector and name | Provenance |
|---|---|
| [`$4AA1 PARSESCAN`](calls/4A.md#s4AA1) | Wilson |

- `00:301F` FARCALL

<a id="p185A83"></a>
### `18:5A83` · offset `$61A83`

| Selector and name | Provenance |
|---|---|
| [`$4AA4 GETPARSE`](calls/4A.md#s4AA4) | Wilson |

- `00:3A0F` FARCALL
- `02:4DB2` CALL via gate `00:3A0F` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:7C10` CALL via gate `00:3A0F`
- `06:50A9` CALL via gate `00:3A0F` · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:69D4` CALL via gate `00:3A0F` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `18:5A74` CALL
- `18:5A80` fallthrough · [`$4AA1 PARSESCAN`](calls/4A.md#s4AA1)
- `18:7592` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `19:4C12` CALL via gate `00:3A0F` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)
- `19:4C9A` CALL via gate `00:3A0F` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91), [`$4B94 ITSOLVERB`](calls/4B.md#s4B94), [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p185AB3"></a>
### `18:5AB3` · offset `$61AB3`

| Selector and name | Provenance |
|---|---|
| [`$4AA7 SAVEPARSE`](calls/4A.md#s4AA7) | Wilson |

- `00:3A03` FARCALL
- `02:4D9C` CALL via gate `00:3A03` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:7B6E` CALL via gate `00:3A03`
- `06:4D87` CALL via gate `00:3A03` · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:67FA` CALL via gate `00:3A03` · [`$4A83 GRAPHQUAD`](calls/4A.md#s4A83)
- ◆ `18:58BC` CALL · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)
- ◆ `18:5AD5` CALL
- `18:752D` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `19:469C` CALL via gate `00:3A03` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E), [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- `19:46AB` CALL via gate `00:3A03` · [`$4B94 ITSOLVERB`](calls/4B.md#s4B94)
- `19:46BF` CALL via gate `00:3A03` · [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97)

<a id="p185B08"></a>
### `18:5B08` · offset `$61B08`

| Selector and name | Provenance |
|---|---|
| [`$4AAA InitPFlgs`](calls/4A.md#s4AAA) | Wilson |

- `00:3211` FARCALL
- `05:5241` CALL via gate `00:3211`
- `05:5A23` CALL via gate `00:3211`
- `05:5F96` CALL via gate `00:3211`
- `05:6131` CALL via gate `00:3211`
- ◆ `18:5920` CALL · [`$4B01 InitializeThenParse`](calls/4B.md#s4B01)
- ◆ `18:5936` CALL · [`$4A9B ParseInp`](calls/4A.md#s4A9B)

<a id="p185BE1"></a>
### `18:5BE1` · offset `$61BE1`

| Selector and name | Provenance |
|---|---|
| [`$4AAD CKENDLINERR`](calls/4A.md#s4AAD) | Wilson |

- `00:3AF9` FARCALL
- `18:40FD` CALL
- `18:4762` CALL
- `18:5BD3` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6B02` CALL
- `18:6E63` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6EA7` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6FDC` CALL

<a id="p185CAB"></a>
### `18:5CAB` · offset `$61CAB`

| Selector and name | Provenance |
|---|---|
| [`$4AB0 OP2Set60`](calls/4A.md#s4AB0) | TI, TI SDK, Wilson |

- `00:3025` FARCALL
- `06:5671` CALL via gate `00:3025` · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `06:5699` CALL via gate `00:3025` · [`$50AD FormatBaseContinuation`](calls/50.md#s50AD)
- `18:5B48` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5B5D` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p185CE7"></a>
### `18:5CE7` · offset `$61CE7`

| Selector and name | Provenance |
|---|---|
| [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8) | Research |

- `18:5CE5` fallthrough · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p185DFC"></a>
### `18:5DFC` · offset `$61DFC`

| Selector and name | Provenance |
|---|---|
| [`$4AFB CheckParserLineEnd`](calls/4A.md#s4AFB) | Research |

- ◆ `18:40CF` JP · [`$4E82 ParsePrgmName`](calls/4E.md#s4E82)
- ◆ `18:5DEC` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:5E1A` DJNZ

<a id="p185E22"></a>
### `18:5E22` · offset `$61E22`

| Selector and name | Provenance |
|---|---|
| [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE) | Research |

- ◆ `18:59DE` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:59E3` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5A16` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5A3A` JP · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p186039"></a>
### `18:6039` · offset `$62039`

| Selector and name | Provenance |
|---|---|
| [`$4AB3 GETSTATPTR`](calls/4A.md#s4AB3) | Wilson |

- `00:2F71` FARCALL
- `07:5CEB` CALL via gate `00:2F71`
- ◆ `18:6026` CALL

<a id="p18603F"></a>
### `18:603F` · offset `$6203F`

| Selector and name | Provenance |
|---|---|
| [`$4AB6 CMP_STATPTR`](calls/4A.md#s4AB6) | Wilson |

- `00:1908` CALL via gate `00:3E83` · [`$42D9 STO_STATVAR`](calls/42.md#s42D9)
- `00:190F` CALL via gate `00:3E83` · [`$42DC Rcl_StatVar`](calls/42.md#s42DC)
- `00:3E83` FARCALL
- `03:74C2` CALL via gate `00:3E83`
- ◆ `18:603D` fallthrough · [`$4AB3 GETSTATPTR`](calls/4A.md#s4AB3)

<a id="p18604D"></a>
### `18:604D` · offset `$6204D`

| Selector and name | Provenance |
|---|---|
| [`$4AB9 VARSYSADR`](calls/4A.md#s4AB9) | Wilson |

- `00:2F77` FARCALL
- `07:5CF3` CALL via gate `00:2F77`
- `18:5E91` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:60F5` CALL · [`$4ABC StoSysTok`](calls/4A.md#s4ABC)
- ◆ `18:66BF` CALL · [`$4AE6 RclSysTok`](calls/4A.md#s4AE6)

<a id="p1860E8"></a>
### `18:60E8` · offset `$620E8`

| Selector and name | Provenance |
|---|---|
| [`$4ABC StoSysTok`](calls/4A.md#s4ABC) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 14 sites for $4ABC, including datamin1.8xk at `15:5636` (1×), datamin1.8xk at `15:5640` (1×), datamin1.8xk at `15:5648` (1×).

- `00:369D` FARCALL
- `03:4779` CALL via gate `00:369D`
- `03:4AE6` CALL via gate `00:369D` · [`$4FBD CommitWindowEdit`](calls/4F.md#s4FBD)
- `03:60D2` CALL via gate `00:369D` · [`$47A4 ZmStats`](calls/47.md#s47A4)
- `03:611B` CALL via gate `00:369D`
- `03:612A` CALL via gate `00:369D`
- `04:5F08` CALL via gate `00:369D` · [`$484C ZmInt`](calls/48.md#s484C)
- `04:60E6` CALL via gate `00:369D` · [`$484F ZmDecml`](calls/48.md#s484F), [`$4861 ZmTrig`](calls/48.md#s4861), [`$4864 SetXMinMax`](calls/48.md#s4864)
- `04:60EE` CALL via gate `00:369D` · [`$484F ZmDecml`](calls/48.md#s484F), [`$4861 ZmTrig`](calls/48.md#s4861), [`$4864 SetXMinMax`](calls/48.md#s4864)
- `04:60F9` CALL via gate `00:369D` · [`$4867 ZooDefault`](calls/48.md#s4867)
- `04:60FE` CALL via gate `00:369D` · [`$4867 ZooDefault`](calls/48.md#s4867)
- `04:6106` CALL via gate `00:369D` · [`$4867 ZooDefault`](calls/48.md#s4867)
- `04:612B` CALL via gate `00:369D` · [`$4867 ZooDefault`](calls/48.md#s4867)
- `04:6130` CALL via gate `00:369D` · [`$4867 ZooDefault`](calls/48.md#s4867)
- `04:6135` CALL via gate `00:369D` · [`$4867 ZooDefault`](calls/48.md#s4867)
- `04:613D` CALL via gate `00:369D` · [`$4867 ZooDefault`](calls/48.md#s4867)
- `05:6E26` CALL via gate `00:369D`
- `18:62D0` JP · [`$4AD4 StoOther`](calls/4A.md#s4AD4)

<a id="p1860FF"></a>
### `18:60FF` · offset `$620FF`

| Selector and name | Provenance |
|---|---|
| [`$4ABF StoAns`](calls/4A.md#s4ABF) | TI, TI SDK, Wilson |

- `00:3361` FARCALL
- `04:4A9D` CALL via gate `00:3361` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5B8B` CALL via gate `00:3361`
- `04:641C` CALL via gate `00:3361`
- ◆ `18:67AA` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `19:4256` CALL via gate `00:3361`

<a id="p18610F"></a>
### `18:610F` · offset `$6210F`

| Selector and name | Provenance |
|---|---|
| [`$4AC2 StoTheta`](calls/4A.md#s4AC2) | TI, TI SDK, Wilson |

- `00:335B` FARCALL
- `04:49D7` CALL via gate `00:335B` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:5B5C` CALL via gate `00:335B`
- `04:72C3` CALL via gate `00:335B`

<a id="p186117"></a>
### `18:6117` · offset `$62117`

| Selector and name | Provenance |
|---|---|
| [`$4AC5 StoR`](calls/4A.md#s4AC5) | TI, TI SDK, Wilson |

- `00:3355` FARCALL
- `04:49D1` CALL via gate `00:3355` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:5633` CALL via gate `00:3355` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:731D` CALL via gate `00:3355`

<a id="p18611F"></a>
### `18:611F` · offset `$6211F`

| Selector and name | Provenance |
|---|---|
| [`$4AC8 StoY`](calls/4A.md#s4AC8) | TI, TI SDK, Wilson |

- `00:334F` FARCALL
- `04:48AB` CALL via gate `00:334F` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$4BB8 TEXT`](calls/4B.md#s4BB8)
- `04:5BC3` CALL via gate `00:334F` · [`$481F YPIXSET`](calls/48.md#s481F)
- `04:730B` CALL via gate `00:334F`

<a id="p186127"></a>
### `18:6127` · offset `$62127`

| Selector and name | Provenance |
|---|---|
| [`$4ACB StoN`](calls/4A.md#s4ACB) | TI, TI SDK, Wilson |

- `00:39F7` FARCALL
- `02:4D0E` CALL via gate `00:39F7` · [`$465A SEQSET`](calls/46.md#s465A)
- `02:4E83` CALL via gate `00:39F7` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:67FF` CALL via gate `00:39F7` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `04:50C7` CALL via gate `00:39F7` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5115` CALL via gate `00:39F7`
- `04:5173` CALL via gate `00:39F7` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:52DB` CALL via gate `00:39F7` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:53E3` CALL via gate `00:39F7` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:584D` CALL via gate `00:39F7`
- `04:6D5E` CALL via gate `00:39F7` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6F39` CALL via gate `00:39F7`
- `05:6F54` CALL via gate `00:39F7` · [`$48F4 TBLTRACE`](calls/48.md#s48F4)
- `19:420C` CALL via gate `00:39F7`

<a id="p18614F"></a>
### `18:614F` · offset `$6214F`

| Selector and name | Provenance |
|---|---|
| [`$4ACE StoT`](calls/4A.md#s4ACE) | TI, TI SDK, Wilson |

- `00:33C1` FARCALL
- `04:5B56` CALL via gate `00:33C1`
- `04:72D2` CALL via gate `00:33C1`

<a id="p186157"></a>
### `18:6157` · offset `$62157`

| Selector and name | Provenance |
|---|---|
| [`$4AD1 StoX`](calls/4A.md#s4AD1) | TI, TI SDK, Wilson |

- `00:3349` FARCALL
- `04:48A5` CALL via gate `00:3349` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$4BB8 TEXT`](calls/4B.md#s4BB8)
- `04:4AA9` CALL via gate `00:3349` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4BB1` CALL via gate `00:3349` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D1E` CALL via gate `00:3349` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:532C` CALL via gate `00:3349` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5B50` CALL via gate `00:3349`
- `04:5C17` CALL via gate `00:3349` · [`$4822 XPIXSET`](calls/48.md#s4822)
- `04:72EA` CALL via gate `00:3349`
- `04:72F7` CALL via gate `00:3349`
- `04:7D4E` CALL via gate `00:3349` · [`$48BE DRAWCMD_INIT`](calls/48.md#s48BE)
- `04:7DF5` CALL via gate `00:3349` · [`$48C4 SHADECMD`](calls/48.md#s48C4)
- `04:7F65` CALL via gate `00:3349` · [`$48C7 InvCmd`](calls/48.md#s48C7)
- `07:6C73` CALL via gate `00:3349` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:7191` CALL via gate `00:3349` · [`$48CA STATSHADE`](calls/48.md#s48CA)
- `1A:72FD` CALL via gate `00:3349`
- `1A:7316` CALL via gate `00:3349`
- `1A:734D` CALL via gate `00:3349`

<a id="p18615D"></a>
### `18:615D` · offset `$6215D`

| Selector and name | Provenance |
|---|---|
| [`$4AD4 StoOther`](calls/4A.md#s4AD4) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4AD4, including conicgrz.8xk at `15:4EC2` (25×).

- `00:3901` FARCALL
- `02:66B5` CALL via gate `00:3901` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6704` CALL via gate `00:3901` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `02:6920` CALL via gate `00:3901`
- `02:6980` CALL via gate `00:3901`
- `02:7B93` CALL via gate `00:3901`
- `05:59EA` CALL via gate `00:3901`
- `06:4E00` CALL via gate `00:3901` · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:50C6` CALL via gate `00:3901` · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- `18:57A5` CALL
- ◆ `18:610D` JR · [`$4ABF StoAns`](calls/4A.md#s4ABF)
- ◆ `18:6115` JR · [`$4AC2 StoTheta`](calls/4A.md#s4AC2)
- ◆ `18:611D` JR · [`$4AC5 StoR`](calls/4A.md#s4AC5)
- ◆ `18:6125` JR · [`$4AC8 StoY`](calls/4A.md#s4AC8)
- ◆ `18:6131` CALL · [`$4ACB StoN`](calls/4A.md#s4ACB)
- ◆ `18:6155` JR · [`$4ACE StoT`](calls/4A.md#s4ACE)
- `18:615A` fallthrough · [`$4AD1 StoX`](calls/4A.md#s4AD1)
- `18:63D4` CALL
- `18:65E7` CALL
- `18:756E` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `1A:648E` CALL via gate `00:3901` · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)

<a id="p186606"></a>
### `18:6606` · offset `$62606`

| Selector and name | Provenance |
|---|---|
| [`$4B0A ErrOnCertainDataTypes`](calls/4B.md#s4B0A) | WikiTI |

- `18:5FC1` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:6175` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:70AB` CALL · [`$4B40 STOTYPEARG`](calls/4B.md#s4B40)

<a id="p186618"></a>
### `18:6618` · offset `$62618`

| Selector and name | Provenance |
|---|---|
| [`$4B0D CreatePair`](calls/4B.md#s4B0D) | TI, TI SDK, WikiTI, Wilson |

- `18:6522` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)

<a id="p186635"></a>
### `18:6635` · offset `$62635`

| Selector and name | Provenance |
|---|---|
| [`$4AD7 RclAns`](calls/4A.md#s4AD7) | TI, TI SDK, WikiTI, Wilson |

- `00:32E9` FARCALL
- `04:78AD` CALL via gate `00:32E9` · [`$4BF4 PutAns`](calls/4B.md#s4BF4)
- `06:531E` CALL via gate `00:32E9` · [`$4981 formMatrix`](calls/49.md#s4981), [`$4984 wscrollLeft`](calls/49.md#s4984), [`$4987 wscrollUp`](calls/49.md#s4987), [`$498A wscrollDown`](calls/49.md#s498A), [`$498D wscrollRight`](calls/49.md#s498D)
- `06:5BC5` CALL via gate `00:32E9` · [`$499C formScrollUp`](calls/49.md#s499C)

<a id="p18663A"></a>
### `18:663A` · offset `$6263A`

| Selector and name | Provenance |
|---|---|
| [`$4ADA RclY`](calls/4A.md#s4ADA) | TI, TI SDK, Wilson |

- `00:3565` FARCALL
- `04:49BE` CALL via gate `00:3565` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4E5D` CALL via gate `00:3565` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:7C11` CALL via gate `00:3565` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CD6` CALL via gate `00:3565` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `05:6121` CALL via gate `00:3565`

<a id="p18663F"></a>
### `18:663F` · offset `$6263F`

| Selector and name | Provenance |
|---|---|
| [`$4ADD RclN`](calls/4A.md#s4ADD) | TI, TI SDK, Wilson |

- `00:3A15` FARCALL
- `02:4E71` CALL via gate `00:3A15` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:4E7D` CALL via gate `00:3A15` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `02:65EF` CALL via gate `00:3A15`
- `02:67F9` CALL via gate `00:3A15` · [`$4741 CPYO1TOES15`](calls/47.md#s4741)
- `04:50BA` CALL via gate `00:3A15` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:513A` CALL via gate `00:3A15` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:53F3` CALL via gate `00:3A15` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:569C` CALL via gate `00:3A15` · [`$4BC1 RCL_SEQ_X`](calls/4B.md#s4BC1)
- `04:57E5` CALL via gate `00:3A15` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:57F3` CALL via gate `00:3A15` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:5847` CALL via gate `00:3A15`
- `04:6F15` CALL via gate `00:3A15`
- `04:6F1E` CALL via gate `00:3A15`
- `05:6F1E` CALL via gate `00:3A15` · [`$48F4 TBLTRACE`](calls/48.md#s48F4)

<a id="p186644"></a>
### `18:6644` · offset `$62644`

| Selector and name | Provenance |
|---|---|
| [`$4AE0 RclX`](calls/4A.md#s4AE0) | TI, TI SDK, Wilson |

- `00:3913` FARCALL
- `02:68EF` CALL via gate `00:3913`
- `04:49C2` CALL via gate `00:3913` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:4A85` CALL via gate `00:3913` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4B73` CALL via gate `00:3913` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4B86` CALL via gate `00:3913` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4BBA` CALL via gate `00:3913` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D29` CALL via gate `00:3913` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4E57` CALL via gate `00:3913` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:5B88` CALL via gate `00:3913`
- `04:6D81` CALL via gate `00:3913` · [`$488E Regraph`](calls/48.md#s488E)
- `04:7C24` CALL via gate `00:3913` · [`$48BB TanLnF`](calls/48.md#s48BB), [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CE3` CALL via gate `00:3913` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `05:6109` CALL via gate `00:3913`
- `06:4DA9` CALL via gate `00:3913` · [`$497B DFMIN2`](calls/49.md#s497B)
- `07:6C24` CALL via gate `00:3913` · [`$4A86 BC2NOREAL`](calls/4A.md#s4A86)
- `07:72BD` CALL via gate `00:3913`
- `19:466C` CALL via gate `00:3913` · [`$4B8E ITSOLVER`](calls/4B.md#s4B8E)
- `19:4684` CALL via gate `00:3913` · [`$4B91 GRITSOLVER`](calls/4B.md#s4B91)
- `1A:7300` CALL via gate `00:3913`

<a id="p186647"></a>
### `18:6647` · offset `$62647`

| Selector and name | Provenance |
|---|---|
| [`$4AE3 RclVarSym`](calls/4A.md#s4AE3) | TI, TI SDK, WikiTI, Wilson |

- `00:38D7` FARCALL
- `02:6929` CALL via gate `00:38D7`
- `02:69C2` CALL via gate `00:38D7` · [`$4FFC EvaluateNumericalDerivative`](calls/4F.md#s4FFC)
- `02:69E2` CALL via gate `00:38D7` · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- `02:6A03` CALL via gate `00:38D7` · [`$4FFF PolarDerivativeComponents`](calls/4F.md#s4FFF)
- `04:46F6` CALL via gate `00:38D7`
- `04:7D06` CALL via gate `00:38D7` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7D15` CALL via gate `00:38D7` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `05:612C` CALL via gate `00:38D7`
- `07:50AA` CALL via gate `00:38D7` · [`$4A3E SAVEDATA`](calls/4A.md#s4A3E)
- ◆ `18:6638` JR · [`$4AD7 RclAns`](calls/4A.md#s4AD7)
- ◆ `18:663D` JR · [`$4ADA RclY`](calls/4A.md#s4ADA)
- ◆ `18:6642` JR · [`$4ADD RclN`](calls/4A.md#s4ADD)
- `18:6644` fallthrough · [`$4AE0 RclX`](calls/4A.md#s4AE0)

<a id="p1866BF"></a>
### `18:66BF` · offset `$626BF`

| Selector and name | Provenance |
|---|---|
| [`$4AE6 RclSysTok`](calls/4A.md#s4AE6) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4AE6, including conicgrz.8xk at `15:4137` (12×).

- `00:365B` FARCALL
- `03:4584` CALL via gate `00:365B` · [`$474A setTitlE`](calls/47.md#s474A), [`$4FC0 RenderWindowValue`](calls/4F.md#s4FC0)
- `03:4610` CALL via gate `00:365B`
- `04:5020` CALL via gate `00:365B`
- `04:67D4` CALL via gate `00:365B` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6E09` CALL via gate `00:365B` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6E14` CALL via gate `00:365B` · [`$488E Regraph`](calls/48.md#s488E)

<a id="p1868C2"></a>
### `18:68C2` · offset `$628C2`

| Selector and name | Provenance |
|---|---|
| [`$4B10 PUSHNUM`](calls/4B.md#s4B10) | Wilson |

- `18:5DB9` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:5F8D` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:67FB` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:68DB` JR
- `18:68FF` JP
- `18:6906` JR
- `18:690D` JP
- `18:6913` JR
- ◆ `18:6944` JP

<a id="p186B15"></a>
### `18:6B15` · offset `$62B15`

| Selector and name | Provenance |
|---|---|
| [`$4AE9 StMatEl`](calls/4A.md#s4AE9) | TI, TI SDK, Wilson |

- `00:32AD` FARCALL

<a id="p186B1E"></a>
### `18:6B1E` · offset `$62B1E`

| Selector and name | Provenance |
|---|---|
| [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC) | Wilson |

- `00:322F` FARCALL
- `05:578F` CALL via gate `00:322F`

<a id="p186E69"></a>
### `18:6E69` · offset `$62E69`

| Selector and name | Provenance |
|---|---|
| [`$50D7 DispatchParserTable`](calls/50.md#s50D7) | Research |

- `18:6E4C` JR · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04)
- `18:6E67` fallthrough · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04)
- `18:6EDD` JR · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04)

<a id="p186F39"></a>
### `18:6F39` · offset `$62F39`

| Selector and name | Provenance |
|---|---|
| [`$4B13 INCCURPCERREND`](calls/4B.md#s4B13) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p186F3C"></a>
### `18:6F3C` · offset `$62F3C`

| Selector and name | Provenance |
|---|---|
| [`$4B16 ERREND`](calls/4B.md#s4B16) | Wilson |

- `18:6F39` fallthrough · [`$4B13 INCCURPCERREND`](calls/4B.md#s4B13)
- ◆ `18:7044` CALL · [`$4B31 FETCHVARA`](calls/4B.md#s4B31)

<a id="p186F43"></a>
### `18:6F43` · offset `$62F43`

| Selector and name | Provenance |
|---|---|
| [`$4B19 COMMAERRF`](calls/4B.md#s4B19) | Wilson |

- `18:51F5` CALL

<a id="p186F46"></a>
### `18:6F46` · offset `$62F46`

| Selector and name | Provenance |
|---|---|
| [`$4B1C COMMAERR`](calls/4B.md#s4B1C) | Wilson |

- `00:2F9B` FARCALL
- `07:570F` CALL via gate `00:2F9B` · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `18:6F43` fallthrough · [`$4B19 COMMAERRF`](calls/4B.md#s4B19)

<a id="p186F51"></a>
### `18:6F51` · offset `$62F51`

| Selector and name | Provenance |
|---|---|
| [`$4B1F STEQARG2`](calls/4B.md#s4B1F) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p186F57"></a>
### `18:6F57` · offset `$62F57`

| Selector and name | Provenance |
|---|---|
| [`$4B22 STEQARG`](calls/4B.md#s4B22) | Wilson |

- `18:51E8` CALL
- `18:67F4` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p186F5A"></a>
### `18:6F5A` · offset `$62F5A`

| Selector and name | Provenance |
|---|---|
| [`$4B25 INPARG`](calls/4B.md#s4B25) | Wilson |

- ◆ `18:6F55` JR · [`$4B1F STEQARG2`](calls/4B.md#s4B1F)
- `18:6F57` fallthrough · [`$4B22 STEQARG`](calls/4B.md#s4B22)

<a id="p186F5F"></a>
### `18:6F5F` · offset `$62F5F`

| Selector and name | Provenance |
|---|---|
| [`$4B28 STEQARG3`](calls/4B.md#s4B28) | Wilson |

- ◆ `18:6F5B` fallthrough · [`$4B25 INPARG`](calls/4B.md#s4B25)

<a id="p186F6C"></a>
### `18:6F6C` · offset `$62F6C`

| Selector and name | Provenance |
|---|---|
| [`$4B6A STTMPEQ`](calls/4B.md#s4B6A) | Wilson |

- ◆ `18:6F6A` fallthrough · [`$4B28 STEQARG3`](calls/4B.md#s4B28)

<a id="p186FBB"></a>
### `18:6FBB` · offset `$62FBB`

| Selector and name | Provenance |
|---|---|
| [`$4B6D FINDEOL`](calls/4B.md#s4B6D) | Wilson |

- `18:75CF` CALL

<a id="p186FE2"></a>
### `18:6FE2` · offset `$62FE2`

| Selector and name | Provenance |
|---|---|
| [`$50DA DispatchParserSubtable`](calls/50.md#s50DA) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p186FFD"></a>
### `18:6FFD` · offset `$62FFD`

| Selector and name | Provenance |
|---|---|
| [`$4B70 BRKINC`](calls/4B.md#s4B70) | Wilson |

- ◆ `18:5C21` CALL
- ◆ `18:67AD` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:67F7` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:6845` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:6F39` CALL · [`$4B13 INCCURPCERREND`](calls/4B.md#s4B13)
- `18:70E0` CALL

<a id="p187000"></a>
### `18:7000` · offset `$63000`

| Selector and name | Provenance |
|---|---|
| [`$4B73 IncFetch`](calls/4B.md#s4B73) | WikiTI |

**[Application callers](applications.md#sitelist)** 1 site for $4B73, including Cramer's at `15:427A` (1×).

- `00:2FA1` FARCALL
- `07:5715` CALL via gate `00:2FA1` · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- ◆ `18:40C0` CALL · [`$4E82 ParsePrgmName`](calls/4E.md#s4E82)
- `18:4151` CALL
- `18:4747` CALL
- `18:4759` CALL
- `18:477A` CALL
- `18:478D` CALL
- `18:479B` CALL
- `18:5310` CALL
- `18:532D` CALL
- `18:5379` CALL
- `18:5382` CALL
- `18:5F28` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:5F88` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:5FB6` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:6DBA` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6E9C` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:6F43` CALL · [`$4B19 COMMAERRF`](calls/4B.md#s4B19)
- `18:6FFD` fallthrough · [`$4B70 BRKINC`](calls/4B.md#s4B70)
- ◆ `18:7041` CALL · [`$4B2E CKFETCHVAR`](calls/4B.md#s4B2E)
- ◆ `18:7088` CALL · [`$4B31 FETCHVARA`](calls/4B.md#s4B31), [`$4B34 FETCHVAR`](calls/4B.md#s4B34)
- `18:72AC` CALL · [`$4B49 AHEADEQUAL`](calls/4B.md#s4B49), [`$4B4C PARSAHEADS`](calls/4B.md#s4B4C), [`$4B4F PARSAHEAD`](calls/4B.md#s4B4F)
- `18:73D0` CALL
- ◆ `18:75B9` CALL
- `18:767B` CALL

<a id="p187007"></a>
### `18:7007` · offset `$63007`

| Selector and name | Provenance |
|---|---|
| [`$4B76 CURFETCH`](calls/4B.md#s4B76) | Wilson |

- ◆ `18:5971` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:5B25` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5B40` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:5B6E` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:5BF7` CALL
- ◆ `18:7004` fallthrough · [`$4B73 IncFetch`](calls/4B.md#s4B73)
- ◆ `18:75A7` CALL
- ◆ `18:7675` CALL

<a id="p187014"></a>
### `18:7014` · offset `$63014`

| Selector and name | Provenance |
|---|---|
| [`$4B2B NXTFETCH`](calls/4B.md#s4B2B) | Wilson |

- `18:40EA` CALL
- `18:412C` CALL
- `18:531D` CALL
- ◆ `18:5DCC` CALL
- `18:5F21` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:5F81` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:6839` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6E00` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:708E` CALL · [`$4B37 CKENDLIN`](calls/4B.md#s4B37)
- ◆ `18:726A` CALL · [`$4B49 AHEADEQUAL`](calls/4B.md#s4B49), [`$4B4C PARSAHEADS`](calls/4B.md#s4B4C), [`$4B4F PARSAHEAD`](calls/4B.md#s4B4F)

<a id="p187041"></a>
### `18:7041` · offset `$63041`

| Selector and name | Provenance |
|---|---|
| [`$4B2E CKFETCHVAR`](calls/4B.md#s4B2E) | Wilson |

- `18:67FE` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p187044"></a>
### `18:7044` · offset `$63044`

| Selector and name | Provenance |
|---|---|
| [`$4B31 FETCHVARA`](calls/4B.md#s4B31) | Wilson |

- `18:7041` fallthrough · [`$4B2E CKFETCHVAR`](calls/4B.md#s4B2E)
- `18:70E3` CALL
- `18:7605` CALL

<a id="p18706C"></a>
### `18:706C` · offset `$6306C`

| Selector and name | Provenance |
|---|---|
| [`$4B34 FETCHVAR`](calls/4B.md#s4B34) | Wilson |

- ◆ `18:5E59` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:7056` JR · [`$4B31 FETCHVARA`](calls/4B.md#s4B31)
- ◆ `18:706A` fallthrough · [`$4B31 FETCHVARA`](calls/4B.md#s4B31)
- `18:75D9` CALL
- `18:75EF` CALL
- `18:7623` CALL
- `18:766B` CALL

<a id="p18708E"></a>
### `18:708E` · offset `$6308E`

| Selector and name | Provenance |
|---|---|
| [`$4B37 CKENDLIN`](calls/4B.md#s4B37) | Wilson |

- `00:2FA7` FARCALL
- `07:571B` CALL via gate `00:2FA7` · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- `07:5728` CALL via gate `00:2FA7` · [`$4E73 AsmComp`](calls/4E.md#s4E73)
- ◆ `18:4137` CALL
- `18:421F` CALL
- `18:4754` CALL
- `18:5337` CALL
- `18:5B83` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:5BE1` CALL · [`$4AAD CKENDLINERR`](calls/4A.md#s4AAD)
- ◆ `18:5DFE` CALL · [`$4AFB CheckParserLineEnd`](calls/4A.md#s4AFB)
- `18:5F93` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:5FB1` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:6ECA` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:7052` JR · [`$4B31 FETCHVARA`](calls/4B.md#s4B31)
- `18:705F` CALL · [`$4B31 FETCHVARA`](calls/4B.md#s4B31)
- `18:7076` JR · [`$4B31 FETCHVARA`](calls/4B.md#s4B31), [`$4B34 FETCHVAR`](calls/4B.md#s4B34)
- ◆ `18:707E` JR · [`$4B31 FETCHVARA`](calls/4B.md#s4B31), [`$4B34 FETCHVAR`](calls/4B.md#s4B34)
- ◆ `18:708B` fallthrough · [`$4B31 FETCHVARA`](calls/4B.md#s4B31), [`$4B34 FETCHVAR`](calls/4B.md#s4B34)
- `18:70F0` CALL
- `18:76A3` CALL

<a id="p187091"></a>
### `18:7091` · offset `$63091`

| Selector and name | Provenance |
|---|---|
| [`$4B3A CKENDEXP`](calls/4B.md#s4B3A) | Wilson |

- `18:4146` CALL
- ◆ `18:6F3C` CALL · [`$4B16 ERREND`](calls/4B.md#s4B16)
- ◆ `18:6F49` CALL · [`$4B1C COMMAERR`](calls/4B.md#s4B1C)
- `18:708E` fallthrough · [`$4B37 CKENDLIN`](calls/4B.md#s4B37)
- `18:729C` CALL · [`$4B49 AHEADEQUAL`](calls/4B.md#s4B49), [`$4B4C PARSAHEADS`](calls/4B.md#s4B4C), [`$4B4F PARSAHEAD`](calls/4B.md#s4B4F)

<a id="p187099"></a>
### `18:7099` · offset `$63099`

| Selector and name | Provenance |
|---|---|
| [`$4B3D CKPARSEND`](calls/4B.md#s4B3D) | Wilson |

- ◆ `18:67B7` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p1870A7"></a>
### `18:70A7` · offset `$630A7`

| Selector and name | Provenance |
|---|---|
| [`$4B40 STOTYPEARG`](calls/4B.md#s4B40) | Wilson |

- `18:6802` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p1871DF"></a>
### `18:71DF` · offset `$631DF`

| Selector and name | Provenance |
|---|---|
| [`$4B43 ConvDim`](calls/4B.md#s4B43) | TI, TI SDK, Wilson |

- `18:712B` CALL
- `18:7131` CALL

<a id="p1871E2"></a>
### `18:71E2` · offset `$631E2`

| Selector and name | Provenance |
|---|---|
| [`$4B46 ConvDim00`](calls/4B.md#s4B46) | TI, TI SDK, Wilson |

- `18:6AE6` CALL
- ◆ `18:71DF` fallthrough · [`$4B43 ConvDim`](calls/4B.md#s4B43)

<a id="p1871F3"></a>
### `18:71F3` · offset `$631F3`

| Selector and name | Provenance |
|---|---|
| [`$4AEF ConvOP1`](calls/4A.md#s4AEF) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4AEF, including easydata.8xk at `15:4C43` (1×).

- `00:3B7D` FARCALL
- `02:4541` CALL via gate `00:3B7D` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:55A1` CALL via gate `00:3B7D`
- `02:60CC` CALL via gate `00:3B7D`
- `02:612E` CALL via gate `00:3B7D` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:61B3` CALL via gate `00:3B7D` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:627F` CALL via gate `00:3B7D` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:628E` CALL via gate `00:3B7D` · [`$4675 ThreeExec`](calls/46.md#s4675)
- `02:64B9` CALL via gate `00:3B7D`
- `03:619A` CALL via gate `00:3B7D` · [`$47AA DRAWSPLOT`](calls/47.md#s47AA)
- `03:6282` CALL via gate `00:3B7D`
- `04:444B` CALL via gate `00:3B7D` · [`$4804 XftoI`](calls/48.md#s4804)
- `04:46AD` CALL via gate `00:3B7D` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:67D7` CALL via gate `00:3B7D` · [`$488E Regraph`](calls/48.md#s488E)
- `04:7BF9` CALL via gate `00:3B7D`
- `18:500C` CALL
- ◆ `18:71E8` CALL · [`$4B46 ConvDim00`](calls/4B.md#s4B46)
- `1A:454D` CALL via gate `00:3B7D`

<a id="p187258"></a>
### `18:7258` · offset `$63258`

| Selector and name | Provenance |
|---|---|
| [`$4B49 AHEADEQUAL`](calls/4B.md#s4B49) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p18725C"></a>
### `18:725C` · offset `$6325C`

| Selector and name | Provenance |
|---|---|
| [`$4B4C PARSAHEADS`](calls/4B.md#s4B4C) | Wilson |

- ◆ `18:5CED` CALL · [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8)

<a id="p187260"></a>
### `18:7260` · offset `$63260`

| Selector and name | Provenance |
|---|---|
| [`$4B4F PARSAHEAD`](calls/4B.md#s4B4F) | Wilson |

- ◆ `18:6F51` CALL · [`$4B1F STEQARG2`](calls/4B.md#s4B1F)
- ◆ `18:6F57` CALL · [`$4B22 STEQARG`](calls/4B.md#s4B22)

<a id="p187395"></a>
### `18:7395` · offset `$63395`

| Selector and name | Provenance |
|---|---|
| [`$4B52 AnsName`](calls/4B.md#s4B52) | TI, TI SDK, WikiTI, Wilson |

- ◆ `18:610A` CALL · [`$4ABF StoAns`](calls/4A.md#s4ABF)
- ◆ `18:6635` CALL · [`$4AD7 RclAns`](calls/4A.md#s4AD7)

<a id="p18739E"></a>
### `18:739E` · offset `$6339E`

| Selector and name | Provenance |
|---|---|
| [`$4B55 STOCMPREALS`](calls/4B.md#s4B55) | Wilson |

- `18:61FA` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:629E` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)
- ◆ `18:64BC` CALL · [`$4AD4 StoOther`](calls/4A.md#s4AD4)

<a id="p187486"></a>
### `18:7486` · offset `$63486`

| Selector and name | Provenance |
|---|---|
| [`$4B58 GETDEPTR`](calls/4B.md#s4B58) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p187493"></a>
### `18:7493` · offset `$63493`

| Selector and name | Provenance |
|---|---|
| [`$4B5B PUSH2BOPER`](calls/4B.md#s4B5B) | Wilson |

- `18:585F` CALL
- `18:591A` CALL
- ◆ `18:5927` CALL · [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04)
- ◆ `18:5941` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E)
- ◆ `18:5945` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E)
- ◆ `18:5949` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E)
- ◆ `18:594F` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04)
- ◆ `18:5ABF` CALL · [`$4AA7 SAVEPARSE`](calls/4A.md#s4AA7)
- `18:6AEB` CALL
- ◆ `18:6B16` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9)
- ◆ `18:6B23` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6B72` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6EC4` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:753C` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:7543` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)

<a id="p1874A3"></a>
### `18:74A3` · offset `$634A3`

| Selector and name | Provenance |
|---|---|
| [`$4B5E POP2BOPER`](calls/4B.md#s4B5E) | Wilson |

- `18:586F` CALL
- ◆ `18:58CE` CALL · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)
- ◆ `18:5A5F` CALL
- ◆ `18:5A63` CALL
- ◆ `18:5A67` CALL
- ◆ `18:5A83` CALL · [`$4AA4 GETPARSE`](calls/4A.md#s4AA4)
- ◆ `18:67B3` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:67BB` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:6C49` CALL · [`$4AE9 StMatEl`](calls/4A.md#s4AE9), [`$4AEC STLSTVECEL`](calls/4A.md#s4AEC)
- `18:6CA6` CALL
- ◆ `18:6CBE` CALL
- `18:7584` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)
- `18:758B` CALL · [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5)

<a id="p1874AC"></a>
### `18:74AC` · offset `$634AC`

| Selector and name | Provenance |
|---|---|
| [`$4B61 PUSHOPER`](calls/4B.md#s4B61) | Wilson |

- ◆ `18:5968` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:6852` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:68D0` JP · [`$4B10 PUSHNUM`](calls/4B.md#s4B10)

<a id="p1874BD"></a>
### `18:74BD` · offset `$634BD`

| Selector and name | Provenance |
|---|---|
| [`$4B64 POPOPER`](calls/4B.md#s4B64) | Wilson |

- `18:5BD6` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:5FDE` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- ◆ `18:679F` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `18:67C3` CALL · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- ◆ `18:6949` CALL
- `18:6A01` CALL
- `18:6B12` JP
- `18:6FCF` CALL
- `18:6FDF` CALL
- `18:70DD` CALL

<a id="p187522"></a>
### `18:7522` · offset `$63522`

| Selector and name | Provenance |
|---|---|
| [`$4AF2 Find_Parse_Formula`](calls/4A.md#s4AF2) | TI, TI SDK, Wilson |

- `00:3577` FARCALL
- `03:7074` CALL via gate `00:3577`

<a id="p187525"></a>
### `18:7525` · offset `$63525`

| Selector and name | Provenance |
|---|---|
| [`$4AF5 PARSE_FORMULA`](calls/4A.md#s4AF5) | Wilson |

- `00:3217` FARCALL
- `05:5244` CALL via gate `00:3217`
- `05:5A26` CALL via gate `00:3217`
- ◆ `18:5F63` CALL · [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE)
- `18:7522` fallthrough · [`$4AF2 Find_Parse_Formula`](calls/4A.md#s4AF2)

<a id="p187EF5"></a>
### `18:7EF5` · offset `$63EF5`

| Selector and name | Provenance |
|---|---|
| [`$4E5E ReadProgramString`](calls/4E.md#s4E5E) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p187EFB"></a>
### `18:7EFB` · offset `$63EFB`

| Selector and name | Provenance |
|---|---|
| [`$4E61 ReadProgramExpression`](calls/4E.md#s4E61) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p187F35"></a>
### `18:7F35` · offset `$63F35`

| Selector and name | Provenance |
|---|---|
| [`$4F45 Disp`](calls/4F.md#s4F45) | TI, TI SDK, Wilson |

- `00:0A5B` CALL via gate `00:3EEF` · [`$4C90 forcecmd`](calls/4C.md#s4C90)
- `00:3EEF` FARCALL
- `03:4DCF` CALL via gate `00:3EEF` · [`$4BB2 OutputExpr`](calls/4B.md#s4BB2)
- ◆ `18:7F93` CALL · [`$4E64 WaitAfterResult`](calls/4E.md#s4E64)

<a id="p187F8F"></a>
### `18:7F8F` · offset `$63F8F`

| Selector and name | Provenance |
|---|---|
| [`$4E64 WaitAfterResult`](calls/4E.md#s4E64) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p194000"></a>
### `19:4000` · offset `$64000`

| Selector and name | Provenance |
|---|---|
| [`$4B79 Random`](calls/4B.md#s4B79) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $4B79, including easydata.8xk at `15:445A` (1×), probsi83.8xk at `15:4124` (1×).

- `00:3A1B` FARCALL
- `02:4F71` CALL via gate `00:3A1B`
- `02:5881` CALL via gate `00:3A1B` · [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:6161` CALL via gate `00:3A1B` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `18:5BCE` CALL via gate `00:3A1B` · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)
- `1A:5E85` CALL via gate `00:3A1B`
- `1A:5ED3` CALL via gate `00:3A1B`

<a id="p19403D"></a>
### `19:403D` · offset `$6403D`

| Selector and name | Provenance |
|---|---|
| [`$4B7C StoRand`](calls/4B.md#s4B7C) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4B7C, including easydata.8xk at `15:4462` (1×).

- `00:2DE5` FARCALL
- `18:5BDC` CALL via gate `00:2DE5` · [`$4A9E PARSEOFF`](calls/4A.md#s4A9E), [`$4AF8 ScanExpressionSpan`](calls/4A.md#s4AF8), [`$4AFE DispatchParserToken`](calls/4A.md#s4AFE), [`$4B04 ResumeFormulaParser`](calls/4B.md#s4B04), [`$50D7 DispatchParserTable`](calls/50.md#s50D7)

<a id="p1940C1"></a>
### `19:40C1` · offset `$640C1`

| Selector and name | Provenance |
|---|---|
| [`$4B7F RandInit`](calls/4B.md#s4B7F) | TI, TI SDK, WikiTI, Wilson |

- ◆ `19:406E` CALL · [`$4B7C StoRand`](calls/4B.md#s4B7C)
- ◆ `19:427F` CALL
- `19:4509` CALL

<a id="p194126"></a>
### `19:4126` · offset `$64126`

| Selector and name | Provenance |
|---|---|
| [`$4B82 ResetStacks`](calls/4B.md#s4B82) | WikiTI |

- `00:0919` CALL via gate `00:3EAD`
- `00:3EAD` FARCALL
- `05:58AE` CALL via gate `00:3EAD`
- `18:7705` CALL via gate `00:3EAD`

<a id="p194139"></a>
### `19:4139` · offset `$64139`

| Selector and name | Provenance |
|---|---|
| [`$4B85 Factorial`](calls/4B.md#s4B85) | TI, TI SDK, Wilson |

- `00:396D` FARCALL
- `02:5C0A` CALL via gate `00:396D` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077)

<a id="p19466C"></a>
### `19:466C` · offset `$6466C`

| Selector and name | Provenance |
|---|---|
| [`$4B8E ITSOLVER`](calls/4B.md#s4B8E) | Wilson |

- `00:3385` FARCALL
- `04:4D1B` CALL via gate `00:3385` · [`$4810 GRDECODA`](calls/48.md#s4810)

<a id="p19467E"></a>
### `19:467E` · offset `$6467E`

| Selector and name | Provenance |
|---|---|
| [`$4B91 GRITSOLVER`](calls/4B.md#s4B91) | Wilson |

- `00:3379` FARCALL
- `04:4BAE` CALL via gate `00:3379` · [`$4810 GRDECODA`](calls/48.md#s4810)

<a id="p1946A5"></a>
### `19:46A5` · offset `$646A5`

| Selector and name | Provenance |
|---|---|
| [`$4B94 ITSOLVERB`](calls/4B.md#s4B94) | Wilson |

- `00:39AF` FARCALL
- `02:6432` CALL via gate `00:39AF` · [`$467B FourExec`](calls/46.md#s467B)

<a id="p1946BC"></a>
### `19:46BC` · offset `$646BC`

| Selector and name | Provenance |
|---|---|
| [`$4B97 ITSOLVERNB`](calls/4B.md#s4B97) | Wilson |

- `00:3985` FARCALL
- `02:5FCC` CALL via gate `00:3985` · [`$4675 ThreeExec`](calls/46.md#s4675)

<a id="p194E8E"></a>
### `19:4E8E` · offset `$64E8E`

| Selector and name | Provenance |
|---|---|
| [`$45CD PullDownChk`](calls/45.md#s45CD) | WikiTI |

- `00:0497` CALL via gate `00:3F55` · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:3F55` FARCALL
- `1C:45D5` CALL via gate `00:3F55` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:48B9` CALL via gate `00:3F55`
- `1C:65CC` CALL via gate `00:3F55`
- `1C:71C5` CALL via gate `00:3F55`

<a id="p194EA9"></a>
### `19:4EA9` · offset `$64EA9`

| Selector and name | Provenance |
|---|---|
| [`$45D0 MenuCatCommon`](calls/45.md#s45D0) | Wilson |

- `00:2F23` FARCALL
- `07:5D58` CALL via gate `00:2F23` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- ◆ `19:4EA6` fallthrough · [`$45CD PullDownChk`](calls/45.md#s45CD)

<a id="p194ED6"></a>
### `19:4ED6` · offset `$64ED6`

| Selector and name | Provenance |
|---|---|
| [`$45D3 ZIfCatalog`](calls/45.md#s45D3) | Wilson |

- `00:2F53` FARCALL
- `07:5DD0` CALL via gate `00:2F53` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)

<a id="p195046"></a>
### `19:5046` · offset `$65046`

| Selector and name | Provenance |
|---|---|
| [`$45D6 ZIfMatrixMenu`](calls/45.md#s45D6) | Wilson |

- `00:2F2F` FARCALL
- `07:5D7B` CALL via gate `00:2F2F` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- ◆ `19:4FC9` CALL · [`$45CD PullDownChk`](calls/45.md#s45CD)
- ◆ `19:51CA` CALL
- ◆ `19:686D` CALL · [`$4600 PrevContext`](calls/46.md#s4600)

<a id="p19505A"></a>
### `19:505A` · offset `$6505A`

| Selector and name | Provenance |
|---|---|
| [`$45D9 LoadMenuNum`](calls/45.md#s45D9) | Wilson |

- `00:2E87` FARCALL
- `07:6CFB` CALL via gate `00:2E87`
- `18:5353` CALL via gate `00:2E87`
- `19:6E11` CALL
- `1C:5B55` CALL via gate `00:2E87` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p19505C"></a>
### `19:505C` · offset `$6505C`

| Selector and name | Provenance |
|---|---|
| [`$45DC LoadMenuNumL`](calls/45.md#s45DC) | Wilson |

- `00:2D97` FARCALL
- ◆ `19:505A` fallthrough · [`$45D9 LoadMenuNum`](calls/45.md#s45D9)
- `19:5536` JP · [`$45DF MenCatRet`](calls/45.md#s45DF)
- `1C:5BFF` CALL via gate `00:2D97`

<a id="p195209"></a>
### `19:5209` · offset `$65209`

| Selector and name | Provenance |
|---|---|
| [`$5062 PrepareMenuRows`](calls/50.md#s5062) | Research |

- ◆ `19:5008` CALL · [`$45CD PullDownChk`](calls/45.md#s45CD), [`$45DC LoadMenuNumL`](calls/45.md#s45DC), [`$45DF MenCatRet`](calls/45.md#s45DF)
- ◆ `19:5597` CALL · [`$45DF MenCatRet`](calls/45.md#s45DF)

<a id="p19521C"></a>
### `19:521C` · offset `$6521C`

| Selector and name | Provenance |
|---|---|
| [`$505F RedrawMenuAtCursor`](calls/50.md#s505F) | Research |

- `19:570D` CALL · [`$45DF MenCatRet`](calls/45.md#s45DF)

<a id="p1952E3"></a>
### `19:52E3` · offset `$652E3`

| Selector and name | Provenance |
|---|---|
| [`$5065 DispMenuTitle`](calls/50.md#s5065) | TI |

- ◆ `19:525F` CALL · [`$505F RedrawMenuAtCursor`](calls/50.md#s505F), [`$5062 PrepareMenuRows`](calls/50.md#s5062)

<a id="p1954FC"></a>
### `19:54FC` · offset `$654FC`

| Selector and name | Provenance |
|---|---|
| [`$45DF MenCatRet`](calls/45.md#s45DF) | Wilson |

- `00:2F5F` FARCALL
- `07:5F0D` CALL via gate `00:2F5F` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- ◆ `19:4EA6` JP · [`$45CD PullDownChk`](calls/45.md#s45CD)
- `19:503B` CALL · [`$45CD PullDownChk`](calls/45.md#s45CD), [`$45DC LoadMenuNumL`](calls/45.md#s45DC)

<a id="p195845"></a>
### `19:5845` · offset `$65845`

| Selector and name | Provenance |
|---|---|
| [`$45E2 ClassifyMenuKey`](calls/45.md#s45E2) | Research |

- `00:2F59` FARCALL
- `07:5E8E` CALL via gate `00:2F59` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- ◆ `19:5842` fallthrough · [`$45DF MenCatRet`](calls/45.md#s45DF), [`$45E5 MenuEdKey`](calls/45.md#s45E5)

<a id="p195883"></a>
### `19:5883` · offset `$65883`

| Selector and name | Provenance |
|---|---|
| [`$45E5 MenuEdKey`](calls/45.md#s45E5) | Wilson |

- `00:2F65` FARCALL
- `07:5F4D` CALL via gate `00:2F65` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- ◆ `19:586F` JR · [`$45DF MenCatRet`](calls/45.md#s45DF)
- `19:5879` JR · [`$45DF MenCatRet`](calls/45.md#s45DF)
- `19:5FCF` JP · [`$45DF MenCatRet`](calls/45.md#s45DF)
- `19:5FDA` JP · [`$45DF MenCatRet`](calls/45.md#s45DF)

<a id="p195BD6"></a>
### `19:5BD6` · offset `$65BD6`

| Selector and name | Provenance |
|---|---|
| [`$45E8 SaveContextFlags`](calls/45.md#s45E8) | Research |

- `00:2F3B` FARCALL
- `07:5D8E` CALL via gate `00:2F3B` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5DAB` CALL via gate `00:2F3B` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- ◆ `19:4FFE` CALL · [`$45CD PullDownChk`](calls/45.md#s45CD), [`$45DC LoadMenuNumL`](calls/45.md#s45DC)

<a id="p195BEF"></a>
### `19:5BEF` · offset `$65BEF`

| Selector and name | Provenance |
|---|---|
| [`$45EB notalphnum`](calls/45.md#s45EB) | Wilson |

- `00:2F41` FARCALL
- `07:5D91` CALL via gate `00:2F41` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5DAE` CALL via gate `00:2F41` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- ◆ `19:5001` CALL · [`$45CD PullDownChk`](calls/45.md#s45CD), [`$45DC LoadMenuNumL`](calls/45.md#s45DC)

<a id="p195C14"></a>
### `19:5C14` · offset `$65C14`

| Selector and name | Provenance |
|---|---|
| [`$45EE SaveSavedFlags`](calls/45.md#s45EE) | Wilson |

- `00:2F35` FARCALL
- `07:5D84` CALL via gate `00:2F35` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `19:4FD2` CALL · [`$45CD PullDownChk`](calls/45.md#s45CD)
- `19:51E4` CALL
- `19:6875` CALL · [`$4600 PrevContext`](calls/46.md#s4600)

<a id="p195C21"></a>
### `19:5C21` · offset `$65C21`

| Selector and name | Provenance |
|---|---|
| [`$5068 ConditionalGraphRestore`](calls/50.md#s5068) | Research |

- ◆ `19:5BBE` CALL

<a id="p195C35"></a>
### `19:5C35` · offset `$65C35`

| Selector and name | Provenance |
|---|---|
| [`$45F1 SetMenuFlags`](calls/45.md#s45F1) | Wilson |

- `00:3721` FARCALL
- `19:5B5B` CALL
- ◆ `19:5BBB` CALL

<a id="p195D0C"></a>
### `19:5D0C` · offset `$65D0C`

| Selector and name | Provenance |
|---|---|
| [`$5053 CheckIndexedEntry`](calls/50.md#s5053) | Research |

- ◆ `19:580C` CALL · [`$45DF MenCatRet`](calls/45.md#s45DF)
- ◆ `19:587C` CALL · [`$45DF MenCatRet`](calls/45.md#s45DF)

<a id="p195F16"></a>
### `19:5F16` · offset `$65F16`

| Selector and name | Provenance |
|---|---|
| [`$45F4 RstrSomeFlags`](calls/45.md#s45F4) | Wilson |

- `00:344B` FARCALL

<a id="p1960EC"></a>
### `19:60EC` · offset `$660EC`

| Selector and name | Provenance |
|---|---|
| [`$45F7 RstrOScreen`](calls/45.md#s45F7) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $45F7, including Graph3 at `15:40B2` (1×).

- `00:0945` CALL via gate `00:3EC5`
- `00:3EC5` FARCALL

<a id="p19610D"></a>
### `19:610D` · offset `$6610D`

| Selector and name | Provenance |
|---|---|
| [`$45FA SaveOScreen`](calls/45.md#s45FA) | Wilson |

- `00:0276` CALL via gate `00:3F97`
- `00:3F97` FARCALL

<a id="p19612E"></a>
### `19:612E` · offset `$6612E`

| Selector and name | Provenance |
|---|---|
| [`$4C7B SaveDisp`](calls/4C.md#s4C7B) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4C7B, including Graph3 at `15:44C9` (1×).

- `00:2D9D` FARCALL
- ◆ `19:6129` CALL · [`$45FA SaveOScreen`](calls/45.md#s45FA)
- `1B:5A3D` CALL via gate `00:2D9D` · [`$4CC3 SaveEditorDisplay`](calls/4C.md#s4CC3), [`$4CE7 SaveEditorDisplay`](calls/4C.md#s4CE7)

<a id="p19684B"></a>
### `19:684B` · offset `$6684B`

| Selector and name | Provenance |
|---|---|
| [`$45FD dispListName`](calls/45.md#s45FD) | Wilson |

- `00:3145` FARCALL
- `05:70B2` CALL via gate `00:3145` · [`$48F7 dispListNameY`](calls/48.md#s48F7)
- `19:5F19` JP · [`$45F4 RstrSomeFlags`](calls/45.md#s45F4)
- ◆ `19:5F1E` JP · [`$45F4 RstrSomeFlags`](calls/45.md#s45F4)
- `19:5F26` JP · [`$45F4 RstrSomeFlags`](calls/45.md#s45F4)

<a id="p19686D"></a>
### `19:686D` · offset `$6686D`

| Selector and name | Provenance |
|---|---|
| [`$4600 PrevContext`](calls/46.md#s4600) | WikiTI |

- `00:0B7D` CALL via gate `00:3F13`
- `00:3F13` FARCALL

<a id="p196880"></a>
### `19:6880` · offset `$66880`

| Selector and name | Provenance |
|---|---|
| [`$4603 CompareContext`](calls/46.md#s4603) | WikiTI |

- `00:06F2` CALL via gate `00:3F85` · [`$4033 NewContext0`](calls/40.md#s4033)
- `00:3F85` FARCALL
- `19:5927` CALL

<a id="p19692D"></a>
### `19:692D` · offset `$6692D`

| Selector and name | Provenance |
|---|---|
| [`$508F ForceFullScreen`](calls/50.md#s508F) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 17 sites for $508F, including Symbolic at `15:40B0` (1×), NoteFlio.8xk at `15:79B3` (1×), areaform.8xk at `15:407E` (1×).

- `00:2DA3` FARCALL
- `1D:61E6` CALL via gate `00:2DA3`

<a id="p1969A1"></a>
### `19:69A1` · offset `$669A1`

| Selector and name | Provenance |
|---|---|
| [`$44EC sDone`](calls/44.md#s44EC) | Wilson |

- `00:3373` FARCALL
- `04:4B12` CALL via gate `00:3373` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:4D76` CALL via gate `00:3373`
- `04:5614` CALL via gate `00:3373` · [`$4810 GRDECODA`](calls/48.md#s4810), [`$50A4 ForceGraphKeypress`](calls/50.md#s50A4)
- `04:6B11` CALL via gate `00:3373` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6BD9` CALL via gate `00:3373` · [`$488E Regraph`](calls/48.md#s488E)
- `04:7C07` CALL via gate `00:3373` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `04:7CBF` CALL via gate `00:3373` · [`$4BFA MATHTANLN`](calls/4B.md#s4BFA)
- `05:65A1` CALL via gate `00:3373`

<a id="p1969B3"></a>
### `19:69B3` · offset `$669B3`

| Selector and name | Provenance |
|---|---|
| [`$44EF serrort`](calls/44.md#s44EF) | Wilson |

- `00:39FD` FARCALL
- `02:4D24` CALL via gate `00:39FD` · [`$465A SEQSET`](calls/46.md#s465A), [`$465D SEQSOLVE`](calls/46.md#s465D)
- `04:6DAB` CALL via gate `00:39FD` · [`$488E Regraph`](calls/48.md#s488E)
- `04:7065` CALL via gate `00:39FD`
- ◆ `19:423B` CALL
- `19:69B1` fallthrough · [`$44EC sDone`](calls/44.md#s44EC)

<a id="p197299"></a>
### `19:7299` · offset `$67299`

| Selector and name | Provenance |
|---|---|
| [`$50C8 UngroupVar`](calls/50.md#s50C8) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1972C7"></a>
### `19:72C7` · offset `$672C7`

| Selector and name | Provenance |
|---|---|
| [`$50C5 GroupAllVars`](calls/50.md#s50C5) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1A42DB"></a>
### `1A:42DB` · offset `$682DB`

| Selector and name | Provenance |
|---|---|
| [`$4BA0 LogGamma`](calls/4B.md#s4BA0) | Wilson |

- `1A:43E2` CALL
- `1A:44EF` CALL
- `1A:44FF` CALL
- `1A:4512` CALL
- `1A:4774` CALL
- `1A:477B` CALL
- `1A:4949` CALL
- `1A:49E9` CALL
- `1A:4B68` CALL
- `1A:4B6F` CALL
- `1A:4B7C` CALL
- `1A:4C1C` CALL
- `1A:4C23` CALL
- `1A:4C30` CALL

<a id="p1A5D01"></a>
### `1A:5D01` · offset `$69D01`

| Selector and name | Provenance |
|---|---|
| [`$4B9A ExTest_INT`](calls/4B.md#s4B9A) | Wilson |

- `00:346F` FARCALL

<a id="p1A5EE2"></a>
### `1A:5EE2` · offset `$69EE2`

| Selector and name | Provenance |
|---|---|
| [`$4B9D DispatchByByteOffset`](calls/4B.md#s4B9D) | Research |

- `00:3991` FARCALL
- `02:616E` CALL via gate `00:3991` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:651C` CALL via gate `00:3991` · [`$4675 ThreeExec`](calls/46.md#s4675), [`$467B FourExec`](calls/46.md#s467B), [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `03:6AD0` CALL via gate `00:3991`
- `07:72CD` CALL via gate `00:3991`
- `1A:64A3` CALL · [`$4BA3 OneVar`](calls/4B.md#s4BA3), [`$50D4 TwoVarSet`](calls/50.md#s50D4)

<a id="p1A636D"></a>
### `1A:636D` · offset `$6A36D`

| Selector and name | Provenance |
|---|---|
| [`$50D4 TwoVarSet`](calls/50.md#s50D4) | TI, TI SDK, Wilson |

- `00:3469` FARCALL

<a id="p1A6378"></a>
### `1A:6378` · offset `$6A378`

| Selector and name | Provenance |
|---|---|
| [`$4BA3 OneVar`](calls/4B.md#s4BA3) | TI, TI SDK, Wilson |

- `00:2E0F` FARCALL

<a id="p1A7440"></a>
### `1A:7440` · offset `$6B440`

| Selector and name | Provenance |
|---|---|
| [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6) | Wilson |

- `00:3925` FARCALL
- `02:50F4` CALL via gate `00:3925` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `02:5104` CALL via gate `00:3925` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)

<a id="p1A7542"></a>
### `1A:7542` · offset `$6B542`

| Selector and name | Provenance |
|---|---|
| [`$4BA9 ORDSTAT`](calls/4B.md#s4BA9) | Wilson |

- `00:3949` FARCALL
- `02:582C` CALL via gate `00:3949` · [`$5077 UnaryOperandDispatch`](calls/50.md#s5077), [`$507A BinaryOperandDispatch`](calls/50.md#s507A)
- `03:63F1` CALL via gate `00:3949`
- `1A:64DF` CALL
- ◆ `1A:7508` CALL · [`$4BA6 ONEVARS_0`](calls/4B.md#s4BA6)

<a id="p1A7AD4"></a>
### `1A:7AD4` · offset `$6BAD4`

| Selector and name | Provenance |
|---|---|
| [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC) | Wilson |

- `00:2DCD` FARCALL
- `18:7BA8` CALL via gate `00:2DCD`

<a id="p1A7E10"></a>
### `1A:7E10` · offset `$6BE10`

| Selector and name | Provenance |
|---|---|
| [`$4BAF ANOVA_SPEC`](calls/4B.md#s4BAF) | Wilson |

- `00:2DD3` FARCALL
- `18:7CEA` CALL via gate `00:2DD3`

<a id="p1B5100"></a>
### `1B:5100` · offset `$6D100`

| Selector and name | Provenance |
|---|---|
| [`$4C75 AppGetCbl`](calls/4C.md#s4C75) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5125"></a>
### `1B:5125` · offset `$6D125`

| Selector and name | Provenance |
|---|---|
| [`$4C78 AppGetCalc`](calls/4C.md#s4C78) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B538B"></a>
### `1B:538B` · offset `$6D38B`

| Selector and name | Provenance |
|---|---|
| [`$4C1E DialogStartGetKey`](calls/4C.md#s4C1E) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5391"></a>
### `1B:5391` · offset `$6D391`

| Selector and name | Provenance |
|---|---|
| [`$4C21 StartDialog_Override`](calls/4C.md#s4C21) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5396"></a>
### `1B:5396` · offset `$6D396`

| Selector and name | Provenance |
|---|---|
| [`$4C03 StartDialog`](calls/4C.md#s4C03) | WikiTI |

- `1B:5506` JP · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B), [`$4C1E DialogStartGetKey`](calls/4C.md#s4C1E), [`$4C21 StartDialog_Override`](calls/4C.md#s4C21), [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E)

<a id="p1B5397"></a>
### `1B:5397` · offset `$6D397`

| Selector and name | Provenance |
|---|---|
| [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E) | Research |

- ◆ `1B:5396` fallthrough · [`$4C03 StartDialog`](calls/4C.md#s4C03)

<a id="p1B5444"></a>
### `1B:5444` · offset `$6D444`

| Selector and name | Provenance |
|---|---|
| [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B) | WikiTI |

- `1B:543B` JR · [`$4C1E DialogStartGetKey`](calls/4C.md#s4C1E), [`$4C21 StartDialog_Override`](calls/4C.md#s4C21), [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E)

<a id="p1B5657"></a>
### `1B:5657` · offset `$6D657`

| Selector and name | Provenance |
|---|---|
| [`$4C06 DialogInit`](calls/4C.md#s4C06) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5674"></a>
### `1B:5674` · offset `$6D674`

| Selector and name | Provenance |
|---|---|
| [`$4C2A ResDialogCallback`](calls/4C.md#s4C2A) | WikiTI |

- `1B:5671` fallthrough · [`$4C06 DialogInit`](calls/4C.md#s4C06)

<a id="p1B5679"></a>
### `1B:5679` · offset `$6D679`

| Selector and name | Provenance |
|---|---|
| [`$4FE1 ResDialogKeyOverride`](calls/4F.md#s4FE1) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5690"></a>
### `1B:5690` · offset `$6D690`

| Selector and name | Provenance |
|---|---|
| [`$4C15 SetDialogKeyOverride`](calls/4C.md#s4C15) | WikiTI |

- ◆ `1B:5391` CALL · [`$4C21 StartDialog_Override`](calls/4C.md#s4C21)

<a id="p1B569B"></a>
### `1B:569B` · offset `$6D69B`

| Selector and name | Provenance |
|---|---|
| [`$4C18 ResDialogKeyOverride`](calls/4C.md#s4C18) | WikiTI |

- ◆ `1B:539A` CALL · [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E)

<a id="p1B56A0"></a>
### `1B:56A0` · offset `$6D6A0`

| Selector and name | Provenance |
|---|---|
| [`$4C24 CallDialogCallback`](calls/4C.md#s4C24) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B56AC"></a>
### `1B:56AC` · offset `$6D6AC`

| Selector and name | Provenance |
|---|---|
| [`$4C27 SetDialogCallback`](calls/4C.md#s4C27) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B56BC"></a>
### `1B:56BC` · offset `$6D6BC`

| Selector and name | Provenance |
|---|---|
| [`$4C09 GetDialogNumOP1`](calls/4C.md#s4C09) | WikiTI |

- ◆ `1B:56EC` CALL · [`$4C2D CopyDialogNum`](calls/4C.md#s4C2D)

<a id="p1B56CA"></a>
### `1B:56CA` · offset `$6D6CA`

| Selector and name | Provenance |
|---|---|
| [`$4C0C SetDialogNumOP1`](calls/4C.md#s4C0C) | WikiTI |

- ◆ `1B:56F1` JR · [`$4C2D CopyDialogNum`](calls/4C.md#s4C2D)

<a id="p1B56DF"></a>
### `1B:56DF` · offset `$6D6DF`

| Selector and name | Provenance |
|---|---|
| [`$4C0F GetDialogNumHL`](calls/4C.md#s4C0F) | WikiTI |

- ◆ `1B:56BC` CALL · [`$4C09 GetDialogNumOP1`](calls/4C.md#s4C09)
- ◆ `1B:56CA` CALL · [`$4C0C SetDialogNumOP1`](calls/4C.md#s4C0C)

<a id="p1B56EA"></a>
### `1B:56EA` · offset `$6D6EA`

| Selector and name | Provenance |
|---|---|
| [`$4C2D CopyDialogNum`](calls/4C.md#s4C2D) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B56F3"></a>
### `1B:56F3` · offset `$6D6F3`

| Selector and name | Provenance |
|---|---|
| [`$4C12 CheckInclusiveBounds`](calls/4C.md#s4C12) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5743"></a>
### `1B:5743` · offset `$6D743`

| Selector and name | Provenance |
|---|---|
| [`$4C5D MatchDialogByte`](calls/4C.md#s4C5D) | Research |

- ◆ `1B:514A` CALL · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B)
- ◆ `1B:544F` CALL · [`$4C1B ForceDialogKeypress`](calls/4C.md#s4C1B), [`$4C1E DialogStartGetKey`](calls/4C.md#s4C1E), [`$4C21 StartDialog_Override`](calls/4C.md#s4C21), [`$4D3E StartDialogWithIndex`](calls/4D.md#s4D3E)
- ◆ `1B:5687` CALL · [`$4FE1 ResDialogKeyOverride`](calls/4F.md#s4FE1)

<a id="p1B5762"></a>
### `1B:5762` · offset `$6D762`

| Selector and name | Provenance |
|---|---|
| [`$4C96 Get_NumKey`](calls/4C.md#s4C96) | WikiTI, Wilson |

- `1B:5769` JR
- `1B:577E` JR
- `1B:5785` JR
- `1B:5789` JR
- `1B:5796` JR

<a id="p1B57BA"></a>
### `1B:57BA` · offset `$6D7BA`

| Selector and name | Provenance |
|---|---|
| [`$4D2F initsmalleditlinevar`](calls/4D.md#s4D2F) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B57C4"></a>
### `1B:57C4` · offset `$6D7C4`

| Selector and name | Provenance |
|---|---|
| [`$4D32 initsmalleditlineop1`](calls/4D.md#s4D32) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B57CE"></a>
### `1B:57CE` · offset `$6D7CE`

| Selector and name | Provenance |
|---|---|
| [`$4CA5 initsmalleditline`](calls/4C.md#s4CA5) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B57E1"></a>
### `1B:57E1` · offset `$6D7E1`

| Selector and name | Provenance |
|---|---|
| [`$4E1F startsmalleditreturn`](calls/4E.md#s4E1F) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B57F0"></a>
### `1B:57F0` · offset `$6D7F0`

| Selector and name | Provenance |
|---|---|
| [`$4CA8 startsmalledit`](calls/4C.md#s4CA8) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B58CB"></a>
### `1B:58CB` · offset `$6D8CB`

| Selector and name | Provenance |
|---|---|
| [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5A2C"></a>
### `1B:5A2C` · offset `$6DA2C`

| Selector and name | Provenance |
|---|---|
| [`$4CC3 SaveEditorDisplay`](calls/4C.md#s4CC3) | Research |
| [`$4CE7 SaveEditorDisplay`](calls/4C.md#s4CE7) | Research |

- ◆ `1B:6409` CALL · [`$4D2C CheckEditorRestore`](calls/4D.md#s4D2C)

<a id="p1B5A44"></a>
### `1B:5A44` · offset `$6DA44`

| Selector and name | Provenance |
|---|---|
| [`$4CC0 RestoreEditorFrame`](calls/4C.md#s4CC0) | Research |
| [`$4CE4 RestoreEditorFrame`](calls/4C.md#s4CE4) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5A56"></a>
### `1B:5A56` · offset `$6DA56`

| Selector and name | Provenance |
|---|---|
| [`$4CA2 ReleaseSedit`](calls/4C.md#s4CA2) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5A7B"></a>
### `1B:5A7B` · offset `$6DA7B`

| Selector and name | Provenance |
|---|---|
| [`$4CBD DoNothing`](calls/4C.md#s4CBD) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5A7C"></a>
### `1B:5A7C` · offset `$6DA7C`

| Selector and name | Provenance |
|---|---|
| [`$4CC6 EnterSmallEditor`](calls/4C.md#s4CC6) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5A89"></a>
### `1B:5A89` · offset `$6DA89`

| Selector and name | Provenance |
|---|---|
| [`$4CBA RestoreEditorDisplay`](calls/4C.md#s4CBA) | Research |
| [`$4CDE RestoreEditorDisplay`](calls/4C.md#s4CDE) | Research |

- ◆ `1B:6406` JP · [`$4D2C CheckEditorRestore`](calls/4D.md#s4D2C)

<a id="p1B5AC3"></a>
### `1B:5AC3` · offset `$6DAC3`

| Selector and name | Provenance |
|---|---|
| [`$4CF0 LocatePreviousEditorToken`](calls/4C.md#s4CF0) | Research |

- ◆ `1B:5DC1` CALL · [`$4CF6 InitializeEditorWithMode`](calls/4C.md#s4CF6)

<a id="p1B5AE1"></a>
### `1B:5AE1` · offset `$6DAE1`

| Selector and name | Provenance |
|---|---|
| [`$4CD2 RenderBeforeCursor`](calls/4C.md#s4CD2) | Research |

- `1B:5978` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- ◆ `1B:5AC6` JR · [`$4CF0 LocatePreviousEditorToken`](calls/4C.md#s4CF0)
- ◆ `1B:5D54` CALL · [`$4CF6 InitializeEditorWithMode`](calls/4C.md#s4CF6)

<a id="p1B5B53"></a>
### `1B:5B53` · offset `$6DB53`

| Selector and name | Provenance |
|---|---|
| [`$4CCF BlankToEditorEdge`](calls/4C.md#s4CCF) | Research |

- `00:3C1F` FARCALL
- `01:5C59` CALL via gate `00:3C1F` · [`$4552 EraseEOL`](calls/45.md#s4552)
- ◆ `1B:5CE9` CALL · [`$4CCC RenderEditorTail`](calls/4C.md#s4CCC)
- ◆ `1B:60A7` CALL · [`$4D14 AdvanceEditorLine`](calls/4D.md#s4D14)
- ◆ `1B:623E` CALL · [`$4D20 RenderTailToBottom`](calls/4D.md#s4D20)
- ◆ `1B:625F` CALL · [`$4D23 FinishEditorLines`](calls/4D.md#s4D23)

<a id="p1B5BD7"></a>
### `1B:5BD7` · offset `$6DBD7`

| Selector and name | Provenance |
|---|---|
| [`$4CF3 PrepareEditorCursor`](calls/4C.md#s4CF3) | Research |

- `00:30AF` FARCALL
- `06:46AB` CALL via gate `00:30AF` · [`$494E InsDisp`](calls/49.md#s494E)
- `1B:5935` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- `1B:59B0` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- `1B:5A1E` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- ◆ `1B:5A26` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- ◆ `1B:5DC8` CALL · [`$4CF6 InitializeEditorWithMode`](calls/4C.md#s4CF6)
- ◆ `1B:63CD` CALL · [`$4E2B errchkalphabox`](calls/4E.md#s4E2B)
- ◆ `1B:63EB` JP · [`$4CEA InitializeEquationEditor`](calls/4C.md#s4CEA)

<a id="p1B5C50"></a>
### `1B:5C50` · offset `$6DC50`

| Selector and name | Provenance |
|---|---|
| [`$4CB7 RestorePenColumn`](calls/4C.md#s4CB7) | Research |

- `00:36F1` FARCALL
- `03:4A03` CALL via gate `00:36F1`

<a id="p1B5C59"></a>
### `1B:5C59` · offset `$6DC59`

| Selector and name | Provenance |
|---|---|
| [`$4CCC RenderEditorTail`](calls/4C.md#s4CCC) | Research |

- `00:3C5B` FARCALL
- `01:62F6` CALL via gate `00:3C5B` · [`$45A9 fdispEOL`](calls/45.md#s45A9)
- ◆ `1B:58AF` CALL
- `1B:5966` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- ◆ `1B:5D4C` CALL · [`$4CF6 InitializeEditorWithMode`](calls/4C.md#s4CF6)

<a id="p1B5CF4"></a>
### `1B:5CF4` · offset `$6DCF4`

| Selector and name | Provenance |
|---|---|
| [`$4CC9 InitializeEditorZero`](calls/4C.md#s4CC9) | Research |

- `00:3BEF` FARCALL
- `01:57FA` CALL via gate `00:3BEF` · [`$4519 putbuf1`](calls/45.md#s4519)
- `1B:59E5` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)

<a id="p1B5CF5"></a>
### `1B:5CF5` · offset `$6DCF5`

| Selector and name | Provenance |
|---|---|
| [`$4CF6 InitializeEditorWithMode`](calls/4C.md#s4CF6) | Research |

- `1B:59F1` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- ◆ `1B:5CF4` fallthrough · [`$4CC9 InitializeEditorZero`](calls/4C.md#s4CC9)

<a id="p1B5DCC"></a>
### `1B:5DCC` · offset `$6DDCC`

| Selector and name | Provenance |
|---|---|
| [`$4CB4 SStringLength`](calls/4C.md#s4CB4) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4CB4, including Graph3 at `15:4523` (5×), PlySmlt2.8xk at `15:4FE0` (4×), conicgrz.8xk at `15:4AFF` (2×).

- ◆ `1B:5C40` CALL
- ◆ `1B:6B66` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)
- ◆ `1B:6C5C` CALL

<a id="p1B5DE4"></a>
### `1B:5DE4` · offset `$6DDE4`

| Selector and name | Provenance |
|---|---|
| [`$4CF9 DrawEditorTokenBackward`](calls/4C.md#s4CF9) | Research |

- `00:308B` FARCALL
- `06:4518` CALL via gate `00:308B` · [`$493F CursorLeft`](calls/49.md#s493F)

<a id="p1B5DEA"></a>
### `1B:5DEA` · offset `$6DDEA`

| Selector and name | Provenance |
|---|---|
| [`$4CD5 MeasureEditorToken`](calls/4C.md#s4CD5) | Research |

- `1B:5B02` CALL · [`$4CD2 RenderBeforeCursor`](calls/4C.md#s4CD2), [`$4CF0 LocatePreviousEditorToken`](calls/4C.md#s4CF0)

<a id="p1B5EC9"></a>
### `1B:5EC9` · offset `$6DEC9`

| Selector and name | Provenance |
|---|---|
| [`$4CFC SeekEditorStart`](calls/4C.md#s4CFC) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5F15"></a>
### `1B:5F15` · offset `$6DF15`

| Selector and name | Provenance |
|---|---|
| [`$4CFF SeekEditorEnd`](calls/4C.md#s4CFF) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B5F56"></a>
### `1B:5F56` · offset `$6DF56`

| Selector and name | Provenance |
|---|---|
| [`$4D02 CursorLeftRedraw`](calls/4D.md#s4D02) | Research |

- `00:3097` FARCALL
- `06:4529` CALL via gate `00:3097` · [`$493F CursorLeft`](calls/49.md#s493F)

<a id="p1B5FC6"></a>
### `1B:5FC6` · offset `$6DFC6`

| Selector and name | Provenance |
|---|---|
| [`$4D05 RedrawFollowingText`](calls/4D.md#s4D05) | Research |

- `00:3091` FARCALL
- `06:4525` CALL via gate `00:3091` · [`$493F CursorLeft`](calls/49.md#s493F)
- `06:46A8` CALL via gate `00:3091` · [`$494E InsDisp`](calls/49.md#s494E)
- `06:479B` CALL via gate `00:3091` · [`$4957 DispEOW`](calls/49.md#s4957)
- `1B:5F7D` CALL · [`$4D02 CursorLeftRedraw`](calls/4D.md#s4D02)
- `1B:6044` CALL · [`$4D0B RedrawAfterInsert`](calls/4D.md#s4D0B)
- ◆ `1B:62C1` CALL

<a id="p1B6005"></a>
### `1B:6005` · offset `$6E005`

| Selector and name | Provenance |
|---|---|
| [`$4D08 RenderSmallTokenString`](calls/4D.md#s4D08) | Research |

- `00:30B5` FARCALL
- `06:47E9` CALL via gate `00:30B5` · [`$4960 PutTokString`](calls/49.md#s4960)
- ◆ `1B:5FE4` CALL · [`$4D05 RedrawFollowingText`](calls/4D.md#s4D05)
- ◆ `1B:622D` CALL · [`$4D20 RenderTailToBottom`](calls/4D.md#s4D20)

<a id="p1B600C"></a>
### `1B:600C` · offset `$6E00C`

| Selector and name | Provenance |
|---|---|
| [`$4D0B RedrawAfterInsert`](calls/4D.md#s4D0B) | Research |

- `00:30A9` FARCALL
- `06:46A3` CALL via gate `00:30A9` · [`$494E InsDisp`](calls/49.md#s494E)

<a id="p1B6048"></a>
### `1B:6048` · offset `$6E048`

| Selector and name | Provenance |
|---|---|
| [`$4D0E WalkCountedField`](calls/4D.md#s4D0E) | Research |

- ◆ `1B:6008` CALL · [`$4D08 RenderSmallTokenString`](calls/4D.md#s4D08)
- ◆ `1B:603C` CALL · [`$4D0B RedrawAfterInsert`](calls/4D.md#s4D0B)

<a id="p1B6067"></a>
### `1B:6067` · offset `$6E067`

| Selector and name | Provenance |
|---|---|
| [`$4D11 HandleEditorCharacter`](calls/4D.md#s4D11) | Research |

- ◆ `1B:604F` CALL · [`$4D0E WalkCountedField`](calls/4D.md#s4D0E)

<a id="p1B60A1"></a>
### `1B:60A1` · offset `$6E0A1`

| Selector and name | Provenance |
|---|---|
| [`$4D14 AdvanceEditorLine`](calls/4D.md#s4D14) | Research |

- `00:309D` FARCALL
- `06:456F` CALL via gate `00:309D` · [`$4942 cursorRight`](calls/49.md#s4942)
- ◆ `1B:6073` CALL · [`$4D11 HandleEditorCharacter`](calls/4D.md#s4D11)
- ◆ `1B:6084` CALL · [`$4D11 HandleEditorCharacter`](calls/4D.md#s4D11)
- `1B:6099` CALL · [`$4D11 HandleEditorCharacter`](calls/4D.md#s4D11)
- ◆ `1B:625A` CALL · [`$4D23 FinishEditorLines`](calls/4D.md#s4D23)

<a id="p1B60E9"></a>
### `1B:60E9` · offset `$6E0E9`

| Selector and name | Provenance |
|---|---|
| [`$4D17 PrepareEditorScroll`](calls/4D.md#s4D17) | Research |

- `1B:60C4` CALL · [`$4D14 AdvanceEditorLine`](calls/4D.md#s4D14)

<a id="p1B610D"></a>
### `1B:610D` · offset `$6E10D`

| Selector and name | Provenance |
|---|---|
| [`$4D1A RetreatEditorLine`](calls/4D.md#s4D1A) | Research |

- `1B:5E07` CALL · [`$4CD5 MeasureEditorToken`](calls/4C.md#s4CD5), [`$4CF9 DrawEditorTokenBackward`](calls/4C.md#s4CF9)
- ◆ `1B:5E89` CALL · [`$4CD5 MeasureEditorToken`](calls/4C.md#s4CD5), [`$4CF9 DrawEditorTokenBackward`](calls/4C.md#s4CF9)

<a id="p1B6144"></a>
### `1B:6144` · offset `$6E144`

| Selector and name | Provenance |
|---|---|
| [`$4D1D ScrollEditorUpOrDown`](calls/4D.md#s4D1D) | Research |

- `1B:611E` CALL · [`$4D1A RetreatEditorLine`](calls/4D.md#s4D1A)

<a id="p1B6211"></a>
### `1B:6211` · offset `$6E211`

| Selector and name | Provenance |
|---|---|
| [`$4D20 RenderTailToBottom`](calls/4D.md#s4D20) | Research |

- `00:30A3` FARCALL
- `06:4597` CALL via gate `00:30A3`

<a id="p1B6247"></a>
### `1B:6247` · offset `$6E247`

| Selector and name | Provenance |
|---|---|
| [`$4D23 FinishEditorLines`](calls/4D.md#s4D23) | Research |

- ◆ `1B:5FF3` CALL · [`$4D05 RedrawFollowingText`](calls/4D.md#s4D05)

<a id="p1B626E"></a>
### `1B:626E` · offset `$6E26E`

| Selector and name | Provenance |
|---|---|
| [`$4D35 initsmalleditboxvar`](calls/4D.md#s4D35) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6278"></a>
### `1B:6278` · offset `$6E278`

| Selector and name | Provenance |
|---|---|
| [`$4D38 initsmalleditboxop1`](calls/4D.md#s4D38) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6282"></a>
### `1B:6282` · offset `$6E282`

| Selector and name | Provenance |
|---|---|
| [`$4CDB initsmalleditBox`](calls/4C.md#s4CDB) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6295"></a>
### `1B:6295` · offset `$6E295`

| Selector and name | Provenance |
|---|---|
| [`$4CE1 EmptyHook`](calls/4C.md#s4CE1) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B63D3"></a>
### `1B:63D3` · offset `$6E3D3`

| Selector and name | Provenance |
|---|---|
| [`$4CEA InitializeEquationEditor`](calls/4C.md#s4CEA) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B63EE"></a>
### `1B:63EE` · offset `$6E3EE`

| Selector and name | Provenance |
|---|---|
| [`$4E2B errchkalphabox`](calls/4E.md#s4E2B) | Wilson |

- ◆ `1B:5A86` JP · [`$4CC6 EnterSmallEditor`](calls/4C.md#s4CC6)
- `1B:63EB` fallthrough · [`$4CEA InitializeEquationEditor`](calls/4C.md#s4CEA)

<a id="p1B63F3"></a>
### `1B:63F3` · offset `$6E3F3`

| Selector and name | Provenance |
|---|---|
| [`$4E2E RebuildCellBox`](calls/4E.md#s4E2E) | Research |

- ◆ `1B:63EE` CALL · [`$4E2B errchkalphabox`](calls/4E.md#s4E2B)

<a id="p1B6406"></a>
### `1B:6406` · offset `$6E406`

| Selector and name | Provenance |
|---|---|
| [`$4D2C CheckEditorRestore`](calls/4D.md#s4D2C) | Research |

- `1B:5AA5` CALL · [`$4CBA RestoreEditorDisplay`](calls/4C.md#s4CBA), [`$4CDE RestoreEditorDisplay`](calls/4C.md#s4CDE)

<a id="p1B642E"></a>
### `1B:642E` · offset `$6E42E`

| Selector and name | Provenance |
|---|---|
| [`$4D59 IndexTimesTwelve`](calls/4D.md#s4D59) | Research |

- ◆ `1B:65A8` CALL · [`$4D5C ClearRect`](calls/4D.md#s4D5C), [`$4D5F InvertRect`](calls/4D.md#s4D5F), [`$4D62 FillRect`](calls/4D.md#s4D62)
- ◆ `1B:672F` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)

<a id="p1B643A"></a>
### `1B:643A` · offset `$6E43A`

| Selector and name | Provenance |
|---|---|
| [`$4D89 FillRectPattern`](calls/4D.md#s4D89) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6512"></a>
### `1B:6512` · offset `$6E512`

| Selector and name | Provenance |
|---|---|
| [`$4D86 EraseRectBorder`](calls/4D.md#s4D86) | TI, TI SDK, WikiTI, Wilson |

- `1B:6B7D` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)

<a id="p1B6516"></a>
### `1B:6516` · offset `$6E516`

| Selector and name | Provenance |
|---|---|
| [`$4D7D DrawRectBorder`](calls/4D.md#s4D7D) | TI, TI SDK, WikiTI, Wilson |

- ◆ `1B:654D` CALL · [`$4D8C DrawRectBorderClear`](calls/4D.md#s4D8C)
- `1B:6B79` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)
- ◆ `1B:6BD9` CALL · [`$4E37 DrawCellBox`](calls/4E.md#s4E37)

<a id="p1B654B"></a>
### `1B:654B` · offset `$6E54B`

| Selector and name | Provenance |
|---|---|
| [`$4D8C DrawRectBorderClear`](calls/4D.md#s4D8C) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6556"></a>
### `1B:6556` · offset `$6E556`

| Selector and name | Provenance |
|---|---|
| [`$4D5C ClearRect`](calls/4D.md#s4D5C) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 5 sites for $4D5C, including Symbolic at `15:4212` (3×), easydata.8xk at `12:4087` (1×), learnchk.8xk at `15:6E5A` (1×).

- ◆ `1B:6555` fallthrough · [`$4D8C DrawRectBorderClear`](calls/4D.md#s4D8C)
- ◆ `1B:6BCD` CALL · [`$4E37 DrawCellBox`](calls/4E.md#s4E37)
- ◆ `1B:6C88` JP

<a id="p1B655A"></a>
### `1B:655A` · offset `$6E55A`

| Selector and name | Provenance |
|---|---|
| [`$4D62 FillRect`](calls/4D.md#s4D62) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 6 sites for $4D62, including Symbolic at `15:41EE` (3×), Symbolic at `15:41F7` (3×), Symbolic at `15:4200` (3×).

- ◆ `1B:6C8B` JP

<a id="p1B655E"></a>
### `1B:655E` · offset `$6E55E`

| Selector and name | Provenance |
|---|---|
| [`$4D5F InvertRect`](calls/4D.md#s4D5F) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 5 sites for $4D5F, including areaform.8xk at `15:40EB` (1×), guescoef019.8xk at `15:6647` (1×), solveit.8xk at `15:5817` (1×).

- ◆ `1B:6C85` JP

<a id="p1B668E"></a>
### `1B:668E` · offset `$6E68E`

| Selector and name | Provenance |
|---|---|
| [`$4D9B DisplayImage`](calls/4D.md#s4D9B) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 13 sites for $4D9B, including Omnicalc at `15:40E3` (1×), Omnicalc at `15:40F7` (1×), NoteFlio.8xk at `15:7A07` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B68A6"></a>
### `1B:68A6` · offset `$6E8A6`

| Selector and name | Provenance |
|---|---|
| [`$4D9E MergeMaskedPixels`](calls/4D.md#s4D9E) | Research |

- ◆ `1B:67D9` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)
- `1B:685F` CALL · [`$4D9B DisplayImage`](calls/4D.md#s4D9B)

<a id="p1B68E5"></a>
### `1B:68E5` · offset `$6E8E5`

| Selector and name | Provenance |
|---|---|
| [`$4E43 initalphabox`](calls/4E.md#s4E43) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6904"></a>
### `1B:6904` · offset `$6E904`

| Selector and name | Provenance |
|---|---|
| [`$4E1C RunCellSelectionLoop`](calls/4E.md#s4E1C) | Research |

- `1B:6916` JR

<a id="p1B6937"></a>
### `1B:6937` · offset `$6E937`

| Selector and name | Provenance |
|---|---|
| [`$4E22 TranslateCellAction`](calls/4E.md#s4E22) | Research |

- `1B:58DB` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)

<a id="p1B6943"></a>
### `1B:6943` · offset `$6E943`

| Selector and name | Provenance |
|---|---|
| [`$4DD1 setmodecellflag`](calls/4D.md#s4DD1) | Wilson |

- ◆ `1B:6949` CALL · [`$4DD4 resetmodecellflag`](calls/4D.md#s4DD4)

<a id="p1B6949"></a>
### `1B:6949` · offset `$6E949`

| Selector and name | Provenance |
|---|---|
| [`$4DD4 resetmodecellflag`](calls/4D.md#s4DD4) | Wilson |

- `1B:6AC2` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)

<a id="p1B694F"></a>
### `1B:694F` · offset `$6E94F`

| Selector and name | Provenance |
|---|---|
| [`$4E3D iscurmodecellset`](calls/4E.md#s4E3D) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6952"></a>
### `1B:6952` · offset `$6E952`

| Selector and name | Provenance |
|---|---|
| [`$4DD7 ismodecellset`](calls/4D.md#s4DD7) | Wilson |

- ◆ `1B:694F` fallthrough · [`$4E3D iscurmodecellset`](calls/4E.md#s4E3D)
- `1B:6CA5` CALL

<a id="p1B6957"></a>
### `1B:6957` · offset `$6E957`

| Selector and name | Provenance |
|---|---|
| [`$4E19 CurrentCellBitmapByte`](calls/4E.md#s4E19) | Research |

- `1B:6A93` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)

<a id="p1B695A"></a>
### `1B:695A` · offset `$6E95A`

| Selector and name | Provenance |
|---|---|
| [`$4DDA getmodecellflag`](calls/4D.md#s4DDA) | Wilson |

- ◆ `1B:6943` CALL · [`$4DD1 setmodecellflag`](calls/4D.md#s4DD1)
- ◆ `1B:6952` CALL · [`$4DD7 ismodecellset`](calls/4D.md#s4DD7)
- ◆ `1B:6957` fallthrough · [`$4E19 CurrentCellBitmapByte`](calls/4E.md#s4E19)

<a id="p1B6985"></a>
### `1B:6985` · offset `$6E985`

| Selector and name | Provenance |
|---|---|
| [`$4E31 ReadTableHeaderOrRecord`](calls/4E.md#s4E31) | Research |

- ◆ `1B:695E` CALL · [`$4DDA getmodecellflag`](calls/4D.md#s4DDA)
- ◆ `1B:69C4` CALL · [`$4E49 LoadCellRecord`](calls/4E.md#s4E49)
- `1B:6A52` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- ◆ `1B:6BDF` CALL · [`$4E37 DrawCellBox`](calls/4E.md#s4E37)

<a id="p1B69AB"></a>
### `1B:69AB` · offset `$6E9AB`

| Selector and name | Provenance |
|---|---|
| [`$4DDD LoadCurrentCell`](calls/4D.md#s4DDD) | Research |

- ◆ `1B:69CF` CALL · [`$4DE6 PrepareCellCursor`](calls/4D.md#s4DE6)
- ◆ `1B:6A00` CALL · [`$4E25 ResolveCellNeighbor`](calls/4E.md#s4E25)
- `1B:6A98` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)

<a id="p1B69AE"></a>
### `1B:69AE` · offset `$6E9AE`

| Selector and name | Provenance |
|---|---|
| [`$4E49 LoadCellRecord`](calls/4E.md#s4E49) | Research |

- ◆ `1B:69AB` fallthrough · [`$4DDD LoadCurrentCell`](calls/4D.md#s4DDD)
- ◆ `1B:6ADF` CALL · [`$4E10 BlinkCellToOff`](calls/4E.md#s4E10)
- ◆ `1B:6AF3` CALL · [`$4DE9 CellCursorHandle`](calls/4D.md#s4DE9)
- ◆ `1B:6B1A` CALL · [`$4E07 BlinkCellToOn`](calls/4E.md#s4E07)
- ◆ `1B:6B27` CALL · [`$4DFE BlinkCell`](calls/4D.md#s4DFE)
- ◆ `1B:6C3C` CALL
- `1B:6CAC` CALL

<a id="p1B69CE"></a>
### `1B:69CE` · offset `$6E9CE`

| Selector and name | Provenance |
|---|---|
| [`$4DE6 PrepareCellCursor`](calls/4D.md#s4DE6) | Research |

- `1B:5804` CALL · [`$4CA8 startsmalledit`](calls/4C.md#s4CA8)
- `1B:5811` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB), [`$4CBA RestoreEditorDisplay`](calls/4C.md#s4CBA), [`$4CDE RestoreEditorDisplay`](calls/4C.md#s4CDE), [`$4E2B errchkalphabox`](calls/4E.md#s4E2B)
- ◆ `1B:69EF` CALL · [`$4DE3 startnewcell`](calls/4D.md#s4DE3)

<a id="p1B69EC"></a>
### `1B:69EC` · offset `$6E9EC`

| Selector and name | Provenance |
|---|---|
| [`$4DE0 CellBoxManager`](calls/4D.md#s4DE0) | Wilson |

- ◆ `1B:6907` CALL · [`$4E1C RunCellSelectionLoop`](calls/4E.md#s4E1C)

<a id="p1B69EF"></a>
### `1B:69EF` · offset `$6E9EF`

| Selector and name | Provenance |
|---|---|
| [`$4DE3 startnewcell`](calls/4D.md#s4DE3) | Wilson |

- ◆ `1B:69EC` fallthrough · [`$4DE0 CellBoxManager`](calls/4D.md#s4DE0)

<a id="p1B69F9"></a>
### `1B:69F9` · offset `$6E9F9`

| Selector and name | Provenance |
|---|---|
| [`$4E25 ResolveCellNeighbor`](calls/4E.md#s4E25) | Research |

- `1B:58D8` CALL · [`$4CAB RouteEditorKey`](calls/4C.md#s4CAB)
- ◆ `1B:69F6` fallthrough · [`$4DE3 startnewcell`](calls/4D.md#s4DE3)

<a id="p1B6A30"></a>
### `1B:6A30` · offset `$6EA30`

| Selector and name | Provenance |
|---|---|
| [`$4E3A eraseallcells`](calls/4E.md#s4E3A) | Wilson |

- `1B:6A4A` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- `1B:6A66` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)

<a id="p1B6A43"></a>
### `1B:6A43` · offset `$6EA43`

| Selector and name | Provenance |
|---|---|
| [`$4E28 CellkHandle`](calls/4E.md#s4E28) | Wilson |

- ◆ `1B:693C` CALL · [`$4E1C RunCellSelectionLoop`](calls/4E.md#s4E1C), [`$4E22 TranslateCellAction`](calls/4E.md#s4E22)

<a id="p1B6AD9"></a>
### `1B:6AD9` · offset `$6EAD9`

| Selector and name | Provenance |
|---|---|
| [`$4E16 BlinkCurCellToOff`](calls/4E.md#s4E16) | Wilson |

- ◆ `1B:6A74` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- `1B:6AD7` JR · [`$4E28 CellkHandle`](calls/4E.md#s4E28)

<a id="p1B6ADC"></a>
### `1B:6ADC` · offset `$6EADC`

| Selector and name | Provenance |
|---|---|
| [`$4E10 BlinkCellToOff`](calls/4E.md#s4E10) | Wilson |

- `1B:6AC6` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- ◆ `1B:6AD9` fallthrough · [`$4E16 BlinkCurCellToOff`](calls/4E.md#s4E16)

<a id="p1B6AE2"></a>
### `1B:6AE2` · offset `$6EAE2`

| Selector and name | Provenance |
|---|---|
| [`$4E13 BlinkCellToOffNoLookUp`](calls/4E.md#s4E13) | Wilson |

- `1B:6ADF` fallthrough · [`$4E10 BlinkCellToOff`](calls/4E.md#s4E10)

<a id="p1B6AE7"></a>
### `1B:6AE7` · offset `$6EAE7`

| Selector and name | Provenance |
|---|---|
| [`$4DE9 CellCursorHandle`](calls/4D.md#s4DE9) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6B14"></a>
### `1B:6B14` · offset `$6EB14`

| Selector and name | Provenance |
|---|---|
| [`$4E0D BlinkCurCellToOn`](calls/4E.md#s4E0D) | Wilson |

- `1B:6AA5` JR · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- `1B:6AD0` JR · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- `1B:6AD5` JR · [`$4E28 CellkHandle`](calls/4E.md#s4E28)

<a id="p1B6B17"></a>
### `1B:6B17` · offset `$6EB17`

| Selector and name | Provenance |
|---|---|
| [`$4E07 BlinkCellToOn`](calls/4E.md#s4E07) | Wilson |

- ◆ `1B:6B14` fallthrough · [`$4E0D BlinkCurCellToOn`](calls/4E.md#s4E0D)
- `1B:6CC7` JP

<a id="p1B6B1D"></a>
### `1B:6B1D` · offset `$6EB1D`

| Selector and name | Provenance |
|---|---|
| [`$4E0A BlinkCellToOnNoLookUp`](calls/4E.md#s4E0A) | Wilson |

- `1B:6B1A` fallthrough · [`$4E07 BlinkCellToOn`](calls/4E.md#s4E07)

<a id="p1B6B21"></a>
### `1B:6B21` · offset `$6EB21`

| Selector and name | Provenance |
|---|---|
| [`$4E04 BlinkCurCell`](calls/4E.md#s4E04) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6B24"></a>
### `1B:6B24` · offset `$6EB24`

| Selector and name | Provenance |
|---|---|
| [`$4DFE BlinkCell`](calls/4D.md#s4DFE) | Wilson |

- ◆ `1B:6B21` fallthrough · [`$4E04 BlinkCurCell`](calls/4E.md#s4E04)

<a id="p1B6B2A"></a>
### `1B:6B2A` · offset `$6EB2A`

| Selector and name | Provenance |
|---|---|
| [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01) | Wilson |

- ◆ `1B:6AE4` JR · [`$4E13 BlinkCellToOffNoLookUp`](calls/4E.md#s4E13)
- ◆ `1B:6AF7` CALL · [`$4DE9 CellCursorHandle`](calls/4D.md#s4DE9)
- ◆ `1B:6B1F` JR · [`$4E0A BlinkCellToOnNoLookUp`](calls/4E.md#s4E0A)
- `1B:6B27` fallthrough · [`$4DFE BlinkCell`](calls/4D.md#s4DFE)

<a id="p1B6BAE"></a>
### `1B:6BAE` · offset `$6EBAE`

| Selector and name | Provenance |
|---|---|
| [`$4D6E initcellbox`](calls/4D.md#s4D6E) | Wilson |

- ◆ `1B:68F7` CALL · [`$4E43 initalphabox`](calls/4E.md#s4E43)

<a id="p1B6BC5"></a>
### `1B:6BC5` · offset `$6EBC5`

| Selector and name | Provenance |
|---|---|
| [`$4E37 DrawCellBox`](calls/4E.md#s4E37) | Research |

- ◆ `1B:63FE` CALL · [`$4E2E RebuildCellBox`](calls/4E.md#s4E2E)
- ◆ `1B:6BC1` fallthrough · [`$4D6E initcellbox`](calls/4D.md#s4D6E)

<a id="p1B6BE6"></a>
### `1B:6BE6` · offset `$6EBE6`

| Selector and name | Provenance |
|---|---|
| [`$4E34 DrawCellsDescending`](calls/4E.md#s4E34) | Research |

- `1B:6A59` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- ◆ `1B:6BE5` fallthrough · [`$4E37 DrawCellBox`](calls/4E.md#s4E37)

<a id="p1B6BF6"></a>
### `1B:6BF6` · offset `$6EBF6`

| Selector and name | Provenance |
|---|---|
| [`$4DFB covercurcell`](calls/4D.md#s4DFB) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6BF9"></a>
### `1B:6BF9` · offset `$6EBF9`

| Selector and name | Provenance |
|---|---|
| [`$4D83 covercell`](calls/4D.md#s4D83) | Wilson |

- ◆ `1B:6BF6` fallthrough · [`$4DFB covercurcell`](calls/4D.md#s4DFB)

<a id="p1B6BFD"></a>
### `1B:6BFD` · offset `$6EBFD`

| Selector and name | Provenance |
|---|---|
| [`$4E4F ClearBlnkCell`](calls/4E.md#s4E4F) | Wilson |

- `1B:6B3F` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)
- `1B:6B51` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)

<a id="p1B6C02"></a>
### `1B:6C02` · offset `$6EC02`

| Selector and name | Provenance |
|---|---|
| [`$4DF2 ClearCurCell`](calls/4D.md#s4DF2) | Wilson |

- `1B:6A77` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)

<a id="p1B6C05"></a>
### `1B:6C05` · offset `$6EC05`

| Selector and name | Provenance |
|---|---|
| [`$4D80 ClearCell`](calls/4D.md#s4D80) | Wilson |

- ◆ `1B:6A36` CALL · [`$4E3A eraseallcells`](calls/4E.md#s4E3A)
- ◆ `1B:6C00` JR · [`$4E4F ClearBlnkCell`](calls/4E.md#s4E4F)
- ◆ `1B:6C02` fallthrough · [`$4DF2 ClearCurCell`](calls/4D.md#s4DF2)

<a id="p1B6C0B"></a>
### `1B:6C0B` · offset `$6EC0B`

| Selector and name | Provenance |
|---|---|
| [`$4E52 invertblnkcell`](calls/4E.md#s4E52) | Wilson |

- `1B:6B58` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)

<a id="p1B6C10"></a>
### `1B:6C10` · offset `$6EC10`

| Selector and name | Provenance |
|---|---|
| [`$4DF8 invertcurcell`](calls/4D.md#s4DF8) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6C13"></a>
### `1B:6C13` · offset `$6EC13`

| Selector and name | Provenance |
|---|---|
| [`$4D77 invertcell`](calls/4D.md#s4D77) | Wilson |

- ◆ `1B:6C0E` JR · [`$4E52 invertblnkcell`](calls/4E.md#s4E52)
- ◆ `1B:6C10` fallthrough · [`$4DF8 invertcurcell`](calls/4D.md#s4DF8)
- `1B:6CC1` JP

<a id="p1B6C19"></a>
### `1B:6C19` · offset `$6EC19`

| Selector and name | Provenance |
|---|---|
| [`$4E4C drawblnkcell`](calls/4E.md#s4E4C) | Wilson |

- `1B:6B43` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)
- `1B:6B54` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)

<a id="p1B6C1E"></a>
### `1B:6C1E` · offset `$6EC1E`

| Selector and name | Provenance |
|---|---|
| [`$4DF5 drawcurcell`](calls/4D.md#s4DF5) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6C21"></a>
### `1B:6C21` · offset `$6EC21`

| Selector and name | Provenance |
|---|---|
| [`$4D71 drawcell`](calls/4D.md#s4D71) | Wilson |

- `1B:6A80` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- `1B:6A89` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)
- ◆ `1B:6BEF` CALL · [`$4E34 DrawCellsDescending`](calls/4E.md#s4E34)
- ◆ `1B:6C1C` JR · [`$4E4C drawblnkcell`](calls/4E.md#s4E4C)
- ◆ `1B:6C1E` fallthrough · [`$4DF5 drawcurcell`](calls/4D.md#s4DF5)

<a id="p1B6C25"></a>
### `1B:6C25` · offset `$6EC25`

| Selector and name | Provenance |
|---|---|
| [`$4DEC DispatchCellDraw`](calls/4D.md#s4DEC) | Research |

- ◆ `1B:6C09` JR · [`$4D80 ClearCell`](calls/4D.md#s4D80)
- ◆ `1B:6C17` JR · [`$4D77 invertcell`](calls/4D.md#s4D77)
- ◆ `1B:6C23` fallthrough · [`$4D71 drawcell`](calls/4D.md#s4D71)

<a id="p1B6C2B"></a>
### `1B:6C2B` · offset `$6EC2B`

| Selector and name | Provenance |
|---|---|
| [`$4D74 DrawCellFromB`](calls/4D.md#s4D74) | Research |

- ◆ `1B:6C2A` fallthrough · [`$4DEC DispatchCellDraw`](calls/4D.md#s4DEC)

<a id="p1B6C2C"></a>
### `1B:6C2C` · offset `$6EC2C`

| Selector and name | Provenance |
|---|---|
| [`$4DA1 PreservePenAroundDraw`](calls/4D.md#s4DA1) | Research |

- ◆ `1B:6BFB` JR · [`$4D83 covercell`](calls/4D.md#s4D83)
- ◆ `1B:6C2B` fallthrough · [`$4D74 DrawCellFromB`](calls/4D.md#s4D74)

<a id="p1B6D2C"></a>
### `1B:6D2C` · offset `$6ED2C`

| Selector and name | Provenance |
|---|---|
| [`$4D7A setcelloverride`](calls/4D.md#s4D7A) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B6D37"></a>
### `1B:6D37` · offset `$6ED37`

| Selector and name | Provenance |
|---|---|
| [`$4DEF InvokeCellOverride`](calls/4D.md#s4DEF) | Research |

- `1B:69B7` CALL · [`$4E49 LoadCellRecord`](calls/4E.md#s4E49)
- ◆ `1B:6B34` CALL · [`$4E01 BlinkCellNoLookUp`](calls/4E.md#s4E01)
- ◆ `1B:6C27` CALL · [`$4DEC DispatchCellDraw`](calls/4D.md#s4DEC)

<a id="p1B6D4F"></a>
### `1B:6D4F` · offset `$6ED4F`

| Selector and name | Provenance |
|---|---|
| [`$4C30 MemClear`](calls/4C.md#s4C30) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 7 sites for $4C30, including PlySmlt2.8xk at `15:4099` (1×), easydata.8xk at `14:57D3` (1×), easydata.8xk at `14:4E94` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B6D50"></a>
### `1B:6D50` · offset `$6ED50`

| Selector and name | Provenance |
|---|---|
| [`$4C33 MemSet`](calls/4C.md#s4C33) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4C33, including easydata.8xk at `14:5044` (1×).

- ◆ `1B:6D4F` fallthrough · [`$4C30 MemClear`](calls/4C.md#s4C30)

<a id="p1B6D88"></a>
### `1B:6D88` · offset `$6ED88`

| Selector and name | Provenance |
|---|---|
| [`$4C66 DrawCirc2`](calls/4C.md#s4C66) | TI, TI SDK, Wilson |

- `00:3553` FARCALL
- `03:6E35` CALL via gate `00:3553`

<a id="p1B6FD0"></a>
### `1B:6FD0` · offset `$6EFD0`

| Selector and name | Provenance |
|---|---|
| [`$4E40 LoadIndexedStringWindow`](calls/4E.md#s4E40) | Research |

- `1B:6AB2` CALL · [`$4E28 CellkHandle`](calls/4E.md#s4E28)

<a id="p1B6FE1"></a>
### `1B:6FE1` · offset `$6EFE1`

| Selector and name | Provenance |
|---|---|
| [`$4E46 LoadRelocatedRecord`](calls/4E.md#s4E46) | Research |

- ◆ `1B:699C` CALL · [`$4E31 ReadTableHeaderOrRecord`](calls/4E.md#s4E31)
- ◆ `1B:69CB` JP · [`$4E49 LoadCellRecord`](calls/4E.md#s4E49)

<a id="p1B7035"></a>
### `1B:7035` · offset `$6F035`

| Selector and name | Provenance |
|---|---|
| [`$4C36 ReloadAppEntryVecs`](calls/4C.md#s4C36) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4C36, including Cramer's at `15:420D` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B7042"></a>
### `1B:7042` · offset `$6F042`

| Selector and name | Provenance |
|---|---|
| [`$4C57 ClearParserSourceType`](calls/4C.md#s4C57) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7046"></a>
### `1B:7046` · offset `$6F046`

| Selector and name | Provenance |
|---|---|
| [`$4C5A SetProtectedProgramSourceType`](calls/4C.md#s4C5A) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B709B"></a>
### `1B:709B` · offset `$6F09B`

| Selector and name | Provenance |
|---|---|
| [`$4C8A EnterKeyLoop`](calls/4C.md#s4C8A) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B709E"></a>
### `1B:709E` · offset `$6F09E`

| Selector and name | Provenance |
|---|---|
| [`$4C9F EnterKeyLoop`](calls/4C.md#s4C9F) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B70EE"></a>
### `1B:70EE` · offset `$6F0EE`

| Selector and name | Provenance |
|---|---|
| [`$4C54 MonReset`](calls/4C.md#s4C54) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B70FC"></a>
### `1B:70FC` · offset `$6F0FC`

| Selector and name | Provenance |
|---|---|
| [`$4C99 AppSetup`](calls/4C.md#s4C99) | WikiTI |

- `00:311B` FARCALL
- `18:76BD` CALL via gate `00:311B`
- ◆ `1B:70FA` fallthrough · [`$4C54 MonReset`](calls/4C.md#s4C54)
- `1B:7649` CALL · [`$4C51 ExecuteApp`](calls/4C.md#s4C51)

<a id="p1B7186"></a>
### `1B:7186` · offset `$6F186`

| Selector and name | Provenance |
|---|---|
| [`$4D56 InitializeMouseState`](calls/4D.md#s4D56) | Research |

- ◆ `1B:748E` CALL · [`$4E58 PositionMouseFromHL`](calls/4E.md#s4E58)
- ◆ `1B:74CF` CALL · [`$4D47 AppStartMouse`](calls/4D.md#s4D47)

<a id="p1B719E"></a>
### `1B:719E` · offset `$6F19E`

| Selector and name | Provenance |
|---|---|
| [`$4DA7 ShiftPairedRowsLeft`](calls/4D.md#s4DA7) | Research |

- ◆ `1B:71A7` DJNZ
- `1B:72E4` CALL · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)

<a id="p1B71AA"></a>
### `1B:71AA` · offset `$6F1AA`

| Selector and name | Provenance |
|---|---|
| [`$4DAA ShiftSavedMouseBytesUp`](calls/4D.md#s4DAA) | Research |

- `1B:72C6` CALL · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)

<a id="p1B71E7"></a>
### `1B:71E7` · offset `$6F1E7`

| Selector and name | Provenance |
|---|---|
| [`$4DAD ShiftSavedDisplayBytes`](calls/4D.md#s4DAD) | Research |

- `1B:72CD` CALL · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)

<a id="p1B721B"></a>
### `1B:721B` · offset `$6F21B`

| Selector and name | Provenance |
|---|---|
| [`$4DB0 AdvanceClippedPointer`](calls/4D.md#s4DB0) | Research |

- ◆ `1B:7230` CALL · [`$4DB3 WriteClippedDisplayByte`](calls/4D.md#s4DB3)
- ◆ `1B:7253` CALL · [`$4DBC ReadClippedDisplayByte`](calls/4D.md#s4DBC)

<a id="p1B7230"></a>
### `1B:7230` · offset `$6F230`

| Selector and name | Provenance |
|---|---|
| [`$4DB3 WriteClippedDisplayByte`](calls/4D.md#s4DB3) | Research |

- ◆ `1B:71B8` CALL · [`$4DAA ShiftSavedMouseBytesUp`](calls/4D.md#s4DAA)
- ◆ `1B:71C0` CALL · [`$4DAA ShiftSavedMouseBytesUp`](calls/4D.md#s4DAA)

<a id="p1B7234"></a>
### `1B:7234` · offset `$6F234`

| Selector and name | Provenance |
|---|---|
| [`$4DB6 WriteDisplayByte`](calls/4D.md#s4DB6) | Research |

- ◆ `1B:71EE` CALL · [`$4DAD ShiftSavedDisplayBytes`](calls/4D.md#s4DAD)
- ◆ `1B:71F6` CALL · [`$4DAD ShiftSavedDisplayBytes`](calls/4D.md#s4DAD)
- ◆ `1B:7233` fallthrough · [`$4DB3 WriteClippedDisplayByte`](calls/4D.md#s4DB3)

<a id="p1B7253"></a>
### `1B:7253` · offset `$6F253`

| Selector and name | Provenance |
|---|---|
| [`$4DBC ReadClippedDisplayByte`](calls/4D.md#s4DBC) | Research |

- ◆ `1B:720B` CALL · [`$4DAD ShiftSavedDisplayBytes`](calls/4D.md#s4DAD)
- ◆ `1B:7217` CALL · [`$4DAD ShiftSavedDisplayBytes`](calls/4D.md#s4DAD)

<a id="p1B7256"></a>
### `1B:7256` · offset `$6F256`

| Selector and name | Provenance |
|---|---|
| [`$4DB9 ReadDisplayByte`](calls/4D.md#s4DB9) | Research |

- ◆ `1B:71D7` CALL · [`$4DAA ShiftSavedMouseBytesUp`](calls/4D.md#s4DAA)
- ◆ `1B:71E3` CALL · [`$4DAA ShiftSavedMouseBytesUp`](calls/4D.md#s4DAA)
- `1B:7253` fallthrough · [`$4DBC ReadClippedDisplayByte`](calls/4D.md#s4DBC)

<a id="p1B7281"></a>
### `1B:7281` · offset `$6F281`

| Selector and name | Provenance |
|---|---|
| [`$4DBF AdjustCoordinate`](calls/4D.md#s4DBF) | Research |

- ◆ `1B:72F7` CALL · [`$4DA4 AdjustThenRestore`](calls/4D.md#s4DA4)
- `1B:733B` CALL · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)
- `1B:739C` CALL · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)

<a id="p1B7293"></a>
### `1B:7293` · offset `$6F293`

| Selector and name | Provenance |
|---|---|
| [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68) | Research |

- ◆ `1B:74C9` CALL · [`$4E5B StepMouse`](calls/4E.md#s4E5B)
- ◆ `1B:7630` CALL · [`$4D65 AppUpdateMouse`](calls/4D.md#s4D65), [`$4D8F WaitWithAlternateMask`](calls/4D.md#s4D8F)

<a id="p1B72F7"></a>
### `1B:72F7` · offset `$6F2F7`

| Selector and name | Provenance |
|---|---|
| [`$4DA4 AdjustThenRestore`](calls/4D.md#s4DA4) | Research |

- `1B:72EC` JR · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)
- `1B:72F5` fallthrough · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)
- ◆ `1B:7347` JP · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)
- `1B:7368` JP · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)
- `1B:7377` JP · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)

<a id="p1B72FA"></a>
### `1B:72FA` · offset `$6F2FA`

| Selector and name | Provenance |
|---|---|
| [`$4DCE RestoreCoordinatePair`](calls/4D.md#s4DCE) | Research |

- `1B:72F7` fallthrough · [`$4DA4 AdjustThenRestore`](calls/4D.md#s4DA4)
- `1B:7341` JR · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)
- `1B:73A2` JP · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)

<a id="p1B73A5"></a>
### `1B:73A5` · offset `$6F3A5`

| Selector and name | Provenance |
|---|---|
| [`$4D53 AppEraseMouse`](calls/4D.md#s4D53) | WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B73AF"></a>
### `1B:73AF` · offset `$6F3AF`

| Selector and name | Provenance |
|---|---|
| [`$4D50 PrepareEditorMasks`](calls/4D.md#s4D50) | Research |

- ◆ `1B:730E` CALL · [`$4DCE RestoreCoordinatePair`](calls/4D.md#s4DCE)
- ◆ `1B:74D2` CALL · [`$4D4A PrepareThenWaitForKey`](calls/4D.md#s4D4A)

<a id="p1B73B7"></a>
### `1B:73B7` · offset `$6F3B7`

| Selector and name | Provenance |
|---|---|
| [`$4DC2 ProcessMouseColumns`](calls/4D.md#s4DC2) | Research |

- ◆ `1B:73AD` JR · [`$4D53 AppEraseMouse`](calls/4D.md#s4D53)
- ◆ `1B:73B3` fallthrough · [`$4D50 PrepareEditorMasks`](calls/4D.md#s4D50)

<a id="p1B73F2"></a>
### `1B:73F2` · offset `$6F3F2`

| Selector and name | Provenance |
|---|---|
| [`$4DC5 ApplyMouseColumnMask`](calls/4D.md#s4DC5) | Research |

- ◆ `1B:72AA` CALL · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)
- ◆ `1B:72B7` CALL · [`$4D68 ProcessEditorMasks`](calls/4D.md#s4D68)
- ◆ `1B:73D4` CALL · [`$4DC2 ProcessMouseColumns`](calls/4D.md#s4DC2)
- ◆ `1B:73EF` fallthrough · [`$4DC2 ProcessMouseColumns`](calls/4D.md#s4DC2)

<a id="p1B748D"></a>
### `1B:748D` · offset `$6F48D`

| Selector and name | Provenance |
|---|---|
| [`$4E58 PositionMouseFromHL`](calls/4E.md#s4E58) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B74BC"></a>
### `1B:74BC` · offset `$6F4BC`

| Selector and name | Provenance |
|---|---|
| [`$4E5B StepMouse`](calls/4E.md#s4E5B) | Research |

- ◆ `1B:749D` CALL · [`$4E58 PositionMouseFromHL`](calls/4E.md#s4E58)
- `1B:74B1` CALL · [`$4E58 PositionMouseFromHL`](calls/4E.md#s4E58)

<a id="p1B74CF"></a>
### `1B:74CF` · offset `$6F4CF`

| Selector and name | Provenance |
|---|---|
| [`$4D47 AppStartMouse`](calls/4D.md#s4D47) | WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B74D2"></a>
### `1B:74D2` · offset `$6F4D2`

| Selector and name | Provenance |
|---|---|
| [`$4D4A PrepareThenWaitForKey`](calls/4D.md#s4D4A) | Research |

- `1B:74CF` fallthrough · [`$4D47 AppStartMouse`](calls/4D.md#s4D47)

<a id="p1B74D5"></a>
### `1B:74D5` · offset `$6F4D5`

| Selector and name | Provenance |
|---|---|
| [`$4D4D WaitForEditorKey`](calls/4D.md#s4D4D) | Research |

- `1B:74D2` fallthrough · [`$4D4A PrepareThenWaitForKey`](calls/4D.md#s4D4A)
- ◆ `1B:74E7` JR
- ◆ `1B:74FE` JR · [`$4E55 DispatchMouseKey`](calls/4E.md#s4E55)
- `1B:7508` JR · [`$4E55 DispatchMouseKey`](calls/4E.md#s4E55)
- `1B:751E` JR · [`$4E55 DispatchMouseKey`](calls/4E.md#s4E55)
- `1B:7542` JR · [`$4E55 DispatchMouseKey`](calls/4E.md#s4E55)
- `1B:7556` JP · [`$4E55 DispatchMouseKey`](calls/4E.md#s4E55)
- `1B:7584` JP · [`$4E55 DispatchMouseKey`](calls/4E.md#s4E55)
- ◆ `1B:7606` JP · [`$4E55 DispatchMouseKey`](calls/4E.md#s4E55)
- ◆ `1B:7633` JP · [`$4D65 AppUpdateMouse`](calls/4D.md#s4D65), [`$4D8F WaitWithAlternateMask`](calls/4D.md#s4D8F)

<a id="p1B74E9"></a>
### `1B:74E9` · offset `$6F4E9`

| Selector and name | Provenance |
|---|---|
| [`$4E55 DispatchMouseKey`](calls/4E.md#s4E55) | Research |

- ◆ `1B:74BE` CALL · [`$4E5B StepMouse`](calls/4E.md#s4E5B)

<a id="p1B762C"></a>
### `1B:762C` · offset `$6F62C`

| Selector and name | Provenance |
|---|---|
| [`$4D65 AppUpdateMouse`](calls/4D.md#s4D65) | WikiTI, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7636"></a>
### `1B:7636` · offset `$6F636`

| Selector and name | Provenance |
|---|---|
| [`$4D8F WaitWithAlternateMask`](calls/4D.md#s4D8F) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B763C"></a>
### `1B:763C` · offset `$6F63C`

| Selector and name | Provenance |
|---|---|
| [`$4C51 ExecuteApp`](calls/4C.md#s4C51) | WikiTI, Wilson |

- `00:3AB7` FARCALL

<a id="p1B7670"></a>
### `1B:7670` · offset `$6F670`

| Selector and name | Provenance |
|---|---|
| [`$4C8D set2IY34`](calls/4C.md#s4C8D) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7675"></a>
### `1B:7675` · offset `$6F675`

| Selector and name | Provenance |
|---|---|
| [`$4C84 DisableApd`](calls/4C.md#s4C84) | TI, TI SDK, Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B767A"></a>
### `1B:767A` · offset `$6F67A`

| Selector and name | Provenance |
|---|---|
| [`$4C87 EnableApd`](calls/4C.md#s4C87) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4C87, including puzzpack.8xk at `15:408B` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B767F"></a>
### `1B:767F` · offset `$6F67F`

| Selector and name | Provenance |
|---|---|
| [`$4C7E SetIgnoreKey`](calls/4C.md#s4C7E) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7684"></a>
### `1B:7684` · offset `$6F684`

| Selector and name | Provenance |
|---|---|
| [`$4C81 SetSendThisKeyBack`](calls/4C.md#s4C81) | Wilson |

No incoming transfer resolved in the static ROM walk.


<a id="p1B768C"></a>
### `1B:768C` · offset `$6F68C`

| Selector and name | Provenance |
|---|---|
| [`$4F51 GetHookByte`](calls/4F.md#s4F51) | WikiTI, Wilson |

- ◆ `1B:76AC` CALL · [`$4F57 cursorhook`](calls/4F.md#s4F57)
- ◆ `1B:76BF` CALL · [`$5059 TryCatalog2Hook`](calls/50.md#s5059)
- ◆ `1B:76CF` CALL · [`$4F81 TryLinkActivityHook`](calls/4F.md#s4F81)
- ◆ `1B:76DE` CALL · [`$4F78 getkeyhook`](calls/4F.md#s4F78)
- ◆ `1B:76EF` CALL · [`$4F5A TryLibraryHook`](calls/4F.md#s4F5A)
- ◆ `1B:76FF` CALL · [`$4F5D TryRawKeyHook`](calls/4F.md#s4F5D)
- `1B:775C` CALL
- ◆ `1B:776C` CALL · [`$4006 LocalizeHook`](calls/40.md#s4006)
- `1B:7786` CALL
- `1B:7797` CALL
- `1B:77A8` CALL
- `1B:77B9` CALL
- ◆ `1B:77CB` CALL · [`$4003 FontHook`](calls/40.md#s4003)
- ◆ `1B:77DB` CALL · [`$4FF9 RunTracerHook`](calls/4F.md#s4FF9)
- ◆ `1B:77EC` CALL · [`$4FF0 RunGraphingHook`](calls/4F.md#s4FF0)
- `1B:77FE` CALL
- `1B:7810` CALL
- `1B:7822` CALL
- ◆ `1B:7834` CALL · [`$505C RunCatalog1Hook`](calls/50.md#s505C)
- `1B:784D` CALL
- `1B:785E` CALL
- `1B:786F` CALL
- `1B:7880` CALL

<a id="p1B76A8"></a>
### `1B:76A8` · offset `$6F6A8`

| Selector and name | Provenance |
|---|---|
| [`$4F57 cursorhook`](calls/4F.md#s4F57) | Wilson |

- `00:3127` FARCALL
- `05:79F7` CALL via gate `00:3127` · [`$45C1 hideCursor`](calls/45.md#s45C1)
- `05:7A8E` CALL via gate `00:3127` · [`$45C7 showCursor`](calls/45.md#s45C7)
- `05:7AC6` CALL via gate `00:3127` · [`$45C7 showCursor`](calls/45.md#s45C7)

<a id="p1B76B5"></a>
### `1B:76B5` · offset `$6F6B5`

| Selector and name | Provenance |
|---|---|
| [`$4F69 ClrCursorHook`](calls/4F.md#s4F69) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4F69, including NoteFlio.8xk at `15:443A` (1×).

- ◆ `1B:69FD` CALL · [`$4E25 ResolveCellNeighbor`](calls/4E.md#s4E25)
- ◆ `1B:76B4` fallthrough · [`$4F57 cursorhook`](calls/4F.md#s4F57)

<a id="p1B76BA"></a>
### `1B:76BA` · offset `$6F6BA`

| Selector and name | Provenance |
|---|---|
| [`$5059 TryCatalog2Hook`](calls/50.md#s5059) | Research |

- `00:2F4D` FARCALL
- `07:5DC4` CALL via gate `00:2F4D` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5E41` CALL via gate `00:2F4D` · [`$5056 ReadCatalogWord`](calls/50.md#s5056)
- `07:5E5F` CALL via gate `00:2F4D` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5EAA` CALL via gate `00:2F4D` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5EBE` CALL via gate `00:2F4D` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5F3C` CALL via gate `00:2F4D` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5F89` CALL via gate `00:2F4D`
- `07:6010` CALL via gate `00:2F4D`
- `07:605B` CALL via gate `00:2F4D`
- `07:6079` CALL via gate `00:2F4D`

<a id="p1B76C6"></a>
### `1B:76C6` · offset `$6F6C6`

| Selector and name | Provenance |
|---|---|
| [`$4F90 ClearCatalog2Hook`](calls/4F.md#s4F90) | Research |

**[Application callers](applications.md#sitelist)** 3 sites for $4F90, including fra83f.8xk at `15:40F8` (1×), por83f.8xk at `15:40F9` (1×), spa83f.8xk at `15:40FA` (1×).

- ◆ `1B:76C5` fallthrough · [`$5059 TryCatalog2Hook`](calls/50.md#s5059)

<a id="p1B76CB"></a>
### `1B:76CB` · offset `$6F6CB`

| Selector and name | Provenance |
|---|---|
| [`$4F81 TryLinkActivityHook`](calls/4F.md#s4F81) | Research |

- `00:0100` CALL via gate `00:3FB5`
- `00:011C` CALL via gate `00:3FB5`
- `00:3FB5` FARCALL

<a id="p1B76D5"></a>
### `1B:76D5` · offset `$6F6D5`

| Selector and name | Provenance |
|---|---|
| [`$4F87 ClearLinkActivityHook`](calls/4F.md#s4F87) | Research |

- ◆ `1B:76D4` fallthrough · [`$4F81 TryLinkActivityHook`](calls/4F.md#s4F81)

<a id="p1B76DA"></a>
### `1B:76DA` · offset `$6F6DA`

| Selector and name | Provenance |
|---|---|
| [`$4F78 getkeyhook`](calls/4F.md#s4F78) | Wilson |

- `00:3073` FARCALL
- `06:49CA` CALL via gate `00:3073` · [`$4972 GetKey`](calls/49.md#s4972)
- `06:49F0` CALL via gate `00:3073` · [`$4972 GetKey`](calls/49.md#s4972)

<a id="p1B76E7"></a>
### `1B:76E7` · offset `$6F6E7`

| Selector and name | Provenance |
|---|---|
| [`$4F7E ClrGetKeyHook`](calls/4F.md#s4F7E) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4F7E, including NoteFlio.8xk at `15:445E` (1×).

- ◆ `1B:76E6` fallthrough · [`$4F78 getkeyhook`](calls/4F.md#s4F78)

<a id="p1B76EC"></a>
### `1B:76EC` · offset `$6F6EC`

| Selector and name | Provenance |
|---|---|
| [`$4F5A TryLibraryHook`](calls/4F.md#s4F5A) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B76F6"></a>
### `1B:76F6` · offset `$6F6F6`

| Selector and name | Provenance |
|---|---|
| [`$4F6C ClearLibraryHook`](calls/4F.md#s4F6C) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $4F6C, including NoteFlio.8xk at `15:443D` (1×).

- ◆ `1B:76F4` fallthrough · [`$4F5A TryLibraryHook`](calls/4F.md#s4F5A)

<a id="p1B76FB"></a>
### `1B:76FB` · offset `$6F6FB`

| Selector and name | Provenance |
|---|---|
| [`$4F5D TryRawKeyHook`](calls/4F.md#s4F5D) | Research |

- `00:047F` CALL via gate `00:3F4F` · [`$4021 MonForceKey`](calls/40.md#s4021)
- `00:3F4F` FARCALL

<a id="p1B7753"></a>
### `1B:7753` · offset `$6F753`

| Selector and name | Provenance |
|---|---|
| [`$4F6F ClrRawKeyHook`](calls/4F.md#s4F6F) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4F6F, including NoteFlio.8xk at `15:4461` (1×).

- ◆ `1B:7752` fallthrough · [`$4F5D TryRawKeyHook`](calls/4F.md#s4F5D)

<a id="p1B7762"></a>
### `1B:7762` · offset `$6F762`

| Selector and name | Provenance |
|---|---|
| [`$4F9C ClearTokenHook`](calls/4F.md#s4F9C) | Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4F9C, including fra83f.8xk at `15:40FB` (1×), por83f.8xk at `15:40FC` (1×), spa83f.8xk at `15:40FD` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B7767"></a>
### `1B:7767` · offset `$6F767`

| Selector and name | Provenance |
|---|---|
| [`$4006 LocalizeHook`](calls/40.md#s4006) | WikiTI |

- `00:3C67` FARCALL
- `01:63D8` CALL via gate `00:3C67` · [`$45B5 DispDone`](calls/45.md#s45B5)
- `01:6662` CALL via gate `00:3C67`
- `01:66B7` CALL via gate `00:3C67` · [`$45CA KeyToString`](calls/45.md#s45CA)
- `01:6703` CALL via gate `00:3C67` · [`$45CA KeyToString`](calls/45.md#s45CA)
- `01:673A` CALL via gate `00:3C67`
- `01:6ADE` CALL via gate `00:3C67`
- `03:4561` CALL via gate `00:3C67` · [`$474A setTitlE`](calls/47.md#s474A)
- `03:4D84` CALL via gate `00:3C67` · [`$4783 Load_SFont`](calls/47.md#s4783)
- `03:4DB0` CALL via gate `00:3C67` · [`$4786 SFont_Len`](calls/47.md#s4786)
- `03:573B` CALL via gate `00:3C67` · [`$4FC3 InitializeWindowContext`](calls/4F.md#s4FC3)
- `03:5792` CALL via gate `00:3C67`
- `03:57C2` CALL via gate `00:3C67`
- `04:78C4` CALL via gate `00:3C67` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:78D2` CALL via gate `00:3C67` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:78E0` CALL via gate `00:3C67` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:78EE` CALL via gate `00:3C67` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:78FC` CALL via gate `00:3C67` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:790A` CALL via gate `00:3C67` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:7918` CALL via gate `00:3C67` · [`$4816 COORDISP`](calls/48.md#s4816)
- `04:796A` CALL via gate `00:3C67`
- `04:7978` CALL via gate `00:3C67`
- `04:7986` CALL via gate `00:3C67`
- `04:7994` CALL via gate `00:3C67`
- `05:5524` CALL via gate `00:3C67`
- `05:63C6` CALL via gate `00:3C67` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:645E` CALL via gate `00:3C67` · [`$48E8 dispTblBot`](calls/48.md#s48E8)
- `05:70BF` CALL via gate `00:3C67` · [`$48F7 dispListNameY`](calls/48.md#s48F7)
- `05:74CD` CALL via gate `00:3C67`
- `05:74F8` CALL via gate `00:3C67`
- `05:751B` CALL via gate `00:3C67`
- `05:753C` CALL via gate `00:3C67`
- `06:6193` CALL via gate `00:3C67`
- `06:6C63` CALL via gate `00:3C67`
- `06:6C82` CALL via gate `00:3C67`
- `06:6CA1` CALL via gate `00:3C67`
- `06:7805` CALL via gate `00:3C67` · [`$49F9 itemName`](calls/49.md#s49F9)
- `06:784A` CALL via gate `00:3C67` · [`$49F9 itemName`](calls/49.md#s49F9)
- `07:4535` CALL via gate `00:3C67`
- `07:5BE5` CALL via gate `00:3C67` · [`$4A6E RCLREGEQ_CALL`](calls/4A.md#s4A6E)
- `07:5D2A` CALL via gate `00:3C67`
- `07:5E19` CALL via gate `00:3C67`
- `07:6D2D` CALL via gate `00:3C67`
- `07:6ECF` CALL via gate `00:3C67` · [`$49DE DispErrorScreen`](calls/49.md#s49DE)
- `07:6EF5` CALL via gate `00:3C67` · [`$49DE DispErrorScreen`](calls/49.md#s49DE)
- `07:7348` CALL via gate `00:3C67`
- `07:736E` CALL via gate `00:3C67`
- `07:737C` CALL via gate `00:3C67`
- `07:738A` CALL via gate `00:3C67`
- `07:77DD` CALL via gate `00:3C67`
- `07:7805` CALL via gate `00:3C67`
- `19:4344` CALL via gate `00:3C67`
- `19:4398` CALL via gate `00:3C67`
- `19:43E3` CALL via gate `00:3C67`
- `19:45AC` CALL via gate `00:3C67`
- `19:5320` CALL via gate `00:3C67` · [`$5065 DispMenuTitle`](calls/50.md#s5065)
- `19:5340` CALL via gate `00:3C67` · [`$5065 DispMenuTitle`](calls/50.md#s5065)
- `19:60D9` CALL via gate `00:3C67`
- `19:6A72` CALL via gate `00:3C67` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:7006` CALL via gate `00:3C67` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:7018` CALL via gate `00:3C67` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:702A` CALL via gate `00:3C67` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `19:70BE` CALL via gate `00:3C67` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)
- `1A:7AE1` CALL via gate `00:3C67` · [`$4BAC INITSTATANS2`](calls/4B.md#s4BAC)
- `1A:7E1B` CALL via gate `00:3C67` · [`$4BAF ANOVA_SPEC`](calls/4B.md#s4BAF)
- `1A:7E29` CALL via gate `00:3C67` · [`$4BAF ANOVA_SPEC`](calls/4B.md#s4BAF)
- `1C:6627` CALL via gate `00:3C67`
- `1C:7E63` CALL via gate `00:3C67`
- `1D:4943` CALL via gate `00:3C67`
- `1D:4955` CALL via gate `00:3C67`
- `1D:5B18` CALL via gate `00:3C67`
- `1D:6226` CALL via gate `00:3C67`
- `1D:6259` CALL via gate `00:3C67`
- `1D:626A` CALL via gate `00:3C67`
- `1D:62AA` CALL via gate `00:3C67`
- `1D:62CF` CALL via gate `00:3C67`
- `1F:7525` BCALL `4006` · [`$806C Load_LFontV2`](calls/80.md#s806C), [`$806F Load_LFontV`](calls/80.md#s806F)
- `1F:7561` BCALL `4006`

<a id="p1B7775"></a>
### `1B:7775` · offset `$6F775`

| Selector and name | Provenance |
|---|---|
| [`$4F96 ClearLocalizeHook`](calls/4F.md#s4F96) | Research |

**[Application callers](applications.md#sitelist)** 3 sites for $4F96, including fra83f.8xk at `15:40FE` (1×), por83f.8xk at `15:40F6` (1×), spa83f.8xk at `15:4100` (1×).

- ◆ `1B:7773` fallthrough · [`$4003 FontHook`](calls/40.md#s4003), [`$4006 LocalizeHook`](calls/40.md#s4006), [`$4FF0 RunGraphingHook`](calls/4F.md#s4FF0), [`$4FF9 RunTracerHook`](calls/4F.md#s4FF9), [`$505C RunCatalog1Hook`](calls/50.md#s505C)

<a id="p1B778D"></a>
### `1B:778D` · offset `$6F78D`

| Selector and name | Provenance |
|---|---|
| [`$4FAE DisableHomescreenHook`](calls/4F.md#s4FAE) | WikiTI |

**[Application callers](applications.md#sitelist)** 1 site for $4FAE, including NoteFlio.8xk at `15:4440` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B779F"></a>
### `1B:779F` · offset `$6F79F`

| Selector and name | Provenance |
|---|---|
| [`$4FB4 ClearWindowHook`](calls/4F.md#s4FB4) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $4FB4, including NoteFlio.8xk at `15:4443` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B77AF"></a>
### `1B:77AF` · offset `$6F7AF`

| Selector and name | Provenance |
|---|---|
| [`$4FBA ClearGraphHook`](calls/4F.md#s4FBA) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $4FBA, including NoteFlio.8xk at `15:4431` (1×).

- `1B:77AE` fallthrough · [`$4003 FontHook`](calls/40.md#s4003), [`$4FF0 RunGraphingHook`](calls/4F.md#s4FF0), [`$4FF9 RunTracerHook`](calls/4F.md#s4FF9), [`$505C RunCatalog1Hook`](calls/50.md#s505C)

<a id="p1B77C1"></a>
### `1B:77C1` · offset `$6F7C1`

| Selector and name | Provenance |
|---|---|
| [`$4FD2 ClearYEquHook`](calls/4F.md#s4FD2) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $4FD2, including NoteFlio.8xk at `15:4446` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B77C6"></a>
### `1B:77C6` · offset `$6F7C6`

| Selector and name | Provenance |
|---|---|
| [`$4003 FontHook`](calls/40.md#s4003) | WikiTI, Wilson |

- `00:372D` FARCALL
- `03:4D75` CALL via gate `00:372D` · [`$4783 Load_SFont`](calls/47.md#s4783)
- `03:4DA2` CALL via gate `00:372D` · [`$4786 SFont_Len`](calls/47.md#s4786)
- `07:4527` CALL via gate `00:372D`
- `1F:7518` BCALL `4003` · [`$806C Load_LFontV2`](calls/80.md#s806C), [`$806F Load_LFontV`](calls/80.md#s806F)
- `1F:7553` BCALL `4003`

<a id="p1B77D2"></a>
### `1B:77D2` · offset `$6F7D2`

| Selector and name | Provenance |
|---|---|
| [`$4FE7 ClrFontHook`](calls/4F.md#s4FE7) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4FE7, including NoteFlio.8xk at `15:4464` (1×).

- ◆ `1B:77D1` fallthrough · [`$4003 FontHook`](calls/40.md#s4003)

<a id="p1B77D7"></a>
### `1B:77D7` · offset `$6F7D7`

| Selector and name | Provenance |
|---|---|
| [`$4FF9 RunTracerHook`](calls/4F.md#s4FF9) | WikiTI |

- `00:3391` FARCALL
- `04:51D3` CALL via gate `00:3391` · [`$4810 GRDECODA`](calls/48.md#s4810)
- `04:58C6` CALL via gate `00:3391`
- `04:64AD` CALL via gate `00:3391` · [`$4882 BLINKGCUR`](calls/48.md#s4882)
- `04:64D1` CALL via gate `00:3391` · [`$4885 NBCURSOR`](calls/48.md#s4885)
- `04:7828` CALL via gate `00:3391` · [`$48A0 PUTEQUNO`](calls/48.md#s48A0)

<a id="p1B77E2"></a>
### `1B:77E2` · offset `$6F7E2`

| Selector and name | Provenance |
|---|---|
| [`$4FF6 ClearTraceHook`](calls/4F.md#s4FF6) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $4FF6, including NoteFlio.8xk at `15:4452` (1×).

- ◆ `1B:77E1` fallthrough · [`$4FF9 RunTracerHook`](calls/4F.md#s4FF9)

<a id="p1B77E7"></a>
### `1B:77E7` · offset `$6F7E7`

| Selector and name | Provenance |
|---|---|
| [`$4FF0 RunGraphingHook`](calls/4F.md#s4FF0) | WikiTI |

- `00:3313` FARCALL
- `04:6796` CALL via gate `00:3313` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6818` CALL via gate `00:3313` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6843` CALL via gate `00:3313` · [`$488E Regraph`](calls/48.md#s488E)
- `04:68CE` CALL via gate `00:3313` · [`$488E Regraph`](calls/48.md#s488E)
- `04:691F` CALL via gate `00:3313` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6969` CALL via gate `00:3313` · [`$488E Regraph`](calls/48.md#s488E)
- `04:69BD` CALL via gate `00:3313` · [`$488E Regraph`](calls/48.md#s488E)
- `04:6FB6` CALL via gate `00:3313`
- `04:71C4` CALL via gate `00:3313` · [`$4BDF PLOTPT`](calls/4B.md#s4BDF)
- `18:58AE` CALL via gate `00:3313` · [`$4A98 PLOTPARS`](calls/4A.md#s4A98)

<a id="p1B77F4"></a>
### `1B:77F4` · offset `$6F7F4`

| Selector and name | Provenance |
|---|---|
| [`$4FED ClearRegraphHook`](calls/4F.md#s4FED) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $4FED, including NoteFlio.8xk at `15:4449` (1×).

- ◆ `1B:77F3` fallthrough · [`$4FF0 RunGraphingHook`](calls/4F.md#s4FF0)

<a id="p1B7806"></a>
### `1B:7806` · offset `$6F806`

| Selector and name | Provenance |
|---|---|
| [`$5029 ClearParserHook`](calls/50.md#s5029) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $5029, including NoteFlio.8xk at `15:444C` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B7818"></a>
### `1B:7818` · offset `$6F818`

| Selector and name | Provenance |
|---|---|
| [`$502F ClearAppChangeHook`](calls/50.md#s502F) | Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $502F, including NoteFlio.8xk at `15:4434` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B782A"></a>
### `1B:782A` · offset `$6F82A`

| Selector and name | Provenance |
|---|---|
| [`$5035 ClearGraphicsHook`](calls/50.md#s5035) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $5035, including NoteFlio.8xk at `15:444F` (1×).

- `1B:7829` fallthrough · [`$505C RunCatalog1Hook`](calls/50.md#s505C)

<a id="p1B782F"></a>
### `1B:782F` · offset `$6F82F`

| Selector and name | Provenance |
|---|---|
| [`$505C RunCatalog1Hook`](calls/50.md#s505C) | WikiTI |

- `00:2F47` FARCALL
- `07:5DBB` CALL via gate `00:2F47` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5E38` CALL via gate `00:2F47` · [`$5056 ReadCatalogWord`](calls/50.md#s5056)
- `07:5F31` CALL via gate `00:2F47` · [`$4A7D CatalogChk`](calls/4A.md#s4A7D)
- `07:5F7F` CALL via gate `00:2F47`
- `07:6007` CALL via gate `00:2F47`
- `07:6029` CALL via gate `00:2F47`
- `07:6052` CALL via gate `00:2F47`
- `07:606E` CALL via gate `00:2F47`
- `07:60A0` CALL via gate `00:2F47`

<a id="p1B7843"></a>
### `1B:7843` · offset `$6F843`

| Selector and name | Provenance |
|---|---|
| [`$5047 ClearCatalog1Hook`](calls/50.md#s5047) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $5047, including NoteFlio.8xk at `15:4455` (1×).

- `1B:7840` JR · [`$505C RunCatalog1Hook`](calls/50.md#s505C)
- ◆ `1B:7842` fallthrough · [`$505C RunCatalog1Hook`](calls/50.md#s505C)

<a id="p1B7855"></a>
### `1B:7855` · offset `$6F855`

| Selector and name | Provenance |
|---|---|
| [`$504D ClearHelpHook`](calls/50.md#s504D) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7865"></a>
### `1B:7865` · offset `$6F865`

| Selector and name | Provenance |
|---|---|
| [`$506E ClearcxRedispHook`](calls/50.md#s506E) | Research |

**[Application callers](applications.md#sitelist)** 1 site for $506E, including NoteFlio.8xk at `15:4458` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B7877"></a>
### `1B:7877` · offset `$6F877`

| Selector and name | Provenance |
|---|---|
| [`$5086 ClearMenuHook`](calls/50.md#s5086) | Wilson |

**[Application callers](applications.md#sitelist)** 2 sites for $5086, including NoteFlio.8xk at `15:4437` (1×), NoteFlio.8xk at `15:445B` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B7886"></a>
### `1B:7886` · offset `$6F886`

| Selector and name | Provenance |
|---|---|
| [`$50D1 ResSilentLink`](calls/50.md#s50D1) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B788B"></a>
### `1B:788B` · offset `$6F88B`

| Selector and name | Provenance |
|---|---|
| [`$4F63 EnableLibraryHook`](calls/4F.md#s4F63) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7896"></a>
### `1B:7896` · offset `$6F896`

| Selector and name | Provenance |
|---|---|
| [`$4F8D EnableCatalog2Hook`](calls/4F.md#s4F8D) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B78A1"></a>
### `1B:78A1` · offset `$6F8A1`

| Selector and name | Provenance |
|---|---|
| [`$4F7B EnableGetCSCHook`](calls/4F.md#s4F7B) | WikiTI |

**[Application callers](applications.md#sitelist)** 2 sites for $4F7B, including Omnicalc at `15:44D4` (2×), NoteFlio.8xk at `15:41B7` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B78AC"></a>
### `1B:78AC` · offset `$6F8AC`

| Selector and name | Provenance |
|---|---|
| [`$4F84 EnableLinkActivityHook`](calls/4F.md#s4F84) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B78B7"></a>
### `1B:78B7` · offset `$6F8B7`

| Selector and name | Provenance |
|---|---|
| [`$4F60 EnableCursorHook`](calls/4F.md#s4F60) | WikiTI |

**[Application callers](applications.md#sitelist)** 2 sites for $4F60, including startup.8xk at `15:537F` (1×), studycrd.8xk at `15:6BB6` (1×).

- `1B:69DD` CALL · [`$4DE6 PrepareCellCursor`](calls/4D.md#s4DE6)

<a id="p1B78C2"></a>
### `1B:78C2` · offset `$6F8C2`

| Selector and name | Provenance |
|---|---|
| [`$4F66 EnableRawKeyHook`](calls/4F.md#s4F66) | WikiTI |

**[Application callers](applications.md#sitelist)** 4 sites for $4F66, including Symbolic at `15:4190` (1×), Omnicalc at `15:44C4` (2×), Cramer's at `15:40FA` (1×).

- ◆ `1B:5671` CALL · [`$4C06 DialogInit`](calls/4C.md#s4C06)

<a id="p1B78CD"></a>
### `1B:78CD` · offset `$6F8CD`

| Selector and name | Provenance |
|---|---|
| [`$4F99 EnableTokenHook`](calls/4F.md#s4F99) | WikiTI |

**[Application callers](applications.md#sitelist)** 1 site for $4F99, including Symbolic at `15:4198` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B78D8"></a>
### `1B:78D8` · offset `$6F8D8`

| Selector and name | Provenance |
|---|---|
| [`$4F93 EnableLocalizeHook`](calls/4F.md#s4F93) | WikiTI |

**[Application callers](applications.md#sitelist)** 3 sites for $4F93, including fra83f.8xk at `15:40AD` (1×), por83f.8xk at `15:40AB` (1×), spa83f.8xk at `15:40AF` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B78E3"></a>
### `1B:78E3` · offset `$6F8E3`

| Selector and name | Provenance |
|---|---|
| [`$4FAB EnableHomescreenHook`](calls/4F.md#s4FAB) | WikiTI |

**[Application callers](applications.md#sitelist)** 2 sites for $4FAB, including Omnicalc at `15:44DC` (2×), Cramer's at `15:40F4` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B78EE"></a>
### `1B:78EE` · offset `$6F8EE`

| Selector and name | Provenance |
|---|---|
| [`$4FB1 EnableWindowHook`](calls/4F.md#s4FB1) | WikiTI |

**[Application callers](applications.md#sitelist)** 1 site for $4FB1, including Graph3 at `15:4140` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B78F9"></a>
### `1B:78F9` · offset `$6F8F9`

| Selector and name | Provenance |
|---|---|
| [`$4FB7 EnableGraphHook`](calls/4F.md#s4FB7) | WikiTI |

**[Application callers](applications.md#sitelist)** 1 site for $4FB7, including Graph3 at `15:4146` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B7904"></a>
### `1B:7904` · offset `$6F904`

| Selector and name | Provenance |
|---|---|
| [`$4FCF EnableYEquHook`](calls/4F.md#s4FCF) | WikiTI |

**[Application callers](applications.md#sitelist)** 1 site for $4FCF, including Graph3 at `15:413A` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B790F"></a>
### `1B:790F` · offset `$6F90F`

| Selector and name | Provenance |
|---|---|
| [`$4FE4 EnableFontHook`](calls/4F.md#s4FE4) | WikiTI |

**[Application callers](applications.md#sitelist)** 2 sites for $4FE4, including NoteFlio.8xk at `15:41BD` (1×), easydata.8xk at `12:483B` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B791A"></a>
### `1B:791A` · offset `$6F91A`

| Selector and name | Provenance |
|---|---|
| [`$4FEA EnableRegraphHook`](calls/4F.md#s4FEA) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7925"></a>
### `1B:7925` · offset `$6F925`

| Selector and name | Provenance |
|---|---|
| [`$4FF3 EnableTraceHook`](calls/4F.md#s4FF3) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7930"></a>
### `1B:7930` · offset `$6F930`

| Selector and name | Provenance |
|---|---|
| [`$5026 EnableParserHook`](calls/50.md#s5026) | WikiTI |

**[Application callers](applications.md#sitelist)** 3 sites for $5026, including Symbolic at `15:41A0` (1×), Omnicalc at `15:44CC` (2×), Cramer's at `15:4100` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B793B"></a>
### `1B:793B` · offset `$6F93B`

| Selector and name | Provenance |
|---|---|
| [`$502C EnableAppChangeHook`](calls/50.md#s502C) | WikiTI |

**[Application callers](applications.md#sitelist)** 1 site for $502C, including Graph3 at `15:414C` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B7946"></a>
### `1B:7946` · offset `$6F946`

| Selector and name | Provenance |
|---|---|
| [`$5032 EnableGraphicsHook`](calls/50.md#s5032) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7951"></a>
### `1B:7951` · offset `$6F951`

| Selector and name | Provenance |
|---|---|
| [`$5044 EnableCatalog1Hook`](calls/50.md#s5044) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B795C"></a>
### `1B:795C` · offset `$6F95C`

| Selector and name | Provenance |
|---|---|
| [`$504A EnableHelpHook`](calls/50.md#s504A) | WikiTI |

**[Application callers](applications.md#sitelist)** 2 sites for $504A, including chihelp.8xk at `15:40A4` (1×), ctlghelp.8xk at `15:40B6` (1×).

No incoming transfer resolved in the static ROM walk.


<a id="p1B7967"></a>
### `1B:7967` · offset `$6F967`

| Selector and name | Provenance |
|---|---|
| [`$506B EnablecxRedispHook`](calls/50.md#s506B) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7972"></a>
### `1B:7972` · offset `$6F972`

| Selector and name | Provenance |
|---|---|
| [`$5083 EnableMenuHook`](calls/50.md#s5083) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B797D"></a>
### `1B:797D` · offset `$6F97D`

| Selector and name | Provenance |
|---|---|
| [`$50CE EnableSilentLinkHook`](calls/50.md#s50CE) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1B7988"></a>
### `1B:7988` · offset `$6F988`

| Selector and name | Provenance |
|---|---|
| [`$4F72 ResetHookBytes`](calls/4F.md#s4F72) | WikiTI |

- `00:2D25` FARCALL
- `1C:7301` CALL via gate `00:2D25`

<a id="p1B7997"></a>
### `1B:7997` · offset `$6F997`

| Selector and name | Provenance |
|---|---|
| [`$4F75 AdjustAllHooks`](calls/4F.md#s4F75) | WikiTI |

- `00:2D2B` FARCALL
- `1C:742A` CALL via gate `00:2D2B`

<a id="p1C4008"></a>
### `1C:4008` · offset `$70008`

| Selector and name | Provenance |
|---|---|
| [`$4EC7 SendHeaderPacket`](calls/4E.md#s4EC7) | WikiTI |

- `1C:5A55` CALL · [`$4F15 SendVariable`](calls/4F.md#s4F15)

<a id="p1C4068"></a>
### `1C:4068` · offset `$70068`

| Selector and name | Provenance |
|---|---|
| [`$4A0E SendSkipExitPacket`](calls/4A.md#s4A0E) | WikiTI |

- `00:03F8` CALL via gate `00:3F31` · [`$401E Mon`](calls/40.md#s401E)
- `00:3F31` FARCALL
- `1C:4667` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:49D0` CALL · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:52E0` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:54ED` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:559C` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:5A38` CALL · [`$4F15 SendVariable`](calls/4F.md#s4F15)
- `1C:5C38` CALL
- `1C:5EB3` JP
- `1C:5FFB` JP
- `1C:63F0` CALL
- `1C:6BD7` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)

<a id="p1C406B"></a>
### `1C:406B` · offset `$7006B`

| Selector and name | Provenance |
|---|---|
| [`$4ECA CancelTransmission`](calls/4E.md#s4ECA) | WikiTI |

- ◆ `1C:4068` fallthrough · [`$4A0E SendSkipExitPacket`](calls/4A.md#s4A0E)
- `1C:4708` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1C4073"></a>
### `1C:4073` · offset `$70073`

| Selector and name | Provenance |
|---|---|
| [`$4ECD SendScreenContents`](calls/4E.md#s4ECD) | WikiTI |

- ◆ `1C:4FEC` CALL · [`$4A17 SendScreenshot`](calls/4A.md#s4A17)
- `1C:53EB` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1C40C5"></a>
### `1C:40C5` · offset `$700C5`

| Selector and name | Provenance |
|---|---|
| [`$4ED0 SendRAMVarData`](calls/4E.md#s4ED0) | WikiTI |

- `1C:4CA3` CALL
- `1C:4CAD` CALL
- `1C:4CB8` CALL
- `1C:5365` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5585` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:673A` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)

<a id="p1C40D1"></a>
### `1C:40D1` · offset `$700D1`

| Selector and name | Provenance |
|---|---|
| [`$4ED3 SendRAMCmd`](calls/4E.md#s4ED3) | WikiTI |

- ◆ `1C:4050` JP · [`$4EC7 SendHeaderPacket`](calls/4E.md#s4EC7)
- `1C:4066` JR
- ◆ `1C:4071` JR · [`$4ECA CancelTransmission`](calls/4E.md#s4ECA)
- `1C:519E` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:52A0` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5FA1` CALL
- ◆ `1C:6A89` CALL · [`$4F36 SendOSPage`](calls/4F.md#s4F36)

<a id="p1C40D3"></a>
### `1C:40D3` · offset `$700D3`

| Selector and name | Provenance |
|---|---|
| [`$4F3F SendCmd`](calls/4F.md#s4F3F) | WikiTI |

- ◆ `1C:40CF` JR · [`$4ED0 SendRAMVarData`](calls/4E.md#s4ED0)
- ◆ `1C:40D1` fallthrough · [`$4ED3 SendRAMCmd`](calls/4E.md#s4ED3)

<a id="p1C4131"></a>
### `1C:4131` · offset `$70131`

| Selector and name | Provenance |
|---|---|
| [`$4ED6 SendPacket`](calls/4E.md#s4ED6) | WikiTI |

- `1C:52C5` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5FBF` CALL

<a id="p1C4135"></a>
### `1C:4135` · offset `$70135`

| Selector and name | Provenance |
|---|---|
| [`$50A1 SendArcPacket`](calls/50.md#s50A1) | WikiTI |

- ◆ `1C:40F2` JR · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- `1C:40F9` JR · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- `1C:4105` JR · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- ◆ `1C:4132` fallthrough · [`$4ED6 SendPacket`](calls/4E.md#s4ED6)

<a id="p1C4170"></a>
### `1C:4170` · offset `$70170`

| Selector and name | Provenance |
|---|---|
| [`$4ED9 ReceiveAck`](calls/4E.md#s4ED9) | WikiTI |

- `00:2CBF` FARCALL
- `1C:416D` fallthrough · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD), [`$4F3F SendCmd`](calls/4F.md#s4F3F), [`$50A1 SendArcPacket`](calls/50.md#s50A1)
- ◆ `1C:41A2` JR · [`$4EDC Send4BytePacket`](calls/4E.md#s4EDC)
- `1C:5315` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1D:7250` CALL via gate `00:2CBF`

<a id="p1C4193"></a>
### `1C:4193` · offset `$70193`

| Selector and name | Provenance |
|---|---|
| [`$4EDC Send4BytePacket`](calls/4E.md#s4EDC) | WikiTI |

- `00:2CC5` FARCALL
- ◆ `1C:418F` JR · [`$4F15 SendVariable`](calls/4F.md#s4F15)
- `1C:5390` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:64EB` CALL
- `1C:65AE` CALL
- `1D:7159` CALL via gate `00:2CC5`
- `1D:744E` CALL via gate `00:2CC5`

<a id="p1C41A4"></a>
### `1C:41A4` · offset `$701A4`

| Selector and name | Provenance |
|---|---|
| [`$4EDF SendDataByte`](calls/4E.md#s4EDF) | WikiTI |

- ◆ `1C:40B0` CALL · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD)
- `1C:4116` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- `1C:411B` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- ◆ `1C:4159` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F), [`$50A1 SendArcPacket`](calls/50.md#s50A1)
- ◆ `1C:67FA` CALL

<a id="p1C41BC"></a>
### `1C:41BC` · offset `$701BC`

| Selector and name | Provenance |
|---|---|
| [`$4EE2 Send4Bytes`](calls/4E.md#s4EE2) | WikiTI |

- ◆ `1C:4085` CALL · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD)
- `1C:410A` CALL · [`$4F3F SendCmd`](calls/4F.md#s4F3F)
- ◆ `1C:4135` CALL · [`$50A1 SendArcPacket`](calls/50.md#s50A1)
- ◆ `1C:419E` CALL · [`$4EDC Send4BytePacket`](calls/4E.md#s4EDC)
- ◆ `1C:4305` CALL · [`$4EF1 SendAck`](calls/4E.md#s4EF1)
- `1C:48DD` CALL
- `1C:5312` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5F41` CALL
- `1C:6780` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- ◆ `1C:67E2` CALL
- `1C:6AC6` CALL · [`$4F39 SendOS`](calls/4F.md#s4F39)
- ◆ `1C:6C06` CALL · [`$4F48 SendGetKeyPress`](calls/4F.md#s4F48)

<a id="p1C4206"></a>
### `1C:4206` · offset `$70206`

| Selector and name | Provenance |
|---|---|
| [`$4EE5 SendAByte`](calls/4E.md#s4EE5) | TI, TI SDK, WikiTI |

- `00:3FA3` FARCALL
- ◆ `1C:4169` CALL · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD), [`$4F3F SendCmd`](calls/4F.md#s4F3F), [`$50A1 SendArcPacket`](calls/50.md#s50A1)
- ◆ `1C:416D` CALL · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD), [`$4F3F SendCmd`](calls/4F.md#s4F3F), [`$50A1 SendArcPacket`](calls/50.md#s50A1)
- ◆ `1C:41F4` CALL · [`$4EE2 Send4Bytes`](calls/4E.md#s4EE2)
- ◆ `1C:41FA` CALL · [`$4EE2 Send4Bytes`](calls/4E.md#s4EE2)
- ◆ `1C:4200` CALL · [`$4EE2 Send4Bytes`](calls/4E.md#s4EE2)
- ◆ `1C:4203` fallthrough · [`$4EE2 Send4Bytes`](calls/4E.md#s4EE2)
- ◆ `1C:680A` CALL
- ◆ `1C:680E` CALL
- `1D:7B12` CALL via gate `00:3FA3`

<a id="p1C4207"></a>
### `1C:4207` · offset `$70207`

| Selector and name | Provenance |
|---|---|
| [`$4EE8 SendCByte`](calls/4E.md#s4EE8) | WikiTI |

- ◆ `1C:41AF` JR · [`$4EDF SendDataByte`](calls/4E.md#s4EDF)
- ◆ `1C:4206` fallthrough · [`$4EE5 SendAByte`](calls/4E.md#s4EE5)

<a id="p1C424E"></a>
### `1C:424E` · offset `$7024E`

| Selector and name | Provenance |
|---|---|
| [`$4EEB GetSmallPacket`](calls/4E.md#s4EEB) | WikiTI |

- `1C:4555` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4593` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4AF6` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:4F49` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- `1C:521E` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:53F9` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:547D` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5541` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:55AC` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:56CE` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:56E5` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:6830` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D), [`$4F30 SendApplication`](calls/4F.md#s4F30), [`$4F39 SendOS`](calls/4F.md#s4F39)
- `1C:69E4` CALL · [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- `1C:6C1B` CALL

<a id="p1C425A"></a>
### `1C:425A` · offset `$7025A`

| Selector and name | Provenance |
|---|---|
| [`$4EEE GetDataPacket`](calls/4E.md#s4EEE) | WikiTI |

- `1C:473B` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4745` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4754` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4A77` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:4AAE` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4F86` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)

<a id="p1C4277"></a>
### `1C:4277` · offset `$70277`

| Selector and name | Provenance |
|---|---|
| [`$4F8A ReceiveShortVariableData`](calls/4F.md#s4F8A) | Research |

- `1C:4C43` CALL
- `1C:4E49` CALL
- `1C:4F3E` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)

<a id="p1C428B"></a>
### `1C:428B` · offset `$7028B`

| Selector and name | Provenance |
|---|---|
| [`$5092 GetVariableData`](calls/50.md#s5092) | WikiTI |

- ◆ `1C:4275` JR · [`$4EEE GetDataPacket`](calls/4E.md#s4EEE)
- ◆ `1C:4286` JR · [`$4EEB GetSmallPacket`](calls/4E.md#s4EEB), [`$4F8A ReceiveShortVariableData`](calls/4F.md#s4F8A)
- `1C:518D` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1C42F4"></a>
### `1C:42F4` · offset `$702F4`

| Selector and name | Provenance |
|---|---|
| [`$4EF1 SendAck`](calls/4E.md#s4EF1) | WikiTI |

- `00:03FD` CALL via gate `00:3F37` · [`$401E Mon`](calls/40.md#s401E)
- `00:3F37` FARCALL
- ◆ `1C:4073` CALL · [`$4ECD SendScreenContents`](calls/4E.md#s4ECD)
- `1C:42F1` fallthrough · [`$5092 GetVariableData`](calls/50.md#s5092)
- `1C:4538` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:4541` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4B0F` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4C95` CALL
- `1C:4E76` CALL
- `1C:512C` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5136` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5141` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:51A8` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:51D8` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5205` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:522D` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:52AE` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:535E` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:538B` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5395` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:550E` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5530` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5580` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5628` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:58D3` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:58F7` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5A75` CALL · [`$4F15 SendVariable`](calls/4F.md#s4F15)
- `1C:6520` CALL
- `1C:671F` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:676C` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:68CE` CALL · [`$4F30 SendApplication`](calls/4F.md#s4F30)
- ◆ `1C:69D6` CALL · [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- ◆ `1C:6A42` CALL · [`$4F36 SendOSPage`](calls/4F.md#s4F36)
- `1C:6BB5` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)
- `1C:6C64` CALL
- `1C:6D06` CALL
- `1C:6D50` CALL
- `1D:7441` CALL via gate `00:3F37`

<a id="p1C4319"></a>
### `1C:4319` · offset `$70319`

| Selector and name | Provenance |
|---|---|
| [`$4F24 SendReadyPacket`](calls/4F.md#s4F24) | WikiTI |

- `1C:4D2D` CALL

<a id="p1C4331"></a>
### `1C:4331` · offset `$70331`

| Selector and name | Provenance |
|---|---|
| [`$4EF4 Get4Bytes`](calls/4E.md#s4EF4) | WikiTI |

- `00:2CCB` FARCALL
- ◆ `1C:4173` CALL · [`$4ED9 ReceiveAck`](calls/4E.md#s4ED9)
- ◆ `1C:425F` CALL · [`$4EEE GetDataPacket`](calls/4E.md#s4EEE)
- `1C:52A3` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5318` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5368` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5436` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:64F6` CALL
- `1C:6C54` CALL
- `1C:6C67` CALL
- `1D:71AD` CALL via gate `00:2CCB`

<a id="p1C4334"></a>
### `1C:4334` · offset `$70334`

| Selector and name | Provenance |
|---|---|
| [`$4EF7 Get3Bytes`](calls/4E.md#s4EF7) | WikiTI |

- `1C:4331` fallthrough · [`$4EF4 Get4Bytes`](calls/4E.md#s4EF4)
- `1C:50D9` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:63B1` CALL · [`$4F18 Get4BytesCursor`](calls/4F.md#s4F18), [`$4F1B Get4BytesNC`](calls/4F.md#s4F1B)

<a id="p1C4395"></a>
### `1C:4395` · offset `$70395`

| Selector and name | Provenance |
|---|---|
| [`$4EFA Rec1stByte`](calls/4E.md#s4EFA) | TI, TI SDK |

- ◆ `1C:63AE` CALL · [`$4F18 Get4BytesCursor`](calls/4F.md#s4F18)

<a id="p1C439C"></a>
### `1C:439C` · offset `$7039C`

| Selector and name | Provenance |
|---|---|
| [`$4EFD Rec1stByteNC`](calls/4E.md#s4EFD) | TI, TI SDK |

- ◆ `1C:4398` fallthrough · [`$4EFA Rec1stByte`](calls/4E.md#s4EFA)
- ◆ `1C:63BC` CALL · [`$4F1B Get4BytesNC`](calls/4F.md#s4F1B)

<a id="p1C43C7"></a>
### `1C:43C7` · offset `$703C7`

| Selector and name | Provenance |
|---|---|
| [`$4F00 ContinueGetByte`](calls/4F.md#s4F00) | WikiTI |

- `1C:5094` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:50B4` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1C443A"></a>
### `1C:443A` · offset `$7043A`

| Selector and name | Provenance |
|---|---|
| [`$4F03 RecAByteIO`](calls/4F.md#s4F03) | TI, TI SDK, Wilson |

- `00:3F9D` FARCALL
- ◆ `1C:42AE` CALL · [`$5092 GetVariableData`](calls/50.md#s5092)
- ◆ `1C:42E8` CALL · [`$5092 GetVariableData`](calls/50.md#s5092)
- ◆ `1C:42EC` CALL · [`$5092 GetVariableData`](calls/50.md#s5092)
- ◆ `1C:4331` CALL · [`$4EF4 Get4Bytes`](calls/4E.md#s4EF4)
- ◆ `1C:4369` CALL · [`$4EF7 Get3Bytes`](calls/4E.md#s4EF7)
- ◆ `1C:4382` CALL · [`$4EF7 Get3Bytes`](calls/4E.md#s4EF7)
- ◆ `1C:4388` CALL · [`$4EF7 Get3Bytes`](calls/4E.md#s4EF7)
- ◆ `1C:438E` CALL · [`$4EF7 Get3Bytes`](calls/4E.md#s4EF7)
- `1C:4443` JR · [`$4EFD Rec1stByteNC`](calls/4E.md#s4EFD)
- `1C:6BCF` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)
- `1C:6BD2` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)
- `1C:6BE0` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)
- `1D:7293` CALL via gate `00:3F9D`
- `1D:72CD` CALL via gate `00:3F9D`
- `1D:72D1` CALL via gate `00:3F9D`
- `1D:7970` CALL via gate `00:3F9D`

<a id="p1C47AB"></a>
### `1C:47AB` · offset `$707AB`

| Selector and name | Provenance |
|---|---|
| [`$4F06 ReceiveVar`](calls/4F.md#s4F06) | WikiTI |

- `1C:4788` JR · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:47A8` fallthrough · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- ◆ `1C:4F5D` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- `1C:5430` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1C4855"></a>
### `1C:4855` · offset `$70855`

| Selector and name | Provenance |
|---|---|
| [`$5080 DisplayVarInfo`](calls/50.md#s5080) | WikiTI |

- `00:2D43` FARJUMP
- `19:6B63` JP via gate `00:2D43` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6BA8` JP via gate `00:2D43` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:727E` JP via gate `00:2D43` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1C:4853` fallthrough · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)

<a id="p1C4953"></a>
### `1C:4953` · offset `$70953`

| Selector and name | Provenance |
|---|---|
| [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09) | WikiTI |

- `1C:4837` JP · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:4843` JP · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:5CEF` JP

<a id="p1C49A3"></a>
### `1C:49A3` · offset `$709A3`

| Selector and name | Provenance |
|---|---|
| [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C) | WikiTI |

- ◆ `1C:481D` JP · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:49A0` fallthrough · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09)
- `1C:5E18` JP

<a id="p1C4EC9"></a>
### `1C:4EC9` · offset `$70EC9`

| Selector and name | Provenance |
|---|---|
| [`$4A11 GetVarCmd`](calls/4A.md#s4A11) | WikiTI |

- `00:2E03` FARCALL
- `1B:5121` CALL via gate `00:2E03` · [`$4C75 AppGetCbl`](calls/4C.md#s4C75), [`$4C78 AppGetCalc`](calls/4C.md#s4C78)

<a id="p1C4F9D"></a>
### `1C:4F9D` · offset `$70F9D`

| Selector and name | Provenance |
|---|---|
| [`$4A14 SendVarCmd`](calls/4A.md#s4A14) | TI, TI SDK, WikiTI, Wilson |

**[Application callers](applications.md#sitelist)** 3 sites for $4A14, including datamin1.8xk at `15:5337` (1×), datamin2.8xk at `15:5337` (1×), easydata.8xk at `14:60DD` (1×).

- `00:2E15` FARCALL
- `18:5159` CALL via gate `00:2E15`

<a id="p1C4FC3"></a>
### `1C:4FC3` · offset `$70FC3`

| Selector and name | Provenance |
|---|---|
| [`$4A17 SendScreenshot`](calls/4A.md#s4A17) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1C500B"></a>
### `1C:500B` · offset `$7100B`

| Selector and name | Provenance |
|---|---|
| [`$4A1A keyscnlnk`](calls/4A.md#s4A1A) | WikiTI, Wilson |

- `00:307F` FARCALL
- `06:4A8B` CALL via gate `00:307F` · [`$4972 GetKey`](calls/49.md#s4972)

<a id="p1C5A2B"></a>
### `1C:5A2B` · offset `$71A2B`

| Selector and name | Provenance |
|---|---|
| [`$4F15 SendVariable`](calls/4F.md#s4F15) | WikiTI |

- ◆ `1C:4FBE` CALL · [`$4A14 SendVarCmd`](calls/4A.md#s4A14)
- `1C:54C1` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1C5A9F"></a>
### `1C:5A9F` · offset `$71A9F`

| Selector and name | Provenance |
|---|---|
| [`$4A1D DeselectAllVars`](calls/4A.md#s4A1D) | WikiTI |

- `00:2DF1` FARCALL
- `18:759E` CALL via gate `00:2DF1`
- `19:69CC` CALL via gate `00:2DF1`
- `19:6DE9` CALL via gate `00:2DF1`
- `19:72B5` CALL via gate `00:2DF1` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1C:4518` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5B1A` CALL
- `1C:6040` CALL

<a id="p1C6307"></a>
### `1C:6307` · offset `$72307`

| Selector and name | Provenance |
|---|---|
| [`$507D SaveLinkDisplayState`](calls/50.md#s507D) | Research |

- ◆ `1C:6304` fallthrough · [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:7193` CALL

<a id="p1C63AB"></a>
### `1C:63AB` · offset `$723AB`

| Selector and name | Provenance |
|---|---|
| [`$4F18 Get4BytesCursor`](calls/4F.md#s4F18) | WikiTI |

- ◆ `1C:4322` CALL · [`$4F24 SendReadyPacket`](calls/4F.md#s4F24)
- `1C:452D` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:454D` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4AEF` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:4C38` CALL
- `1C:4E24` CALL
- ◆ `1C:4FE4` CALL · [`$4A17 SendScreenshot`](calls/4A.md#s4A17)
- `1C:5208` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:5EA7` CALL
- `1C:5FEF` CALL
- ◆ `1C:69C6` CALL · [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- ◆ `1C:6A37` CALL · [`$4F36 SendOSPage`](calls/4F.md#s4F36)
- `1C:6ACA` CALL · [`$4F39 SendOS`](calls/4F.md#s4F39)

<a id="p1C63B8"></a>
### `1C:63B8` · offset `$723B8`

| Selector and name | Provenance |
|---|---|
| [`$4F1B Get4BytesNC`](calls/4F.md#s4F1B) | WikiTI |

- `1C:493B` CALL
- `1C:4C33` CALL
- ◆ `1C:4F37` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- `1C:5139` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:53C0` CALL
- `1C:5578` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5A6D` CALL · [`$4F15 SendVariable`](calls/4F.md#s4F15)
- `1C:5F44` CALL
- `1C:6714` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:6761` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:6783` CALL · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- ◆ `1C:6811` CALL
- `1C:68BE` CALL · [`$4F30 SendApplication`](calls/4F.md#s4F30)

<a id="p1C63F7"></a>
### `1C:63F7` · offset `$723F7`

| Selector and name | Provenance |
|---|---|
| [`$4F1E CompactReceivedElements`](calls/4F.md#s4F1E) | Research |

- `1C:4F6A` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)

<a id="p1C6413"></a>
### `1C:6413` · offset `$72413`

| Selector and name | Provenance |
|---|---|
| [`$4F27 RepackTenBytes`](calls/4F.md#s4F27) | Research |

- `1C:4F98` CALL · [`$4A11 GetVarCmd`](calls/4A.md#s4A11)
- ◆ `1C:6407` CALL · [`$4F1E CompactReceivedElements`](calls/4F.md#s4F1E)

<a id="p1C644B"></a>
### `1C:644B` · offset `$7244B`

| Selector and name | Provenance |
|---|---|
| [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21) | WikiTI |

- `1C:5497` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1C66A1"></a>
### `1C:66A1` · offset `$726A1`

| Selector and name | Provenance |
|---|---|
| [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A) | Research |

- `1C:5EE9` CALL

<a id="p1C66D6"></a>
### `1C:66D6` · offset `$726D6`

| Selector and name | Provenance |
|---|---|
| [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D) | Research |

- `1C:5F0A` CALL

<a id="p1C6861"></a>
### `1C:6861` · offset `$72861`

| Selector and name | Provenance |
|---|---|
| [`$4F30 SendApplication`](calls/4F.md#s4F30) | WikiTI |

- `1C:5252` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5F1F` CALL

<a id="p1C6968"></a>
### `1C:6968` · offset `$72968`

| Selector and name | Provenance |
|---|---|
| [`$4F3C FlashWriteDisable`](calls/4F.md#s4F3C) | WikiTI, Wilson |

- `1C:4053` CALL
- `1C:4AA2` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1C:5333` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5357` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:562B` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5769` CALL
- `1C:5810` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5831` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5892` JP · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:5900` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A), [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1C:5921` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5927` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5976` CALL · [`$4F06 ReceiveVar`](calls/4F.md#s4F06)
- `1C:5A15` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5F69` CALL
- `1C:690A` CALL · [`$4F30 SendApplication`](calls/4F.md#s4F30)
- `1C:6DA0` CALL

<a id="p1C697E"></a>
### `1C:697E` · offset `$7297E`

| Selector and name | Provenance |
|---|---|
| [`$4F33 SendOSHeader`](calls/4F.md#s4F33) | WikiTI |

- ◆ `1C:6A9F` CALL · [`$4F39 SendOS`](calls/4F.md#s4F39)

<a id="p1C6989"></a>
### `1C:6989` · offset `$72989`

| Selector and name | Provenance |
|---|---|
| [`$4F42 StageOSPacket`](calls/4F.md#s4F42) | Research |

- `1C:6AB7` CALL · [`$4F39 SendOS`](calls/4F.md#s4F39)

<a id="p1C69F0"></a>
### `1C:69F0` · offset `$729F0`

| Selector and name | Provenance |
|---|---|
| [`$4F36 SendOSPage`](calls/4F.md#s4F36) | WikiTI |

- `1C:6AB1` CALL · [`$4F39 SendOS`](calls/4F.md#s4F39)

<a id="p1C6A9F"></a>
### `1C:6A9F` · offset `$72A9F`

| Selector and name | Provenance |
|---|---|
| [`$4F39 SendOS`](calls/4F.md#s4F39) | WikiTI |

- `1C:601E` CALL

<a id="p1C6B5F"></a>
### `1C:6B5F` · offset `$72B5F`

| Selector and name | Provenance |
|---|---|
| [`$4F4E CheckLinkLines`](calls/4F.md#s4F4E) | WikiTI |

- ◆ `1C:501D` CALL · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1C:6B8C` CALL · [`$4F4B RejectCommand`](calls/4F.md#s4F4B)

<a id="p1C6B88"></a>
### `1C:6B88` · offset `$72B88`

| Selector and name | Provenance |
|---|---|
| [`$4F4B RejectCommand`](calls/4F.md#s4F4B) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1C6BF6"></a>
### `1C:6BF6` · offset `$72BF6`

| Selector and name | Provenance |
|---|---|
| [`$4F48 SendGetKeyPress`](calls/4F.md#s4F48) | WikiTI |

- `00:3085` FARCALL
- `06:4AB6` CALL via gate `00:3085` · [`$4972 GetKey`](calls/49.md#s4972)

<a id="p1C6E15"></a>
### `1C:6E15` · offset `$72E15`

| Selector and name | Provenance |
|---|---|
| [`$501A LoadDEIndPaged`](calls/50.md#s501A) | TI, TI SDK, Wilson |

- ◆ `1C:6E2C` CALL

<a id="p1C707F"></a>
### `1C:707F` · offset `$7307F`

| Selector and name | Provenance |
|---|---|
| [`$50E9 KeyboardGetKey`](calls/50.md#s50E9) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1C7212"></a>
### `1C:7212` · offset `$73212`

| Selector and name | Provenance |
|---|---|
| [`$50B0 IsFragmented`](calls/50.md#s50B0) | WikiTI |

- ◆ `1C:71FD` CALL

<a id="p1D4022"></a>
### `1D:4022` · offset `$74022`

| Selector and name | Provenance |
|---|---|
| [`$4DCB DeleteApp`](calls/4D.md#s4DCB) | WikiTI, Wilson |

- `00:2EAB` FARCALL
- `1C:48F8` CALL via gate `00:2EAB`
- `1C:54F6` CALL via gate `00:2EAB` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1D:6A79` CALL

<a id="p1D49D0"></a>
### `1D:49D0` · offset `$749D0`

| Selector and name | Provenance |
|---|---|
| [`$5098 CopyFlashPage`](calls/50.md#s5098) | WikiTI |

- `00:2CA7` FARCALL
- `1C:6DE1` CALL via gate `00:2CA7`
- `1C:6DE6` CALL via gate `00:2CA7`
- `1C:6DF9` CALL via gate `00:2CA7`
- `1C:6DFE` CALL via gate `00:2CA7`
- `1C:75FA` CALL via gate `00:2CA7`
- `1C:766D` CALL via gate `00:2CA7`
- `1C:7A61` CALL via gate `00:2CA7`

<a id="p1D4A37"></a>
### `1D:4A37` · offset `$74A37`

| Selector and name | Provenance |
|---|---|
| [`$509B FindAppNumPages`](calls/50.md#s509B) | TI, TI SDK, Wilson |

- `00:2E39` FARCALL
- `07:779B` CALL via gate `00:2E39`
- `1C:64A6` CALL via gate `00:2E39` · [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)
- `1C:6DD2` CALL via gate `00:2E39`
- `1C:72F3` CALL via gate `00:2E39`
- `1C:73BC` CALL via gate `00:2E39`
- `1C:741B` CALL via gate `00:2E39`
- `1C:7432` CALL via gate `00:2E39`
- `1C:749D` CALL via gate `00:2E39`
- `1D:404B` CALL
- `1D:6834` CALL
- `1D:6F09` CALL
- `1D:6F34` CALL
- `1D:6F58` CALL
- `1D:7BFC` CALL

<a id="p1D5240"></a>
### `1D:5240` · offset `$75240`

| Selector and name | Provenance |
|---|---|
| [`$5095 FindSwapSector`](calls/50.md#s5095) | WikiTI |

- `00:2C11` FARCALL
- `1C:534F` CALL via gate `00:2C11` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:6DD9` CALL via gate `00:2C11`
- `1C:6DEF` CALL via gate `00:2C11`
- `1C:6E09` CALL via gate `00:2C11`
- `1D:42AE` CALL
- `1D:42D0` CALL
- `1D:42F6` CALL
- `1D:59A2` CALL
- `1D:7370` CALL
- `1D:7384` CALL
- `1D:768C` CALL
- `1D:76A0` CALL

<a id="p1D610F"></a>
### `1D:610F` · offset `$7610F`

| Selector and name | Provenance |
|---|---|
| [`$4C48 FindAppUp`](calls/4C.md#s4C48) | TI, TI SDK, Wilson |

**[Application callers](applications.md#sitelist)** 1 site for $4C48, including startup.8xk at `15:4101` (2×).

- `00:2E21` FARCALL
- `07:73CC` CALL via gate `00:2E21` · [`$4F0F SrchVLstUp`](calls/4F.md#s4F0F)
- `19:512D` CALL via gate `00:2E21`
- `19:5D5D` CALL via gate `00:2E21`
- `1C:5AEA` CALL via gate `00:2E21`
- `1C:649F` CALL via gate `00:2E21` · [`$4F21 SendDirectoryContents`](calls/4F.md#s4F21)

<a id="p1D6113"></a>
### `1D:6113` · offset `$76113`

| Selector and name | Provenance |
|---|---|
| [`$4C4B FindAppDn`](calls/4C.md#s4C4B) | TI, TI SDK, Wilson |

- `00:2E33` FARCALL
- `07:750E` CALL via gate `00:2E33` · [`$4F12 SrchVLstDn`](calls/4F.md#s4F12)
- `19:5D6C` CALL via gate `00:2E33`

<a id="p1D61C0"></a>
### `1D:61C0` · offset `$761C0`

| Selector and name | Provenance |
|---|---|
| [`$4C4E FindApp`](calls/4C.md#s4C4E) | TI, TI SDK, Wilson |

- `00:2EA5` FARCALL
- `07:7797` CALL via gate `00:2EA5`
- `1C:524C` CALL via gate `00:2EA5` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:54F3` CALL via gate `00:2EA5` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- ◆ `1D:62F8` CALL

<a id="p1D65DC"></a>
### `1D:65DC` · offset `$765DC`

| Selector and name | Provenance |
|---|---|
| [`$5014 ArcChk`](calls/50.md#s5014) | WikiTI, Wilson |

- `00:2ECF` FARCALL
- `07:6635` CALL via gate `00:2ECF`
- `19:534B` CALL via gate `00:2ECF` · [`$5065 DispMenuTitle`](calls/50.md#s5065)
- `19:6F6F` CALL via gate `00:2ECF` · [`$50C5 GroupAllVars`](calls/50.md#s50C5)

<a id="p1D6B61"></a>
### `1D:6B61` · offset `$76B61`

| Selector and name | Provenance |
|---|---|
| [`$5017 FlashToRam`](calls/50.md#s5017) | TI, TI SDK, Wilson |

- `00:2FB3` FARCALL
- `19:6D22` CALL via gate `00:2FB3` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `19:6DA4` CALL via gate `00:2FB3` · [`$50C8 UngroupVar`](calls/50.md#s50C8)
- `1D:424C` CALL
- `1D:42B8` CALL
- `1D:4551` CALL
- `1D:49FA` CALL · [`$5098 CopyFlashPage`](calls/50.md#s5098)
- `1D:4F07` CALL
- `1D:58FE` CALL
- ◆ `1D:6B57` CALL
- `1D:6C9A` CALL
- `1D:6DF4` CALL

<a id="p1D76C6"></a>
### `1D:76C6` · offset `$776C6`

| Selector and name | Provenance |
|---|---|
| [`$50CB PrepareFlashOperation`](calls/50.md#s50CB) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1D79A4"></a>
### `1D:79A4` · offset `$779A4`

| Selector and name | Provenance |
|---|---|
| [`$50E3 LinkStatus`](calls/50.md#s50E3) | WikiTI |

- `1D:79C0` CALL

<a id="p1D7C9C"></a>
### `1D:7C9C` · offset `$77C9C`

| Selector and name | Provenance |
|---|---|
| [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1F435B"></a>
### `1F:435B` · offset `$7C35B`

| Selector and name | Provenance |
|---|---|
| [`$807E GetCalcSerial`](calls/80.md#s807E) | WikiTI |

- `1D:562F` BCALL `807E`
- `1D:56AF` BCALL `807E`
- `1D:56B9` BCALL `807E`
- `1F:442C` CALL

<a id="p1F4419"></a>
### `1F:4419` · offset `$7C419`

| Selector and name | Provenance |
|---|---|
| [`$808A DispBootVer`](calls/80.md#s808A) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1F4670"></a>
### `1F:4670` · offset `$7C670`

| Selector and name | Provenance |
|---|---|
| [`$80B7 GetBootVer`](calls/80.md#s80B7) | WikiTI |

- `07:766F` BCALL `80B7` · [`$50DD GetSysInfo`](calls/50.md#s50DD)
- `1C:514D` BCALL `80B7` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1F4675"></a>
### `1F:4675` · offset `$7C675`

| Selector and name | Provenance |
|---|---|
| [`$80BA GetHWVer`](calls/80.md#s80BA) | WikiTI |

- `07:7675` BCALL `80BA` · [`$50DD GetSysInfo`](calls/50.md#s50DD)
- `1C:5160` BCALL `80BA` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1F4678"></a>
### `1F:4678` · offset `$7C678`

| Selector and name | Provenance |
|---|---|
| [`$80CF SetFlashLowerBound`](calls/80.md#s80CF) | WikiTI, Wilson |

- `1C:779E` BCALL `80CF`
- `1C:7C3C` BCALL `80CF`
- `1C:7EFD` BCALL `80CF`
- `1D:4914` BCALL `80CF`
- `1D:7625` BCALL `80CF`
- `1D:773D` BCALL `80CF` · [`$50CB PrepareFlashOperation`](calls/50.md#s50CB)
- `1D:7C96` BCALL `80CF`

<a id="p1F47BE"></a>
### `1F:47BE` · offset `$7C7BE`

| Selector and name | Provenance |
|---|---|
| [`$8033 WowWhatAnIncrediblyUsefulBCall`](calls/80.md#s8033) | WikiTI |
| [`$8036 ImmediateReturn`](calls/80.md#s8036) | Research |
| [`$8039 ImmediateReturn`](calls/80.md#s8039) | Research |
| [`$803C ImmediateReturn`](calls/80.md#s803C) | Research |
| [`$803F ImmediateReturn`](calls/80.md#s803F) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1F47BF"></a>
### `1F:47BF` · offset `$7C7BF`

| Selector and name | Provenance |
|---|---|
| [`$8051 LoadAIndPaged`](calls/80.md#s8051) | WikiTI, Wilson |

- `1C:6641` BCALL `8051`
- `1C:66BC` BCALL `8051` · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A)
- `1C:66C3` BCALL `8051` · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A)
- `1C:6884` BCALL `8051` · [`$4F30 SendApplication`](calls/4F.md#s4F30)
- `1C:6D1F` BCALL `8051`
- `1C:6D27` BCALL `8051`
- `1C:7337` BCALL `8051`
- `1C:73CF` BCALL `8051`
- `1C:73FD` BCALL `8051`
- `1C:781F` BCALL `8051`
- `1C:7834` BCALL `8051`
- `1C:78DB` BCALL `8051`
- `1C:7A92` BCALL `8051`
- `1C:7B14` BCALL `8051`
- `1C:7B75` BCALL `8051`
- `1C:7B81` BCALL `8051`
- `1C:7BD4` BCALL `8051`
- `1C:7DB5` BCALL `8051`
- `1C:7DBE` BCALL `8051`
- `1D:4043` BCALL `8051`
- `1D:40AB` BCALL `8051`
- `1D:4404` BCALL `8051`
- `1D:440C` BCALL `8051`
- `1D:455F` BCALL `8051`
- `1D:4A4B` BCALL `8051` · [`$509B FindAppNumPages`](calls/50.md#s509B)
- `1D:4A5D` BCALL `8051`
- `1D:4C72` BCALL `8051`
- `1D:4C7A` BCALL `8051`
- `1D:50D8` BCALL `8051`
- `1D:50F5` BCALL `8051`
- `1D:524E` BCALL `8051` · [`$5095 FindSwapSector`](calls/50.md#s5095)
- `1D:5263` BCALL `8051` · [`$5095 FindSwapSector`](calls/50.md#s5095)
- `1D:52C4` BCALL `8051`
- `1D:554B` BCALL `8051`
- `1D:5573` BCALL `8051`
- `1D:55A9` BCALL `8051`
- `1D:55B4` BCALL `8051`
- `1D:55D5` BCALL `8051`
- `1D:55F9` BCALL `8051`
- `1D:5603` BCALL `8051`
- `1D:570E` BCALL `8051`
- `1D:5B81` BCALL `8051`
- `1D:5BA5` BCALL `8051`
- `1D:5C38` BCALL `8051`
- `1D:5C67` BCALL `8051`
- `1D:5D36` BCALL `8051`
- `1D:5EE3` BCALL `8051`
- `1D:60CF` BCALL `8051`
- `1D:6413` BCALL `8051`
- `1D:7076` BCALL `8051`
- `1D:707F` BCALL `8051`
- `1D:709A` BCALL `8051`
- `1F:43CB` CALL · [`$807E GetCalcSerial`](calls/80.md#s807E)
- `1F:43D8` CALL · [`$807E GetCalcSerial`](calls/80.md#s807E)
- `1F:487A` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:48AA` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:48B5` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:48C3` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:48CA` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4B0E` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- `1F:4B20` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- `1F:4B3C` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- `1F:4B4C` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- ◆ `1F:4C75` CALL · [`$8057 GetCertificateStart`](calls/80.md#s8057)
- ◆ `1F:4C9A` CALL · [`$8027 FindFirstCertificateField`](calls/80.md#s8027)
- ◆ `1F:4CA4` CALL · [`$8027 FindFirstCertificateField`](calls/80.md#s8027), [`$8078 FindNextCertificateField`](calls/80.md#s8078)
- ◆ `1F:4CB1` CALL · [`$8027 FindFirstCertificateField`](calls/80.md#s8027), [`$8078 FindNextCertificateField`](calls/80.md#s8078)
- ◆ `1F:4CC7` CALL · [`$8027 FindFirstCertificateField`](calls/80.md#s8027), [`$8078 FindNextCertificateField`](calls/80.md#s8078)
- ◆ `1F:4CE8` CALL · [`$805A GetFieldSize`](calls/80.md#s805A)
- ◆ `1F:4D0A` CALL · [`$805A GetFieldSize`](calls/80.md#s805A)
- ◆ `1F:4D13` CALL · [`$805A GetFieldSize`](calls/80.md#s805A)
- ◆ `1F:4D1B` CALL · [`$805A GetFieldSize`](calls/80.md#s805A)
- ◆ `1F:4D23` CALL · [`$805A GetFieldSize`](calls/80.md#s805A)
- ◆ `1F:4D41` CALL · [`$805D FindSubField`](calls/80.md#s805D)
- ◆ `1F:4D98` CALL · [`$80B4 ScanTaggedFields`](calls/80.md#s80B4)
- ◆ `1F:4DA1` CALL · [`$80B4 ScanTaggedFields`](calls/80.md#s80B4)
- ◆ `1F:4DC4` CALL · [`$8030 FindGroupedField`](calls/80.md#s8030)
- ◆ `1F:4DCD` CALL · [`$8030 FindGroupedField`](calls/80.md#s8030)
- ◆ `1F:4DF0` CALL · [`$8030 FindGroupedField`](calls/80.md#s8030)
- ◆ `1F:4DF6` CALL · [`$8030 FindGroupedField`](calls/80.md#s8030)
- `1F:4F12` CALL · [`$8066 FindNestedField0310`](calls/80.md#s8066)
- `1F:4F48` CALL
- ◆ `1F:4F6A` CALL · [`$80AB FindAppHeaderSubField`](calls/80.md#s80AB)
- ◆ `1F:4F78` CALL · [`$8075 FindOSHeaderSubField`](calls/80.md#s8075)
- ◆ `1F:4F88` CALL · [`$8075 FindOSHeaderSubField`](calls/80.md#s8075), [`$80AB FindAppHeaderSubField`](calls/80.md#s80AB)
- ◆ `1F:4FB0` CALL · [`$8075 FindOSHeaderSubField`](calls/80.md#s8075), [`$80AB FindAppHeaderSubField`](calls/80.md#s80AB)
- ◆ `1F:4FEB` CALL · [`$8075 FindOSHeaderSubField`](calls/80.md#s8075), [`$80AB FindAppHeaderSubField`](calls/80.md#s80AB)
- `1F:50CC` CALL
- `1F:50D5` CALL
- ◆ `1F:5173` CALL · [`$8099 MarkOSValid`](calls/80.md#s8099)
- ◆ `1F:518B` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:51D7` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:51F1` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- ◆ `1F:5246` CALL · [`$809C CheckOSValidated`](calls/80.md#s809C)
- ◆ `1F:525C` CALL · [`$80A8 IsAppFreeware`](calls/80.md#s80A8)
- ◆ `1F:526A` CALL · [`$80A8 IsAppFreeware`](calls/80.md#s80A8)
- `1F:52D2` CALL
- ◆ `1F:530C` CALL · [`$809F SetupAppPubKey`](calls/80.md#s809F)
- ◆ `1F:53B7` CALL · [`$80CC SetupDateStampPubKey`](calls/80.md#s80CC)
- ◆ `1F:5D0A` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5D34` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5D3F` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5D5F` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5D6D` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5DC9` CALL
- `1F:5DD0` CALL
- `1F:5E02` CALL
- `1F:5E09` CALL

<a id="p1F47D7"></a>
### `1F:47D7` · offset `$7C7D7`

| Selector and name | Provenance |
|---|---|
| [`$8054 FlashToRAM2`](calls/80.md#s8054) | WikiTI |

- `1C:6657` BCALL `8054`
- `1C:668A` BCALL `8054`
- `1C:672F` BCALL `8054` · [`$4F2A ConditionalLinkTransfer`](calls/4F.md#s4F2A), [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:67B9` BCALL `8054`
- `1C:68DF` BCALL `8054` · [`$4F30 SendApplication`](calls/4F.md#s4F30)
- `1C:699E` BCALL `8054` · [`$4F33 SendOSHeader`](calls/4F.md#s4F33), [`$4F42 StageOSPacket`](calls/4F.md#s4F42)
- `1C:6A54` BCALL `8054` · [`$4F36 SendOSPage`](calls/4F.md#s4F36)
- `1C:7468` BCALL `8054`
- `1D:43D7` BCALL `8054`
- `1D:4631` BCALL `8054`
- `1D:4669` BCALL `8054`
- `1D:46CC` BCALL `8054`
- `1D:474E` BCALL `8054`
- `1D:475F` BCALL `8054`
- `1D:476F` BCALL `8054`
- `1D:4853` BCALL `8054`
- `1D:49A4` BCALL `8054`
- `1D:4BD4` BCALL `8054`
- `1D:4BEF` BCALL `8054`
- `1D:4CA1` BCALL `8054`
- `1D:5017` BCALL `8054`
- `1D:5067` BCALL `8054`
- `1D:5179` BCALL `8054`
- `1D:5495` BCALL `8054`
- `1D:54D8` BCALL `8054`
- `1D:561F` BCALL `8054`
- `1D:565A` BCALL `8054`
- `1D:587F` BCALL `8054`
- `1D:593D` BCALL `8054`
- `1D:5AFE` BCALL `8054`
- `1D:5E7A` BCALL `8054`
- `1D:5E99` BCALL `8054`
- `1D:5FA7` BCALL `8054`
- `1D:6109` BCALL `8054`
- `1D:6455` BCALL `8054`
- `1D:6871` BCALL `8054`
- `1D:77B9` BCALL `8054`
- ◆ `1F:47CA` CALL · [`$8051 LoadAIndPaged`](calls/80.md#s8051)
- `1F:4910` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4924` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4996` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:49D1` CALL
- `1F:49EA` CALL
- `1F:4A0D` CALL
- `1F:4AAD` CALL · [`$8096 FindAppKeyHeader`](calls/80.md#s8096)
- `1F:4AF9` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- `1F:4E8D` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:505E` CALL
- `1F:51AD` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:52BD` CALL
- `1F:52DB` CALL
- `1F:52F7` CALL · [`$809F SetupAppPubKey`](calls/80.md#s809F)
- ◆ `1F:5315` CALL · [`$809F SetupAppPubKey`](calls/80.md#s809F)
- `1F:5339` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5356` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- ◆ `1F:53C0` CALL · [`$80CC SetupDateStampPubKey`](calls/80.md#s80CC)
- `1F:5D9B` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)

<a id="p1F486C"></a>
### `1F:486C` · offset `$7C86C`

| Selector and name | Provenance |
|---|---|
| [`$804E InspectBootFields`](calls/80.md#s804E) | Research |

- `1C:5887` BCALL `804E` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)

<a id="p1F4A8C"></a>
### `1F:4A8C` · offset `$7CA8C`

| Selector and name | Provenance |
|---|---|
| [`$8096 FindAppKeyHeader`](calls/80.md#s8096) | Research |

- `1C:5ECB` BCALL `8096`
- `1D:632D` BCALL `8096`
- `1F:52A7` CALL
- ◆ `1F:52E3` CALL · [`$809F SetupAppPubKey`](calls/80.md#s809F)

<a id="p1F4ABC"></a>
### `1F:4ABC` · offset `$7CABC`

| Selector and name | Provenance |
|---|---|
| [`$8063 CheckHeaderKey`](calls/80.md#s8063) | WikiTI |

- `1D:7315` BCALL `8063`
- `1D:763F` BCALL `8063`
- `1F:5801` CALL

<a id="p1F4B63"></a>
### `1F:4B63` · offset `$7CB63`

| Selector and name | Provenance |
|---|---|
| [`$8084 EraseFlashPage`](calls/80.md#s8084) | WikiTI, Wilson |

- `1C:6DEC` BCALL `8084`
- `1C:6E06` BCALL `8084`
- `1C:6E0D` BCALL `8084`
- `1C:7586` BCALL `8084`
- `1C:763F` BCALL `8084`
- `1C:7701` BCALL `8084`
- `1C:788A` BCALL `8084`
- `1C:7A4B` BCALL `8084`
- `1C:7B6C` BCALL `8084`
- `1C:7BB9` BCALL `8084`
- `1C:7C82` BCALL `8084`
- `1C:7CAE` BCALL `8084`
- `1C:7CE5` BCALL `8084`
- `1C:7CF5` BCALL `8084`
- `1C:7CFE` BCALL `8084`
- `1C:7D09` BCALL `8084`
- `1C:7D12` BCALL `8084`
- `1C:7D2A` BCALL `8084`
- `1D:42D4` BCALL `8084`
- `1D:6AA5` BCALL `8084`
- `1D:6ABA` BCALL `8084`
- `1F:429C` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072), [`$807B GetByteOrBoot`](calls/80.md#s807B), [`$8081 ReceiveOSContinuation`](calls/80.md#s8081), [`$80D2 LowBatteryBoot`](calls/80.md#s80D2)
- `1F:44AB` CALL
- `1F:588A` CALL
- `1F:5C07` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F4B6F"></a>
### `1F:4B6F` · offset `$7CB6F`

| Selector and name | Provenance |
|---|---|
| [`$8024 EraseFlash`](calls/80.md#s8024) | WikiTI, Wilson |

- `1D:4575` BCALL `8024`
- ◆ `1F:4B6C` JR · [`$8084 EraseFlashPage`](calls/80.md#s8084)
- ◆ `1F:4B6E` fallthrough · [`$8084 EraseFlashPage`](calls/80.md#s8084)
- `1F:4D89` CALL · [`$8060 EraseCertificateSector`](calls/80.md#s8060)
- `1F:51C6` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:5235` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:5D28` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)

<a id="p1F4BCF"></a>
### `1F:4BCF` · offset `$7CBCF`

| Selector and name | Provenance |
|---|---|
| [`$80C9 WriteFlash`](calls/80.md#s80C9) | WikiTI, Wilson |

- `1C:6531` BCALL `80C9`
- `1C:6D9D` BCALL `80C9`
- `1F:5898` CALL
- `1F:58D8` CALL
- `1F:5CE6` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F4BD6"></a>
### `1F:4BD6` · offset `$7CBD6`

| Selector and name | Provenance |
|---|---|
| [`$80C6 WriteAByteSafe`](calls/80.md#s80C6) | WikiTI |

- `1C:4A9F` BCALL `80C6` · [`$4F06 ReceiveVar`](calls/4F.md#s4F06), [`$4F09 ReceiveVarData2`](calls/4F.md#s4F09), [`$4F0C ReceiveVarData`](calls/4F.md#s4F0C)
- `1D:406C` BCALL `80C6`
- `1D:5C8B` BCALL `80C6`
- `1D:5C94` BCALL `80C6`
- `1D:5C9C` BCALL `80C6`
- `1D:7DA4` BCALL `80C6` · [`$50E6 BranchOnVariableRequest`](calls/50.md#s50E6)

<a id="p1F4BDB"></a>
### `1F:4BDB` · offset `$7CBDB`

| Selector and name | Provenance |
|---|---|
| [`$8021 WriteAByte`](calls/80.md#s8021) | WikiTI, Wilson |

- `1C:770C` BCALL `8021`
- `1C:799A` BCALL `8021`
- `1C:79DF` BCALL `8021`
- `1C:7A16` BCALL `8021`
- `1C:7B00` BCALL `8021`
- `1C:7DFE` BCALL `8021`
- `1D:4091` BCALL `8021`
- `1D:40B4` BCALL `8021`
- `1D:4566` BCALL `8021`
- `1D:528E` BCALL `8021`
- `1D:584F` BCALL `8021`
- `1D:687D` BCALL `8021`
- `1D:68DE` BCALL `8021`
- `1D:6900` BCALL `8021`
- `1D:69E6` BCALL `8021`
- `1D:6AAF` BCALL `8021`
- `1D:6BF4` BCALL `8021`
- `1D:6DAF` BCALL `8021`
- `1D:6DBF` BCALL `8021`
- `1D:6DCE` BCALL `8021`
- `1D:6ED4` BCALL `8021`
- `1D:6F44` BCALL `8021`
- `1D:70DD` BCALL `8021`
- `1F:4943` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:494D` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4957` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- ◆ `1F:4BDA` fallthrough · [`$80C6 WriteAByteSafe`](calls/80.md#s80C6)
- ◆ `1F:4CE4` JP · [`$802A ZeroToCertificate`](calls/80.md#s802A)
- `1F:517C` CALL · [`$8099 MarkOSValid`](calls/80.md#s8099)
- `1F:51F8` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:522F` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:5391` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5398` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:539F` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:53A6` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5CD5` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)
- `1F:5D66` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5D74` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)

<a id="p1F4BE2"></a>
### `1F:4BE2` · offset `$7CBE2`

| Selector and name | Provenance |
|---|---|
| [`$8087 WriteFlashUnsafe`](calls/80.md#s8087) | WikiTI, Wilson |

- `1C:6D4D` BCALL `8087`
- `1D:42FD` BCALL `8087`
- `1D:45FC` BCALL `8087`
- `1D:502C` BCALL `8087`
- `1D:588B` BCALL `8087`
- `1D:5926` BCALL `8087`
- `1D:595F` BCALL `8087`
- `1D:5FBA` BCALL `8087`
- `1D:6927` BCALL `8087`
- `1D:6972` BCALL `8087`
- `1D:69B4` BCALL `8087`
- `1D:6E1D` BCALL `8087`
- `1D:6E33` BCALL `8087`
- `1D:6EA0` BCALL `8087`
- `1D:6EC8` BCALL `8087`
- `1D:743B` BCALL `8087`
- `1D:78BC` BCALL `8087`
- `1D:78D5` BCALL `8087`
- `1D:7E18` BCALL `8087`
- `1F:4963` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:49A0` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- ◆ `1F:4BD4` JR · [`$80C9 WriteFlash`](calls/80.md#s80C9)
- ◆ `1F:4BDF` fallthrough · [`$8021 WriteAByte`](calls/80.md#s8021)
- `1F:5221` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:5DAE` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5E83` CALL

<a id="p1F4C70"></a>
### `1F:4C70` · offset `$7CC70`

| Selector and name | Provenance |
|---|---|
| [`$8057 GetCertificateStart`](calls/80.md#s8057) | WikiTI, Wilson |

- `1C:5781` BCALL `8057`
- `1C:66D6` BCALL `8057` · [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:6D16` BCALL `8057`
- `1C:7E1E` BCALL `8057`
- `1C:7E8C` BCALL `8057`
- `1D:4105` BCALL `8057`
- `1D:4316` BCALL `8057`
- `1D:488A` BCALL `8057`
- `1D:5221` BCALL `8057`
- `1D:5645` BCALL `8057`
- `1D:57F4` BCALL `8057`
- `1D:5978` BCALL `8057`
- `1D:5E16` BCALL `8057`
- `1D:5F51` BCALL `8057`
- ◆ `1F:43BB` CALL · [`$807E GetCalcSerial`](calls/80.md#s807E)
- ◆ `1F:4843` CALL
- `1F:4875` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:488D` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:48DE` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4969` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:49B3` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- ◆ `1F:4C95` CALL · [`$8027 FindFirstCertificateField`](calls/80.md#s8027)
- `1F:5198` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:51BD` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:51CB` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:5224` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- ◆ `1F:53DE` CALL
- ◆ `1F:5D05` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5D1F` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)
- `1F:5DFA` CALL

<a id="p1F4C7F"></a>
### `1F:4C7F` · offset `$7CC7F`

| Selector and name | Provenance |
|---|---|
| [`$802D GetCertificateEnd`](calls/80.md#s802D) | WikiTI, Wilson |

- `1D:4312` BCALL `802D`
- `1D:432F` BCALL `802D`
- `1D:57FA` BCALL `802D`
- `1D:5E12` BCALL `802D`
- `1D:5F69` BCALL `802D`
- `1F:4939` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4979` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:538A` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5D54` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)

<a id="p1F4C88"></a>
### `1F:4C88` · offset `$7CC88`

| Selector and name | Provenance |
|---|---|
| [`$8078 FindNextCertificateField`](calls/80.md#s8078) | WikiTI |

- `1F:4F2A` CALL · [`$8066 FindNestedField0310`](calls/80.md#s8066)

<a id="p1F4C90"></a>
### `1F:4C90` · offset `$7CC90`

| Selector and name | Provenance |
|---|---|
| [`$8027 FindFirstCertificateField`](calls/80.md#s8027) | WikiTI |

- `1C:57EC` BCALL `8027` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5967` BCALL `8027`
- `1D:43C7` BCALL `8027`
- `1D:44D1` BCALL `8027`
- `1D:451E` BCALL `8027`
- `1D:5032` BCALL `8027`
- `1D:5097` BCALL `8027`
- `1D:50CA` BCALL `8027`
- `1D:564D` BCALL `8027`
- `1D:5837` BCALL `8027`
- `1D:5932` BCALL `8027`
- `1D:5B5B` BCALL `8027`
- `1D:5C28` BCALL `8027`
- `1D:70E7` BCALL `8027`
- ◆ `1F:43C3` CALL · [`$807E GetCalcSerial`](calls/80.md#s807E)
- `1F:4887` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4916` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4933` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:49A8` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:49DC` CALL
- `1F:4ADB` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- `1F:4B04` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- `1F:4B32` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- ◆ `1F:4C83` CALL · [`$802D GetCertificateEnd`](calls/80.md#s802D)
- ◆ `1F:4E43` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:4E62` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- ◆ `1F:4EE4` CALL · [`$8066 FindNestedField0310`](calls/80.md#s8066)
- `1F:4FFC` CALL
- `1F:5033` CALL
- `1F:52C5` CALL
- ◆ `1F:52FF` CALL · [`$809F SetupAppPubKey`](calls/80.md#s809F)
- ◆ `1F:5327` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5343` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:537B` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5E72` CALL

<a id="p1F4CDE"></a>
### `1F:4CDE` · offset `$7CCDE`

| Selector and name | Provenance |
|---|---|
| [`$802A ZeroToCertificate`](calls/80.md#s802A) | WikiTI, Wilson |

- `1D:4526` BCALL `802A`
- `1D:45B2` BCALL `802A`
- `1D:4737` BCALL `802A`
- `1D:4BDC` BCALL `802A`
- `1D:5037` BCALL `802A`
- `1D:509C` BCALL `802A`
- `1F:4936` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:49AB` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:5380` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)

<a id="p1F4CE7"></a>
### `1F:4CE7` · offset `$7CCE7`

| Selector and name | Provenance |
|---|---|
| [`$805A GetFieldSize`](calls/80.md#s805A) | WikiTI, Wilson |

- `1C:667F` BCALL `805A`
- `1C:66E2` BCALL `805A` · [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:66EB` BCALL `805A` · [`$4F2D TransferFieldSequence`](calls/4F.md#s4F2D)
- `1C:67A9` BCALL `805A`
- `1D:43FE` BCALL `805A`
- `1D:443A` BCALL `805A`
- `1D:456E` BCALL `805A`
- `1D:4715` BCALL `805A`
- `1D:4877` BCALL `805A`
- `1D:4FFD` BCALL `805A`
- `1D:5005` BCALL `805A`
- `1D:5044` BCALL `805A`
- `1D:504C` BCALL `805A`
- `1D:52A6` BCALL `805A`
- `1D:52B0` BCALL `805A`
- `1D:5373` BCALL `805A`
- `1D:54D1` BCALL `805A`
- `1D:556E` BCALL `805A`
- `1D:55C1` BCALL `805A`
- `1D:55CB` BCALL `805A`
- `1D:55F1` BCALL `805A`
- `1D:560E` BCALL `805A`
- `1D:5617` BCALL `805A`
- `1D:5729` BCALL `805A`
- `1D:5744` BCALL `805A`
- `1D:5845` BCALL `805A`
- `1D:586B` BCALL `805A`
- `1D:5BBC` BCALL `805A`
- `1D:5BC8` BCALL `805A`
- `1D:5E04` BCALL `805A`
- `1D:5E69` BCALL `805A`
- `1D:5E8E` BCALL `805A`
- `1D:5EDE` BCALL `805A`
- `1D:60C9` BCALL `805A`
- `1D:61E0` BCALL `805A` · [`$4C4E FindApp`](calls/4C.md#s4C4E)
- `1D:61FF` BCALL `805A`
- `1D:63F3` BCALL `805A`
- `1D:640F` BCALL `805A`
- `1D:6FE5` BCALL `805A`
- `1D:7027` BCALL `805A`
- `1D:708E` BCALL `805A`
- `1D:73DA` BCALL `805A`
- `1D:7470` BCALL `805A`
- `1D:7BC8` BCALL `805A`
- `1F:48F2` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:491C` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4984` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:49E2` CALL
- `1F:4A9E` CALL · [`$8096 FindAppKeyHeader`](calls/80.md#s8096)
- `1F:4AD3` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- ◆ `1F:4CBF` CALL · [`$8027 FindFirstCertificateField`](calls/80.md#s8027), [`$8078 FindNextCertificateField`](calls/80.md#s8078)
- ◆ `1F:4D3A` CALL · [`$805D FindSubField`](calls/80.md#s805D)
- ◆ `1F:4D51` CALL · [`$805D FindSubField`](calls/80.md#s805D)
- `1F:4D62` CALL · [`$805D FindSubField`](calls/80.md#s805D)
- ◆ `1F:4DAF` CALL · [`$80B4 ScanTaggedFields`](calls/80.md#s80B4)
- ◆ `1F:4DD7` CALL · [`$8030 FindGroupedField`](calls/80.md#s8030)
- ◆ `1F:4DDF` CALL · [`$8030 FindGroupedField`](calls/80.md#s8030)
- `1F:4E54` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:4E73` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:4EB0` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:4EF6` CALL · [`$8066 FindNestedField0310`](calls/80.md#s8066)
- ◆ `1F:4FC9` CALL · [`$8075 FindOSHeaderSubField`](calls/80.md#s8075), [`$80AB FindAppHeaderSubField`](calls/80.md#s80AB)
- `1F:4FD9` CALL · [`$8075 FindOSHeaderSubField`](calls/80.md#s8075), [`$80AB FindAppHeaderSubField`](calls/80.md#s80AB)
- `1F:500A` CALL
- `1F:5041` CALL
- `1F:5073` CALL
- `1F:50B5` CALL
- `1F:50BF` CALL
- `1F:51E1` CALL · [`$8093 MarkOSInvalid`](calls/80.md#s8093)
- `1F:532F` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5349` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5828` CALL
- `1F:5CAD` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)
- `1F:5D7C` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)

<a id="p1F4D32"></a>
### `1F:4D32` · offset `$7CD32`

| Selector and name | Provenance |
|---|---|
| [`$805D FindSubField`](calls/80.md#s805D) | WikiTI |

- `1D:4432` BCALL `805D`
- `1D:4870` BCALL `805D`
- `1D:763B` BCALL `805D`
- `1F:484F` CALL
- `1F:485B` CALL
- `1F:4867` CALL
- `1F:489E` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:48E9` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4974` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:4E4E` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:4E6D` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:4EAA` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:4EF0` CALL · [`$8066 FindNestedField0310`](calls/80.md#s8066)
- `1F:5004` CALL
- `1F:503B` CALL
- `1F:506D` CALL
- `1F:5D4F` CALL · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)

<a id="p1F4D76"></a>
### `1F:4D76` · offset `$7CD76`

| Selector and name | Provenance |
|---|---|
| [`$8060 EraseCertificateSector`](calls/80.md#s8060) | WikiTI, Wilson |

- `1C:7E24` BCALL `8060`
- `1D:4102` BCALL `8060`
- `1D:43F0` BCALL `8060`
- `1D:45D2` BCALL `8060`
- `1D:469E` BCALL `8060`
- `1D:4790` BCALL `8060`
- `1D:479E` BCALL `8060`
- `1D:5022` BCALL `8060`
- `1F:49BB` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)

<a id="p1F4D95"></a>
### `1F:4D95` · offset `$7CD95`

| Selector and name | Provenance |
|---|---|
| [`$80B4 ScanTaggedFields`](calls/80.md#s80B4) | Research |

No incoming transfer resolved in the static ROM walk.


<a id="p1F4DC1"></a>
### `1F:4DC1` · offset `$7CDC1`

| Selector and name | Provenance |
|---|---|
| [`$8030 FindGroupedField`](calls/80.md#s8030) | WikiTI |

- `1D:43B2` BCALL `8030`
- `1D:445C` BCALL `8030`
- `1D:461D` BCALL `8030`
- `1D:4811` BCALL `8030`
- `1D:4CE1` BCALL `8030`
- `1D:4D21` BCALL `8030`
- `1D:4D6A` BCALL `8030`
- `1D:4DB2` BCALL `8030`
- `1D:4DD8` BCALL `8030`
- `1D:4DE7` BCALL `8030`
- `1D:4E4B` BCALL `8030`
- `1D:4F4C` BCALL `8030`
- `1D:4F74` BCALL `8030`
- `1D:4F80` BCALL `8030`
- `1D:4F9B` BCALL `8030`
- `1D:4FA7` BCALL `8030`
- `1D:5531` BCALL `8030`
- `1D:74D3` BCALL `8030`
- `1F:4E7B` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:4EFE` CALL · [`$8066 FindNestedField0310`](calls/80.md#s8066)
- `1F:4F39` CALL
- `1F:5012` CALL
- `1F:5049` CALL
- `1F:507D` CALL
- `1F:52B1` CALL
- `1F:52ED` CALL · [`$809F SetupAppPubKey`](calls/80.md#s809F)

<a id="p1F4E37"></a>
### `1F:4E37` · offset `$7CE37`

| Selector and name | Provenance |
|---|---|
| [`$8069 InspectField0300`](calls/80.md#s8069) | Research |

- `1D:482B` BCALL `8069`
- `1D:485B` BCALL `8069`
- `1D:4EDC` BCALL `8069`
- `1D:51F0` BCALL `8069`
- `1D:5424` BCALL `8069`

<a id="p1F4EDD"></a>
### `1F:4EDD` · offset `$7CEDD`

| Selector and name | Provenance |
|---|---|
| [`$8066 FindNestedField0310`](calls/80.md#s8066) | Research |

- `1D:4634` BCALL `8066`
- `1D:46CF` BCALL `8066`
- `1D:4726` BCALL `8066`
- `1D:4731` BCALL `8066`
- `1D:4787` BCALL `8066`
- `1D:4BD7` BCALL `8066`
- `1D:4BF2` BCALL `8066`
- `1D:4F30` BCALL `8066`
- `1D:5296` BCALL `8066`
- `1F:4E97` CALL · [`$8069 InspectField0300`](calls/80.md#s8069)
- `1F:5061` CALL

<a id="p1F4F66"></a>
### `1F:4F66` · offset `$7CF66`

| Selector and name | Provenance |
|---|---|
| [`$80AB FindAppHeaderSubField`](calls/80.md#s80AB) | WikiTI |

- `1D:4A40` BCALL `80AB` · [`$509B FindAppNumPages`](calls/50.md#s509B)

<a id="p1F4F74"></a>
### `1F:4F74` · offset `$7CF74`

| Selector and name | Provenance |
|---|---|
| [`$8075 FindOSHeaderSubField`](calls/80.md#s8075) | WikiTI |

- `00:19EE` BCALL `8075` · [`$5011 FillBasePageTable`](calls/50.md#s5011)
- `1C:6677` BCALL `8075`
- `1C:67A1` BCALL `8075`
- `1C:687A` BCALL `8075` · [`$4F30 SendApplication`](calls/4F.md#s4F30)
- `1D:52DF` BCALL `8075`
- `1D:531D` BCALL `8075`
- `1D:536A` BCALL `8075`
- `1D:5477` BCALL `8075`
- `1D:54C9` BCALL `8075`
- `1D:5568` BCALL `8075`
- `1D:5865` BCALL `8075`
- `1D:5C5C` BCALL `8075`
- `1D:5DFE` BCALL `8075`
- `1D:5E60` BCALL `8075`
- `1D:5E85` BCALL `8075`
- `1D:5EC1` BCALL `8075`
- `1D:5ECC` BCALL `8075`
- `1D:60C0` BCALL `8075`
- `1D:61DA` BCALL `8075` · [`$4C4E FindApp`](calls/4C.md#s4C4E)
- `1D:61F9` BCALL `8075`
- `1D:63E3` BCALL `8075`
- `1D:6405` BCALL `8075`
- `1D:6FDC` BCALL `8075`
- `1D:701E` BCALL `8075`
- `1D:7467` BCALL `8075`
- `1D:7BBF` BCALL `8075`
- ◆ `1F:4A95` CALL · [`$8096 FindAppKeyHeader`](calls/80.md#s8096)
- `1F:4ACA` CALL · [`$8063 CheckHeaderKey`](calls/80.md#s8063)
- `1F:5822` CALL

<a id="p1F516B"></a>
### `1F:516B` · offset `$7D16B`

| Selector and name | Provenance |
|---|---|
| [`$8099 MarkOSValid`](calls/80.md#s8099) | WikiTI |

- `1D:464A` BCALL `8099`
- `1F:5CD8` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F5183"></a>
### `1F:5183` · offset `$7D183`

| Selector and name | Provenance |
|---|---|
| [`$8093 MarkOSInvalid`](calls/80.md#s8093) | WikiTI |

- `1F:5810` CALL

<a id="p1F5240"></a>
### `1F:5240` · offset `$7D240`

| Selector and name | Provenance |
|---|---|
| [`$809C CheckOSValidated`](calls/80.md#s809C) | WikiTI, Wilson |

- ◆ `1F:433A` CALL
- `1F:5876` CALL
- `1F:5BE3` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)
- `1F:5C9E` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F524D"></a>
### `1F:524D` · offset `$7D24D`

| Selector and name | Provenance |
|---|---|
| [`$80A8 IsAppFreeware`](calls/80.md#s80A8) | WikiTI |

- `1C:5ED9` BCALL `80A8`
- `1D:466C` BCALL `80A8`
- `1D:4A88` BCALL `80A8`
- `1D:4AEE` BCALL `80A8`
- `1D:51DA` BCALL `80A8`
- `1D:540C` BCALL `80A8`
- `1D:6326` BCALL `80A8`
- `1D:6358` BCALL `80A8`

<a id="p1F52E1"></a>
### `1F:52E1` · offset `$7D2E1`

| Selector and name | Provenance |
|---|---|
| [`$809F SetupAppPubKey`](calls/80.md#s809F) | WikiTI, Wilson |

- `1D:4413` BCALL `809F`

<a id="p1F531B"></a>
### `1F:531B` · offset `$7D31B`

| Selector and name | Provenance |
|---|---|
| [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE) | Research |

- `1D:5C2D` BCALL `80AE` · [About via 01:6543 → 00:3C73 → 1D:5C08](live.md#about)
- `1F:49BE` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)

<a id="p1F53AC"></a>
### `1F:53AC` · offset `$7D3AC`

| Selector and name | Provenance |
|---|---|
| [`$80CC SetupDateStampPubKey`](calls/80.md#s80CC) | WikiTI |

- `1D:43BF` BCALL `80CC`

<a id="p1F55AE"></a>
### `1F:55AE` · offset `$7D5AE`

| Selector and name | Provenance |
|---|---|
| [`$80D2 LowBatteryBoot`](calls/80.md#s80D2) | WikiTI |

- `1F:5B4B` JP · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F59FE"></a>
### `1F:59FE` · offset `$7D9FE`

| Selector and name | Provenance |
|---|---|
| [`$807B GetByteOrBoot`](calls/80.md#s807B) | WikiTI |

- `1C:6570` BCALL `807B`
- `1C:6574` BCALL `807B`
- `1C:65B5` BCALL `807B`
- `1C:6C8D` BCALL `807B`
- `1C:6C9C` BCALL `807B`

<a id="p1F5A89"></a>
### `1F:5A89` · offset `$7DA89`

| Selector and name | Provenance |
|---|---|
| [`$80BD XorA`](calls/80.md#s80BD) | WikiTI |

No incoming transfer resolved in the static ROM walk.


<a id="p1F5B48"></a>
### `1F:5B48` · offset `$7DB48`

| Selector and name | Provenance |
|---|---|
| [`$8072 ReceiveOS`](calls/80.md#s8072) | WikiTI |

- `1C:58AE` BCALL `8072` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1F:5ABC` JP · [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)

<a id="p1F5D05"></a>
### `1F:5D05` · offset `$7DD05`

| Selector and name | Provenance |
|---|---|
| [`$8081 ReceiveOSContinuation`](calls/80.md#s8081) | Research |

- `1C:596D` BCALL `8081`
- `1F:5B22` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F5FFA"></a>
### `1F:5FFA` · offset `$7DFFA`

| Selector and name | Provenance |
|---|---|
| [`$80C3 ProdNrPart1`](calls/80.md#s80C3) | WikiTI |

- `1D:5FD1` BCALL `80C3`

<a id="p1F642A"></a>
### `1F:642A` · offset `$7E42A`

| Selector and name | Provenance |
|---|---|
| [`$808D MD5Init`](calls/80.md#s808D) | WikiTI, Wilson |

- `1C:566F` BCALL `808D` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:58AB` BCALL `808D` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1D:435B` BCALL `808D`
- `1D:58D3` BCALL `808D`
- `1D:76FA` BCALL `808D` · [`$50CB PrepareFlashOperation`](calls/50.md#s50CB)
- ◆ `1F:531D` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5AAA` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072), [`$8081 ReceiveOSContinuation`](calls/80.md#s8081)

<a id="p1F6444"></a>
### `1F:6444` · offset `$7E444`

| Selector and name | Provenance |
|---|---|
| [`$8090 MD5Update`](calls/80.md#s8090) | WikiTI, Wilson |

- `1D:436F` BCALL `8090`
- `1D:5E44` BCALL `8090`
- `1D:77CF` BCALL `8090`
- `1F:5105` CALL
- `1F:535F` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5836` CALL

<a id="p1F64A1"></a>
### `1F:64A1` · offset `$7E4A1`

| Selector and name | Provenance |
|---|---|
| [`$8018 MD5Final`](calls/80.md#s8018) | WikiTI, Wilson |

- `1C:56EB` BCALL `8018` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1D:437A` BCALL `8018`
- `1D:5910` BCALL `8018`
- `1D:7703` BCALL `8018` · [`$50CB PrepareFlashOperation`](calls/50.md#s50CB)
- `1F:536A` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5CA4` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F664B"></a>
### `1F:664B` · offset `$7E64B`

| Selector and name | Provenance |
|---|---|
| [`$801B RSAValidate`](calls/80.md#s801B) | WikiTI, Wilson |

- `1D:43DE` BCALL `801B`
- `1F:492A` CALL · [`$804E InspectBootFields`](calls/80.md#s804E)
- `1F:49F0` CALL
- `1F:4A18` CALL
- `1F:5370` CALL · [`$80AE ProcessBootFieldRange`](calls/80.md#s80AE)
- `1F:5CBF` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F6654"></a>
### `1F:6654` · offset `$7E654`

| Selector and name | Provenance |
|---|---|
| [`$80C0 bignumpowermod17`](calls/80.md#s80C0) | WikiTI, Wilson |

- `1D:594F` BCALL `80C0`
- ◆ `1F:6652` fallthrough · [`$801B RSAValidate`](calls/80.md#s801B)

<a id="p1F68E0"></a>
### `1F:68E0` · offset `$7E8E0`

| Selector and name | Provenance |
|---|---|
| [`$8042 Mult8By8`](calls/80.md#s8042) | WikiTI, Wilson |

- ◆ `1F:66D4` CALL

<a id="p1F68E2"></a>
### `1F:68E2` · offset `$7E8E2`

| Selector and name | Provenance |
|---|---|
| [`$8045 Mult16By8`](calls/80.md#s8045) | WikiTI, Wilson |

- `1C:5287` BCALL `8045` · [`$4A1A keyscnlnk`](calls/4A.md#s4A1A)
- `1C:5FB3` BCALL `8045`
- `1D:5A27` BCALL `8045`
- `1D:659A` BCALL `8045`
- ◆ `1F:5FE9` CALL
- ◆ `1F:6788` CALL
- ◆ `1F:67AA` CALL
- ◆ `1F:6824` CALL
- ◆ `1F:68E0` fallthrough · [`$8042 Mult8By8`](calls/80.md#s8042)

<a id="p1F68F5"></a>
### `1F:68F5` · offset `$7E8F5`

| Selector and name | Provenance |
|---|---|
| [`$80B1 Div32By16`](calls/80.md#s80B1) | WikiTI, Wilson |

- `01:56F4` BCALL `80B1`
- `1D:59DF` BCALL `80B1`
- `1D:59E5` BCALL `80B1`

<a id="p1F69CD"></a>
### `1F:69CD` · offset `$7E9CD`

| Selector and name | Provenance |
|---|---|
| [`$8048 Div16By8`](calls/80.md#s8048) | WikiTI, Wilson |

- ◆ `1F:5FE3` CALL
- ◆ `1F:6760` CALL

<a id="p1F69CF"></a>
### `1F:69CF` · offset `$7E9CF`

| Selector and name | Provenance |
|---|---|
| [`$804B Divide16By16`](calls/80.md#s804B) | WikiTI |

- `1D:59F1` BCALL `804B`
- `1D:5A14` BCALL `804B`
- `1D:5AA3` BCALL `804B`
- `1D:5AAC` BCALL `804B`
- `1D:5AB4` BCALL `804B`
- `1D:5AD1` BCALL `804B`
- `1D:5ADD` BCALL `804B`
- `1D:5AE9` BCALL `804B`
- `1D:658C` BCALL `804B`
- ◆ `1F:69CD` fallthrough · [`$8048 Div16By8`](calls/80.md#s8048)

<a id="p1F6A1C"></a>
### `1F:6A1C` · offset `$7EA1C`

| Selector and name | Provenance |
|---|---|
| [`$801E BigNumCompare`](calls/80.md#s801E) | WikiTI |

- `1D:43E7` BCALL `801E`
- `1D:4425` BCALL `801E`
- `1F:5CC8` CALL · [`$8072 ReceiveOS`](calls/80.md#s8072)

<a id="p1F6A75"></a>
### `1F:6A75` · offset `$7EA75`

| Selector and name | Provenance |
|---|---|
| [`$80A2 SigModR`](calls/80.md#s80A2) | WikiTI, Wilson |

- `1D:4419` BCALL `80A2`

<a id="p1F6A8F"></a>
### `1F:6A8F` · offset `$7EA8F`

| Selector and name | Provenance |
|---|---|
| [`$80A5 TransformHash`](calls/80.md#s80A5) | WikiTI, Wilson |

- `1D:441C` BCALL `80A5`

<a id="p1F7509"></a>
### `1F:7509` · offset `$7F509`

| Selector and name | Provenance |
|---|---|
| [`$806C Load_LFontV2`](calls/80.md#s806C) | WikiTI |
| [`$806F Load_LFontV`](calls/80.md#s806F) | WikiTI |

No incoming transfer resolved in the static ROM walk.


