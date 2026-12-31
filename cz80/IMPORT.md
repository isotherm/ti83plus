# cz80 source import

The baseline is the [cz80 archive on ticalc.org](https://www.ticalc.org/pub/win/asm/cz80.zip)
as downloaded on 2026-12-30. SHA-256 of the ZIP file
`db704d76007808639c46fb5927451979a13e39e3da91192801cfb9a0fac48cde`.

| Archive path under cz80/ | Local path | Import changes |
| --- | --- | --- |
| Source/Assembler.cpp, Source/Assembler.h | src/ | CRLF to LF |
| readme.txt | README.upstream.txt | CRLF to LF |
| license.txt | COPYING | CRLF to LF |
| Include/app.inc, Include/ti83plus.inc | include/ | None |
| tasm80.tab | tasm80.tab | None |

This is the assembler core and the data used to build Graph3. The Windows
driver, plugins, IDE files, binaries and other calculator includes are omitted.
The Linux port follows the import in a separate commit.

See the original readme and source headers for the Assembly Studio 8x and
cz80 credits and GPL terms. The TI include and TASM table retain their
own notices. The include files are the versions bundled with cz80, including
the compatibility edits described at the top of app.inc.
