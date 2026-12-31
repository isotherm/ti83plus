# TI-OS expression and keypad tests

<a id="parser"></a>
## Replaying $4AFE during evaluation

TI-OS 1.16 jumps to [$4AFE](calls/4A.md#s4AFE) when it encounters a name or Ans while parsing an expression. The same entry handles both occurrences of X in X+X, and it also handles X as the destination in 4→X. The state of the enclosing evaluation matters. The register values for a token alone are insufficient to reproduce it.

The [key sequences](tools/session.h) enter these expressions on a booted calculator in order. The [driver](tools/parser_live.py) checks the source bytes, current position and displayed answer. Each row links one expression to its numbered TilEm save states in [the capture log](parser-live.json).

| Snapshots | Expression | Current token on each visit | Displayed result |
|---|---|---|---|
| 01 | 4→X | X | 4 |
| 02 | X² | X | 16 |
| 03, 04 | X+X | X, X | 8 |
| 05 | (X+1)×2 | X | 10 |
| 06 | Ans+1 | Ans | 11 |
| 07 | 7→A | A | 7 |
| 08, 09 | A−X | A, X | 3 |
| 10 | {1,2}→L₁ | L₁ | {1 2} |
| 11 | L₁(2) | L₁ | 2 |
| 12 | prgmABC | prgm | 5 |

### Where to break

Break **before** [18:5E22](rom.md#p185E22), file offset $61E22. The previous instruction was JP C at 18:59DE, or JP Z at 18:59E3 for Ans. Neither pushes a return address. SP stays at $FFE9 with $0546 on top, inherited from CALL $0798 at 00:0543. Evaluation eventually returns through 00:07A8 to 00:0546 with SP=$FFEB. Multiple visits in one expression share that continuation. The answer is the result of the remaining evaluation, so a visit at the first X does not by itself compute 8.

In every capture A is the token at BC. The words at $965B, $965D and $965F point to the first, current and last bytes. BC equals the current pointer and HL counts bytes after it. DE was $0001 throughout. These are observations for the cases above.

| X+X | BC | HL | Floating-point stack pointer ($9824) | Operator stack pointer ($9828) |
|---|---|---|---|---|
| First X | $9DB7 | $0002 | $9E0A | $FCDD |
| Second X | $9DB9 | $0000 | $9E13 | $FCDC |

The token bytes are 58 70 58. Between visits the floating-point stack grows by nine bytes, the size of one TI real, and the operator stack grows down by one byte.

For snapshot 12 the keypad script first creates ABC in the program editor with the line 3+2. At entry the bytes at $9DC7–$9DCA are 5F 41 42 43. AF=$5FAB, BC=$9DC7, DE=$0001, HL=$0003, IX=$0000, IY=$89F0 and SP=$FFE9. The stack pointers are $9E2C and $FCCA. At 18:5DEF the replay checks OP1 for 05 41 42 43 00, a program type followed by the terminated name. The program runs and displays 5. The isolated error tests remain useful for showing what happens without the enclosing state.

### Two independent comparisons

1. The [recorder](tools/live.h) clones the running machine at each entry. It compares the physical instruction address and SP at every step through the inherited return, then compares all 32 KiB of RAM.
2. It also saves each entry to disk and loads it into a new TilEm calculator with the same ROM. It restores the held ENTER key, which TilEm omits from its save file, and checks the key matrix and RAM. It removes the inherited return word and runs EF FE 4A at $9D8A. Once dispatch reaches 18:5E22 it restores those three RAM bytes. The dispatcher adds four bytes of stack overhead relative to the native path. The replay has to return to $9D8D with SP=$FFEB.

The second comparison checks AF, BC, DE, HL, IX, IY, SP, interrupt enable IFF1, page mappings, Flash, LCD memory and RAM. Only the discarded stack area from the lowest observed replay SP through $FFEA may differ. The log records the count for each replay. This comparison allows timing differences.

Run [the reproduction steps](reproduce.md) to build the emulator, then run `python3 tools/parser_live.py` from the reference directory. The local files .cache/parser-01.sav through .cache/parser-12.sav contain the actual states. The JSON records their SHA-256 digests and the checked observations.

To [replay a saved entry](tools/replay_parser.py) without booting the calculator or rewriting the captures, run `python3 tools/replay_parser.py 12` for prgmABC or omit the number for all twelve. Each replay starts a new emulator process, verifies the ROM and state digests, and checks the answer, register values, step count, lowest SP and program-name observation against the saved record.

<a id="monitor"></a>
## Keypad tests after dispatch

The [interaction driver](tools/workflows.h) starts each test from a copy of a running home screen. The [assertions](tools/workflows.py) distinguish ten returns through the dispatcher from fifteen cases where TI-OS takes control and subsequently accepts 2+3 and displays 5. A working monitor establishes recovery for the tested path. It does not rule out a return on another path. [All 25 outcomes](workflows.json) include the physical target and a description.

| Entry | What the interaction establishes |
|---|---|
| [$4C03](calls/4C.md#s4C03), [$4D3E](calls/4D.md#s4D3E) | With two selectable items at $8100, ENTER accepts the first item for $4C03 and the second for $4D3E with A=1. Both return A=0. |
| [$4C06](calls/4C.md#s4C06), [$4C21](calls/4C.md#s4C21) | $4C06 saves a callback at $8003–$8005. The dialog code checks the page at 1B:5719. A separate key override records ENTER ($05) at $A100. |
| [$4C3C](calls/4C.md#s4C3C) | After closing the home editor, A=6 and HL=$A000 pointing to 41 42 43 00 03 00 33 70 32 create and run protected program ABC. Its three tokens mean 3+2. |
| [$4CA8](calls/4C.md#s4CA8) | After InitSmallEditLine, typing 2+3 and ENTER returns A=$05 and a nine-byte TI floating-point 5 in OP1. |
| [$4E5E](calls/4E.md#s4E5E), [$4E61](calls/4E.md#s4E61) | Both echo 2+3 in program input context $50, restore $9653 and return in context $40 with zero in OP1. The [running programs](live.md#input) below distinguish the two modes. |
| [$4FC3](calls/4F.md#s4FC3), [$4FD5](calls/4F.md#s4FD5) | WINDOW displays Xmin=−10 with the same value in OP1. The Y= test checks the heading, A=$10 and the equation descriptor in OP1. |
| [$5008](calls/50.md#s5008) | The CPU halts at 00:08E9. ON wakes the calculator and a fresh calculation succeeds. |
| [$50C5](calls/50.md#s50C5) | The group screen displays “Copying Variables to” for ABC and returns. The resulting group contents remain unchecked. |

<a id="programs"></a>
## TI-BASIC dispatchers

The [program driver](tools/programs.h) runs ten short programs with [$4C3C](calls/4C.md#s4C3C). The [tests](tools/programs.py) match the handler address in HL to the physical PC after each indirect jump. They then check the saved return word, SP after the corresponding return, the screen and the restored command context. [Recorded traces](programs.json) use physical file offsets in the from and offset columns. A stack word is a CPU address.

| Program | Dispatch observed | Result |
|---|---|---|
| Disp 3+2 | [$50D7](calls/50.md#s50D7) with C=1, A=$10 calls 18:452C | 5, then Done |
| normalpdf(0) | [$4B9D](calls/4B.md#s4B9D) with A=$0C jumps to 1A:441A | .3989422804 |
| tpdf(0,1) | $4B9D with A=$08 jumps to 1A:4766 | .3183098862 |
| Z-Test(0,1,0,1,1,0) | $50D7 → [$50DA](calls/50.md#s50DA) → [$4B9A](calls/4B.md#s4B9A) | z=0, p=.4999999995 |
| Z-Test(0,1,1,1,1,0) | Same handlers with sample mean 1 | z=1, p=.1586552596 |

For the Z-Test runs the hypothesized mean is 0, the population standard deviation is 1 and the sample size is 1. The alternative is μ>0. The numerical checks compare the displayed probabilities to the upper tail of the standard normal distribution within 0.00000001. The two density results agree with 1/√(2π) and 1/π within 0.0000000001.

TI-OS first enters 18:6E69 with A=$36. Its handler at 18:498A returns to 18:6E99. Later 18:6FE2 dispatches index $22 to 18:4EBD with A=6. That code reaches the statistical test dispatcher at 1A:5D01 with E=$22. The selected calculation at 1A:5061 returns through 00:2B9E, then the outer handler resumes at 18:6844. Ultimately the monitor regains control at 00:0546. These are native continuations in real programs. The isolated tests cover more table entries but stop at their destinations.

<a id="input"></a>
## TI-BASIC string and expression input

The [three input programs](programs.json) each request one value and then use Disp to read the destination variable back. The keypad enters 2+3 and ENTER in all three cases. The first row of output echoes the input in every run. The subsequent Disp distinguishes the stored values.

| Program | Native call → entry | $89F9 at 18:7EFF | Resume at | Disp output |
|---|---|---|---|---|
| Input Str1, then Disp Str1 | 18:4473 → [$4E5E](calls/4E.md#s4E5E) | $08 | 18:4476 | 2+3 |
| Input X, then Disp X | 18:44D7 → [$4E61](calls/4E.md#s4E61) | $0A | 18:44DA | 5 |
| Prompt X, then Disp X | 18:44D7 → $4E61 | $0A | 18:44DA | 5 |

The two entries differ in a single bit operation before they share the editor. Bit 1 of $89F9 is clear for literal string input and set for expression input. Prompt X adds the variable name to the question on screen. Both numeric cases use the same entry. The isolated editor tests have no running program to receive the answer, so OP1 at the end of those tests is insufficient to establish assignment behavior. The names `ReadProgramString` and `ReadProgramExpression` are inferred from the traces.

<a id="frames"></a>
## Nested error handlers

The [native test](tools/errorframes.h) calls [$44DD](calls/44.md#s44DD) twice at 00:260C. The hardware stack pointer moves from $FF00 to $FEF6 to $FEEC. The word at $86DE always identifies the active frame. The ten bytes left on the stack are the result of the call. Expecting a balanced return would lose the handler.

One run removes the inner handler using [$44E0](calls/44.md#s44E0). The other enters [$4498](calls/44.md#s4498), the division-by-zero error routine. The latter reaches $A345 with A and errNo equal to $82, restoring the floating-point and operator stack pointers to $A01B and $B009. Both paths leave the outer frame at $FEF6. Raising overflow through [$4495](calls/44.md#s4495) then reaches $A234 with error $81 and restores SP=$FF00, the previous handler pointer $FC00 and the original stack pointers $A012 and $B006.

<a id="battery"></a>
## Low-battery shutdown

The [boot test](tools/battery.h) enters [$80D2](calls/80.md#s80D2) through RST $28. It records the LCD after the last line of the low-battery prompt. The screen asks for a battery change and a key press to switch off. ENTER and CLEAR each exit the wait on the first scan with key codes $09 and $0F. With no key the loop at 1F:5561 runs 100 times, then exits with A=0. All three runs take 1F:5571 through 00:0053 and halt with PC=$0AA8 and SP=$FFC5. The caller's frame is gone.

The [saved outcomes](continuations.json) include a digest of all 960 LCD bytes. Run [the driver](tools/continuations.py) to repeat both sets of tests. The battery fixture enters the prompt directly and does not simulate the voltage threshold that triggers it.

<a id="disconnected"></a>
## Link errors without a sender

For [$50CB](calls/50.md#s50CB), the [link test](tools/errorframes.h) sets C=3 and leaves the link idle. On reaching 1D:775F the temporary error frame is still active, SP=$FEF0 and errNo=$9F. The routine calls 00:2632 to remove that frame and sets errNo=$23. It returns to the instruction after the BCALL with A=$23, SP=$FF00, the old handler pointer restored and page 1 mapped again.

For [$8072](calls/80.md#s8072), the [receive test](tools/battery.h) enters with empty RAM and no incoming transfer. It checks the sequence of string pointers passed to the display code, including the receive heading, error message and instructions for turning the calculator off and back on. It compares the final screen digest and presses ENTER. That reaches the same shutdown path as the low-battery test. Neither case establishes a successful software transfer.

<a id="archive"></a>
## Flash writes during normal variable archiving

The [archive tests](tools/calculus.py) create a real variable Q with value 7. TI-OS stores it in the user archive on page $0C, then restores it to RAM. The [trace checker](tools/archive_calls.py) follows calls made by the OS through the dispatcher. It distinguishes a direct dispatch to [$8087](calls/80.md#s8087) from the same code reached by fallthrough from [$8021](calls/80.md#s8021). The [21 recorded returns](archive-calls.json) come from three store cases and three recall cases.

| Operation | Destination on page $0C | What TI-OS writes |
|---|---|---|
| Store | $4000 | $F0 at the start of the page |
| Store | $4001 | $FE before writing the record |
| Store | $4002–$4003 | Two-byte length from $83F9 |
| Store | $4004–$400C | Nine bytes of variable information from OP1 |
| Store | $400D–$4015 | Nine-byte TI real 7 from $9DB7 |
| Store | $4001 | $FC after writing the record |
| Recall | $4001 | $F0 when the variable returns to RAM |

The single-byte entry copies B into OP1 and sets BC=1. The block entry takes HL as the source and BC as the byte count. In these operations both reached RET at 1F:4BF1 with IX restored, BC=0, A=0, Z set and HL and DE advanced by the byte count. The return reached 00:2B9E with SP advanced by two. The enclosing tests verify the final 22 bytes, the variable allocation table, the restored number and the absence of unrelated Flash changes. These checks cover ordinary archive operations on an emulated user data page.

<a id="collect"></a>
## Garbage collection

Removing a variable from the archive marks its record as deleted. The bytes still occupy Flash. The [GarbageCollect tests](tools/programs.h) start with a deleted Q=7 record on user page $0C of a fresh emulator copy. They run the same TI-BASIC command (tokens BB CE) and answer the confirmation screen using the keypad.

* **1, No** leaves the record in place. The test checks every byte of Flash against the initial fixture.
* **2, Yes** reaches [$8024](calls/80.md#s8024) at 1F:4B6F for page $0C with HL=$4000. The return at 1F:4B7A reaches 00:2B9E with A=0, Z set and SP advancing from $FFCD to $FFCF. The deleted record now reads as all $FF. The test compares all 512 KiB of Flash against the original empty-archive image.

Both runs display Done and restore the home screen context. This exercises a single deleted variable. It does not establish how live records would move during compaction or the complete size of an erase unit.

<a id="update"></a>
## Installing TI’s OS 1.19 over the link

A fresh TilEm TI-83 Plus started on OS 1.16 with boot 1.00. The [driver](tools/update.py) reads TI83Plus_OS119.8Xu from the supplied family CD, checks the file digest and each record checksum, and sends the update over a [virtual GrayLink cable](tools/update.h). The calculator enters LINK → RECEIVE, then accepts Continue at the OS Upgrade prompt. All writes are confined to that emulator process. The reference ROM on disk remains OS 1.16.

The calculator acknowledged 898 blocks and the end packet, then powered off. After ON, it calculated 2+3 as 5. [GetBaseVer](calls/4C.md#s4C6F) returned A=$01 and B=$13 (19 decimal). This confirms that the newly installed OS ran. The [machine results](update.json) record all ten watched selectors, including zero counts.

| Entry | Observed control flow | Checked outcome |
|---|---|---|
| [$8072](calls/80.md#s8072) at 1F:5B48 | First through 00:2B1C, then 897 times from 1F:5ABC with SP=$FFD5 | One entry per block. The saved first entry reproduced the remaining transfer, reboot and calculation. |
| [$8093](calls/80.md#s8093) at 1F:5183 | Called at 1F:5810 during the first block | Returned to 1F:5813 with SP=$FFD3 before the first block’s final acknowledgment. |
| [$8099](calls/80.md#s8099) at 1F:516B | Called at 1F:5CD8 after the end packet | Returned to 1F:5CDB with SP=$FFD5 before the last acknowledgment. |
| [$80A5](calls/80.md#s80A5) at 1F:6A8F | A separate transfer of TI’s AreaForm app entered through 00:2B1C | Returned to 00:2B9E with SP=$FFCD. All 16,384 bytes of the installed app page matched the CD image. |

The first $8072 entry is saved in .cache/update-8072.sav while the cable is idle. The sender has sent 16 bytes and received four. The replay restores that position, the elapsed sender delay and the held ENTER key in a fresh emulator. The driver compares all subsequent reply bytes, transfer positions, watched entries and returns with the original log. The remaining three entries use in-memory copies that advance alongside the original through each return. The checks compare physical PC and SP each step, then AF, RAM and Flash at return. They establish the observed path and its result. They do not independently establish every internal side effect or the behavior of other versions.

Neither transfer reached [$4F2D](calls/4F.md#s4F2D), [$50CB](calls/50.md#s50CB), [$802A](calls/80.md#s802A), [$804E](calls/80.md#s804E), [$8081](calls/80.md#s8081) or [$80AE](calls/80.md#s80AE). The disconnected test for $50CB still covers only a failure. A similar name or neighboring address is insufficient evidence of execution.

After [building the fixtures](reproduce.md), run `python3 tools/update.py` for a new transfer and replay. Use `python3 tools/update.py --reuse` to check the saved receiver against the original trace without replacing the capture. Both commands repeat the AreaForm installation.

<a id="limits"></a>
## Six contracts that still need evidence

The [extended test driver](tools/outcomes.py) checks terminal states separately from the original entry tests. The [results](outcomes.json) include TilEm’s protected-read counts. The debugger image cannot establish how a calculator with readable, populated certificate fields would behave. None of these tests changes the emulator’s access controls. See the [ROM and emulator comparison](live.md#emulators) and the [three caller tests](live.md#callers).

| Selector | Name | Provenance | Checked on the debugger image | Still open |
|---|---|---|---|---|
| [$4F2D](calls/4F.md#s4F2D) | `TransferFieldSequence` | Research | Sent a type $25 request, 283 data frames and an end command. Returned with the original SP. | Field contents and length on a populated calculator |
| [$50CB](calls/50.md#s50CB) | `PrepareFlashOperation` | Research | Two different link conditions returned status $23. | Intended request and successful result |
| [$802A](calls/80.md#s802A) | `ZeroToCertificate` | WikiTI, Wilson | Staged one zero byte and selected the single-byte writer. | A natural caller and the final effect of the write |
| [$804E](calls/80.md#s804E) | `InspectBootFields` | Research | Returned AF=$FF90, preserving BC, DE and HL. | Meaning of the status with valid fields |
| [$8081](calls/80.md#s8081) | `ReceiveOSContinuation` | Research | [Native request replay](live.md#rts) through Clear to Send. Isolated call powered off. | Completion with a real transfer and the direct boot caller |
| [$80AE](calls/80.md#s80AE) | `ProcessBootFieldRange` | Research | Returned AF=$1F08 with SP restored. | Meaning of the status with valid fields |

### What the link tests establish

For $4F2D the [virtual receiver](tools/outcomes.h) checks the request, acknowledgment and data frame sequence, each packet length and checksum, and the final acknowledgment. It discards payloads. The calculator sent 68,510 bytes and received 2,276. Each of the 283 data frames carried 232 bytes. The initial field reads produced five warnings. Treat the block count as a property of this fixture.

For $50CB a [second test](tools/update.h) uses the same 16-byte AreaForm request accepted by the normal LINK receiver. Starting from a booted home screen with C=3, the routine entered RecAByteIO 17 times, including an additional read after the request. It sent seven bytes, set errNo and A to $23, and restored SP=$FFE5. The sender offered no application payload. This documents a failure with a waiting peer as well as the [disconnected case](live.md#disconnected).

### Why the OS update skips $8081

The [ROM checks](tools/outcomes.py) distinguish two incoming paths to [1F:5D05](rom.md#p1F5D05). In ReceiveOS, 1F:5AB0 handles command $06 and checks $867F for $23 before branching to 1F:5B48. The captured OS 1.19 request has precisely those command and type bytes. AreaForm uses $06 and $24.

The other branch at 1F:5AC1 checks for command $C9. After reading the header, it compares ($8681) with $25. Further checks precede the direct CALL at 1F:5B22. The second caller on page $1C also compares ($8681) with $25 at 1C:594A before the BCALL at 1C:596D. Neither caller entered $8081 during the OS and AreaForm transfers. The [header-only test](live.md#rts) independently reached the page $1C caller. The page $1F path remains static evidence.

The [$4F2D receiver test](tools/outcomes.h) now checks the type byte as well as the command. It observed $25 at packet offset 6 under command $06. That differs from the $C9 dispatch above. The shared value $25 alone cannot establish a sender and receiver pair.

### What the boot tests establish

The longer runs took 40,142,919 steps for $804E and 40,078,375 for $80AE. Both returned to $9D98 with SP=$FF00 and left Flash unchanged. The emulator reported 16,402 and 16,396 protected reads respectively. Neither return value has an established success or failure meaning.

The isolated $8081 test reported two protected reads. ENTER and CLEAR each ended the prompt on the first scan. With no key the loop ran 100 scans. All three cases halted at 00:0AA8 with SP=$FFC5 and unchanged Flash. The earlier isolated test stopped at the first comparison.

The [official transfers](live.md#update) also ran from the home screen via computer-initiated silent link. The receiver acknowledged the same blocks and visited the same watched entries as the LINK menu runs. A separate Apps reset on an emulator copy cleared the entire 16 KiB AreaForm page and then evaluated 2+3 as 5. None of the six entries above ran during that reset. The test for $802A still stops before its write.

<a id="emulators"></a>
## What the protected reads mean

TilEm 2.0 supports changing the Flash lock. Its TI-83 Plus model tracks privileged ROM execution in `emu/xp/xp_memory.c` and accepts the protected control operation in `emu/xp/xp_io.c` only when that check succeeds. The [native request monitor](tools/rts.h) observed the stock OS start locked and change state exactly once before $8081 entered with Flash readable. The emulator driver never sets the lock. Access state and the presence of a populated certificate are independent.

TilEm 2.0 also models read protection on the TI-83 Plus. In `emu/xp/xp_memory.c` lines 76–79 and 102–105, both data reads and instruction fetches from locked physical page $1E produce the warning and return $FF before consulting the stored byte. The warning establishes that the emulator blocked the read. It tells us nothing about the underlying byte or whether a physical calculator would be in the same state at that point.

The [image check](tools/outcomes.py) measures a separate limitation. Of the debugger ROM’s 16,384 bytes on page $1E, 16,380 are erased ($FF). Only four differ. TilEm’s normal loader preserved the entire 512 KiB image byte for byte. The AreaForm fixture has the same page. [TI’s SDK glossary](https://archive.org/download/83psdk/83psysroutines.pdf#page=508) describes the unit certificate as a TI-signed record of the calculator’s licenses, owner information and serial number. This image shows no populated unit certificate. A generic OS update does not supply those individual records.

The [July 2009 ticalc.org news story](https://www.ticalc.org/archives/news/articles/14/145/145103.html) says Free83P backed up an existing calculator certificate as part of enabling third-party operating systems. That historical report supplies neither the contents of this image nor a measurement of locked reads. For $4F2D, $804E, $8081 and $80AE the isolated measurements remain specific to this fixture. The [native $8081 call](live.md#rts) demonstrates how the caller changes the read result. $802A stops before a write. $50CB can be tested separately without reading that page.

### The disconnected $50CB call

[TilEm’s session driver](tools/session.h) and the [MAME keyboard script](tools/mame-home.lua) boot the same SDK image, evaluate 2+3, check the home-screen result of 5 and clear the screen. Each starts a RAM caller at $9D8A with BC=3 and the link idle. The caller executes BCALL $50CB followed by a loop at $9D8D so the result remains observable. This is a controlled invocation from the home screen. No native caller is implied.

| Observation | TilEm 2.0 | MAME 0.251 |
|---|---|---|
| Entry at 1D:76C6 | Observed by physical PC | Unsampled |
| Intermediate errNo | $9F | $9F |
| Return PC and AF | $9D8D, $2320 | $9D8D, $2320 |
| SP before and after | $FFE5 | $FFE5 |
| Final errNo | $23 | $23 |
| Flash | Unchanged | Unchanged |

Three consecutive [comparison runs](tools/compare_home.py) exited cleanly. Other MAME trials intermittently segfaulted at shutdown after logging the same result. The check rejects every nonzero exit. MAME labels the TI-83 Plus driver preliminary and warns about the checksum because its v116 slot expects a different image. The agreement supports the disconnected return only. It does not validate certificate access or a successful transfer.

### What C controls in $50CB

At 1D:77EC the receiver starts the expected block number at zero. After the call at 1D:7810 it compares the returned C with that number, repeats on mismatch and increments the expected number on a match. The input C has a separate role. At 1D:7A80–7A8E, the receiver converts it to a counter. The [TilEm sweep](tools/trace.c) calls the public entry for all 256 inputs and checks the saved counter at 1D:7A91, before link traffic.

| Input C (decimal) | Initial counter (decimal) |
|---|---|
| 0 | 50 |
| 1 through 51 | C minus 1 |
| 52 through 255 | 50 |

After a failed block read, 1D:7AB3–7AC2 reloads the counter, checks a flag, and can decrement the 16-bit BC pair and retry. The initial value alone does not predict the number of attempts. The disconnected test for C=3 takes the error path. The AreaForm header test supplies no valid numbered block. Neither establishes a successful transfer.

See the [reproduction steps](reproduce.md#emulators) and [TilEm measurements](outcomes.json).

<a id="rts"></a>
## Native $8081 request and replay

**What sends $C9?** It is a computer’s silent Request to Send (RTS). The [TI-83 Plus link guide](https://www.merthsoft.com/linkguide/ti83%2B/packet.html) describes ordinary variable transfers using this command. The [TI-89 link guide](https://www.merthsoft.com/linkguide/ti89/packet.html) identifies sender $08 as a computer using the TI-89/92+/V200 protocol. The sender byte describes the protocol, so it cannot identify a particular desktop program.

TiLP provides a concrete example. Its [68k certificate sender](https://github.com/debrouxl/tilibs/blob/6dba390e7390c4b98ae96287b39a3971c331fbef/libticalcs/trunk/src/calc_9x.cc#L1765-L1768) delegates to the Flash sender. Its [RTS encoder](https://github.com/debrouxl/tilibs/blob/6dba390e7390c4b98ae96287b39a3971c331fbef/libticalcs/trunk/src/cmd68k.cc#L270-L298) uses a four-byte length followed by the type. TiLP’s [83 Plus certificate sender](https://github.com/debrouxl/tilibs/blob/6dba390e7390c4b98ae96287b39a3971c331fbef/libticalcs/trunk/src/calc_73.cc#L1492-L1520) uses VAR ($06) and a different field layout. No capture from TI Connect or a historical TI certificate service was available.

**Experiment.** The [TilEm driver](tools/rts.h) booted the unchanged SDK ROM to the home screen. A virtual computer sent one synthetic 68k-style RTS announcing 232 bytes, certificate type $25 and an empty name. The size is a test choice. No payload followed. TI-OS acknowledged the request, dispatched sender $08 at 1C:64BB, compared the type at 1C:594A and executed BCALL $8081 at 1C:596D. This is a native calculator call with a simulated sender. The driver did not set PC, registers, RAM or Flash permissions to enter the routine.

| At 1F:5D05, before the first instruction | Value |
|---|---|
| SP, AF, BC, DE | $FFBD, $FF90, $FCF1, $0A10 |
| HL, IX, IY | $6001, $0000, $89F0 |
| Flash state | Readable on entry |
| First read, sampled at 1F:5D0D | A=$00, zero protected-read warnings |

The [isolated check](calls/80.md#s8081) had skipped the caller’s preparation. With Flash locked, the same read yielded $FF and the routine eventually powered off. [WikiTI’s port documentation](https://wikiti.brandonw.net/index.php?title=83Plus:Ports:14) identifies page $1E as inaccessible while locked on the original TI-83 Plus. Its [protected-port notes](https://wikiti.brandonw.net/index.php/Category%3A83Plus%3APorts%3ABy_Address%3AProtected) restrict changes to the Flash lock to privileged ROM code. That restriction concerns who may change the lock. Neither source establishes the exact byte value of a locked read on a particular physical unit. The normal TI-OS caller accounts for the difference in TilEm. The $00 observed here is a byte from this SDK image, not a universal certificate value or a success code.

**Replay boundary.** At entry the driver saved TilEm state in the ignored cache and loaded it into a fresh calculator with the same ROM and an idle virtual cable. It compared PC, SP, AF, memory mapping, Flash access state, emulator stops and link output for 149,162 steps. The combined replies were ACK and a Clear to Send header ($09, length field 7). At 1F:567B both copies had identical RAM and unchanged Flash. The test stops there. No completed installation, return to the caller or successful validation is claimed.

**Separate $4F2D control.** The [TiLP receive routine](https://github.com/debrouxl/tilibs/blob/6dba390e7390c4b98ae96287b39a3971c331fbef/libticalcs/trunk/src/calc_73.cc#L1565-L1596) requests a certificate using REQ ($A2) and GETCERT ($27). The SDK ROM returned ACK and a zero-length VAR header without visiting 1C:66D6. The test ended there. The isolated $4F2D sender starts with a ten-byte VAR header. The two prefixes differ, and a later visit remains untested.

[Reproduce the capture](reproduce.md#rts) · [Recorded results](outcomes.json)

<a id="callers"></a>
## Caller tests for $4F2D, $804E and $80AE

Only the nested $80AE call was reached. Its immediate caller was real TI-OS code, but the outer $804E invocation still came from the isolated harness. This differs from the [home-screen $8081 replay](live.md#rts), where TI-OS made the entire dispatch decision.

| Entry | What ran | Protected reads at the target |
|---|---|---|
| [$4F2D](calls/4F.md#s4F2D) | Two calculators connected through LINK. All [65 app fixtures](live.md#disc) skipped the call. | No entry to measure |
| [$804E](calls/80.md#s804E) | TI-OS acknowledged a type $25 VAR header and requested data. | No entry to measure |
| [$80AE](calls/80.md#s80AE) | $804E called 1F:531B directly. The captured state replayed through RET. | 16,396 in both runs |

### Sending an application from the calculator

The [paired test](tools/caller_tests.h) opens LINK → SEND → Apps on one TilEm instance, selects the installed app and opens LINK → RECEIVE on a second instance. Both run their own TI-OS and exchange the two link lines. The test watches both calculators until the sender decides whether to include the field sequence. It does not assert delivery of the app. The [full application streams](applications.md#sends) have separate tests.

The sender recognized the receiver as $73. It called [$8096](calls/80.md#s8096) at 1C:5ECB with page $15 and Flash readable. The [app header lookup succeeded, then the certificate search returned NZ](live.md#appkey) with AF=$FF90. The branch at 1C:5ECE landed at 1C:5F0D, immediately after the CALL to $4F2D at 1C:5F0A. The sender skipped the later freeware test as well. This explains the absence of $4F2D in these runs without assuming what a licensed calculator would do.

The original 37 preloaded applications share the same $0104 identifier in the first header field. HL was $600D after the lookup. A separate run first installed AreaForm over the virtual cable from the TI CD fixture, woke the calculator and repeated the send. HL changed to $6058, but the branch was identical. There were no protected-read warnings during either workflow. The five warnings in the isolated $4F2D test remain unexplained by a native execution of that entry.

### Receiving a VAR header

The [83 Plus sender format](https://github.com/debrouxl/tilibs/blob/6dba390e7390c4b98ae96287b39a3971c331fbef/libticalcs/trunk/src/calc_73.cc#L1492-L1520) uses command $06, unlike the $C9 request that reached $8081. The emulated sender announced one 232-byte block of type $25. TI-OS recognized the type at 1C:5799. It called [$8027](calls/80.md#s8027) at 1C:57EC with Flash readable and received AF=$FF90. It then followed 1C:57F1 and sent Clear to Send. The test ended at that header with no payload supplied. The later BCALL at 1C:5887 did not execute. No warning count or return value for a native $804E call can be inferred from that prefix.

### Replaying the direct call from $804E

The [nested test](tools/outcomes.h) begins with the same isolated $804E input as the earlier long run. At 1F:49BE the CPU executes CALL $531B. The driver verifies the stacked return address $49C1 and saves the state before executing the first instruction of $80AE. A fresh TilEm instance loads the snapshot against the original debugger image.

| Register | Value at 1F:531B |
|---|---|
| SP, AF, BC | $FEF0, $1EAA, $0003 |
| DE, HL | $0A00, $6000 |
| IX, IY | $FFFF, $89F0 |

Flash was locked on entry. PC, SP, AF, bank mapping and Flash access state matched at each step. After 40,142,025 steps both instances reached 1F:49C1 with AF=$1F08 and SP=$FEF2, identical RAM and unchanged Flash. Six warnings preceded the call and 16,396 occurred inside it, accounting for all 16,402 warnings in $804E. The outer routine returned AF=$FF90. The [About screen test](live.md#about) explains why TI-OS skipped the other call at 1D:5C2D.

[Measurements](callers.json) · [Test runner](tools/callers.py) · [Reproduction](reproduce.md#callers)

<a id="about"></a>
## How About can reach $80AE

On this OS, the second call site is inside a routine used by **2nd → MEM → About**. The [About test](tools/callers.py) watches the physical PCs, checks the fixed-page call descriptor and records no serial number.

| Site | Action | Evidence on the SDK image |
|---|---|---|
| 01:6512 | BCALL [$807E GetCalcSerial](calls/80.md#s807E) | Reached 1F:435B |
| 01:6515 | Branch to 01:654E if Z is clear | Taken with AF=$0100 |
| 01:6543 | CALL 00:3C73 | Skipped |
| 00:3C73 | Fixed-page bank switch to 1D:5C08 | Resolved from ROM |
| 1D:5C28 | BCALL [$8027 FindFirstCertificateField](calls/80.md#s8027) with DE=$0410 | Skipped |
| 1D:5C2D | BCALL [$80AE](calls/80.md#s80AE) if the preceding lookup returned NZ | Skipped |

The banked routine checks the field again after $80AE returns. The About screen skips this entire block when the serial lookup returns NZ. A successful serial lookup alone would still leave the second condition to check. This path explains the static reference in the [ROM index](rom.md#p1F531B). The [nested replay from $804E](live.md#callers) remains a separate observation.

<a id="disc"></a>
## Which applications can exercise $4F2D?

[TI’s Developer Guide, application signing](https://education.ti.com/html/eguides/discontinued/computer-software/EN/SDK-TI-83-Developer-Guide_EN.pdf#page=134) distinguishes freeware applications from applications requiring a calculator certificate. The [disc audit](tools/disc_audit.py) reads each application’s identifier, checks the model catalogs in every language and passes the identifier to [$80A8](calls/80.md#s80A8) in TilEm. This classification concerns how the OS treats the application. It cannot establish every publisher’s pricing or whether the program itself enforces a trial period.

| Source | Files | Identifier | TI-83 Plus OS 1.16 result |
|---|---:|---|---|
| English TI-83 Plus CD catalog | 32 | $0104 | Z set |
| Other CD files with the same identifier | 28 | $0104 | Z set |
| Community applications | 5 | $0104 | Z set |
| TI-84 Plus language packages and SmartPad | 11 | $010A | Z clear |

All 37 original applications match the TI-83 Plus freeware test. The CD contains 71 standalone .8xk files. Of those, 60 use $0104 and 46 appear in at least one TI-83 Plus language catalog. Ten $010A files are v2.40 localization packages listed for the TI-84 Plus family. [TI identifies SmartPad](https://education.ti.com/eu/software/details/en/EE314B40536F4E378182D30450A8E25D/84smartpad) as a TI-84 Plus and Silver Edition application. A failed $0104 comparison is insufficient evidence of a paid app. No certificate-licensed TI-83 Plus example was identified on this disc.

The [additional results](disc-audit.json) cover 28 more paired LINK tests. Each used one preloaded image and stopped at the same sender decision as the [original 37](callers.json). The sender branched around $4F2D **before** it could run $80A8 in every case. The separate $80A8 tests classify the identifiers. They do not explain that earlier branch. Only the sender decision was tested for the extra 28 files, without establishing full compatibility or launch behavior.

<a id="appkey"></a>
## What $8096 checks before the field transfer

[$8096 FindAppKeyHeader](calls/80.md#s8096) looks for a certificate record matching the app’s developer-key identifier. The previous research name, ReadOSHeaderField8010, described only the first step. TI’s include calls the destination [appID](ram.md#m838D). [WikiTI’s field index](https://wikiti.brandonw.net/index.php?title=Category:83Plus:OS:Certificate/Headers:Fields_By_Number) supplies the names Developer key, Standard Key Header and Custom App Key Header. In the ROM, field types are shifted left four bits so the low nibble can encode length.

| Physical PC | Observation in the paired LINK tests |
|---|---|
| 1C:5ECB | TI-OS calls $8096 with A=$15, the app’s first Flash page. |
| 1F:4A98 | [$8075](calls/80.md#s8075) found field $8010 and returned Z set, HL=$4006. |
| 1F:4AB3 | The four bytes at appID match the header at 15:4006. They encode a two-byte identifier, $0104. The next CALL starts the certificate search at 1F:4FF5. |
| 1F:5016 | The search for a standard key header ($0710) under $0700 returned NZ. |
| 1F:504D | The fallback search for a custom app key header ($0810) under $0800 also returned NZ. |
| 1F:4AB6 | The certificate search returned NZ without comparing a candidate. |
| 1C:5ECE | The sender took the NZ branch to 1C:5F0D, past [$4F2D](calls/4F.md#s4F2D). |

The [monitor](tools/caller_tests.h) checked this sequence for all 65 preloaded applications and a separate over-the-link installation of AreaForm. No protected-read warnings occurred. The application identifier was present. Neither search produced a candidate key header, so the tests do not establish how a populated calculator would match one. A successful $8096 lookup would still leave the freeware test and further checks before the transfer.

### About after a live installation

The [second About run](callers.json) started with the SDK ROM and installed AreaForm over the virtual cable. After waking the calculator, the driver pressed 2nd → MEM → About. At the return from GetCalcSerial, HL changed from $6001 to $604C, but AF was still $0100. In both runs 01:6515 branched to 01:654E, skipping the [second $80AE caller](live.md#about). The changed HL does not establish that the calculator acquired a unit certificate.

[TI’s glossary](https://education.ti.com/html/eguides/discontinued/computer-software/EN/SDK-TI-83-System-Routines_EN.pdf#page=508) ties unit certificates to individual calculators, their serial numbers, owners and licenses. No independent populated image was available for this comparison. The [local About check](reproduce.md#private-about) reports branch coverage without saving identifiers, display contents or machine state.
