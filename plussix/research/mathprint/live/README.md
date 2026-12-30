# P6MP live MathPrint prototype

**The calculator now does the whole calculation.** In one TilEm TI-84 Plus session, enter an expression in native MathPrint, press ENTER, see a PlusSix result in TI's history, then use Ans or select the previous result with Up and ENTER. No host conversion, result injection, custom drawing or calculator restart occurs between those steps.

![Native input, native result and the following Ans expression in three live sessions](sessions.png)

Each row is a separate cold boot. From left to right the columns show editing, the first answer and the next calculation. The top row expands (X+√2)² and subtracts X². The middle row enters (X+1)/(2+1) through the fraction template, then presses multiplication and 3. TI inserts Ans automatically. The bottom row expands (X+1)², then subtracts 1.

This is an experimental two-page Flash app named **P6MP**, built separately from PlusSix. The first page contains the [Home hook](app.asm). The second compiles the [PlusSix algebra engine](../../../src/surds.c) with a [small input and output adapter](adapter.c). It does not install the standard editor, menu hooks or other PlusSix features. Only the monochrome English 2.53MP fixture has been tested. Use a disposable emulator.

See the [PlusSix 4.9 Home boundary](boundary.md) for mode transitions, assignment controls and the proposed shared CAS interface.

## Control flow on ENTER

1. The hook passes key events to TI. MathPrint handles cursor movement, templates and history recall. The app checks the 2.53MP version string on launch and uses the MathPrint test at bit 5 of (IY+$44), as at 00:2090. Reopening P6MP releases its own hook. It declines to replace another Home hook.
2. On event 2, read the temporary program named # through ChkFindSym. The editor has closed. A stacked fraction arrives as grouped token runs separated by EF 2E. Map that pair to division, and bind Ans as an algebraic value. Use formal X only when ChkFindSym cannot find X. Delegate ordinary expressions with a bound X to TI. Ordinary arithmetic such as 2+3 stays native.
3. Reserve 2,466 bytes on the floating-point stack after checking for another 1,024 bytes free. Save the 768 bytes of appBackUpScreen, run the second page through a RAM trampoline, restore the screen buffer and release the frame. The evaluator receives 1,692 work bytes. No app pointer into movable memory survives a relocation.
4. A completed CAS result makes event 2 return NZ. At 38:7B4B this skips the native evaluator and still reaches event 0. A native fallback returns Z. Recognized expressions outside the algebra or display bounds go to ERR:INVALID. This avoids silently showing the value at a numeric X for a failed expansion.
5. At event 0, promote the pending expression, synchronize an integer if possible, restore the saved OP1 and submit the native display bytes through [BCALL $53C8](../results.md). TI performs layout, drawing and history insertion. Clearing bit 5 of (IY+0) suppresses the extra Done result.

For example, in the start replay at step 27, # contained `07 00 10 58 70 31 11 F0 32`. The CPU entered the second app page at $4000 with HL=$A276. At $53C8, A=$02, BC=8 and the result was `58 F0 32 70 32 58 70 31`. Step 33 supplied `03 00 72 71 31` and the prior eight-byte answer. It produced `58 F0 32 70 32 58`. The event 2 and event 0 stack pointers matched within each submission. The two submissions used different work addresses.

## Longer results and recall

**28 bytes was a limit in the first live adapter.** The [earlier probe](../results.md) used the short scalar path. At 37:6F8B the OS saves 30 bytes from $848E. Increasing the copy count there would write into adjacent OS scratch. The live app now uses a separate path in the same $53C8 writer on English 2.53MP.

- With A=$02, 37:6FA2 skips the short copy. At 6FEE the writer loads BC from $82B3 and skips conversion at 6FF3. In MathPrint mode 7013 selects $9891. At 701E it copies the native bytes into $86F7. Both calls through 7164 see the complete length-prefixed stream, including EF 2E fractions. The hook borrows 144 bytes on the floating-point stack to preserve this part of appBackUpScreen and saves the old length word separately.
- Type $02 alone displays and scrolls. Up selected the answer, but ENTER left the editor empty. Pressing minus then produced an automatic Ans, which could make a recall test pass by accident.
- At 37:7297–72A5 the OS inserts the newest record at RAM page $83 offset $177E (mapped at $577E). The hook checks the type and original length, then compares the 11-byte header and every payload byte with $86EC onward using the OS bank copy at 00:1881. Only on a match does it change the single history type byte at $5785 to $18, the earlier probe’s editable result type. A mismatch skips the edit. This direct write to private history RAM is the most version-sensitive part of the prototype.

![Left edge of the answer, recalled right edge and repeated Ans subtraction](long.png)

In one session, (X+5)⁶/29989 + √2/29989 produced **105 native bytes**. Up and ENTER exposed the last terms. TI returned 133 bytes including extra parentheses, which normalized to 125 bytes. ENTER reproduced the same 105 bytes. Ans−Ans then returned zero. In a separate session adding √3/29989 exceeded the formatter budget. ERR:INVALID left the previous answer intact. The shorter (X+1)⁶ test verifies a 31-byte answer followed by a 35-byte edited submission ending in −X⁶. These are measured cases. The ROM’s maximum expression size remains unknown.

## Symbolic Ans policy

**Keep exact Ans at the Home expression level.** Native recall and numeric Ans serve different purposes. Storing a string as TI Ans would change how ordinary numeric programs and operators see it.

The 268-byte RAM AppVar P6MPLNG contains a four-byte P6M2 signature and two 132-byte records. Each has a length, up to 128 native token bytes, a scalar tag and an optional two-byte magnitude. A pending length of FF signals an invalid expression and FE signals insufficient workspace. The hook validates the variable's size and signature and rechecks its address after StoAns. Activating the prototype clears the two lengths. Disabling leaves the AppVar allocated.

- For a successful symbolic, radical or rational answer, remember the exact tokens. Parse the previous answer once into the existing Work.arg slot. Each Ans pushes a copy of that algebraic value using the parser’s substitution mechanism. The adapter reserves Z internally and rejects literal Z. This preserves precedence without growing the input line for each reference. The visible input and native history continue to say Ans.
- For an integer, also convert its magnitude and sign to a real and call StoAns. In tests, √8 followed by Ans² produced 8. After releasing the hook, native Ans+1 gave 9. A negative result of −2 likewise gave −1.
- A successful native numeric line supersedes the exact answer. The current prototype invalidates the old record at native submission, even if TI subsequently fails. A rejected CAS chain keeps the previous answer for retry.
- Other applications, programs and Classic mode see native Ans. After 7 followed by X+1 and disabling P6MP, Ans+1 returned 8. No fake numeric value was assigned for X+1. Returning to Classic Home clears both records on event 3, even without a submission. A Classic submission also clears the overlay. Reopening the app to activate it starts a new exact session.

This policy is specific to Home. It cannot detect every external edit to native Ans. A release should invalidate or verify the overlay on context changes, validate the full token stream and handle native assignments and program entry explicitly. Recalling an input containing Ans uses the current answer. To recover a particular old expression, recall its result instead.

## Reproduce

Use the local [MathPrint fixtures](../README.md#replay), SDCC with Z80 libraries, Pasmo and RabbitSign with the development key used in this checkout. Run from the PlusSix directory.

```sh
make -f research/mathprint/live/Makefile test
```

The build writes build/mp/P6MP.8xk and verifies its signature. The [test runner](test.py) decodes both signed pages into free Flash in a fresh model 4 fixture and drives the keypad. It launches the second APPS item, accepts the activation message, and clears Home. Two negative controls disable one instruction sequence each in a disposable image before boot. There are no runtime code patches. This placement does not test transfer, installation or recovery on hardware. Generated traces and numbered PBM captures are under build/mp/live-*/.

The 21 core cold sessions cover templates, radicals, fraction normalization, explicit and automatic Ans, repeated references, grouping, assigned X, edited history recall, signed integer synchronization, native takeover, disabling the hook, Classic, wide output, rejected chains, oversized output and RAM pressure. Checks include display bytes, normalized streams, selected LCD fingerprints, stack balance and a checksum of the borrowed screen area. Seven additional [boundary sessions](boundary.py) include two deliberately modified negative controls. The RAM test allocates lists of 999, 999 and 300 elements. X+1 reports ERR:MEMORY, then 2+3 still returns 5.

## Limits

Only formal X, integer literals, basic operators, bounded powers and supported square roots are in the exact subset. The engine inherits degree, coefficient, term and stack limits. The adapter accepts 128 bytes after normalizing EF 2E to division. The [shared formatter](../../../src/checked.h) caps output at 105 bytes before conversion, and the adapter reserves 128 bytes after conversion. Each fraction adds one byte and each radical opener saves one. A wide result can still exceed the input budget on recall if TI adds enough grouping. Variable denominators and sin(Ans) on a symbolic answer are rejected. Unrecognized lines can fall through to TI, including functions using an assigned X. The fallback scan for Ans and the low-memory scan are byte-based. They can mistake a byte in another token or string for an operator.

The app uses private 2.53MP behavior. No other OS version, physical calculator, concurrent hook, archive cycle or interrupted operation has been qualified. If using the prototype in an emulator, disable it by launching it again before removing the app.
