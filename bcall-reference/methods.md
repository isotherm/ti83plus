# Reading a selector record

[Reference](README.md) · [Physical ROM index](rom.md) · [RAM index](ram.md) · [Reproduction](reproduce.md)

## From selector to implementation

For the OS table, subtract $4000 from the selector and add $6C000. For the boot table, subtract $8000 and add $7C000. Read a little-endian PC and one bank byte. The low five bits select physical Flash on this model. The **implementation offset** is bank × $4000 + (PC modulo $4000). The **table offset** addresses the descriptor itself. A selector is neither of those offsets.

For example, [$450A](calls/45.md#s450A) selects [01:5795](rom.md#p015795), file $05795. An ordinary CALL to $5795 on another bank can mean something else. The fixed page contains a bank-switch stub at 00:3CA9. The [ROM index](rom.md) groups different routes by the final physical destination, preserving selectors that share code. A source label at a misaligned address is listed [separately](outside.md).

The Ghidra walk follows both conditional successors. It records calls without attributing all callee operations to the caller. The separate helper walk expands the code available for reverse lookup. At another exported entry the local relationship walk records a transfer and stops that branch. It recognizes ordinary CALL, JP, JR, DJNZ, fall-through, RST vectors, inline selector words and the $2B71 and $2BA6 gates with inline address and page. A caller may target the gate stub instead of the destination. There can also be jumps into the middle of shared code.

◆ indicates an observed adjacent pair of physical PCs. A gate, dispatcher or RST vector can interpose other instructions, so a resolved multi-step link may lack a diamond even when its destination ran. Static sites are candidates. Bank changes, computed targets, inline bytes and unreachable paths can introduce omissions or false positives. Owners are local walks containing the site. A routine without a known owner can still call an exported entry.

## What the tests establish

- **Observed behavior** and **Tested** describe the checked cases. The default harness executes RST $28 with the inline selector. A normal case must reach $9D98 (or $9D8D for booted RAM fixtures) with SP=$FF00 and bank 1 restored. Error cases supply a handler frame at $FC00 and require $9D99 with SP=$FC0A. Case-specific checks cover registers, selected flags or byte ranges. A repeated description can summarize multiple inputs. Numeric comparisons decode the seven BCD mantissa bytes, sign and biased exponent, with relative tolerance 2×10⁻¹¹ and absolute tolerance 10⁻¹². Exact byte checks are separate.
- **Native CALL and JP** cases use the bank and address recorded during live dispatch, then execute a Z80 CALL or a JP with an explicit initial stack. These cases exercise internal calling conventions. They do not establish that an ordinary RST invocation is safe.
- **Booted session** counts entries while TilEm runs stock firmware and receives keypad events. The phase names describe intended inputs. Interrupts, display refresh and previous work can run in the same interval. Eight expression/result pairs are checked in textShadow. A visit alone does not verify the routine's purpose.
- **Native CALL** requires the preceding opcode and target operand, a two-byte SP decrease and the expected stacked return PC. The trace matches a RET or conditional RET at that depth, restores SP and verifies the physical continuation. It retains up to three completed examples per destination in the normal RAM mapping. The record shows the first. Nested work and interrupts may contribute to the changes.
- **Flag operands** interpret BIT, SET and RES relative to IY=$89F0. These are static candidates, including branches that did not run. Code can repurpose IY. TI symbols and derived OP offsets suggest interpretation. Compare against actual R/W events in the [RAM index](ram.md).
- **Data** slots get a dispatcher destination check and exact ROM byte tests. Their contents are excluded from executable path probes. The fourth slot's use as a constant is inferred from its bytes and neighbors. A direct consumer has yet to be located.

## Paired runs

For each candidate code slot and each seed, one fresh calculator dispatches via BCALL. A second maps the physical page and performs a plain Z80 CALL from $9D95. Both must reach the expected entry. Initial BC=$0003, DE=$A100, HL=$A000, IX=$A300, IY=$89F0, OP1=2 and OP2=3. Seed 0 uses AF=$0000 and a zero at $A000. Seed 1 uses AF=$0141 and $41. These are exploratory inputs. A real caller may need a valid VAT, selected graph, key, stack frame or callback.

**Agree** requires both returns and matching tracked register changes, net RAM changes, access sets and physical PC sequences after collapsing consecutive duplicate PCs and trimming the final dispatcher unwind. Tracked registers are AF, BC, DE, HL, IX, IY and IFF1. SP is checked on return. RAM comparisons cover $8000–$EFFF. Port comparisons omit bank port 6 and use the low port byte. The table shows direct-run changes even when execution stops early. Unchanged final bytes can still have been written.

**Different** indicates two completed runs with a mismatch. At $4D7D, $4D86 and $4E67 IX differs by four bytes, consistent with different stack frames. At $456D and $4D56 seed 0 paths diverge around interrupt-related work. **Incomplete** includes leaving ROM or entering reset, leaving the fixture stack range, emulator stops and the 2,048-step limit. These do not establish return behavior. Separate 512-step samples have fixed regression fingerprints.

[Machine-readable relationships](relations.json) retain the full lists of transfer sites, matched frames, flag locations, RAM operands and paired outcomes, including sample before/after bytes. [Findings](findings.json) distinguish inferred names from source spellings. Each conclusion is scoped to the pinned image.

## Replaying calls seen in the OS

At a native CALL entry, TilEm clones the running machine. The original continues unchanged. Once a matching return is observed, the clone rewinds SP by undoing the CALL push and runs the public selector at $9D95. On arrival at the same physical routine the harness restores the three temporary instruction bytes before executing the first instruction. This matters when the caller is editing data at userMem. For identical destinations the lowest selector represents the group. The report names the tested selector explicitly.

Each replay must reach the physical entry. It gets 100,000 steps to return to the sentinel with the caller’s SP. A match checks AF, BC, DE, HL, IX, IY, IFF1, mapped bank and all bytes at $8000–$EFFF against the original return. A difference lists the original value first and up to eight RAM mismatches. Examples include four-byte IX shifts in stack-relative code, a changed bank in $4045 and changes to indicCounter ($8476) in longer paths. Extra dispatcher cycles can affect interrupts. Future key events from the original session are not injected into a clone. Timing, peripheral state and execution outside the compared ranges remain unverified.


## Specialized tests

[Graphics](tools/graphics.py) compares the 12 visible bytes of each of the 64 LCD controller rows, respecting the controller stride. Tests that also check plotSScreen compare all 768 bytes independently. These isolated cases select interrupt mode 1 and mask the calculator interrupt sources through port 3. The reset-state path samples use the default CPU mode. Interrupts during those samples can disturb drawing and cannot establish pixel accuracy.

[Variable tests](tools/variables.py) use the booted RAM image with the standard two-page mapping. The home editor initially holds the free gap. The session driver releases it by running $476E and snapshots the resulting RAM. Calls in these snapshots execute from $9D8A, leaving userMem at $9D95 intact. Chained cases run a producer and copy changed RAM through $FE66 except the temporary instruction and OP1. They reload OP1 for the consumer. These are RAM-state fixtures. The timings and peripheral state of the original interactive session are not carried over.

[Indirect jump tests](tools/indirect.py) use the first 21 plausible words at each of two tables. For [$4B9D](calls/4B.md#s4B9D), A takes the even values 0 through 40. For [$50DA](calls/50.md#s50DA), A takes 0 through 20 with the hook disabled. Each case checks HL before JP (HL), the bank and PC after it, and for $50DA the replacement A. The 42 checks stop before the handler body and are counted separately from behavior tests. Another 21 cases in the behavior suite check the destinations of [$4B9A](calls/4B.md#s4B9A) and [$50D7](calls/50.md#s50D7). The former indexes two-byte words from 1A:5D29 with E=$22…$30. The latter selects among three tables using C and indexes by A. The ROM word, observed HL and stop address must agree. The table lengths are observed ranges, not enforced input bounds.

<a id="entry-checks"></a>
## Entry checks

[The recorder](tools/blocks.h) dispatches each code selector twice with interrupts masked. Seed 0 starts with AF=$1200 and BC=$0003. Seed 1 uses AF=$8141, BC=$0105, set flag bytes at $89F0–$8A2F, and nonzero operand and buffer samples. Both use HL=$A000, DE=$A100 and IX=$A300. The checks start at the physical destination after the dispatcher's RET.

[The checker](tools/blocks.py) interprets the Ghidra instruction at each executed address using the pre-step registers and observed memory reads. It predicts PC, SP, the main register pairs, IX, IY, I, IFF1, interrupt mode and RAM write addresses and values. For operations that compute flags it generally checks sign, zero and carry, not every flag. Port inputs come from the emulator. Device effects, alternate registers and cycle counts are outside this check. Each instruction starts from the observed state to localize discrepancies.

A check ends after the first explicit control transfer, including an untaken conditional, or after 1,024 instructions. Repeated block operations count once per iteration. The next address is the immediate CPU destination, which may be a dispatcher or a trampoline. Matching a short prefix leaves the callee's purpose open.

<a id="nested"></a>
## Direct calls during the behavior tests

[The trace reader](tools/nested.py) tracks taken CALLs from ROM to an exported physical entry and matches RET, stack depth and physical continuation in the same test. It checks the instruction operand, PC and stack movement. Unlike the native session recorder it does not inspect the stacked word. The enclosing test can be several calls up the stack. Only an observed call site is attributed to the transfer. The trace retains one register example and the total completed frame count for each combination of enclosing test selector, site and destination. Case numbers count invocations of that selector in test order, starting at 1. An enclosing assertion can succeed without testing every effect of the helper.

[Window tests](tools/window.py) use an asymmetric graph window and compare the two clipping entry points, including equality at every edge. [Text tests](tools/text83.py) place the editing gap between 12 and 34. The large and small digit shapes are encoded independently from the OS drawing loops. Tests compare all LCD bytes where a bitmap is supplied.

## Monitors, dialogs and the link port

[Monitor tests](tools/monitor.py) install separate marker callbacks for the six context vectors. Key-wait tests preload the scan-code latch and enable timer interrupts in mode 1. They exercise wakeup and consumption, independently of the keyboard matrix tests. A test marked **checked on reaching** stops before the indicated physical instruction, verifies SP and checks the listed effects there. This can be a permanent stack transfer, entry to another context or a point before rendering. It establishes no subsequent behavior.

[Link tests](tools/link83.py) use a [virtual GrayLink](tools/peer.h) in TilEm. For receive tests the peer starts transmitting when the firmware reaches the specified receive loop. It holds each subsequent byte until the previous transfer completes. The harness checks outgoing bytes in order and requires every injected byte to finish transmission. The link is entirely local. Cases cover ordinary packet exchanges, little-endian payload sums and ACK handling. For a variable request, the peer waits until the calculator sends clearance before supplying the data. For the directory listing it waits for each new receive loop before acknowledging another packet. The [Flash transfer tests](applications.md#sends) compare complete output streams against independently constructed packets. Timing on real cables, error recovery and operation on other models remain open.

[Parser tests](tools/parser83.py) check cursor advancement, terminators, type rejection, stack direction and error codes. [SDK cases](tools/sdkcases.py) compare arithmetic and formatting with independent results. Where an individual test specifies a relative tolerance it overrides the default above.

### Replaying captured entry states

The keyboard session records the first register set and RAM snapshot for each observed physical entry. The focused tests in `tools/from_session.py` select a register record by ROM offset, convert TilEm's two physical RAM pages to CPU order and copy the working state up to $FEAF. The test leaves the RAM call stub and the top of the dispatcher stack available for the new invocation. This checks selected postconditions under a fresh BCALL frame. The separate native replay retains the original calling context for comparison.

For a continuation that requires a caller-owned stack, the harness can map the implementation bank observed at dispatch and issue a native JP with a prepared SP and return address. A native CALL instead pushes its own return address. The test checks the exit bank as well as the return PC and SP. A test stopping before a named instruction establishes only the state up to that instruction.

## Reading a test case

[Case records](cases.json) are grouped by selector and ordered as in the instrumented log. Find the test declaration using `source` under `tools/`. Each case records its entry convention, RAM baseline, selected RAM patches, initial and final AF, BC, DE, HL, IX and IY, assertions and exit type. Register pairs and RAM addresses are hexadecimal strings. Patches apply in listed order, so later writes override earlier snapshots. Small RAM entries give the start address, decimal byte count and bytes in memory order. A blank string denotes a longer buffer whose construction is in the test source. Numeric expectations refer to a nine-byte real. A pair of numbers gives the expectation and its relative tolerance. Flag checks are decimal mask and masked value. For example, [the $42C7 record](calls/42.md#s42C7) tests a domain error as well as valid inputs.

**Changed on return** is the union of register differences in successful normal-return cases. It excludes stops inside the routine and handler exits. A register can be changed and restored internally, or written with the same value. An omitted register has no preservation guarantee. F includes undocumented flag bits. Examples use the first returning case when available, except that CmpSyms shows the ABC versus ABB comparison and the directory test shows all eight acknowledgments. For all assertions, including sentinel bytes and numeric comparisons, consult the linked test source.

Ordinary cases have a 300,000-step limit. Longer graph and math cases may take up to 3,000,000 steps. The keypad fixture for $4E64 presses ENTER on the first HALT and releases it after leaving the routine. Link cases use a separate GrayLink peer. Each outcome test compares Flash to the starting image after accounting for the exact archive record described below. Write and erase setup tests stop before the common worker, and the protected-sector read warnings from TilEm limit conclusions about boot behavior on hardware.

<a id="local-access"></a>
## Local RAM reads and writes

For each named byte, [the trace reader](tools/nested.py) records the first read and first write in the selector's behavior tests at a PC belonging to its local control-flow walk. The record includes the physical instruction address and one-based case number in [cases.json](cases.json). The [RAM index](ram.md) separates these from static address operands and the two ordinary CALL samples. The entry shows up to five observations. [relations.json](relations.json) contains the rest under `local_access`. Shared tails may belong to more than one walk. An access shows that the instruction touched a byte, without establishing the meaning of a reused buffer or whether a write changed the value.

## Archive fixture

The emulator reads the original ROM file and works on a private memory copy. For the six Q=7 tests only, [trace.c](tools/trace.c) checks a specific 22-byte record at offset $30000 in a previously erased region. A `store` case must create the exact expected page prefix. A `recall` case starts with that prefix and must replace its second byte with $F0. The harness restores the prefix and compares all 524,288 bytes against the original after each case. The RAM for recall comes from an actual archive run. This tests one real variable on an empty archive. It does not exercise garbage collection or low-space cases.
