# Milestone 3.75 · Function entry on CAS Home

This page describes the 3.75 release. [Milestone 4](milestone-4.md)
replaced its character aliases and added a TI-BASIC parser hook.

Launch PlusSix once. At the Home prompt, press **MATH**, **Right** twice,
then **2**. The cursor follows `∫(`. Enter **X**, **x²**, **,**, **X**,
**)** and **ENTER**. Add `,0,3` before the closing parenthesis for a
definite integral. Press **2nd ENTER** to edit the previous entry or
**↑ ENTER** to recall the latest retained input.

![Entry before ENTER](images/call-entry.png)
![Antiderivative](images/call-integral.png)
![Definite integral](images/call-bounds.png)

Choose functions in the order you read them. Each menu selection inserts
one token, including the opening parenthesis. You can insert a function
in front of existing text. Move past the argument before closing the
call. DEL removes the entire function token. **2nd DEL** still selects
insert mode. **MATH 9** inserts TI's numerical fnInt. **GRAPH 9** in
the MATH tabs recalls a Y equation. See the [command guide](desk.md).

| Submitted line | TilEm result |
|---|---|
| `∫(X²,X,0,3)+5` | 14 |
| `d(sin(X²),X)` | 2X cos(X²) |
| `d(X²,X)+d(X,X)` | 2X+1 |
| `solve(X²−9=0,X)` | X=3,−3 |
| `factor(expand((X+1)²))` | (X+1)(X+1) |
| `factor()` or missing final parenthesis on the tested integral | Unevaluated |

## What the token hook permits

The [decoder sweep](../research/tokens.py) calls GetTokString ($4594)
for every BB suffix with a recording hook in TilEm. Both TI-83 Plus
1.16 and 1.19 reached the hook 256 times. T below is the suffix byte.

| Bytes | Hook registers on both ROMs |
|---|---|
| BB 00 through BB CE | DE = $03AA + 2T |
| BB CF through BB F5 | DE = $000C, BC = $03AA + 2T |
| BB F6 through BB FF | DE = $000C, BC = $0596 for all ten. The stock glyph is ? |

Thus BC distinguishes 39 suffixes in the middle range. The last ten
cannot be distinguished by that register pair. A question mark alone
does not establish that a code is free. The [hook notes](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9BC8)
also describe version differences. These measurements apply only to
the two ROMs tested, and only to the BB decoder.

PlusSix aliases **BB DB through BB F4** in CAS Home. Some are native
extended characters. A pasted character in this range, even in a string,
can be mistaken for a call. Switch to Classic for literal use. A CAS line
recalled through native ENTRY outside CAS Home may show its underlying
characters. Do not treat these aliases as portable BASIC syntax. If the
Token slot is busy the app leaves it alone and names may display incorrectly.

[The token hook](../src/contexts.asm) supplies spellings through the OS
RAM string buffer. It cannot define the meaning of a function for the
native parser. The Home submission hook reads the token stream in #
before evaluation. The [call evaluator](../src/calls.h) reduces the
innermost call and groups each intermediate result in parentheses. It
keeps the original line intact. Definitions and graph exports require
a complete top-level call. TI-BASIC and native Y equations continue to
use TI syntax. No global parser hook is installed.

## Ownership and storage

[The editor](../src/entry.inc) handles translated Home keys in the OS
gap. It uses TI cursor, delete and wrapped insertion services. TI still
runs the event loop, cursor blink, modifiers, initial automatic Ans and
context changes. The single-line field routine finsDisp produced an
ellipsis on long lines. InsDisp wraps. Recall puts the complete token
stream on the right of the gap and calls JCursorLast once. It reserves
128 bytes beyond the temporary LCD backup so recall can move the gap
without overwriting the backup.

The five-page image is 76,498 bytes before signing, up from 64,664.
This costs one extra 16 KiB Flash page. The new page holds submission
and call evaluation. The temporary reduction line fits inside the
existing borrowed 768-byte screen. No separate editor AppVar is needed.
For `∫(X²,X)`, the input is seven bytes, `BB E3 58 0D 2B 58 11`.
The retained pair occupies 17 bytes including the seven result bytes
and three record fields. See [RAM and persistence](home.md#ram-and-persistence).

The CAS limit is 128 bytes including each expanded intermediate, and
105 output glyphs. Only results convertible to math tokens enter indexed
history. Use native ENTRY for messages or solution lists. For storing
a reusable call result, evaluate it first and then enter `Ans→A`.
Flat input wraps. Short supported inputs and results receive mathematical
layout after ENTER. Long lines can retain the OS text layout. The bounded
integral layout handles unsigned integer limits. History can reflow older
entries and pan with the arrow keys. TI still controls native scrolling
and can restore plain text on context changes.

## Verification

Run `make verify` with the [local fixtures](../README.md). The signed
app passed on OS 1.16 and 1.19 in TilEm. [Entry tests](../tests/entry.py)
press actual keys, check stored bytes, exercise nested and sibling calls,
edit in the middle of a line, recall across a wrap and check the stacks.
The suite also covers 132 signed-page arithmetic cases per ROM, LCD
scrolling and restoration, graph equivalence, MODE and Classic, native
variables, TI-BASIC, low memory, archive recovery and other app fixtures.
Peer fixtures do not establish full interoperability with every hook.
The images above are scaled LCD captures. Physical hardware and other
OS releases remain unverified.
