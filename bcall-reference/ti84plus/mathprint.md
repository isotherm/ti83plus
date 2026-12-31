# Monochrome TI-84 Plus · MathPrint on OS 2.53MP

[2.53MP overview](README.md) · [Quick reference](quick.md) · [Physical ROM index](rom.md)

These are observations of the stock OS running in TilEm model 4. The names describe measured roles. The examples assume that TI-OS has already initialized the relevant editor or Home context.

## Entering a power with $5350

[$5350 MathPrintEditorKey](added.md#os5350) is the structured editor’s key handler at physical $34:43C4. It receives a **processed key code in A**. The keypad scan code used by the host test harness is a different number.

| Key | A at entry | Word at $8DC2 | Saved at $8529 after two instructions |
|---|---|---|---|
| 2 | $90 | $9DCD | $9DCD |
| ^ | $84 | $9DCD | $9DCD |
| 3 | $91 | $9DFD | $9DFD |
| Right | $01 | $9DFD | $9DFD |

The first two instructions load HL from $8DC2 and store it at $8529. The address changes as the user enters the exponent. A program moving the cursor through a flat token string would miss that change of field. Keys 1–4 in the processed key table are the arrow keys. For example, the handler branches to $4181 on Right and $4293 on Left. An isolated test with $8DB5 = $10 and input $8A or $C6 saved the pointer and returned A = 0. This early return does not exercise normal editing.

## Showing text beyond the edge

The wide run entered a fraction and kept typing into the same child field until it scrolled. [$538F](added.md#os538F) sets the viewport. The four bytes $8DFA–8DFD describe its left edge, top edge and horizontal and vertical extents. For the captured arrows they were 0, 0, 95 and 62.

| Entry | Route seen in the wide run | HL at the shared tail | penCol, penRow |
|---|---|---|---|
| [$53BC DrawLeftScrollArrow](added.md#os53BC) | Direct conditional CALL at $34:60F3 to $34:612D | $61B4 | 0, 3 |
| [$53B9 DrawRightScrollArrow](added.md#os53B9) | RST $28 dispatcher return at $00:2AB0 to $34:618B | $61BC | 91, 3 |
| [$543D DrawEightByteGlyph](added.md#os543D) | Both paths fall through from $34:6168 to $34:616A | One of the two pointers above | Already set |

The left path uses the left edge directly. The right path computes 0 + 95 − 4 = 91 and jumps into the left path at $6136. The row calculation uses half the selected height, plus the top row, minus three. The caller at $60F3 checks the word at $8E02 before drawing the left marker. The right marker also has a direct conditional call at $60F9.

Both paths reach $543D with A = 8. The eight-byte records are `04 00 02 06 0E 06 02 00` and `04 00 04 06 07 06 04 00`. The initial 4 describes the width. The remaining seven rows point in opposite directions. $543D calls $34:62AE, copies eight bytes from HL to ioPrompt at $865F, and uses the fixed-page veneer at $00:3CCA to reach $01:621D. An isolated, distinct eight-byte pattern survived this copy. The following byte stayed unchanged. On return, bit 7 at IY+$32 and bit 0 at IY−1 were clear. Calling the tail alone omits the pen and drawing setup performed above it.

## Home results and the two token representations

[$53C8 WriteHomeResult](added.md#os53C8) at $37:6F36 handles more than one result type. In the stock test the fraction 123/4 took this route on ENTER.

| Point | Registers or memory | Interpretation |
|---|---|---|
| $37:6F36 | A = $18, HL = $848E (OP3), BC = 5 | The source was `31 32 33 F6 34 00`. The zero terminator is outside the count. |
| $37:7164 | HL = $86F5, bytes `06 00 31 32 33 EF 2E 34` | $F6 has expanded to $EF $2E. The little-endian length counts the six token bytes following it. |
| [$537D OpenMathPrintExpression](added.md#os537D) at $34:4DD7 | HL = $FFFF, OP1 begins `18 FF FF F5 86` | OP1+1 holds $FFFF. The word at OP1+3 points to the length word, not the first digit. |
| [$5380 CloseMathPrintExpression](added.md#os5380) at $34:4E03 | Calls $4935 and clears bit 0 at IY+$2D | A separate probe restored four bytes to $965D and 21 bytes to $8DAF from the saved editor state. |

The stock run reached $537D more than once for a single result. Do not assume one render pass per ENTER. $537D itself calls $5380 on a carry exit. The Classic run visited $53C8 twice without reaching $537D. A result writer visit alone does not imply a structured rendering pass.

**Independent application evidence.** The separate MathPrint study’s disposable Home event 0 callback supplied symbolic results at OP3 with A = $18 and BC excluding the terminator. Its author reports successful display and Up/ENTER recall. The callback also managed the surrounding Home flags. The stock traces here verify the fraction handoff independently. They do not reproduce the custom application or establish a public TI API for arbitrary results.

## How to read the visits

[run.sh](run.sh) specifies the keypad sequences in hexadecimal. MathPrint and Classic use the same arithmetic keys after mode selection. The wide run repeatedly extends one fraction field and then navigates the line. Each run includes setup and navigation. Visits are counted before execution by physical page and PC, including the same code reached internally.

| Destination | MathPrint | Classic | Wide |
|---|---:|---:|---:|
| $5350 | 19 | 0 | 30 |
| $537D | 7 | 0 | 1 |
| $5380 | 7 | 0 | 1 |
| $53B9 | 0 | 0 | 1 |
| $53BC | 0 | 0 | 5 |
| $53C8 | 3 | 2 | 0 |
| $543D | 0 | 0 | 6 |

The [trace code](trace.c) records the preceding instruction as well as the destination. $00:2AB0 is the BCALL dispatcher’s final RET, $00:2B59 returns from the internal paged-call dispatcher, and $00:2B61 resumes the caller after restoring its page. A return to the start of an entry can therefore appear in the counts even if no selector was issued there.
