# PlusSix 4.9 at the TI-84 Plus linear Home boundary

**Keep the existing PlusSix viewport on 2.43 if the goal is 83+ parity. On English 2.53MP Classic, give TI the editor and visible history.** In Classic the smallest working change in these tests was to bypass the scan hook's prompt pin, pass Home keys, keep submission for CAS, then use TI's result writer only for a pending CAS reply. Native arithmetic needs an explicit handoff of bare Ans. The same Home callback can yield to MathPrint without reinstalling.

These are TilEm observations from the signed six-page app at ca4f617. The controls change the app only in disposable model 4 images. No OS, signed package or production source is modified. [study.py](study.py) drives real keys. [gate.asm](gate.asm) runs on the emulated Z80 and converts live 4.9 answers. There is no host-supplied answer.

## Three separate causes

![Classic controls, signed app through native handoff](boundary.png)

Each row shows 2+3, Up, ENTER and a subsequent 1 ÷ 3. From the top down:

1. **Signed 4.9.** TI prints Done above the app's answer. Up selects the PlusSix input.
2. **Clear Done only.** Returning NZ with bit 5 of (IY+0) cleared prevents the second write. Up still recalls 2+3.
3. **Use TI's writer for every handled answer.** Up recalls 5. PlusSix's 1/3 is now a selectable linear expression.
4. **Reserve the writer for pending CAS results.** The decimal is native again. This is the compatibility profile, which intentionally gives up automatic exact display of ordinary division. Row three is a useful alternative for explicit exact mode, subject to conversion checks.

**Display event 0.** On 2.43 the NZ branch at 38:7B5C jumps over the Done test at 38:7B82. On 2.53MP, NZ at 38:7B78 still reaches 38:7B96 on the tested path. Type $15 then reaches 37:6F36 with Done. Clear the flag only after handling an answer. Leaving event 2 active and passing all of event 0 also produced Done for a formal command because submission had skipped evaluation.

**Editor and stale pixels.** Passing all Home events still left the prompt on the last line. Bank 2 beforeScan at $74B6 calls pin at $78EB independently of Home. Skipping just that three-byte call while passing Home restored all 18 ordinary and 15 repeat/clear/ENTRY frames on each OS. The scan hook remained installed. Its pin routine can both force curRow to 7 and repaint the private journal for states $61–$63. Gate this work wherever TI owns the viewport, including during transitions. Passing keys also prevents makeRoom and recallPaint from scheduling PlusSix refreshes. Do not let two histories paint the same Home.

**2.43 control.** The signed 4.9 app and the same signed app on 83+ 1.16 matched on 72 of 73 full LCD samples across arithmetic, formal, repeated and mixed sessions. Only the 5×7 blinking cursor differed on the idle sample after dismissing MATH. All upper 56 scanlines matched throughout. Retained earlier pairs in this corpus are consistent with the intended PlusSix viewport. Stock 2.43 Up then ENTER repeats the calculation. Native 2nd ENTER recalls input. There is no evidence of native selectable answer history here. A separate linear profile also worked with ordinary display delegated and private formal drawing retained. Never send $53C8 to 2.43 based on this study.

## Native recall and Ans are independent

![Private drawing, writer with stale Ans, writer with native Ans](formal.png)

Columns show (X+1)², Up, ENTER, then the later result of 2+3 followed by Ans+1. The first row draws privately with the editor delegated. Up cannot recall that answer. The second writes a native record but leaves a stale formal Ans, yielding X²+2X+2. The last row hands Ans back to TI and yields 6.

- **Event 2** runs the existing onSubmit on the linear path. On event 0, bit 7 of the app's mode byte at $9B8F identifies a pending reply. Keep the existing reply cleanup. The probe redirects drawResult at $435B, common to the two tested drawing paths. IX+14 supplies the byte count, IX+16 the result bytes.
- **Classic writer** stages bytes at $848E, translates +, ^ and / to $70, $F0 and $83, passes HL, BC and A=$18 to $53C8 with the formatter flags, then clears bit 2 of (IY+$49) and suppresses Done. Up and ENTER returned `58 F0 32 70 32 58 70 31` for X²+2X+1. Five expansions followed by recall, resubmission and recall again produced six type-$18 writes. Immediate symbolic Ans+1 also worked.
- **Native event 0** returns Z. For an ordinary real or observed type $18 the probe first sets the v3 P6HIST fingerprint byte to $FE, following the existing contexts.asm convention. prepare.h then uses TI for bare Ans while retaining indexed records. This does not append native results to PlusSix's indexed history. If that history must stay complete, implement explicit native recording with invalidation on failure. Blindly calling recordNative can fail when MathPrint submission was delegated and the saved original length is stale.
- **Arithmetic compatibility** is tested for the examples above only. A general writer needs grouped conversion, validated lengths, type checks, scratch ownership, error recovery, a fallback before consuming submission, and a policy for stores, non-real results, stale pending state and CAS errors. The diagnostic encoder is deliberately limited to known inputs. It cannot be shipped as a general renderer.

## Live mode changes

![Signed and gated runs while changing Classic to MathPrint and back](switch.png)

Top is signed 4.9, bottom the Classic profile. Columns show the power key in MathPrint, 2³ submitted, 8 recalled and 5 recalled after returning to Classic. The signed run exposes a stale cursor and history fragments. The gated run matched all 768 bytes of every one of 45 stock frames, including both MODE menus.

The 2.53MP probe checks bit 5 of (IY+$44) on every callback. When set it yields keys, submission and display, retaining only native Ans invalidation. In a second run a Classic symbolic record reopened in MathPrint with an exponent child reference. In a third, Classic expansion → MathPrint 2³ → Classic Ans+1 gave 9. The recordNative control instead produced X²+2X+2. The analogous MathPrint n/d entry 1/3 returned OP1 type $18. Classic Ans+1 gave 4/3 only after including that type in invalidation. Do not infer the active mode from result type alone.

This probe deliberately leaves MathPrint CAS to the separate native adapter. It does not validate a combined adapter, other versions, hardware, arbitrary expressions, low RAM, foreign hooks, saved drafts, app disable behavior or unrestricted editing.

## Replay

Use the [parent fixtures](../README.md#replay), including 2.43, the 2.53MP ISO, model 4 boot image, the 1.16 reference cache and Pillow. The older PlusSix build in the parent experiment is unnecessary. Use a fresh ignored build/linear directory. From plussix run the following with TOOLROOT pointing at a private copy of the project build tools (usr/bin, usr/share and the RabbitSign 0104 test key).

```sh
mkdir -p build/linear/src
git -C .. archive ca4f617 plussix bcall-reference/tools | tar -x -C build/linear/src
ln -s "$PWD/../bcall-reference/.cache" build/linear/src/bcall-reference/.cache
d=build/linear/src/plussix/build
mkdir -p "$d/rabbitsign-2.1/keys"
cp -a "$TOOLROOT/usr" "$d/"
cp "$TOOLROOT/rabbitsign-2.1/keys/0104.key" "$d/rabbitsign-2.1/keys/"
make -C build/linear/src/plussix -j3
PYTHONPATH=tests python3 research/hooks/linear/study.py
```

The Makefile signs and verifies the package. The study checks SHA-256 of the signed package and symbols, builds its own trace executable and checks the blank app padding before inserting controls. Logs and contact sheets are under build/linear by OS, test and profile. The 83+ control runs the archived tests in the isolated tree. Clock intervals differ between the two runners.
