# PlusSix on native Home

Install the hook once with **APPS → PlusSix → ENTER**. The two vertical
arrows on full-screen Home open different views of the current work.

| Keys | What happens |
|---|---|
| `1/3 ENTER`, then `Ans+1 ENTER` | The first answer is stacked. The next is 4/3. |
| `1/3 → A ENTER`, then `A+1 ENTER` | TI owns A. PlusSix can reuse its fraction while the native value matches. |
| **↓** | Open the current line, including tokens after the cursor. You can start on an empty line too. |
| **← → DEL** | Move or edit the small-font copy. Use ordinary digit and operation keys to insert. |
| **↓** again | Send the edited expression back to the native line without evaluating. |
| **ENTER** | Submit through TI-OS. A stored X has its usual numerical meaning. |
| **CLEAR** | Dismiss the view and keep the original line. Inside a menu, return to the editor. |
| **MODE** in the editor | Cycle Auto, Exact and Approx. The change takes effect immediately. |
| **↑** on Home | Browse the last six retained expressions and results. Up goes older and Down newer. |
| **←** or **→** in history | Select input or result. ENTER copies the selection into the native line for editing. TRACE scrolls long output. |

![A quotient being edited](images/preview-home.png)
![Result selected for recall](images/history-home.png)

## Formal work

Enter `X²−9` at Home, then press **↓ MATH 2**. The selected command
uses a formal X without changing the stored X. The answer appears on
the native screen. To differentiate the same input, press **↑ ENTER**
to recall it and **↓ VARS 1**. Use **↓ Y=** for graph commands and
**↓ ZOOM** for advanced operations. The [command guide](desk.md)
lists the supported forms.

![Factorization on the native prompt](images/factor-home.png)

A numeric command result that is an integer or simple fraction updates
native Ans. Try `X²,0,2`, **↓ VARS 3**, then `Ans+1`. The definite
integral gives 8/3 and the next result is 11/3. A polynomial, equation,
matrix display or unevaluated operation preserves the previous Ans.
Use result recall for expressions. Text such as a list of solutions,
a graph confirmation or an integration constant cannot always be
converted into editable TI tokens. The browser reports Cannot insert
and still offers the input. Recalled output is an expression. A
subsequent ordinary ENTER evaluates any letters numerically.

## Scope and persistence

* The native editor, scrolling transcript, ENTRY, program execution,
  graph and mode screens are still TI-OS. Home uses the large font.
  The editor and history use the small OS font, raised literal powers,
  radicals and stacked fractions. The live preview stacks a simple
  quotient, keeping ambiguous sums linear. Nested typesetting is limited.
* The small editor accepts up to 40 supported single-byte tokens.
  The history ring retains inputs up to 40 bytes and results up to 64
  characters. Longer calculations still have the usual native ENTRY.
  A result must convert to at most 40 supported tokens for insertion.
  Native fallback history covers supported real expressions, with the
  displayed decimal precision. Programs and arbitrary token streams
  cannot be replayed from this view.
* The versioned **P6HOME** AppVar contains the ring, mode, one F(X)
  definition, numeric hints and transient state. It takes 1,246 payload
  bytes plus the size word and VAT entry. It is created on hook install.
  An archived, incompatible or missing journal disables the views and
  hints. Ordinary exact arithmetic can still operate. Restore RAM space
  and disable and re-enable the hook to retry creation.
* For a backup, use **2nd → MEM → Mem Mgmt/Del → AppVars**, select
  P6HOME and press ENTER. An asterisk indicates an archived copy.
  Unarchive it before using it. After a RAM clear unarchive first,
  then relaunch PlusSix. History, mode and F(X) survive this round trip.
  The numerical hints are invalidated on installation. An unarchived
  journal is lost on RAM clear.
* If another app owns the Home slot, PlusSix leaves it alone. Only the
  busy screen offers **5** for the previous standalone editor. That
  fallback has its own PLUS6H book and leaves native Ans unchanged.
  There is no automatic migration between books.

## Implementation and TilEm checks

The [hook probes](home-probes.md) identified event 1 before editing,
event 2 after closing the editor and event 0 for display. For the two
arrow keys the hook checks editOpen, full-screen mode and a gap of at
least 1,024 bytes. It saves 768 bytes of appBackUpScreen at the top of
the open gap, runs the bank switch and editor in appBackUpScreen,
then restores the saved bytes before returning. The runner compares all
768 bytes after each overlay and submission. The line is copied from
both sides of the gap. fDel and finsDisp replace the line only after
confirmation. Clearing bit 5 at IY+12 after insertion prevents a
spurious auto-Ans on the next operator. The cancellation test compares
the complete LCD and text shadow with the pre-menu screen.

A selected operation changes the key to ENTER. At event 2 the hook
consumes this one submission, with a 774-byte FPS reservation for the
backup. It computes after the editor closes, when normal allocation is
available. Algebra uses 270 further bytes. Scalar conversion may use
1,692 instead. All reservations leave a safety margin. The backup is
found relative to the current FPS because exporting Y can move RAM.
Event 0 displays the result and suppresses Done. The normal ENTER path
never borrows the backup screen.

The [Home workflows](../tests/home.py) drive the signed package with
key presses. They cover editing in the middle of a line, recall of
both sides, ring wrap, cancel, variables written before installation or
by TI-BASIC, definitions, menus, fraction
reuse, native decimal recall and a pixel comparison with a manually
entered graph. [Compatibility tests](../tests/compat.py) exercise
archive recovery, including reset in the middle of editing. These are
emulator tests. Physical key timing, link installation and power loss
during a Flash write remain untested.

## Release measurements

The unsigned image occupies 44,396 bytes, padded between banks. The
signed package needs three 16 KiB Flash pages. The Home bank includes
13,484 bytes of compiled arithmetic and journal code. The editor bank
uses 7,851 bytes and the symbolic bank uses 11,628 bytes. The previous
two-page build had only 511 bytes of physical space after its combined
editor and algebra code, including space needed for signing.

On both tested OS images, 1/3 reserved 81 FPS bytes and used 36,812
TilEm clocks inside the arithmetic kernel. The forced general path
reserved 1,692 and used 217,611 clocks. These exclude the OS parser,
history, redraw and key handling. MemChk reported 23,053 bytes on
first use. The AppVar's total RAM charge was 1,261 bytes including
the VAT entry. The same journal is reused across submissions.

With two 999-element lists and L3 varied by keypad, the following
MemChk readings were identical on OS 1.16 and 1.19.

| L3 length | 2/3+1/7 | 1/3 |
|---:|---|---|
| 291 | 2,448 free, exact | 2,452 free, exact |
| 426 | 1,233 free, decimal | 1,237 free, exact |
| 496 | 603 free, decimal | 607 free, exact |
| 501 | 558 free, decimal | 562 free, decimal |
| 526 | 333 free, decimal | 337 free, decimal |

At L3 length 426 the editor opened, but a derivative needed more
space. It displayed No RAM, returned to Home and successfully stacked
1/3 afterward. An unsupported command displays Unevaluated. Neither
condition should silently evaluate a formal X at its stored value.
