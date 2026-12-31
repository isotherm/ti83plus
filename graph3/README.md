# Graph3 for the TI-83 Plus

Run `make` in this directory to build and sign `build/Graph3.8xk`.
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
