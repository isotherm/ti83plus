# Milestone 1.75 · Native Home contract

For the current packed format and key bindings see [milestone 2.5](home.md).
The AppVar sizes and fixed hint counts below describe the earlier build.

Run `python3 research/home.py` and then `PLUS_OS=119 python3 research/home.py`
after building. The runner starts a disposable TilEm image with the signed
application. Only the two return-convention experiments replace six bytes
of the callback in the emulator for four instructions. They restore the
bytes immediately. Neither the OS nor the on-disk package changes.

On both 1.16 and 1.19 the first event after installation was 3, followed
by event 1 with B=0. While the editor is open, event 1 supplies a
translated key in B before insertion. With keys 123, returning Z and
B=$92 for the middle key produced 143, even with A=$93. Returning NZ
produced 13. Passing through produced 123. This gives a supported place
to consume a shortcut or dispatch ENTER without polling the keypad.

The two halves of the live native line are [editTop,editCursor) and
[editTail,editBtm) at $96F4 through $96FB. In 1/3 after Left the lengths
were two and one. editOpen at (IY+1).2 was set. The token for STO is $04,
A is $41 and Ans is $72. At event 2 the editor is closed and the gap
has ceased to be scratch. The program # must be looked up afresh.
In the store test the next editTop moved, and Ans times 3 returned 1.

The [submission experiment](../research/check-cas-home.py) also verified on
1.16 that returning NZ at event 2 skips the parser, preserves the old
Ans and still gives a display event. Suppressing event 0 hides Done.
This is appropriate for explicit formal operations. Ordinary ENTER
should retain native assignment, error, program and variable semantics.

MATH and graph context keys can be routed before event 1. Up and Down
do arrive here. The integration should use those keys for recall and
math actions, preserve native menus and keep the OS editor as the
source of truth. The Home hook cannot assume the Flash app owns
appBackUpScreen. Any temporary use needs a balanced save and restore.

## Native number ownership

At event 2 on both tested ROMs the freshly submitted program # can
already be looked up. Read Ans here, before TI replaces it. Use AnsName
and ChkFindSym. Single-letter real names need all three name bytes
initialized, including both trailing zeros. A stale byte from an AppVar
lookup made a perfectly valid A appear missing.

TI performs the store. Calling StoOther a second time inside the result
callback moved FPBase and FPS by nine bytes in the store experiment.
The cause was a dirty third name byte. The erroneous call could
create a *different* VAT record. The final implementation checks for
an existing RAM real, explicitly zeros the two trailing name bytes and
calls StoOther only if native rounding differs. It checks all nine
stored bytes again before attaching a hint. The direct-store test uses
`10^15+1−10^15→X`, disables the hook, then reads native X. Both ROMs
return 1 with no stack drift. Native Ans uses
StoAns after releasing the arithmetic frame. The RAM AppVar P6HOME holds
one Ans hint and four letter hints. Reuse requires a fresh VAT lookup
and matching native real, even after BASIC or other editors run.
A same-value rewrite is indistinguishable from an unchanged value.
Reinstallation discards the hints. No private variable overrides an
absent native name. Input expansion is bounded to 128 token bytes.

The milestone 1.75 journal cost 1,207 data bytes including its length word.
MemChk for 1/3 returned 23,094 bytes on the fixture. Its ES arithmetic
still reserved 81 bytes, while (1/3)+1 used 1,692. The optional journal
is skipped on insufficient memory, a name conflict or an archived copy.


The [integrated editor](home.md) adds a 41-byte F(X) slot. The final
MemChk reading is 23,053 bytes for 1/3. The open editor has 13 fewer
bytes above the gap due to the VAT record. The native calculator and
BASIC comparisons account for that difference in both stack pointers.
