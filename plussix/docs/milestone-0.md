# PlusSix · Milestone 0 archive

These results and instructions describe commit `3c879af`. For the current application, see the [README](../README.md).

Milestone 0 is a one-page Z80 Flash app. It displays the literal
`1÷3` as a stacked fraction on the native full-screen Home display.
TI-OS still computes a 14-digit decimal real. This release changes
presentation only. It does not implement rational arithmetic.

![Native Home after entering 1 divided by 3, captured from TilEm](images/home.png)

## Try it

1. Build or transfer `build/PlusSix.8xk`. Select **APPS → PlusSix**.
2. Check for **PlusSix enabled**. Press ENTER or CLEAR to return to Home.
3. Press **1 ÷ 3 ENTER**. The cursor should appear below the denominator.
4. Try **2nd (−) × 3 ENTER**. TI-OS displays 1. Try **2nd ENTER**
   to recall an entry, or store Ans to X and use X normally.
5. Launch PlusSix again to disable it. Disable before removing or
   replacing the application. Launching it once more enables it again.

**Home hook busy** means the slot already has another owner. PlusSix
leaves it alone. There is no hook chaining. Horizontal split mode uses
the ordinary decimal display. The hook deliberately leaves equivalent
inputs such as `2/6`, `(1/3)` and `1/3+0` alone.

## Build and test

Run from this directory with Make, Pasmo 0.5.3 and RabbitSign 2.1.
The standard TI-83 Plus 0104 shareware signing support is needed.
Debian's RabbitSign omits it. If needed, pass
`make KEY=/path/to/0104.key` using the shareware file distributed with
[upstream RabbitSign](https://www.ticalc.org/archives/files/fileinfo/383/38392.html).
Local tools under `build/usr/bin` and the extracted upstream package
under `build/rabbitsign-2.1` are also recognized.

```sh
make
make -B test
```

The first command produces the release. The second rebuilds, verifies
signatures, and runs the suite with Python 3 and a C compiler. It needs
the [reference cache](../../bcall-reference/reproduce.md) through the
TilEm build step, specifically `ti83plus.rom` and
`tilem-2.0/emu/libtilemcore.a` with its headers. It does not require
Ghidra or any other installed calculator app. The recorder reuses the
reference's TilEm shims. Logs and the raw LCD capture `home.pbm` are
in `build/`. The PNG above is the scanout enlarged fivefold.

**Keep Probe.8xk in the emulator.** This separate instrumented build
has the same internal name as PlusSix and deliberately requests a large
temporary object without a free-memory check on a clean test image.

## What the OS actually does

These observations are specific to TI-83 Plus OS 1.16, boot 1.00,
in TilEm 2.0. See the [hook traces](../../bcall-reference/applications.md)
and the earlier [cancellation experiment](../research/check-cas-home.py).

- The 408-byte unsigned image includes its header. The installed app
  occupies one 16 KiB page. In this fixture the entry is `15:406F`.
  The installer reads the mapped page from port 6 and registers the
  marker at `$410B` with [EnableHomescreenHook](../../bcall-reference/calls/4F.md#s4FAB).
  The OS enters one byte later. Disable checks the active bit and
  both address and page. The OS can leave a stale pointer when disabled.
- A normal ENTER gave Home events 1 (key), 2 (submit), 0 (display).
  Returning NZ on submission would cancel evaluation and leave the
  previous Ans. PlusSix always passes submission through. Only the display
  callback for a verified match returns NZ to suppress the decimal.
- On display, OP1 was `00 7F 33 33 33 33 33 33 33`. A value check alone
  also matches 2/6. Conversely, [GetLastEntryPtr](../../bcall-reference/calls/42.md#s42A9)
  still saw the **previous** entry. In a prototype this put the fraction
  on the following answer. Instead, PlusSix saves four OP1 bytes on the CPU
  stack, looks up the OS temporary program `#` (type 05, name 23) with
  [ChkFindSym](../../bcall-reference/calls/42.md#s42F1), then restores OP1.
  It checks carry, the RAM page indicator and all five bytes
  `03 00 31 83 33` at the returned address. This address moved from
  `$9DB5` to `$9DB3` in a recall test. Never cache it.
- PutS read unrelated bytes when given a pointer into the banked app
  page. The status screen fetches one character at a time in app code.
  PutC and NewLine maintain Home's text shadow and LCD together. A final
  NewLine is essential or the next input can overwrite the denominator.
  The bar is the native minus glyph. Three text rows trade space for
  correct native scrolling and restoration.
- No application heap, AppVar, private Ans, alternate variable table or
  fixed scratch region is used. The release borrows registers, CPU
  stack space and four restored OP1 bytes. The app is hand-written
  assembly. Ghidra's Z80 disassembly and C-like output alone cannot
  identify the original ROM implementation language.

## Temporary storage experiment

[Probe](../tests/probe.inc) calls [CreateTempString](../../bcall-reference/calls/43.md#s4324)
with HL = 6144 inside the same display callback. On each of 16 passes
the OS returned a two-byte length at `$9DF8`. The payload occupied
`$9DFA–$B5F9`. Both FP base and FPS advanced to `$B5FA`. The test
filled and verified every payload byte. At the next display the
allocation started at the same address. The call clobbered OP1, which
an explicit register-area comparison caught. Saving and restoring the
real fixed the failure. The subsequent native Ans calculation worked.

This establishes **temporary capacity on an empty calculator**. It
does not establish a reserved pool, availability with user data, or
survival across OS operations. An editor-open snapshot showed FP base
and FPS at `$FCF2`, very different from callback entry. Future arithmetic
should measure free space at point of use, budget for OS stacks, cap
requests, and test low-memory unwinding before relying on this path.
A fixed six-byte record is possible inside such an object, but the
number of records must depend on what the OS can currently provide.

## Verification and limits

The suite passed 33 fresh emulator sessions with 570 keypad or idle
snapshots. It validates the signed container and Intel HEX records,
maps the decoded page into a fresh in-memory copy of the pinned ROM,
boots the calculator and selects the app through APPS.

- Check all 144 LCD bits in the three fraction cells, the independent
  Home text buffer, cursor placement, callback order and OP1 restoration.
- Repeat ENTER 32 times across scrolling boundaries. Check the CPU
  stack at the same callback instruction each time, since an idle
  sample may catch an interrupt. Check FP pointers and ENTRY recall.
- Compare Ans, assignment to X, arithmetic, equivalent expressions,
  lists, and horizontal split behavior with hook-disabled runs. Compare
  divide-by-zero and syntax error LCDs, quit the error and retry.
- Visit MODE, Y= and GRAPH, turn off and wake with ON, and disable and
  re-enable PlusSix. Two synthetic busy-slot tests change the page or
  address at app entry and verify that the existing slot is preserved.

The harness checks an already installed page. It does not exercise
link installation, hardware, other OS releases, relocation, or live
coexistence with third-party hook owners. A two-app image experiment
did not expose both apps in APPS, so the contention checks use synthetic
descriptors. The release has no dependency on Omnicalc or Symbolic.
