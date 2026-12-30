# Milestone 3.5 · CAS Home and graph contexts

Open PlusSix once, then use the calculator normally. The first MODE,
Y= or GRAPH press still goes to TI. Once that screen has opened, press
the same key again for its CAS page. No timing window is involved.

![Second MODE page](images/cas-mode.png)
![Graph tools](images/cas-graph.png)

## Choosing a mode

On the second **MODE** page, use Up and Down to choose a row and Left
and Right to change its setting. ENTER saves and returns Home. CLEAR
discards changes and returns to the stock MODE screen. The numbers
underneath each option are also shortcuts.

| Key | Selection |
|---|---|
| 1 | CAS Home, including the MATH tabs, graph tools and history |
| 2 | Classic Home, including TI's stock MATH, Y= and GRAPH behavior |
| 3, 4, 5 | Auto, Exact, Approx respectively |

Classic leaves the hooks installed so the second MODE page remains
available. Disable in APPS removes them. Choosing an arithmetic mode
in APPS also returns to CAS Home. The mode byte in P6HIST uses bit 6
for Classic. No new persistent allocation is needed. A missing or
archived AppVar precludes saving to RAM. Switching to Classic marks
the former exact Ans inactive. Otherwise a symbolic result could hide
a later TI calculation. Explicit Ans(n) still addresses recorded CAS
history. Classic calculations do not enter this history.

## From a curve to an expression

In full-screen Function mode, type X² into Y1. Press Y= again, choose
Derivative, then press 1. Home should show the source and 2X. To compare
both curves, open GRAPH, wait for plotting to finish, then press GRAPH
again. Choose Plot deriv and press 1. After the Y2 OK message, press
GRAPH to draw both curves if Y2 was the first empty slot.

| Second Y= or GRAPH page | Effect after choosing 1–9 or 0 |
|---|---|
| 1 Edit in Home | Copy that Y equation to the TI edit line |
| 2 Derivative | Differentiate it on Home |
| 3 Zeros | Solve the polynomial equation on Home |
| 4 Plot deriv | Export the derivative into the first empty Y slot |

Up and Down move the selection and ENTER chooses it. CLEAR at either
prompt cancels. Y= preserves an in-progress equation. GRAPH cancellation
copies the live plot buffer back to the LCD. The graph tools share the
[existing polynomial limits](desk.md). Recall accepts digits, X, basic
arithmetic, negation, parentheses, powers and the square token. An
empty or unsupported equation can return to Home without a result.
No live linkage is kept between curves. WINDOW, ZOOM, TRACE, tables
and plotting continue to use native equations and TI's rendering.

## Moving through history

Press Up on Home. Up and Down move between pairs, and ENTER recalls
the selected tokens. Use TRACE to switch input and output directly.
Left and Right pan a wide selection by eight pixels, stopping at the
edge. On a short pair Right selects the result and Left the input.
Plus and minus move the list four scanlines at a time toward older
and newer entries. CLEAR restores the working screen. A context key
such as Y= can leave recall directly.

![Horizontal pan of a 30-digit result](images/cas-pan.png)
![Four-pixel vertical movement](images/cas-scroll.png)

This is a shared Home screen. TI still owns the flat editor, ENTRY,
numeric variables, native evaluation and automatic scrolling as input
wraps. PlusSix handles result layout, history navigation and explicit
CAS commands. In Classic, an empty line did not scroll into history.
Up on a 20-digit line moved the cursor from position 20 to 4, and
Down moved it back to 20. These observations explain why trapping Up
alone cannot fix automatic scrolling.

Normal results avoid every eighth scanline skipped by SCREENUP. After
QUIT the app checks visible token pairs against the OS text shadow
before repainting powers, roots and integrals. It stops at a mismatch.
Long wrapped answers, mixed native output and partial pairs can still
come back as TI text. The pixel view draws from tokens and can use all
scanlines. It lays out the input as a formula, so command decorations
such as the integral sign on Home can differ in the scrolled view.

## Implementation and RAM

[Graph3 and Symbolic traces](../../bcall-reference/applications.md)
show different integration strategies. Graph3 registers Y=, WINDOW,
GRAPH and application-change handlers. Symbolic registers raw-key,
token and parser handlers. A [token hook](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9BC8)
changes how a token appears. Giving it evaluation semantics also needs
a [parser hook](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9BAC).
PlusSix keeps native tokens in the edit buffer and dispatches commands
only from Home. BASIC programs keep their ordinary parser and fnInt.

The [context handler](../src/contexts.asm) adds one optional
[GetCSC hook](https://wikiti.brandonw.net/index.php?title=83Plus:Hooks:9B88)
at bank 2, address $7100. Its post-scan event receives physical keys.
The pre-scan event can replay one **translated** key when leaving
history. Sending a physical Y= scan there opened VARS in TilEm.
The fourth descriptor byte also carries a graph action and Y number
across QUIT. The Home callback copies native tokens with the OS editor
open and returns ENTER only for immediate commands. The bank address
is relative to the installed first page. Disable checks ownership.

If GetCSC is occupied, the extra pages and key replay are unavailable.
The normal app settings, history and Home MATH commands remain usable
when their own slots are free. The app does not chain arbitrary hooks.

| Storage | Observations and policy |
|---|---|
| saveSScreen $86EC | Blank in the simple transitions sampled. The OS owns it. No assumption of lasting free space. |
| plotSScreen $9340 | Matched all 768 bytes of the settled X² plot and survived QUIT. Kept intact for GRAPH. |
| appBackUpScreen $9872 | Temporarily holds the bank switch and Home workspace. Save and restore all 768 bytes around the editor callback. |
| Open edit gap ≥1,024 bytes | Space for the backup or the Y= cancellation snapshot, in separate contexts. |
| Gap ≥1,792 bytes | Also retain an exact LCD snapshot for Home cancellation. |
| Gap ≥2,560 bytes | Add a 768-byte pixel frame after that snapshot. Preserve the last 96 bytes for the working line. |

[The renderer](../src/viewport.h) reads the native small glyph record
with Load_SFont and clips its bits at both edges. It uses signed pixel
coordinates for the complete formula. No bitmap is kept per entry.
Below the pixel threshold, recall uses the earlier band layout. Below
1,792 bytes cancellation reconstructs the text shadow. A very small
gap can prevent recall. The unsigned app grew from 64,662 to 64,664
bytes because the added code used padding inside existing Flash pages.
The Home bank grew from 11,936 to 16,117 bytes. The new assembly in
the polynomial bank occupies 976 bytes. All four pages remain required.

## Verification

`make verify` passed in TilEm on TI-83 Plus OS 1.16 and 1.19.
Run `make verify` with the [local fixtures](../README.md). The
[context tests](../tests/contexts.py) boot the signed app and drive
physical keys. They compare all LCD bytes on cancel and QUIT, compare
88 overlapping pixels per row after a horizontal step and 52 scanlines
after a vertical step, and inspect graph memory and native Y records
through the editor. They also exercise a foreign GetCSC pass-through
handler installed in otherwise unused emulator page padding. The
runner waits up to 20,000 additional clocks for HALT to avoid sampling
SP midway through a keypad scan. It checks the actual stack pointer.

The [compatibility tests](../tests/compat.py) separately launch Graph3,
Symbolic and Omnicalc, test BASIC, exhaust memory with native lists and
exercise archive/reset recovery. Manually placing a second app image
below PlusSix in this debugger ROM led to defragmentation instead of
a usable two-app session. Simultaneous operation with either Graph3
or Symbolic remains unverified. No physical calculator was tested.
