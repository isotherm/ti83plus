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

The two entries differ in a single bit operation before they share the editor. Bit 1 of $89F9 is clear for literal string input and set for expression input. Prompt X adds the variable name to the question on screen. Both numeric cases use the same entry. The isolated editor tests have no running program to receive the answer, so OP1 at the end of those tests is insufficient to establish assignment behavior. The names ReadProgramString and ReadProgramExpression are inferred from the traces.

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
