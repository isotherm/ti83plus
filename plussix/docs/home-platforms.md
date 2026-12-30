# Home on the TI-83 Plus and monochrome TI-84 Plus

## Build decision

Keep one PlusSix math implementation. Ship the existing six-page 83+
build and develop the 84+ Home integration in a separate test target.
For the first 84+ release candidate, target a verified OS family and
select the current editing mode at runtime. A calculator can change
modes without reinstalling an app. Separate Classic and MathPrint
packages would still have to detect mode changes.

| Environment | Who edits and draws | Evidence and next step |
|---|---|---|
| 83+ and SE, 1.16 and 1.19 | TI gap and cursor, PlusSix one-line window and pixel history | Retain [4.9](milestone-4.9.md). Offer structured input later as an explicit choice. |
| 84+, 2.43 | Linear TI editor | [Stock traces](../research/hooks/README.md) resemble the earlier editor. Qualify signed PlusSix independently before enabling the 83+ path. |
| 84+ and SE, 2.53MP Classic | Linear entry with TI's newer history | Test TI's result handoff independently. The 4.9 renderer can retain Done and stale pixels. |
| 84+, English 2.53MP MathPrint | TI templates, cursor, history, drawing and recall | [P6MP](../research/mathprint/live/README.md) demonstrates native handoff on TilEm model 4. It is a two-page experiment. |
| Other versions, models or languages | Native OS until verified | Avoid assuming that a shared version prefix or model name guarantees compatible RAM layouts. |

A universal package may become attractive if the adapters fit the
existing banks and the disabled paths are demonstrably inert. Bank 1
has 6,930 padding bytes, while bank 4 has 1,055. The prototype's
11,734-byte second bank includes its own copy of the algebra engine.
Adding its whole image would duplicate code. Measure the incremental
cost after sharing the evaluator before choosing a final page count.

## Integration boundary

1. **Editing.** Check OS support and mode on Home entry and after a
   context change. In native MathPrint, yield key events, cursor,
   redraws and history navigation to TI. Do not pin the last row.
   In Classic on 2.53MP, test the newer history separately from the
   linear editor. In both modes the stock Up and ENTER sequence recalls
   a result, unlike the 2.43 control.
2. **Submission.** At Home event 2 read the completed temporary program
   `#`. A live MathPrint gap can describe only the active child. Walk
   tokens, respecting multibyte boundaries and strings. Convert the
   tested grouped EF 2E fraction operator to native division for the
   evaluator. Preserve grouping and the original expression for recall.
   Ordinary native input should pass through. If a recognized exact
   operation cannot be represented, avoid accidentally evaluating it
   with a stale numeric variable.
3. **Math and state.** Reuse the release paths for assigned variables,
   exact arithmetic, symbolic bindings and Ans. Keep the distinction
   between recalling a displayed answer and retrieving native numeric
   Ans. P6MP's private AppVar, formal-X policy and integer-only native
   synchronization are experimental. Do not create a second permanent
   answer store. A full implementation must test changes to Ans by
   programs, stores, errors and mode switches.
4. **Display.** At event 0 use one writer per answer. The live probe
   passes a length-prefixed stream to $53C8 and suppresses Done.
   It displayed 105 bytes and TI recalled 133 bytes including added
   parentheses. The previous 28-byte ceiling belonged to the short
   prototype path. Display alone did not guarantee editable recall.
   The prototype checks the newest RAM page $83 record and rewrites
   its type byte at $5785. This private write needs an independently
   verified layout and a safe fallback before release. Test replay
   with changed values, horizontal panning, full history and low RAM.

## Next milestone

Start with the shared submission and result boundary on 2.53MP. Feed
the same expressions through the real PlusSix evaluation path and
compare exact tokens, numeric Ans and assignments with the 83+.
Require one answer, editable recall, correct Classic ↔ MathPrint
transitions without a submission, no stale pixels and clean disable.
Keep the [device matrix](device-tests.md) as a regression control.
A match to a known 84+ failure is not a compatibility pass.

Then prototype optional structured entry on the 83+. The
[hook study](../research/hooks/README.md) proves that a draft can be
serialized into TI's edit gap for native ENTER, ENTRY and Ans. Its
four fixed digit slots, persistent appBackUpScreen scratch and full
LCD clears are unsuitable for 4.9. Start with a variable-length
fraction containing a power and a radical. Keep holes and field
boundaries in draft state. Check capacity before inserting a complete,
grouped token stream and restore the prior line on cancel. Exercise
the real CAS, menu insertion and context changes with history visible.

## Replaying the experiments

With the [device fixtures](device-tests.md) available, run
`make test-mathprint` from the PlusSix directory. It builds and checks
`build/mp/P6MP.8xk` separately. It does not install anything on hardware.
Use a disposable emulator. The release remains `build/PlusSix.8xk`.

The historical probes require the signed package and symbols at
`1148b57` in `build/mp/1148b57/`. They verify both hashes before
redirecting code in memory. Follow the [hook study](../research/hooks/README.md)
for the 2.43 fixture and the [MathPrint study](../research/mathprint/README.md)
for the other dependencies. Run serially because the runners share
output paths.

```sh
export PATH="$PWD/build/usr/bin:$PATH"
export PYTHONPATH=tests
python3 research/hooks/probe.py
PLUS_OS=119 python3 research/hooks/probe.py
python3 research/hooks/compare.py
python3 research/mathprint/run.py
python3 research/mathprint/feed.py
```
