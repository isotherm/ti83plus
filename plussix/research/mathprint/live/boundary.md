# Native Home boundary for PlusSix 4.9

This checkpoint exercises the P6MP research app on monochrome English 2.53MP in TilEm model 4. It uses the algebra bank from this worktree. The 4.9 Home behavior and journal at ca4f617 inform the integration proposal. The tests do not load the 4.9 app or exercise its editor and menu hooks together with P6MP.

## Same keys, three outcomes

![Stale symbolic answer, extra Done row and corrected Home display](boundary.png)

Enter 7, then X+1 with X absent. Select Classic in MODE, return to Home, select MathPrint and return to Home again. Enter Ans+1, then X. The hook stays installed. All three runs see event 3 at steps 19, 40 and 52 with MathPrint, Classic and MathPrint respectively. There is no submission between the two switches.

| Image, left to right | Ans+1 | Last line | Evidence |
|---|---|---|---|
| Ignore event 3 | X+2 | X | Old formal value survives the round trip |
| Skip clearing bit 5 of (IY+0) | 8 | X followed by Done | An extra type $15 call to $53C8 follows each type $02 write |
| Signed app unchanged | 8 | X | Exactly one writer per submission, types $00, $02, $00, $02 |

The [runner](test.py) disables four bytes at one named label per negative control in the disposable app image before boot. The OS and package on disk stay unchanged. [Assertions](boundary.py) inspect the live mode bit, event sequence, writer payloads, LCD hashes and the X lookup result. Run from the PlusSix directory with the [live build](README.md#reproduce).

## Dispatch and ownership

- Recheck the OS, full-screen context and live MathPrint bit. TI's Classic/MathPrint setting is separate from PlusSix's own mode. On this fixture bit 5 of (IY+$44) selects MathPrint. In 4.9 dispatch Classic to its existing path. P6MP delegates Classic to TI for the control. When Classic Home resumes, invalidate pending and previous MathPrint records even if the user never presses ENTER.
- In MathPrint let TI consume ordinary editing keys, cursor movement, templates and history. Do not run 4.9's flat gap editor inside a child field. On event 2 read the closed program # by VAT lookup, normalize whole tokens and preserve grouping. Reacquire pointers after operations that can move RAM.
- Return Z on native submission and display. Return NZ on submission only when a complete answer is ready. On event 0 consume the pending result once, preserve OP1, restore scratch and the FPS, then clear the Done flag only for handled output. A native store or program must retain TI's own display decisions. The current [writer](README.md#longer-results-and-recall) touches private history RAM and requires independent qualification for every ROM.
- The 4.9 CAS should accept a length-delimited expression, explicit command context, binding lookup and exact Ans by value. It must distinguish a native pass, a complete result and a recognized failure. Supply an exact reusable value, any valid native numeric projection, and structured output or losslessly encodable tokens with lengths. Keep formatting and OS calls outside the algebra engine. Commit the journal once per result. Use 4.9's nine-byte real fingerprints for numeric Ans and bindings. Preserve the native real for a purely formal answer. P6MP only synchronizes final integers and has one exact history slot.
- A native handoff invalidates this prototype's overlay before evaluation, including on a subsequent TI error. A rejected CAS operation preserves the old value. In production check external changes on return to Home and route indexed Ans, symbolic stores and explicit formal commands to 4.9's existing resolver. P6MP cannot detect every out-of-band write.

## Assignment and fallback controls

| Input or condition | Observed or required behavior |
|---|---|
| X+1, 2→X, Ans+1, X+3→X, X² | Formal X+1, then native 2, 3, 5, 25. The second store uses the previous X. The square independently reads the updated X. |
| 2→X, (X+1)², Ans−X² | Native 2, 9, 5. Ordinary bound X belongs to TI. Explicit formal commands require the shared CAS. |
| X+1 in MathPrint, X+1 in Classic, then Ans+1, X+3, √8 in MathPrint | X+1, 1, 2, 3, 2√2. ChkFindSym first reports X absent, then present after Classic evaluation. A zero binding is significant. |
| X+1, Ans→X, retry Ans+1 | ERR:INVALID on the unsupported symbolic store, then X+2. Passing the store to TI would write an unrelated numeric Ans. |
| Low RAM, 2→X, Ans+1 | TI stores 2 and returns 3. A formal X+1 without space for the CAS frame reports ERR:MEMORY. The low-memory scan is conservative and can still reject expressions containing a bound X. |

Ordinary numeric arithmetic, native assignments, programs and unsupported native functions without a symbolic dependency should pass through. Unsupported operations on symbolic Ans, recognized algebra failures and capacity errors must stop before numeric evaluation. If exact evaluation succeeds but native formatting cannot represent the result, 4.9 should use its own renderer. The prototype reports an error for recognized output overflow. Its byte scans are insufficient for production strings, multibyte tokens and arbitrary statements. Formal dependencies beyond Ans need token-aware classification before allowing native fallback.
