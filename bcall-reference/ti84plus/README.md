# Monochrome TI-84 Plus BCALLs · OS 2.53MP

**TI-84 Plus, 1 MiB Flash, English OS 2.53MP** · [TI-83 Plus 1.16 reference](../README.md)

[Quick reference for additions](quick.md) · [New entry details](added.md) · [Shared selectors side by side](shared.md) · [451 changed calls](comparison.md) · [Caller replays](callers.md) · [Solver and link tests](../app-solver.md) · [235-app study](../app-callers.md) · [Follow-up](../app-routes.md) · [Trials](trials.md) · [Physical ROM index](rom.md) · [MathPrint examples](mathprint.md)

Use the selector to compare the same entry across OS images. Use the physical page and PC to locate its implementation within one image. An application built for a TI-83 Plus may reach different code at the same selector on a TI-84 Plus.

| What the 2.53MP OS table contains | Count |
|---|---:|
| Three-byte descriptors from $4000 through $5449 | 1,732 |
| Distinct physical destinations | 1,722 |
| Selectors also present on TI-83 Plus OS 1.16 | 1,444 |
| Additional selectors from $50EC through $5449 | 288 |
| Missing 1.16 OS selectors | 0 |
| Former routines reduced to a single RET | 2 |

The TI-83 Plus reference also includes 63 **boot** entries starting at $8018. TI’s 2.53MP update contains no TI-84 Plus boot page. Those 63 entries are outside this comparison. The replacement boot fixture used for keypad tests cannot establish what TI shipped in boot ROM. “Added” means present relative to 1.16. Some calls appeared in releases before 2.53MP.

## What changes for a programmer?

| Selector | Difference confirmed on this image |
|---|---|
| [$42A9](comparison.md#diff42A9) and [$5368](added.md#os5368) | The home screen history now occupies banked RAM. Its newest record starts at $577E on page 3 and begins with a two-byte length. |
| [$4345](comparison.md#diff4345) and [$4348](comparison.md#diff4348) | The OS also adjusts the pointer at $9D1E when moving memory. Values at or below DE stayed unchanged. |
| [$49EA](comparison.md#diff49EA) | Screen restoration reads RAM page 3. The full image starts at offset $1A7E and the lower half at $1BFE. |
| [$4A20](comparison.md#diff4A20) | Invalidating statistical results overwrites the digits as well as the type. |
| [$4F72](comparison.md#diff4F72) and [$4F75](comparison.md#diff4F75) | Hook maintenance now includes a 24th descriptor at $9BD4 for USB activity. |
| [$4AA7](comparison.md#diff4AA7) and [$4AA4](comparison.md#diff4AA4) | Save and restore three bytes of parser state on the downward-growing stack. The extra byte comes from $9CCD. |
| [$4EFA](comparison.md#diff4EFA) through [$4F03](comparison.md#diff4F03) | Link input bytes agreed. B was nonzero after reception, so use the byte result directly. |
| [$4FD8](comparison.md#diff4FD8) and [$50B9](comparison.md#diff50B9) | The first archived real went to $08:4001 instead of $0C:4001. Both calls released and recovered nine RAM bytes in the [native archive test](archive.h). |
| [$5011](comparison.md#diff5011) and [$50BC](comparison.md#diff50BC) | Look up Flash application base pages on RAM page 3. The former table at $8230 is stale. |
| [$45D3](shared.md#os45D3) | The CATALOG entry writes $46 to MenuCurrent at $85DE. The older image writes $45. Avoid hard-coding the old menu number. |
| [$49E4](shared.md#os49E4) | The saved error entry changes from $260B to $27F2. Both addresses still identify the implementation of $44DA. |
| [$4C6F](shared.md#os4C6F) | GetBaseVer returns A = 2, B = 53 decimal. On 1.16 it returns A = 1, B = 16 decimal. |
| [$4F2A](shared.md#os4F2A) and [$50E6](shared.md#os50E6) | Both old link operations have become immediate returns. An application cannot use these selectors to request their previous behavior. Both preserved AF, BC, DE and HL in two tests. This says nothing about replacement services elsewhere. |
| [$50E0](shared.md#os50E0) | The same instructions test port 2 on both models. The TI-84 Plus returns Z where the TI-83 Plus returned NZ. |
| [$5242](added.md#os5242) | WikiTI calls this LoadA5. The code at $3B:75C2 is `LD A,6` followed by `RET`. Two argument values both produced 6. The local name is LoadA6. |

Of the shared entries, **620** have identical bytes through the first control transfer, **820** differ there, and **four** are matching numeric data records. The side-by-side table prints both opening blocks. For **369** of the 820 changed blocks, the only difference is an absolute CALL or JP address that still reaches the same selector’s implementation. These rows link to that selector as **Same target**. For example, [$4003 FontHook](shared.md#os4003) calls $768C on the older image and $7CA0 on this one. Both lead to [$4F51 GetHookByte](shared.md#os4F51) on the respective mapped pages. The [451 remaining entries](comparison.md) each have a differential test result or a model-specific checkpoint. Of 926 original examples, 844 passed the original assertions on both machines. In 22 passing cases across 12 selectors, Z or carry still changed. The [flag analysis](comparison.md#flags4366) traces all 22 to instructions in both images and explains when a caller could observe a different branch. The 142 adapted checks use model-specific expectations and include some of the same examples. Even identical bytes can call changed code or read model-dependent hardware. The two RET replacements above exhaust the new *single-instruction RET* cases. A full comparison of every later branch remains open.

Four new selectors duplicate another target. [$5116](added.md#os5116) shares $4939, [$5206](added.md#os5206) shares $4780, [$53EC](added.md#os53EC) shares $4FD5 and [$5299](added.md#os5299) shares $5224. The [ROM index](rom.md) groups all ten pairs, including six inherited pairs.

## Why the table ends at $5449

The dispatcher at $00:2A48 reads the selector following RST $28. For the OS range, it selects page byte $7B, removes the selector’s $4000 bit and reads a little-endian PC and a page byte from the mapped table. The model-specific paging path at $00:1835 uses six Flash page bits on this model. Thus $7B selects physical $3B and $74 selects physical $34. A zero target page byte preserves the previous mapping, with the target in fixed page zero for this image.

| Selector or location | Observation |
|---|---|
| $5350 | Descriptor `C4 43 74` reaches $34:43C4. |
| $5443 | $37:4E38 clears A and sets Z. |
| $5446 | $37:4E3A sets carry. |
| $5449 | $37:4E3B returns immediately. The descriptor occupies $3B:5449–544B. |
| $3B:544C | `CP 3` and `JP Z,$5535` begin the implementation of [$5377](added.md#os5377). Its descriptor is `4C 54 7B`. |

This boundary follows from a positive code reference and the complete sequence of valid descriptors. The dispatcher itself does no range check here. Do not call $544C as a selector.

## Working with the timer

Reserve the timer with [$526C](added.md#os526C) and save the returned B. Pass that handle in **A** to subsequent calls. Supply the period in DE and choose one-shot or repeating operation in C before [$5272](added.md#os5272). Poll with [$527E](added.md#os527E), collect the pending count with [$5281](added.md#os5281) and give the timer back with [$526F](added.md#os526F). Stopping the countdown alone leaves the reservation and pending count intact.

The OS uses ports $30–$32. Bits 0–3 of $9C0C record reservation, running, pending and repeat respectively. The words at $9C0D, $9C0F and $9C11 hold the repeat period, remaining count beyond the current interval and pending expirations. The pending count saturates at $FFFF. The [timer tests](services.h) inject events by calling the OS service at $03:7F25 through the descriptor at $00:3FBB. They verify state transitions without establishing real-time accuracy or the duration of a tick.

## Evidence and terminology

* The [TI-83 Plus SDK and TI include](../README.md#provenance) provide the baseline names, RAM terminology and operand conventions. Neither supplies names for the added range in the project’s source records. TI’s [2.53MP guidebook](https://education.ti.com/~/media/BFCE3AD7C01344139EC8EFD7D1C30008) describes the user-facing MathPrint, Classic, clock and graphing features. It does not establish the private calling conventions used here.
* The saved [WikiTI index](../wikiti.json) and locally cached [WikiTI articles](https://wikiti.brandonw.net/index.php/Category:83Plus:BCALLs:By_Name) supply 55 candidate names. Wilson’s community include supplies additional spellings, including DisableUSBHook at $528D. A name marked **Research** describes this investigation’s interpretation. No added name is attributed to TI solely because a community page calls it official.
* **Dispatch** means TilEm model 4 ran RST $28 from $9D95 and stopped at the first target instruction. All 1,732 matched the independently decoded descriptors. This leaves the four data constants unexecuted. **Probe** marks 180 additions with specific register, flag or memory checks beyond dispatch. The [probe code](probes.h), [service tests](services.h), [field tests](fields.h), [editor tests](editor.h), [numeric tests](numeric.h), [display tests](display.h), [graph dispatch tests](graph.h), [list tests](lists.h), [statistical plot tests](plots.h), [USB and application tests](device.h), [scroll tests](scroll.h), [MODE and graph tests](focused.h), [parser and history tests](state.h), [home tests](walk.c) and [dispatcher harness](trace.c) specify exactly what was tested.
* The three stock keyboard runs visited 420 distinct OS destinations, including 61 in the added range. Visits include direct calls, jumps, fall-through and returns into shared code. A visit alone establishes neither the selector used nor a working standalone contract. The [1,192 exploratory calls](trials.md) cover the original 149 anonymous entries in both modes. All 149 have [research notes](verified.txt) and targeted checks. Their names are provisional. The [36 follow-up studies](callers.md) compare entry snapshots with the original execution through a return or continuation. All 36 now have live caller evidence. Keypad sessions reached 28, including [$52A5 in Manual-Fit](callers.md#capture52A5). TI-OS parsed test programs for six others. TI Catalog Help 1.1 called [$53F8](callers.md#capture53F8) and [$53FE](callers.md#capture53FE) when pasting a function. Two clock offset tests reproduced the [$5215](callers.md#capture5215) discrepancy at port $45. The quick reference distinguishes these cases and identifies tests needing a peer, an application or simulated USB ports. [Layout tests](layout.h) connect [$5437](added.md#os5437) to the MathPrint child records and [$53BF](added.md#os53BF) to matrix column widths. The [menu test](menu_query.h) follows [$52FC](added.md#os52FC) for all three program types. It requires the replacement boot fixture. Only the default status was observed.

## Reproduction

Start in the parent BCALL reference directory with the [existing dependencies](../reproduce.md), local family ISO and original 1.16 baseline. Supply the local model 4 boot fixture as an argument to the loader. No application build or modification to another worktree is needed.

```sh
python3 ti84plus/image.py /path/to/bf84pbe.hex
sh ti84plus/run.sh live
python3 ti84plus/decode.py
sh ti84plus/walk.sh
python3 ti84plus/captures.py
python3 ti84plus/replay.py
python3 ti84plus/flags.py
python3 ti84plus/build.py
python3 ti84plus/check.py
```

For an OS-only dispatch and probe run, omit the boot argument and run `sh ti84plus/run.sh` without `live`. Regenerating the published comparison also requires the stock runs and the parent project’s cached 1.16 test fixtures, including its native editor captures. The replay harness reads the original cases through tools/probes.py and keeps its own results in .cache/84. [image.py](image.py) checks Intel HEX record checksums and pinned SHA-256 hashes. It extracts `software/TI84_253MP.8XU` from the family 1.5 ISO, placing update pages $00–07 unchanged and $14–1D at physical $34–3D. Only the separate live fixture adds installed-state metadata and the replacement boot page. Images, binaries and logs remain under the ignored cache.

[decode.py](decode.py) starts z80dasm 1.1.6 at each resolved PC and stops at the first branch, call, return, restart or halt. It treats the selector following RST $28 as an operand. The four known data records are compared as bytes. [build.py](build.py) joins those results to [role notes](roles.txt), [initial observations](partial.txt), [tested descriptions](verified.txt), the original source records and the emulator logs.

### Reproducing the app search

The [caller tests](captures.py) extract Catalog Help from the same family ISO, check its digest and load the two pages into a separate copy of the emulator image. The tests require a linker supporting `--wrap=time`. The fixed host clock makes the TI-84 Plus clock port reproducible. The original ISO and base image stay unchanged.

The wider [app scan](appscan.py) is optional for replay. It uses the CD packages extracted by the parent tests and the pinned [ticalc.org Flash archives](app-archives.txt). The list covers the top-level ZIP files in games, graphics, libraries, math, programs, science and shells. It excludes subdirectories and non-app files. Two archive paths distributed the same tiboy_se.zip. The scan counts each package occurrence and also deduplicates by SHA-256. Run these commands from the parent reference directory to repeat the search.

```sh
mkdir -p .cache/84/appscan
7z x -y -o.cache/ti-iso ../../TI-83_TI-84Plus_Family_1.5.iso '-ir!*.8xk'
while read -r digest name url; do
    file=".cache/84/appscan/$name"
    if [ ! -f "$file" ]; then
        curl -fsS "$url" -o "$file" || exit 1
    fi
    printf '%s  %s\n' "$digest" "$file" | sha256sum -c - || exit 1
done < ti84plus/app-archives.txt
python3 ti84plus/appscan.py
```

<a id="appstudy"></a>
## Undocumented calls across 235 apps

The [caller study](../app-callers.md) separates TI-83 Plus 1.16 and TI-84 Plus 2.53MP results. The [selector index](../app-sites.json) includes empty results, app hashes, source filenames and before/after registers. Use the cached ROMs, TilEm library and packages described above. From the parent reference directory run

```sh
python3 ti84plus/appruns.py
python3 ti84plus/appblocks.py
python3 ti84plus/appstudy.py
python3 tools/report.py
python3 ti84plus/build.py
python3 ti84plus/check.py
python3 tools/check.py
```

The [driver](appruns.py) puts one package at a time into a private image, starting at page $15 or $29 and descending. It opens APPS, selects the app and supplies a short keypad sequence. Catalog Help gets a separate editor sequence. The [recorder](apptrace.c) follows the first two successful dispatches per site per run to the mapped ROM instruction. It matches a return by app page, PC and SP. No return is expected after B_JUMP. A failed launch, an untouched menu option, code copied to RAM or an indirect call can leave no sample. The [byte scanner](corpus.py) also sees bytes that never execute.

[Prepared tests](appblocks.c) use the installed SmartPad and EasyData instructions with selected entry PCs, stack, interrupt settings and device state. Their results are separate from keypad coverage. The [checks](appchecks.py) test specific observations in the recorded state. Regenerating the published pages from the checked-in index alone does not need the apps.

<a id="routes"></a>
## Following the 251 unconfirmed selectors

[Follow-up results](../app-routes.md) · [Machine-readable paths and trials](../app-routes.json)

From the parent directory, after preparing the corpus and baseline above, run

```sh
python3 ti84plus/routes.py
python3 ti84plus/flowstudy.py
python3 ti84plus/routestudy.py
python3 ti84plus/appstudy.py
python3 tools/report.py
python3 ti84plus/build.py
python3 ti84plus/check.py
python3 tools/check.py
```

The [route driver](routes.py) also accepts one or more route names, such as `linear select symbol20 dummy`, to repeat a subset. The complete study requires all 394 runs. Each starts fresh. The Nspire8x library trials put usb8x immediately below the app in Flash. The other trials use one package each. No register or PC injection is used. A route name describes the intended keypad operation. An app may decline the input, time out or leave the requested screen.

The [recorder](apptrace.c) saves the LCD after each key and a bitmap of executed instructions for each app page in the local cache. The [flow analysis](flowstudy.py) uses these bitmaps as starting points, preserving each page separately. The [checks](routechecks.py) compare saved pre-call and post-call state. The published index omits screen and RAM dumps. Counts in the original study stay fixed so the two sets of launches can be compared independently.

<a id="branches"></a>
## Testing the remaining 168 selectors

[Branch observations](../app-branches.md) · [Run index](../app-branches.json) · [Sampler](branch.h) · [Key sequences](branchkeys.py)

After the 394 runs above, run these from the parent directory before rebuilding the caller study and model references.

```sh
python3 ti84plus/branchruns.py
python3 ti84plus/branchstudy.py
```

The first command accepts route names for a partial replay. The second requires all logs. Tags identify the app by the first 12 hex digits of its hash, model 3 or 4 and route name. The recorded step includes the initial two keypad steps on 1.16 or four on 2.53MP. For program trials, the driver adds eleven steps to create prgmA containing 1. The BM trials use fourteen steps per program instead, typing ALPHA APPS and ALPHA ÷ in A or in both A and B. APPS, Down, an optional second Down, ENTER and a wait precede the listed keys. Keys are hexadecimal scancodes. Zero waits 1.5 seconds. Bit $100 adds ON one millisecond after pressing the key. Both are held for 80 milliseconds. Other keys use 80 milliseconds down and 360 milliseconds released.

The driver copies the app into erased pages in a private image. Mirage trials also install MirageOS. Parser trials open Omnicalc before NoShell. Each companion takes the other of the top two app pages. No branch, PC, flags or program variables are forced. The sampler records up to 256 visits per watched address per trial and two confirmed dispatches per site. The index gives edge counts and one witness per model, preferring an observed successor. The five prior PCs are app callbacks and can span intervening OS work. The next PC is the next mapped callback. Coverage of separate edges does not prove that a single invocation traversed the whole path.

In the index, each edge records hits and observations by model. Register words and addresses are hexadecimal. The branch columns named by address contain individual bytes. Edit-buffer snapshots are four little-endian words starting at $96F4. The model 4 replacement boot trials are stored separately under `fixture` and are excluded from the TI totals.

<a id="solver"></a>
## PlySmlt2 flag writes and remote keys

[Findings](../app-solver.md) · [Evidence](../app-solver.json) · [Direct flow analysis](solverflow.py) · [Write recorder](solver.h) · [Virtual peer](remote.h)

From the parent reference directory with the same packages and ROMs as the branch study, run

```sh
python3 ti84plus/solverruns.py
python3 ti84plus/remoteruns.py
python3 ti84plus/solverstudy.py
```

The solver driver accepts route names or complete tags such as `3-twice-0` or `4-cubic-25`. The natural executable omits the state-changing code at compile time. The control executable runs in separate, disposable images. The link driver uses a third build with neither solver modification. Rebuild the caller and model pages as above after updating the index.

In the solver index, trial tags encode model, keypad route and control. Entry events P record step, solver PC, flag byte, AF, IY, preceding app location and stack word. U records UI step, PC, flag byte, order, format and the first OP1 byte. W records step, mapped writer, old and new bytes, PC after the write, IY, last app callback and stack word. X identifies an experimental override and D the equal-operand control. The sites map lists flag values allowed by the direct walk, independently of execution. The link traces record transmitted key packets (K), received bytes (B) and sampled PC, AF, $8A0F, $8444 and $8446 (T). A packet is supplied by the peer through TilEm’s GrayLink API. No packets go to hardware.
