# Which paths can PlySmlt2 take?

[Reference](README.md) · [Earlier branch trials](app-branches.md) · [Traces, checks and key sequences](app-solver.json) · [Reproduction](ti84plus/README.md#solver)

**No tested mode in TI’s PlySmlt2 2.00 selected the other arithmetic paths.** In the disc build, both direct entry points on the second page are accounted for. The normal solver clears bit 3 of xapFlag0 and sets bit 0 before entering its main calculation. The other entry handles the result after the solve. All 22 selectors ran in separate experiments that changed calculator state. These controls establish what the skipped instructions do. They do not establish a user-selectable mode.

Two other selectors, $4EF1 and $4A1A, ran with ordinary app code and an emulated link peer. That brings the three earlier passes and this study to **206 of 360** selectors with matching bytes observed through unmodified app execution. Of the 149 outstanding after the branch trials, **147 remain without a natural TI entry trace**, including the 25 controls below.

## Who writes xapFlag0?

The TI include defines xapFlag0 at IY+46 decimal. IY was $89F0, so the watched byte was $8A1E. Page 0 is the UI and page 1 is the solver, mapped at $14 on 1.16 or $28 on 2.53MP. TilEm’s memory-write breakpoint fires after the store, including a store that leaves the byte unchanged. The recorder uses the preceding instruction address for the extra callback inside FD CB instructions.

| Step | App address | Instruction or operation | Consequence |
|---|---|---|---|
| Solve | 0:6102 | RST $28 with local vector $0084 | The header at 0:4084 selects 1:4047. |
| Initialize | 1:404B | CALL $4754 | RES 3,(IY+$2E) writes $8A1E. The saved return address was $404E. |
| Select calculation | 1:4159 | SET 0,(IY+$2E) | The next instruction calls $4265 and returns to $4160. Linear input bypassed this step. |
| Alternate entry | 1:4261 | RES 0,(IY+$2E) | A RET at $4260 prevents fall-through. No direct app call, jump or header vector selects this entry. |
| Return to UI | 0:6105, 0:610B | Store the result name and use vector $0087 | The descriptor at 0:4087 selects 1:4013. The UI resumes at 0:610E. |

**The address collision at $4261 matters.** The bytes at 1:5C00 are EF 61 42. RST $28 consumes the following word as the OS selector FDiv100. This does not transfer to the app instruction at 1:4261. No instruction in either app page directly sets bit 3 using the indexed SET encoding.

### What the mode trials covered

On each model, 76 keypad trials produced 71 paired visits to the solver and result routine. The simultaneous-equation route and five attempted coefficient sequences (`odd`, `imaginary`, `imag3`, `imag4` and `imag5`) never entered the polynomial solver. One trial solved twice without restarting. The second invocation started at $01. Both writes stored $01 again. A trace that logged only changes would miss both instructions.

The matrix used orders 2–10 with coefficients 1, 2, intervening zeros and 3. At 0:6102 the selected order was in $9872 and the format in $9873. The REAL, a+bi and polar selections gave $00, $01 and $02 at orders 2 and 3. Orders 4–10 started at $01 and trying Left on the format row still yielded $01. Polar gave $02. Other runs exercised a linear equation, repeated and zero roots, signed coefficients, number display settings and reentry. The linear solve reached 1:4013 with $00 without visiting the three tests below.

| Test | Required for the earlier candidate path | Observed per model |
|---|---|---|
| 1:49C5 after CALL $474F | Bit 3 set, JP NZ to $5608 | 229 visits, bit 3 clear |
| 1:5037 after CALL $5D0E | Bit 0 clear, continue at $5039 | 134 visits, bit 0 set |
| 1:511D after CALL $5D0E | Bit 0 clear, continue at $5120 | 70 visits, bit 0 set |

The [direct branch analysis](ti84plus/solverflow.py) walks 2,972 possible instruction starts from both vectors with unresolved conditions left open. Removing either the call at $404B or the SET at $4159 cuts off all 42 sites for the 22 selectors. Applying the known BIT results at 27 immediate conditional consumers leaves 1,451 instruction starts and **none of the 42 sites**. All page-1 execution callbacks in the natural trials fit this smaller set or the interiors of its prefixed instructions. This is a result about the direct paths in this build. An external caller, code using a constructed return address or another release could behave differently. The flag byte is designated for external applications. No TI meaning for these two bits is assumed.

## Link activity that reached two other calls

**PlySmlt2** · Instead of pressing ENTER on the splash screen, send the remote key packet `73 87 05 00` or `23 87 05 00` over the emulated GrayLink cable. TI-OS sent `73 56 00 00`, stored kEnter at $8444 and set bit 5 of $8A0F at 1C:51CA or 3C:510D. When the app next checked the keyboard, 0:4E42 fell through. The app cleared the flag at $4E45 and called SendAck at $4E53. The peer received the same four-byte ACK a second time. Physical ENTER alone produced no app SendAck.

**World Geography** · On 2.53MP the peer began sending at 0:5213 immediately before IN A,($00). This timing was synchronized to the app PC. Neither register state nor input port values were forced. With the cable idle the read gave $03 and JR Z skipped the call. With the peer active it gave $01 and the app called keyscnlnk. Three packets supplied key codes $01, $05 and $09. The byte at $8444 followed each packet while returned A stayed $05. Do not infer the incoming key from A in these examples.

| Selector | Example trial and app PC | 1.16 count and ROM | 2.53MP count and ROM | Checked effect |
|---|---|---|---|---|
| <a id="solver4A1A"></a>[$4A1A](calls/4A.md#s4A1A) `keyscnlnk` | `world1` · `29:5219` | — | 3 · `3C:4F4A` | With a remote key pending, World Geography saw port $00 read $01 and called keyscnlnk. The peer received one ACK. |
| <a id="solver4EF1"></a>[$4EF1](calls/4E.md#s4EF1) `SendAck` | `3-73` · `15:4E53` | 2 · `1C:42F4` | 2 · `3C:42FB` | PlySmlt2 cleared the pending key flag and sent a second ACK after TI-OS acknowledged the remote key packet. |

## Controlled tests of the 22 selectors

The control executable changes the byte **after** an app write, without editing ROM, moving PC or forcing the branch flags. The last number in each trial tag identifies the intervention. 1 clears bit 0 after SET. 8 sets bit 3 after RES. 9 does both. The initial number is the model, 3 for 1.16 or 4 for 2.53MP. The middle name identifies a key sequence in the index.

Those three controls reached 21 selectors. For **$4261** a second condition remained. At $5BF5 the app calls CSub, then CkOP1C0 at $5BF8. A nonzero difference skips FDiv100. Control 25 also copied the two stacked components to OP1 and OP2 once before CSub. Subtraction produced complex zero and the app took the zero case. The subsequent real operand came from FPS2. Its exponent stepped from $81 to $7F to $7D with the mantissa intact.

In 138 control trials, 116 reached 0:610E, ten entered the error handler at 0:6133 and twelve did not reach either continuation within the observation window. Some of the latter showed further OS writes after the solver had returned to the result routine. These artificial states are unsuitable as evidence for correct roots. All 1,526 sampled BCALLs across both tables of controls returned to the expected app page, PC and SP. The recorder samples at most two dispatches per site per run.

For the original 22 selectors the controls exercised 37 of 42 sites. The remaining sites are $569A ($46A5), $5264 ($46C3), $5270 ($46D2) and $526D and $5276 ($4732). A selector can have more than one route. For example, $46CC ran with either bit changed.

| Selector | Example trial and app PC | 1.16 count and ROM | 2.53MP count and ROM | Checked effect |
|---|---|---|---|---|
| <a id="solver4261"></a>[$4261](calls/42.md#s4261) `FDiv100` | `3-cubic-25` · `14:5C00` | 2 · `00:1649` | 2 · `00:1BB2` | OP1 exponent decreased by two. Sign and mantissa stayed fixed. |
| <a id="solver4405"></a>[$4405](calls/44.md#s4405) `CPYCTO1FPS3` | `3-complex-8` · `14:5962` | 32 · `00:2336` | 32 · `00:165D` | FPS−36 and FPS−27 supplied OP1 and OP2. FPS stayed fixed. |
| <a id="solver468D"></a>[$468D](calls/46.md#s468D) `CPYTO3ES2` | `3-p14-9` · `14:572D` | 28 · `00:2915` | 28 · `00:28BC` | ES2 → OP3. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver469C"></a>[$469C](calls/46.md#s469C) `CPYTO3ES4` | `3-cubic-8` · `14:5632` | 74 · `00:2940` | 73 · `00:28E7` | ES4 → OP3. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46A5"></a>[$46A5](calls/46.md#s46A5) `CPYTO1ES4` | `3-p0-1` · `14:503C` | 38 · `00:294F` | 39 · `00:28F6` | ES4 → OP1. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46C0"></a>[$46C0](calls/46.md#s46C0) `CPYTO1ES7` | `3-p0-1` · `14:53CA` | 10 · `00:2986` | 10 · `00:292D` | ES7 → OP1. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46C3"></a>[$46C3](calls/46.md#s46C3) `CPYTO2ES8` | `3-p0-1` · `14:53D3` | 4 · `00:298D` | 4 · `00:2934` | ES8 → OP2. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46CC"></a>[$46CC](calls/46.md#s46CC) `CPYTO2ES9` | `3-p18-1` · `14:52B9` | 38 · `00:299E` | 41 · `00:2945` | ES9 → OP2. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46CF"></a>[$46CF](calls/46.md#s46CF) `CPYTO2ES10` | `3-complex-8` · `14:5A30` | 50 · `00:29AA` | 50 · `00:2951` | ES10 → OP2. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46D2"></a>[$46D2](calls/46.md#s46D2) `CPYTO1ES10` | `3-p18-1` · `14:52B6` | 57 · `00:29AF` | 59 · `00:2956` | ES10 → OP1. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46D5"></a>[$46D5](calls/46.md#s46D5) `CPYTO2ES11` | `3-p14-1` · `14:51D6` | 26 · `00:29B6` | 30 · `00:295D` | ES11 → OP2. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46D8"></a>[$46D8](calls/46.md#s46D8) `CPYTO1ES11` | `3-p14-1` · `14:51F3` | 33 · `00:29BB` | 39 · `00:2962` | ES11 → OP1. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46DB"></a>[$46DB](calls/46.md#s46DB) `CPYTO2ES12` | `3-p14-1` · `14:51E0` | 45 · `00:29C2` | 51 · `00:2969` | ES12 → OP2. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46DE"></a>[$46DE](calls/46.md#s46DE) `CPYTO1ES12` | `3-p18-1` · `14:5298` | 14 · `00:29C7` | 18 · `00:296E` | ES12 → OP1. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver46E1"></a>[$46E1](calls/46.md#s46E1) `CPYTO2ES13` | `3-p15-1` · `14:4F6D` | 19 · `00:29CE` | 23 · `00:2975` | ES13 → OP2. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver4708"></a>[$4708](calls/47.md#s4708) `CPYO2TOES2` | `3-p0-1` · `14:5142` | 58 · `00:2A36` | 60 · `00:29DD` | OP2 → ES2. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver472C"></a>[$472C](calls/47.md#s472C) `CPYO1TOES8` | `3-complex-8` · `14:5816` | 14 · `00:2A79` | 13 · `00:2A20` | OP1 → ES8. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver472F"></a>[$472F](calls/47.md#s472F) `CPYO1TOES9` | `3-p18-1` · `14:5232` | 7 · `00:2A7D` | 9 · `00:2A24` | OP1 → ES9. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver4732"></a>[$4732](calls/47.md#s4732) `CPYO1TOES10` | `3-p18-1` · `14:5245` | 85 · `00:2A81` | 87 · `00:2A28` | OP1 → ES10. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver4735"></a>[$4735](calls/47.md#s4735) `CPYO1TOES11` | `3-p14-1` · `14:51BE` | 43 · `00:2A85` | 47 · `00:2A2C` | OP1 → ES11. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver4738"></a>[$4738](calls/47.md#s4738) `CPYO1TOES12` | `3-p14-1` · `14:51C8` | 24 · `00:2A89` | 26 · `00:2A30` | OP1 → ES12. Nine bytes matched and the expression stack pointer stayed fixed. |
| <a id="solver473B"></a>[$473B](calls/47.md#s473B) `CPYO1TOES13` | `3-p15-1` · `14:53A5` | 6 · `00:2A91` | 6 · `00:2A38` | OP1 → ES13. Nine bytes matched and the expression stack pointer stayed fixed. |

## Three more calls reached in those controls

These selectors originally had different preferred paths. The measurements below came from the same solver experiments and are also excluded from natural coverage.

| Selector | Example trial and app PC | 1.16 count and ROM | 2.53MP count and ROM | Checked effect |
|---|---|---|---|---|
| <a id="solver4297"></a>[$4297](calls/42.md#s4297) `MarkTempDirty` | `3-zero-1` · `14:41C6` | 2 · `00:1728` | 2 · `00:1F94` | OP1 named a temporary matrix. The VAT type byte at returned HL had bit 7 set. |
| <a id="solver4399"></a>[$4399](calls/43.md#s4399) `FPOPREAL` | `3-p0-9` · `14:5C59` | 30 · `00:2210` | 30 · `00:1534` | FPS decreased by nine bytes. |
| <a id="solver463F"></a>[$463F](calls/46.md#s463F) `GETL2TOP1A` | `3-zero-1` · `14:41AE` | 4 · `02:47C0` | 4 · `02:4833` | HL selected a complex list element. Its real component reached OP1 and HL advanced past both components. |
