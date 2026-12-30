# One signed PlusSix build across monochrome calculators

Freeze the release before changing speed, RAM use or rendering. At commit
`3bd3622` the local build of `PlusSix.8xk` had SHA-256
`e86c01ada36edafc185835b19bfa82e104a2a3d1dce9b546aabea0f34fd0370b`.
Keep the matching symbols. Run serially from the PlusSix directory using
the [reference fixtures](../../bcall-reference/reproduce.md).

```sh
make all build/Probe.8xk
sha256sum build/PlusSix.8xk
make device-speed
PLUS_OS=116 python3 tests/test.py
PLUS_OS=119 python3 tests/test.py
```

Both baseline runs passed. The separate Probe checks temporary storage.
Only the signed release counts for compatibility. The existing loader
places decoded pages directly in a disposable image. Record normal transfer
and installation separately from execution.

## Reproduce the device matrix

Run from the PlusSix directory with the reference cache, 7-Zip and the
family ISO in the parent of the worktree. The first target downloads
three checksum-pinned [Wabbitemu BootFree images](https://github.com/sputt/wabbitemu/tree/48c2dc0e6d1d87bb5cf9611efbeb0d048b19c422/gui/ROM)
into the ignored build directory. Subsequent tests run offline.

```sh
make device-firmware
make test-devices
# Optional rerun with a labeled comparison, requires ImageMagick and DejaVu Sans
make device-captures
```

[devices.py](../tests/devices.py) maps the eight low pages and the
top-relative OS pages of the local 2.53MP update into the 1 MiB or 2 MiB
machine. The update lacks boot firmware. Use BootFree on 4, z and s,
and the reference debugger image on p. The 83 Plus SE uses the low
and high OS regions from the same 1.16 and 1.19 fixtures as p.
The [runner](../tests/devices.c) uses TilEm's state-load callback, boots
from reset and presses keys. It never edits the OS editor mode, hook
vectors or app code. The application occupies six free pages descending
from 15h, 29h or 69h according to model. No ROM is saved.

Each row uses five separate boots. The stock control checks the native
power editor and answer, 1/3 and Ans×3. Each app session repeats the
power control before launch, then runs one of four cases. They cover
1/3 followed by Ans×3, factor(X²−9), the integral of X² from 0 to 2,
and 2^3. Each disables the app and repeats 1/3 against the stock LCD.
The native MODE screen and power layout independently distinguish Classic
from MathPrint. PlusSix stays in its default Auto configuration.

| TilEm model | OS and native Home | Results with the same signed package |
|---|---|---|
| p, TI-83 Plus | 1.16 and 1.19 | Pass |
| s, TI-83 Plus SE | 1.16 and 1.19 | Pass |
| 4 and z, TI-84 Plus and SE | 2.53MP Classic | Partial. Extra Done and stale pixels above some pairs |
| 4 and z, TI-84 Plus and SE | 2.53MP MathPrint | Partial. Stale text above some results |

In [4.9](milestone-4.9.md) the 83 Plus and SE match across all 56
history rows. The bottom cursor blinks at different times. The 84
checks retain the full frames because the affected rows differ by
mode. Both modes now show math, but an extra Done or parts of older
text can survive the incremental scroll. These remain known failures.

All eight configurations launched the app, set the Home vector, reached
the numeric callback and recovered stock fraction output after disable.
Event 0 for 1/3 supplied OP1 007f33333333333333 at 6000 kHz in both
84 modes. This confirms the numeric input to the hook. It does not
establish that symbolic evaluation completed correctly in MathPrint.

The target exits successfully when the observed behavior matches the
reviewed baseline, **including known display failures**. Unexpected LCD
changes, missing callbacks and control failures fail the run. Review
changed frames before updating fingerprints, including improvements.
See `build/devices/results.txt`, per-session `trace.log` (keys, PC, SP,
LCD status, flags, hook vector, text shadow, pixels, event, clock and OP1)
and the named PBM captures. The optional montage is
`build/devices/comparison.png`.

## Remaining coverage

Test 2.55MP, changing modes with hooks active, history, editing, graph
contexts, BASIC, low RAM and error recovery separately. Repeat with
retail boot firmware, physical transfer and slow LCD controllers.
The cached 84 models both have 128 KiB. Check later 48 KiB hardware
separately. Regional versions and the Nspire keypad remain unverified.

## Speed and RAM experiments after baseline

[device_speed.c](../tests/device_speed.c) runs the OS 1.16 page-zero
implementation of [SetExSpeed](../../bcall-reference/calls/50.md#s50BF)
directly with a synthetic stack on each port model. It checks both requests,
counts speed-port writes and restores each supported starting speed.
It does not boot a different OS or test BCALL dispatch on an 84.

Trace the actual clock on hook entry, in arithmetic, around OS calls and
during drawing before optimizing. Gate speed-port access on port 02h bit 7.
Save the incoming setting per call, request fast only when useful, and
restore on all exits including errors and nested hooks. Start with pure
arithmetic. Check LCD timing independently before changing drawing speed.

Keep extra RAM disabled by default. Identify ASIC and OS separately from
speed capability. Check OS and resident-app ownership before borrowing
any bank. On 48 KiB hardware the extra bank overlaps OS state. Never
probe by writing patterns in a live user's memory. Test mapping restoration
and preservation of history, USB buffers and LCD state on disposable copies.

References: [hardware flags](https://wikiti.brandonw.net/index.php?title=83Plus:Ports:02),
[speed port](https://wikiti.brandonw.net/index.php?title=83Plus:Ports:20),
[RAM use](https://wikiti.brandonw.net/index.php?title=83Plus:OS:Ram_Pages).
