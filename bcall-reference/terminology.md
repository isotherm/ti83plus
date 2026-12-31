# Reading a TI-83 Plus routine

[Reference](README.md) · [Worked examples](analysis.md) · [RAM names](ram.md) · [ROM addresses](rom.md)

<a id="bcalls"></a>
## Why use a BCALL?

The Z80 can address 64 KiB at a time. TI-OS and Flash applications occupy more than that, so different Flash pages can appear at the same CPU address. A BCALL lets an assembly program name a service by its selector while TI-OS handles the page change and, for a normal return, restores the caller’s page. The usual encoding is `RST $28` followed by a little-endian selector. For example, `EF 04 45` requests [PutC](calls/45.md#s4504). The bytes `04 45` identify the service. They do not give its physical location.

Sharing the calculator’s own routines also saves application space and keeps behavior familiar. [PutC](calls/45.md#s4504) advances the text cursor as it prints. [PutMap](calls/45.md#s4501) leaves it in place, which is convenient when repeatedly updating one character. Both rely on the existing font and screen state. Inside the ROM, code that already has the correct page mapped can call the implementation directly. Follow the ROM address in the [quick reference](quick-reference.md) to see those callers.

Some entries are steps in a larger operation. [DispatchParserToken](calls/4A.md#s4AFE) expects an expression already being evaluated. [The π/2 entry](calls/42.md#s4243) points to data. Having a selector alone tells you neither that it is safe to call nor that TI documented it for application use.

**Programming context** gives practical uses and interpretations of the observed behavior. TI’s original reason for publishing a particular selector is often unknown. **Provenance** identifies sources for the name. **ROM evidence** on research entries records the observations behind the description. Check the test inputs and exit conditions before relying on a particular branch.

<a id="real"></a>
## What is a real?

A **real** is TI’s Real data type. It holds one decimal floating-point number. A stored real occupies nine bytes. For example, 7 is `00 80 70 00 00 00 00 00 00`. The same number in a Z80 register could be the single byte `07`. A routine that expects a real needs the nine-byte representation.

| Offset | What it stores | Example for −234.5 |
|---|---|---|
| 0 | Sign in bit 7 and object type in bits 0–4. Real has type zero. | `80` |
| 1 | Power of ten with a bias of 128. Subtract $80 to decode it. | `82` means 2 |
| 2–8 | Fourteen decimal digits of the mantissa, two per byte, most significant first | `23 45 00 00 00 00 00` means 2.345 |

The example is −2.345 × 10². The calculator treats a zero leading mantissa digit as zero. A complex variable uses two consecutive nine-byte numbers, real part first, with type $0C. See [TI Developer Guide, table 2.9 and examples](https://archive.org/download/83psdk/sdk83pguide.pdf#page=32).

**OP1 through OP6** are TI’s operand registers in RAM. Each has 11 bytes, including two bytes beyond the nine-byte stored number. A nine-byte copy of a real and an eleven-byte copy of an entire OP register have different effects on the trailing bytes. The CPU registers A, BC, DE, HL, IX and IY are separate. OP1 may also hold a name or another object descriptor. The individual routine determines which interpretation applies.

<a id="memory"></a>
## What does releasing memory do?

The calculator tracks used and free RAM with addresses. Making bytes free means the OS may use them again. Their old contents may still be visible until overwritten. Which addresses change depends on the operation.

* **Floating Point Stack (FPS).** The word at $9824 points just past the last occupied byte. Removing one nine-byte entry from a stack ending at $A209 lowers the pointer to $A200. A pop copies the value out first. Deallocation can simply move the boundary. FPST names the top entry and FPS1 the one immediately below it. See [TI’s stack convention](https://archive.org/download/83psdk/sdk83pguide.pdf#page=67).
* **Variable data.** Removing a range from the middle of a packed data area can require moving later bytes and updating addresses. [$4A26](calls/4A.md#s4A26) shrinks a 2×3 real matrix to 2×2. Removing the last column deletes two numbers, making 18 bytes available. [$4F1E](calls/4F.md#s4F1E) instead shortens ten-byte incoming records to nine bytes each.
* **Editing.** The editor reserves a gap for new tokens. Closing the gap returns unused space while retaining the text. [ReleaseBuffer](calls/47.md#s4771) deletes the numeric edit buffer itself. In the test, its temporary equation is named `@`. Compare [TI’s ReleaseBuffer entry](https://archive.org/download/83psdk/83psysroutines.pdf#page=63).
* **Archive.** Moving a variable to Flash preserves its value and frees its former RAM data area. Moving it back allocates RAM again. Marking an archived record inactive and erasing a Flash sector are distinct operations. See [Q=7 in both locations](analysis.md#archive-q).

The **Symbol Table**, often called the **VAT** (Variable Allocation Table) in assembly documentation, records names, types and locations. A symbol lookup searches this table. An object’s name, its entry in the table and its data bytes can occupy three different addresses. The **Operator Stack** (OPS) holds parser state and operators. It is separate from the FPS and the Z80 hardware stack addressed by SP.

<a id="symbols"></a>
## What are ABC and ABB in CmpSyms?

They are two example names, each three characters long. [$4A4A](calls/4A.md#s4A4A) compares bytes supplied by the caller. It does not look up variables called ABC and ABB. In the test, HL points to the final C of `ABC`, DE to the final B of `ABB`, and B holds the length 3.

The calculator subtracts from right to left with borrow. B minus C borrows one. The next subtraction is B minus B minus one, then A minus A minus one. None gives zero, so register C ends at 0. For equality, compare C to the original length. See the [three comparisons](analysis.md#compare-names) and [TI’s CmpSyms entry](https://archive.org/download/83psdk/83psysroutines.pdf#page=354).

<a id="link"></a>
## What does a receive routine receive?

The link port has two signal lines. The calculators coordinate each bit by changing the lines and acknowledging each other. A byte, a packet and a variable are different units of work.

1. [RecAByteIO](calls/4F.md#s4F03) reads one byte. [ContinueGetByte](calls/4F.md#s4F00) starts after the first sample. A caller that has already read the lines passes that sample in A. See [the first-bit experiment](analysis.md#wire).
2. A four-byte packet header contains a device ID, a command and a two-byte length. [Get4Bytes](calls/4E.md#s4EF4) reads the header. [GetDataPacket](calls/4E.md#s4EEE) handles the data that follows. ACK acknowledges a packet. CTS means clear to send.
3. [ReceiveVar](calls/4F.md#s4F06) can create a named variable. The test sends a real with value 7, then checks its symbol table entry, stored number and replies on the cable. [$4F1E](calls/4F.md#s4F1E) converts elements already in memory. It does not itself read bytes from the cable.

**GrayLink** is the virtual cable endpoint used by the tests. It supplies bytes and records replies. The calculator still runs the ROM’s link routines.

<a id="hooks"></a>
## What is a hook?

An app registers a routine for the OS to call on an event, such as a keypress or the parsing of an expression. The hook pointer holds a little-endian address and a Flash page. A separate flag enables the hook. For the hooks tested here, the first byte is the $83 marker. The OS calls the code immediately after it. [Application traces](applications.md) show registration and later execution separately.

A **BCALL selector** is an index into a dispatch table. `15:4070` denotes Flash page $15 and CPU address $4070. A native CALL or jump can reach the same implementation without using its BCALL selector. In a register expression, `(HL)` means memory at the address held in HL. Z is the zero flag. Carry is a flag distinct from the eight-bit register C.
