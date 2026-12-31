# Graph3 for the TI-83 Plus

Run `make` here with GNU Make 4.3 or later to build and sign
`build/Graph3.8xk`. The same assembly writes `build/Graph3.sym` with
labels and equates, including OS symbols.
The build compiles the [native cz80 port](../cz80/README.md) automatically
with a C++17 compiler on little-endian Linux. It assembles the original
files in `src/` directly, using the table and headers bundled with cz80.

For assembly alone, run `make build/Graph3.bin`. Signing requires RabbitSign
and the 0104 development key. The Makefile finds the local PlusSix tools
and key automatically. To override them, use
`make RABBITSIGN=/path/to/rabbitsign KEY=/path/to/0104.key`.

Run `make test` with Python 3 installed to verify the signature and compare
against Graph3 2.0. The first hash covers all 15,870 bytes from $4080 through
the RAM routine. The second covers the entire 15,998-byte application after
RabbitSign fills in the length field. The transfer date and trailing signature
are outside the application body. Intentional source changes can change the
release hashes.

The separate `diffequ/` directory preserves the earlier standalone solver.
See the [original manual](doc/content.html) for calculator instructions.

## Development checks

Use `make size` to inspect the current page without checking release hashes.
With RabbitSign 2.1 and the 0104 key, the 2.0 body is 15,998 bytes. The signed
page uses 16,094 of 16,384 bytes. RabbitSign shortens its trailing padding
as the application grows. A padded 16,315-byte body signed and verified,
while 16,316 failed. This leaves up to 317 more bytes at the end.

Most changes land before the page-aligned BitTable in
[src/3d/data.asm](src/3d/data.asm#L170). Its 128-byte gap at $7880–$78FF
can absorb edits. In temporary builds, adding 128 bytes left the body size
unchanged, 129 through 384 bytes moved the table by $100, and 385 bytes
moved it by $200 and overflowed the page. After moving it once, only 61
more bytes fit at the end. These estimates assume unchanged table layout.
The final 126 bytes at $7E00 are copied to $86EC for execution in RAM.

Run `make exercise` for cold-boot keypad tests independent of the release
hashes. This needs Python 3 with Pillow, a C compiler, TilEm 2.0's
`libtilemcore.a` and the TI-83 Plus OS 1.16 ROM fixture used by PlusSix.
Set `TILEM` to the emulator include/library directory and `ROM` to the ROM
path to override the local reference cache. The runner loads the signed
page into a disposable copy in memory. It records LCD frames and execution
on app page $15, then resolves hook and routine addresses via Graph3.sym.
See `build/screens.png` for the captured displays.

The tests cover installation, the double-Y= menu, standard graphing,
Euler and Runge–Kutta with a slope field, trace, table, 3D surface styles,
rotation, axis views, zoom bounds, mode changes and uninstall. They check
hook destinations, execution and flag cleanup. This is a UI smoke test on
one OS, not numerical validation or a test of coexistence with other apps.

## 3D controls and extension points

* Press ZOOM for Zoom In, Zoom Out or ZStandard. Move the trace cursor and
  press ENTER to center the new window. For Z=X+Y at (4,0,4), Zoom In
  changed each span from 20 to 10. Zoom Out restored spans of 20 around
  that point. ZStandard reset all three ranges to [-10,10].
  [Key dispatch](src/3d/mainhook.asm#L171) and
  [range arithmetic](src/3d/graph.asm#L185) already handle all three dimensions.
  Changing the fixed factor is small. Independent factors would also need
  settings and persistence. A box zoom needs a definition of depth and a
  second point-selection state.
* Use 2nd ZOOM (FORMAT) for AxesOn and LabelOn. Both default to off.
  [FORMAT](src/shared.asm#L501) controls separate bits. The grapher
  [locates zero](src/3d/mainhook.asm#L448) and [projects the axes and
  labels](src/3d/graph.asm#L1102) over the rendered surface. An axis
  disappears if either perpendicular range excludes zero. ALPHA X/Y/Z
  selects a viewing direction independently of these settings.
  Changing defaults is a flag edit for new AppVars. Tick marks can reuse
  projection, but need clipping and spacing. Hiding axes behind the
  surface would require integrating them into visibility handling.
