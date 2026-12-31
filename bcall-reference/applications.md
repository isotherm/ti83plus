# Flash applications and system hooks

[Reference](README.md) · [Machine-readable results](applications.json) · [Test driver](tools/apps.py) · [TilEm recorder](tools/apps.c)

Each run starts with one application in a separate copy of OS 1.16. The importer checks the disc or application hash and Intel HEX records and loads the application into the erased page at $15. This tests use of an installed app. It does not test transfer from a PC over the link port.

## Finding and launching an application

The APPS menu is opened with scan code $27, followed by Down and Enter. The OS dispatches [ExecuteApp](calls/4C.md#s4C51) at 1B:763C. It sets bits 4 and 6 at $8A18, stores the address and page at $843C, and transfers through 00:2BBC. In an independent [FindApp](calls/4C.md#s4C4E) test the eight-byte application name field followed type $14 in OP1. The bank and address in A and HL agreed with the first app instruction.

### Community apps

| Application archive | FindApp | First PC | Outcome |
|---|---|---|---|
| [Symbolic](https://www.ticalc.org/pub/83plus/flash/programs/symbolic.zip) | 15:4070 | 15:4070 | Reached application code |
| [Omnicalc](https://www.ticalc.org/pub/83plus/flash/programs/omnicalc.zip) | 15:4070 | 15:4070 | Reached application code |
| [Cramer's](https://www.ticalc.org/pub/83plus/flash/math/cramers.zip) | 15:4070 | 15:4070 | Reached application code |
| [Graph3](https://www.ticalc.org/pub/83plus/flash/math/graph3.zip) | 15:4073 | 15:4073 | Reached application code |
| [EEA](https://www.ticalc.org/pub/83plus/flash/math/eea.zip) | 15:4070 | 15:4070 | OS-version warning after entry |

EEA displayed a request for TI-OS 1.13 or newer on this 1.16 image. Entry is verified. Full EEA compatibility is unresolved. These tests run separately from the stock image, where a missing application produced error $28.

## What the OS calls

A hook lets an application receive control later, when the OS processes an event. For example, Symbolic can examine a key or an expression after its setup screen has closed. Symbolic and Omnicalc ran in separate sessions. Both received parser callbacks while evaluating 2+3 and the home screen showed 5. Graph3 received callbacks while switching between Y=, WINDOW and GRAPH. Counts depend on the keys and time spent in each screen.

| App | App call site | BCALL | RAM pointer | Enable bit | Stored address | First PC | Visits |
|---|---|---|---|---|---|---|---:|
| Symbolic | 15:4190 | [$4F66 raw key](calls/4F.md#s4F66) | $9B84 | $8A24.5 | 15:43B7 | 15:43B8 | 5 |
| Symbolic | 15:4198 | [$4F99 token](calls/4F.md#s4F99) | $9BC8 | $8A25.0 | 15:43E1 | 15:43E2 | 3 |
| Symbolic | 15:41A0 | [$5026 parser](calls/50.md#s5026) | $9BAC | $8A26.1 | 15:47D0 | 15:47D1 | 2 |
| Omnicalc | 15:44C4 | [$4F66 raw key](calls/4F.md#s4F66) | $9B84 | $8A24.5 | 15:6270 | 15:6271 | 4 |
| Omnicalc | 15:44CC | [$5026 parser](calls/50.md#s5026) | $9BAC | $8A26.1 | 15:4D10 | 15:4D11 | 2 |
| Omnicalc | 15:44D4 | [$4F7B GetCSC](calls/4F.md#s4F7B) | $9B88 | $8A24.0 | 15:7930 | 15:7931 | 272 |
| Omnicalc | 15:44DC | [$4FAB home screen](calls/4F.md#s4FAB) | $9B8C | $8A24.4 | 15:5DE6 | 15:5DE7 | 8 |
| Cramer's | 15:40F4 | [$4FAB home screen](calls/4F.md#s4FAB) | $9B8C | $8A24.4 | 15:41A9 | unobserved | 0 |
| Cramer's | 15:40FA | [$4F66 raw key](calls/4F.md#s4F66) | $9B84 | $8A24.5 | 15:419B | 15:419C | 3 |
| Cramer's | 15:4100 | [$5026 parser](calls/50.md#s5026) | $9BAC | $8A26.1 | 15:4230 | 15:4231 | 13 |
| Graph3 | 15:413A | [$4FCF Y= editor](calls/4F.md#s4FCF) | $9B98 | $8A25.4 | 15:4083 | 15:4084 | 32 |
| Graph3 | 15:4140 | [$4FB1 window](calls/4F.md#s4FB1) | $9B90 | $8A25.2 | 15:4087 | 15:4088 | 24 |
| Graph3 | 15:4146 | [$4FB7 graph](calls/4F.md#s4FB7) | $9B94 | $8A25.3 | 15:408B | 15:408C | 16 |
| Graph3 | 15:414C | [$502C application change](calls/50.md#s502C) | $9BB0 | $8A26.2 | 15:408F | 15:4090 | 5 |

Cramer's installed the home-screen hook but no invocation of that pointer was observed. Omnicalc supplied a live invocation for the same selector. Calls in different images can have identical addresses. Always keep the application name with the page and PC.

## Why execution starts one byte later

Symbolic registers its raw-key routine with [$4F66](calls/4F.md#s4F66) at 15:4190. Its source uses the mnemonic `ADD A,E` to emit byte $83. The OS reads this byte as a marker. The following checks distinguish this from logging PC after executing the first instruction.

1. [$4F51](calls/4F.md#s4F51) loads the pointer from $9B84. At 1B:769E, B=$83 and HL=$43B7. The ROM executes `INC HL`. At 1B:769F, HL=$43B8. The OS stores this address at $9B75 and checks the marker against $83.
2. **Before** the dispatcher executes `RET` at 00:2B9D, SP=$FFDB and the word at SP is already $43B8.
3. At 15:43B8, SP=$FFDD. The opcode is $FE, a two-byte immediate comparison. One step advances PC to $43BA, leaving A=$09 and changing F from $01 to $8B.
4. The token hook gives a second check. Its first opcode at 15:43E2 is `PUSH HL`. The next PC is $43E3 and SP drops by two. Graph3 starts its hooks with three-byte absolute jumps, and the recorded destinations agree with the encoded addresses.

The recorder reads registers before each step. For the community apps, the checker also verifies the original marker, selected enable bit, pre-return stack word and next PC for each distinct callback seen. App source and manuals identify intended features. The addresses and behavior above come from running the binaries.


## TI-83 Plus family disc

[Disc tests](tools/tiapps.py) · [Results and hashes](ti-applications.json) · [Freeware checks for all 71 disc files](live.md#disc)

The English TI-83 Plus pages on TI’s Family 1.5 disc link 32 of the 71 application files. Each was installed separately. No Windows installer was run. For every launch the program recorded the lookup result, observed the transfer from 00:2BBC, and checked the bank and PC against the vector in RAM. The table records successful entry, without assuming that every feature works on OS 1.16.

Nine short names occupy fewer than eight bytes inside the Flash header. Reading eight bytes unconditionally included the start of the next field. Using the declared length and zero-filling the remaining name bytes made those lookups agree with the APPS menu. Explicit spaces in names are retained.

| Disc file | Pages | Free bytes | Lookup and entry | Hook BCALL → callback |
|---|---:|---:|---|---|
| NoteFlio.8xk | 1 | 147,456 | 15:4070 | [$4FE4](calls/4F.md#s4FE4) → 15:4469, [$4F7B](calls/4F.md#s4F7B) → 15:44ED |
| PlySmlt2.8xk | 2 | 131,072 | 15:4073 | — |
| areaform.8xk | 1 | 147,456 | 15:4073 | — |
| cabrijr200.8xk | 4 | 98,304 | 15:4073 | — |
| chihelp.8xk | 5 | 81,920 | 15:4070 | — |
| conicgrz.8xk | 2 | 131,072 | 15:4071 | — |
| ctlghelp.8xk | 2 | 131,072 | 15:4070 | — |
| dan83f.8xk | 1 | 147,456 | 15:406D | — |
| datamin1.8xk | 4 | 98,304 | 15:4070 | — |
| datamin2.8xk | 4 | 98,304 | 15:4070 | — |
| dut83f.8xk | 1 | 147,456 | 15:4070 | — |
| easydata.8xk | 4 | 98,304 | 15:4074 | — |
| fin83f.8xk | 1 | 147,456 | 15:406D | — |
| fra83f.8xk | 1 | 147,456 | 15:4070 | [$4F93](calls/4F.md#s4F93) → 15:42F3 |
| ger83f.8xk | 1 | 147,456 | 15:406F | — |
| guescoef019.8xk | 1 | 147,456 | 15:4070 | — |
| ita83f.8xk | 1 | 147,456 | 15:4070 | — |
| learnchk.8xk | 2 | 131,072 | 15:4070 | — |
| magyar.8xk | 1 | 147,456 | 15:406E | — |
| nor83f.8xk | 1 | 147,456 | 15:406D | — |
| polski.8xk | 1 | 147,456 | 15:4070 | — |
| por83f.8xk | 1 | 147,456 | 15:406E | [$4F93](calls/4F.md#s4F93) → 15:42F4 |
| probsi83.8xk | 2 | 131,072 | 15:4070 | — |
| puzzpack.8xk | 1 | 147,456 | 15:4070 | — |
| scitools.8xk | 2 | 131,072 | 15:4070 | — |
| solveit.8xk | 1 | 147,456 | 15:4070 | — |
| spa83f.8xk | 1 | 147,456 | 15:406F | [$4F93](calls/4F.md#s4F93) → 15:42F2 |
| startup.8xk | 1 | 147,456 | 15:4073 | — |
| studycrd.8xk | 1 | 147,456 | 15:4070 | — |
| swe83f.8xk | 1 | 147,456 | 15:406F | — |
| timespan.8xk | 1 | 147,456 | 15:4070 | — |
| worldgeo.8xk | 3 | 114,688 | 15:4070 | — |

A dash means the launch test did not observe a callback. NoteFolio used the font and GetCSC hooks. The French, Portuguese and Spanish applications used the localization hook. Each of their first observed callbacks began one byte after the registered pointer.

<a id="sends"></a>
## Complete sends to an emulated peer

[Packet checks](tools/transfers.py) · [GrayLink peer](tools/stream.h) · [Counts and SHA-256 hashes](transfers.json)

The test starts with a real RST $28 instruction in RAM. TilEm’s virtual cable delivers ACK, CTS (clear to send) and a final ACK for each block. The sender transmits a request, acknowledges CTS and sends the data. The tests compare the entire outgoing stream, including headers, addresses, payloads and checksums. Each run must resume at $9D98 with SP=$FF00, page 1 mapped and Flash unchanged. The receiving end is a test peer. These checks establish the sender’s behavior and do not install an OS on another calculator.

* [SendApplication](calls/4F.md#s4F30) takes the first application page in A. It sends 128 bytes per block. The first request describes page zero at $4000. After $7F80 the wire page number increases and the physical Flash page decreases. The routine can finish partway through the last page. For these applications the count matches one plus the integer quotient of (header length field + 75) divided by 128, capped by the allocated pages. The Symbolic trace shows additions of 6 and 69 at 1D:5764 and the subtraction of 128 at 1C:6F7C.
* [SendOSPage](calls/4F.md#s4F36) sends 64 blocks of 256 bytes. Page 0 starts at $0000 and other pages at $4000. The sender substitutes $FF at page 0 offset $56 and fills the first two blocks of page $1A with $FF. The tests compare both special pages and ordinary page 3.
* [SendOS](calls/4F.md#s4F39) sends the header, pages $00–$07 and $18–$1D in order, then a final 256-byte record. That makes 898 blocks. A four-byte end command (`73 92 00 00`) brings the outgoing total to 253,240 bytes. The OS waits for the final acknowledgment before it returns.

| Application image | Blocks | Outgoing bytes |
|---|---:|---:|
| symbolic | 128 | 19,712 |
| omnicalc | 120 | 18,480 |
| cramers | 14 | 2,156 |
| graph3 | 126 | 19,404 |
| eea | 43 | 6,622 |
| ti-NoteFlio | 128 | 19,712 |
| ti-PlySmlt2 | 188 | 28,952 |
| ti-areaform | 128 | 19,712 |
| ti-cabrijr200 | 485 | 74,690 |
| ti-chihelp | 635 | 97,790 |
| ti-conicgrz | 161 | 24,794 |
| ti-ctlghelp | 191 | 29,414 |
| ti-dan83f | 96 | 14,784 |
| ti-datamin1 | 505 | 77,770 |
| ti-datamin2 | 503 | 77,462 |
| ti-dut83f | 104 | 16,016 |
| ti-easydata | 507 | 78,078 |
| ti-fin83f | 114 | 17,556 |
| ti-fra83f | 110 | 16,940 |
| ti-ger83f | 103 | 15,862 |
| ti-guescoef019 | 81 | 12,474 |
| ti-ita83f | 98 | 15,092 |
| ti-learnchk | 205 | 31,570 |
| ti-magyar | 121 | 18,634 |
| ti-nor83f | 117 | 18,018 |
| ti-polski | 118 | 18,172 |
| ti-por83f | 110 | 16,940 |
| ti-probsi83 | 253 | 38,962 |
| ti-puzzpack | 128 | 19,712 |
| ti-scitools | 179 | 27,566 |
| ti-solveit | 57 | 8,778 |
| ti-spa83f | 110 | 16,940 |
| ti-startup | 102 | 15,708 |
| ti-studycrd | 117 | 18,018 |
| ti-swe83f | 113 | 17,402 |
| ti-timespan | 128 | 19,712 |
| ti-worldgeo | 371 | 57,134 |

<a id="sitelist"></a>
## Calls made by installed applications

Across the scripted sessions, 27,273 transfers from 639 application sites reached 138 distinct selectors. Counts include repeated keyboard polls. Each site is identified by application, Flash page and instruction address. The recorder requires an executed RST $28 followed by entry to the dispatcher and a visit to the bank and PC from the table within 512 steps, before the app resumes. This checks entry, without assuming a successful return.

| Selector | OS entry | Application | Caller | Visits |
|---|---|---|---|---:|
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | dan83f.8xk | 15:465C | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | dut83f.8xk | 15:4670 | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | easydata.8xk | 14:5028 | 12 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | fin83f.8xk | 15:46BB | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | fra83f.8xk | 15:4733 | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | ger83f.8xk | 15:4668 | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | ita83f.8xk | 15:45EA | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | magyar.8xk | 15:5DEC | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | nor83f.8xk | 15:46AD | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | polski.8xk | 15:5CA6 | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | por83f.8xk | 15:4658 | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | por83f.8xk | 15:6657 | 1 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | scitools.8xk | 15:5A6E | 4 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | spa83f.8xk | 15:46BD | 5 |
| [$4009](calls/40.md#s4009) | [00:0033](rom.md#p000033) | swe83f.8xk | 15:469C | 5 |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | Symbolic | 15:40DB | 4166 |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | Symbolic | 15:432D | 1964 |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | Symbolic | 15:42FA | 3874 |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | Omnicalc | 15:4119 | 39 |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | cabrijr200.8xk | 14:4738 | 38 |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | probsi83.8xk | 15:42BF | 1 |
| [$4018](calls/40.md#s4018) | [00:038C](rom.md#p00038C) | puzzpack.8xk | 15:4154 | 27 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | Cramer's | 15:40EC | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | NoteFlio.8xk | 15:40A6 | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | PlySmlt2.8xk | 15:408D | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | areaform.8xk | 15:407B | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | cabrijr200.8xk | 15:4301 | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | conicgrz.8xk | 15:4240 | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | easydata.8xk | 15:44E5 | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | guescoef019.8xk | 15:4083 | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | learnchk.8xk | 15:42EA | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | solveit.8xk | 15:408C | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | startup.8xk | 15:5385 | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | studycrd.8xk | 15:6BBC | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | timespan.8xk | 15:409D | 1 |
| [$404B](calls/40.md#s404B) | [00:07D4](rom.md#p0007D4) | worldgeo.8xk | 15:40A8 | 1 |
| [$4084](calls/40.md#s4084) | [00:0D1C](rom.md#p000D1C) | easydata.8xk | 15:4BF9 | 1 |
| [$410B](calls/41.md#s410B) | [00:10DF](rom.md#p0010DF) | easydata.8xk | 15:4C91 | 1 |
| [$4111](calls/41.md#s4111) | [00:10EA](rom.md#p0010EA) | easydata.8xk | 15:4C79 | 1 |
| [$4138](calls/41.md#s4138) | [00:11A1](rom.md#p0011A1) | easydata.8xk | 14:60D6 | 1 |
| [$4156](calls/41.md#s4156) | [00:11E5](rom.md#p0011E5) | easydata.8xk | 15:447B | 1 |
| [$4156](calls/41.md#s4156) | [00:11E5](rom.md#p0011E5) | easydata.8xk | 15:4C50 | 3 |
| [$415F](calls/41.md#s415F) | [00:11EF](rom.md#p0011EF) | easydata.8xk | 15:44C7 | 1 |
| [$415F](calls/41.md#s415F) | [00:11EF](rom.md#p0011EF) | easydata.8xk | 15:44D0 | 1 |
| [$415F](calls/41.md#s415F) | [00:11EF](rom.md#p0011EF) | easydata.8xk | 14:6127 | 1 |
| [$415F](calls/41.md#s415F) | [00:11EF](rom.md#p0011EF) | learnchk.8xk | 14:5D9F | 1 |
| [$4165](calls/41.md#s4165) | [00:11F1](rom.md#p0011F1) | por83f.8xk | 15:6634 | 1 |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | conicgrz.8xk | 15:419F | 1 |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | datamin1.8xk | 15:513C | 1 |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | datamin1.8xk | 15:516A | 4 |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | datamin2.8xk | 15:513C | 1 |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | datamin2.8xk | 15:516A | 4 |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | solveit.8xk | 15:59FD | 1 |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | startup.8xk | 15:40DF | 1 |
| [$417A](calls/41.md#s417A) | [00:125E](rom.md#p00125E) | startup.8xk | 15:411F | 1 |
| [$4180](calls/41.md#s4180) | [00:1264](rom.md#p001264) | easydata.8xk | 15:4C73 | 1 |
| [$4183](calls/41.md#s4183) | [00:1269](rom.md#p001269) | Omnicalc | 15:60A5 | 1 |
| [$4183](calls/41.md#s4183) | [00:1269](rom.md#p001269) | easydata.8xk | 15:4C24 | 1 |
| [$4183](calls/41.md#s4183) | [00:1269](rom.md#p001269) | easydata.8xk | 15:4487 | 1 |
| [$4183](calls/41.md#s4183) | [00:1269](rom.md#p001269) | easydata.8xk | 14:5E06 | 1 |
| [$41BF](calls/41.md#s41BF) | [00:12F6](rom.md#p0012F6) | conicgrz.8xk | 15:4178 | 25 |
| [$41BF](calls/41.md#s41BF) | [00:12F6](rom.md#p0012F6) | conicgrz.8xk | 15:417E | 25 |
| [$41BF](calls/41.md#s41BF) | [00:12F6](rom.md#p0012F6) | datamin1.8xk | 15:5643 | 1 |
| [$41BF](calls/41.md#s41BF) | [00:12F6](rom.md#p0012F6) | datamin2.8xk | 15:5643 | 1 |
| [$41BF](calls/41.md#s41BF) | [00:12F6](rom.md#p0012F6) | easydata.8xk | 13:4059 | 1 |
| [$41BF](calls/41.md#s41BF) | [00:12F6](rom.md#p0012F6) | easydata.8xk | 15:4481 | 1 |
| [$41C5](calls/41.md#s41C5) | [00:1301](rom.md#p001301) | conicgrz.8xk | 15:414B | 25 |
| [$41C5](calls/41.md#s41C5) | [00:1301](rom.md#p001301) | conicgrz.8xk | 15:4EBB | 25 |
| [$41C5](calls/41.md#s41C5) | [00:1301](rom.md#p001301) | conicgrz.8xk | 15:4192 | 1 |
| [$41C5](calls/41.md#s41C5) | [00:1301](rom.md#p001301) | easydata.8xk | 14:5DF7 | 1 |
| [$41C5](calls/41.md#s41C5) | [00:1301](rom.md#p001301) | startup.8xk | 15:40FE | 1 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | NoteFlio.8xk | 15:79D5 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | PlySmlt2.8xk | 15:41A2 | 180 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | dan83f.8xk | 15:4087 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | dut83f.8xk | 15:408A | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | fin83f.8xk | 15:4087 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | fra83f.8xk | 15:408A | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | ger83f.8xk | 15:4089 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | guescoef019.8xk | 15:65EE | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | ita83f.8xk | 15:408D | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | learnchk.8xk | 14:58D0 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | magyar.8xk | 15:4088 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | nor83f.8xk | 15:4087 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | polski.8xk | 15:408A | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | por83f.8xk | 15:4088 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | scitools.8xk | 15:5850 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | solveit.8xk | 15:57BA | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | spa83f.8xk | 15:408C | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | startup.8xk | 15:42EF | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | studycrd.8xk | 15:61FE | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | swe83f.8xk | 15:4089 | 181 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | timespan.8xk | 15:42D9 | 180 |
| [$41D4](calls/41.md#s41D4) | [00:131D](rom.md#p00131D) | worldgeo.8xk | 13:60AD | 181 |
| [$4228](calls/42.md#s4228) | [00:1533](rom.md#p001533) | easydata.8xk | 15:4C39 | 1 |
| [$4270](calls/42.md#s4270) | [00:1667](rom.md#p001667) | conicgrz.8xk | 15:4EB5 | 25 |
| [$42A3](calls/42.md#s42A3) | [00:179C](rom.md#p00179C) | Symbolic | 15:4864 | 3 |
| [$42A3](calls/42.md#s42A3) | [00:179C](rom.md#p00179C) | Symbolic | 15:48DD | 3 |
| [$42E5](calls/42.md#s42E5) | [00:1A1C](rom.md#p001A1C) | easydata.8xk | 15:4B29 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | Symbolic | 15:4839 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | Omnicalc | 15:4090 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | Omnicalc | 15:40AB | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | Omnicalc | 15:446B | 10 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | Cramer's | 15:42EB | 2 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | Cramer's | 15:42B8 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | Graph3 | 15:4129 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | PlySmlt2.8xk | 15:5999 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | conicgrz.8xk | 15:41A2 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | datamin1.8xk | 13:663E | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | datamin2.8xk | 13:66A2 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | easydata.8xk | 14:56F0 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | easydata.8xk | 14:589B | 6 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | easydata.8xk | 14:5E09 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | easydata.8xk | 14:55A4 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | guescoef019.8xk | 15:470C | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | learnchk.8xk | 14:5AC1 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | puzzpack.8xk | 15:4B7D | 2 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | solveit.8xk | 15:5A00 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | studycrd.8xk | 15:6817 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | timespan.8xk | 15:41D9 | 1 |
| [$42F1](calls/42.md#s42F1) | [00:1A59](rom.md#p001A59) | timespan.8xk | 15:40BF | 1 |
| [$42F4](calls/42.md#s42F4) | [00:1A5E](rom.md#p001A5E) | datamin1.8xk | 15:513F | 1 |
| [$42F4](calls/42.md#s42F4) | [00:1A5E](rom.md#p001A5E) | datamin1.8xk | 15:5171 | 3 |
| [$42F4](calls/42.md#s42F4) | [00:1A5E](rom.md#p001A5E) | datamin2.8xk | 15:513F | 1 |
| [$42F4](calls/42.md#s42F4) | [00:1A5E](rom.md#p001A5E) | datamin2.8xk | 15:5171 | 3 |
| [$42FD](calls/42.md#s42FD) | [00:1B9F](rom.md#p001B9F) | conicgrz.8xk | 15:4122 | 1 |
| [$42FD](calls/42.md#s42FD) | [00:1B9F](rom.md#p001B9F) | datamin1.8xk | 15:426B | 1 |
| [$42FD](calls/42.md#s42FD) | [00:1B9F](rom.md#p001B9F) | datamin2.8xk | 15:426B | 1 |
| [$42FD](calls/42.md#s42FD) | [00:1B9F](rom.md#p001B9F) | guescoef019.8xk | 15:4096 | 1 |
| [$42FD](calls/42.md#s42FD) | [00:1B9F](rom.md#p001B9F) | timespan.8xk | 15:4131 | 1 |
| [$4312](calls/43.md#s4312) | [00:1CA8](rom.md#p001CA8) | easydata.8xk | 14:60E1 | 1 |
| [$4315](calls/43.md#s4315) | [00:1CAE](rom.md#p001CAE) | datamin1.8xk | 15:5153 | 2 |
| [$4315](calls/43.md#s4315) | [00:1CAE](rom.md#p001CAE) | datamin2.8xk | 15:5153 | 2 |
| [$4315](calls/43.md#s4315) | [00:1CAE](rom.md#p001CAE) | easydata.8xk | 14:4F3C | 6 |
| [$4351](calls/43.md#s4351) | [00:1FC0](rom.md#p001FC0) | datamin1.8xk | 15:514F | 1 |
| [$4351](calls/43.md#s4351) | [00:1FC0](rom.md#p001FC0) | datamin2.8xk | 15:514F | 1 |
| [$438D](calls/43.md#s438D) | [00:21FF](rom.md#p0021FF) | easydata.8xk | 15:4C36 | 1 |
| [$4390](calls/43.md#s4390) | [00:2204](rom.md#p002204) | easydata.8xk | 15:4C76 | 1 |
| [$43C9](calls/43.md#s43C9) | [00:228B](rom.md#p00228B) | conicgrz.8xk | 15:413A | 12 |
| [$43C9](calls/43.md#s43C9) | [00:228B](rom.md#p00228B) | conicgrz.8xk | 15:417B | 25 |
| [$43C9](calls/43.md#s43C9) | [00:228B](rom.md#p00228B) | conicgrz.8xk | 15:4EB8 | 25 |
| [$448C](calls/44.md#s448C) | [00:2427](rom.md#p002427) | Cramer's | 15:409F | 1 |
| [$448C](calls/44.md#s448C) | [00:2427](rom.md#p002427) | PlySmlt2.8xk | 15:40D7 | 1 |
| [$44E3](calls/44.md#s44E3) | [00:2642](rom.md#p002642) | PlySmlt2.8xk | 15:4FD7 | 4 |
| [$44E3](calls/44.md#s44E3) | [00:2642](rom.md#p002642) | conicgrz.8xk | 14:4F7D | 7 |
| [$44E3](calls/44.md#s44E3) | [00:2642](rom.md#p002642) | conicgrz.8xk | 14:5009 | 4 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | EEA | 15:49B1 | 95 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | dan83f.8xk | 15:5718 | 5 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | dut83f.8xk | 15:596B | 10 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | fin83f.8xk | 15:5D38 | 5 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | fra83f.8xk | 15:5AAC | 8 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | ger83f.8xk | 15:59EA | 7 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | ita83f.8xk | 15:57D0 | 8 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | magyar.8xk | 15:628B | 6 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | nor83f.8xk | 15:5C82 | 6 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | polski.8xk | 15:6140 | 6 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | por83f.8xk | 15:5BA4 | 9 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | spa83f.8xk | 15:5BF2 | 7 |
| [$4504](calls/45.md#s4504) | [01:56A8](rom.md#p0156A8) | swe83f.8xk | 15:5C45 | 7 |
| [$450A](calls/45.md#s450A) | [01:5795](rom.md#p015795) | conicgrz.8xk | 14:5017 | 9 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | Omnicalc | 15:40C8 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | NoteFlio.8xk | 15:79B6 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | PlySmlt2.8xk | 15:418B | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | areaform.8xk | 15:7ED6 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | dan83f.8xk | 15:4070 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | datamin1.8xk | 15:429F | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | datamin2.8xk | 15:429F | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | dut83f.8xk | 15:4073 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | fin83f.8xk | 15:4070 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | fra83f.8xk | 15:4073 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | ger83f.8xk | 15:4072 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | guescoef019.8xk | 15:65D7 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | ita83f.8xk | 15:4076 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | magyar.8xk | 15:4071 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | nor83f.8xk | 15:4070 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | polski.8xk | 15:4073 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | por83f.8xk | 15:4071 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | scitools.8xk | 15:5839 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | solveit.8xk | 15:57A3 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | spa83f.8xk | 15:4075 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | startup.8xk | 15:42D8 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | swe83f.8xk | 15:4072 | 1 |
| [$4540](calls/45.md#s4540) | [01:5B76](rom.md#p015B76) | worldgeo.8xk | 13:6096 | 1 |
| [$4543](calls/45.md#s4543) | [01:5B87](rom.md#p015B87) | chihelp.8xk | 15:40A7 | 1 |
| [$4543](calls/45.md#s4543) | [01:5B87](rom.md#p015B87) | chihelp.8xk | 15:5A81 | 1 |
| [$4543](calls/45.md#s4543) | [01:5B87](rom.md#p015B87) | ctlghelp.8xk | 15:40C0 | 1 |
| [$4543](calls/45.md#s4543) | [01:5B87](rom.md#p015B87) | datamin1.8xk | 15:4292 | 1 |
| [$4543](calls/45.md#s4543) | [01:5B87](rom.md#p015B87) | datamin2.8xk | 15:4292 | 1 |
| [$4546](calls/45.md#s4546) | [01:5BEE](rom.md#p015BEE) | Omnicalc | 15:417C | 2 |
| [$4546](calls/45.md#s4546) | [01:5BEE](rom.md#p015BEE) | Omnicalc | 15:420F | 1 |
| [$4546](calls/45.md#s4546) | [01:5BEE](rom.md#p015BEE) | ctlghelp.8xk | 15:5B07 | 1 |
| [$4549](calls/45.md#s4549) | [01:5BF3](rom.md#p015BF3) | Cramer's | 15:4106 | 1 |
| [$4549](calls/45.md#s4549) | [01:5BF3](rom.md#p015BF3) | NoteFlio.8xk | 15:40B5 | 1 |
| [$4549](calls/45.md#s4549) | [01:5BF3](rom.md#p015BF3) | conicgrz.8xk | 15:448A | 1 |
| [$4549](calls/45.md#s4549) | [01:5BF3](rom.md#p015BF3) | probsi83.8xk | 15:426E | 1 |
| [$454C](calls/45.md#s454C) | [01:5BFB](rom.md#p015BFB) | guescoef019.8xk | 15:40A1 | 1 |
| [$4558](calls/45.md#s4558) | [01:5C9F](rom.md#p015C9F) | Cramer's | 15:4103 | 1 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | Symbolic | 15:422F | 177 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | Omnicalc | 15:470A | 238 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | Omnicalc | 15:4555 | 2 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | Omnicalc | 15:455D | 2 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | Omnicalc | 15:4562 | 2 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | NoteFlio.8xk | 15:7A50 | 38 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | PlySmlt2.8xk | 15:421C | 24 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | areaform.8xk | 15:7D27 | 61 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | easydata.8xk | 12:415E | 25 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | guescoef019.8xk | 15:6668 | 74 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | learnchk.8xk | 15:4D9F | 64 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | puzzpack.8xk | 15:47E3 | 65 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | scitools.8xk | 15:59FE | 52 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | solveit.8xk | 15:5834 | 62 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | studycrd.8xk | 15:4738 | 64 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | timespan.8xk | 15:4544 | 52 |
| [$455E](calls/45.md#s455E) | [01:5D0E](rom.md#p015D0E) | worldgeo.8xk | 13:6123 | 76 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | Graph3 | 15:452F | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | NoteFlio.8xk | 15:7CAE | 1 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | PlySmlt2.8xk | 15:4FC9 | 4 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | conicgrz.8xk | 15:4B10 | 2 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | dan83f.8xk | 15:466F | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | datamin1.8xk | 14:46BD | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | datamin2.8xk | 14:46BD | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | dut83f.8xk | 15:4683 | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | fin83f.8xk | 15:46CE | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | fra83f.8xk | 15:4746 | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | ger83f.8xk | 15:467B | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | ita83f.8xk | 15:45FD | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | magyar.8xk | 15:5DFF | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | nor83f.8xk | 15:46C0 | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | polski.8xk | 15:5CB9 | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | por83f.8xk | 15:466B | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | probsi83.8xk | 15:436B | 4 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | spa83f.8xk | 15:46D0 | 5 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | startup.8xk | 15:4232 | 4 |
| [$4561](calls/45.md#s4561) | [01:5E9C](rom.md#p015E9C) | swe83f.8xk | 15:46AF | 5 |
| [$4564](calls/45.md#s4564) | [01:5EAF](rom.md#p015EAF) | cabrijr200.8xk | 14:41A9 | 2 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | Graph3 | 15:44BE | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | NoteFlio.8xk | 15:40A9 | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | PlySmlt2.8xk | 15:4090 | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | cabrijr200.8xk | 14:4000 | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | easydata.8xk | 15:43DE | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | easydata.8xk | 15:42DE | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | guescoef019.8xk | 15:4086 | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | learnchk.8xk | 15:4281 | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | scitools.8xk | 15:5A86 | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | solveit.8xk | 15:408F | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | timespan.8xk | 15:40A0 | 1 |
| [$4570](calls/45.md#s4570) | [01:5F72](rom.md#p015F72) | worldgeo.8xk | 15:40AB | 1 |
| [$4576](calls/45.md#s4576) | [01:5FBD](rom.md#p015FBD) | Cramer's | 15:41E0 | 1 |
| [$4579](calls/45.md#s4579) | [01:5FF2](rom.md#p015FF2) | Cramer's | 15:41E4 | 1 |
| [$45BE](calls/45.md#s45BE) | [05:7994](rom.md#p057994) | NoteFlio.8xk | 15:40B2 | 1 |
| [$45BE](calls/45.md#s45BE) | [05:7994](rom.md#p057994) | easydata.8xk | 15:43DB | 1 |
| [$45BE](calls/45.md#s45BE) | [05:7994](rom.md#p057994) | startup.8xk | 15:5374 | 1 |
| [$45BE](calls/45.md#s45BE) | [05:7994](rom.md#p057994) | studycrd.8xk | 15:6BAB | 1 |
| [$45F7](calls/45.md#s45F7) | [19:60EC](rom.md#p1960EC) | Graph3 | 15:40B2 | 1 |
| [$4645](calls/46.md#s4645) | [02:47DC](rom.md#p0247DC) | datamin1.8xk | 15:530A | 1 |
| [$4645](calls/46.md#s4645) | [02:47DC](rom.md#p0247DC) | datamin2.8xk | 15:530A | 1 |
| [$4786](calls/47.md#s4786) | [03:4D99](rom.md#p034D99) | NoteFlio.8xk | 15:7C7C | 13 |
| [$4786](calls/47.md#s4786) | [03:4D99](rom.md#p034D99) | cabrijr200.8xk | 15:6DE4 | 396 |
| [$4786](calls/47.md#s4786) | [03:4D99](rom.md#p034D99) | scitools.8xk | 15:5825 | 25 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | datamin1.8xk | 15:5631 | 1 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | datamin1.8xk | 15:563B | 1 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | datamin1.8xk | 15:5303 | 1 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | datamin2.8xk | 15:5631 | 1 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | datamin2.8xk | 15:563B | 1 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | datamin2.8xk | 15:5303 | 1 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | easydata.8xk | 13:4038 | 1 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | easydata.8xk | 13:4042 | 1 |
| [$478C](calls/47.md#s478C) | [03:5991](rom.md#p035991) | easydata.8xk | 13:404C | 1 |
| [$4792](calls/47.md#s4792) | [03:59B1](rom.md#p0359B1) | easydata.8xk | 15:4478 | 1 |
| [$4792](calls/47.md#s4792) | [03:59B1](rom.md#p0359B1) | easydata.8xk | 15:4C4D | 3 |
| [$4792](calls/47.md#s4792) | [03:59B1](rom.md#p0359B1) | easydata.8xk | 14:6120 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | Omnicalc | 15:443A | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | Omnicalc | 15:4443 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | Omnicalc | 15:444C | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | Omnicalc | 15:4455 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | Omnicalc | 15:445A | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | Omnicalc | 15:4463 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | dan83f.8xk | 15:40D2 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | dan83f.8xk | 15:40D8 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | dan83f.8xk | 15:40E1 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | dan83f.8xk | 15:40E7 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | dut83f.8xk | 15:40D5 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | dut83f.8xk | 15:40DB | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | dut83f.8xk | 15:40E4 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | dut83f.8xk | 15:40EA | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | fin83f.8xk | 15:40D2 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | fin83f.8xk | 15:40D8 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | fin83f.8xk | 15:40E1 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | fin83f.8xk | 15:40E7 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | fra83f.8xk | 15:40DD | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | fra83f.8xk | 15:40E3 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | fra83f.8xk | 15:40EC | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | fra83f.8xk | 15:40F2 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | ger83f.8xk | 15:40D4 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | ger83f.8xk | 15:40DA | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | ger83f.8xk | 15:40E3 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | ger83f.8xk | 15:40E9 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | ita83f.8xk | 15:40D8 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | ita83f.8xk | 15:40DE | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | ita83f.8xk | 15:40E7 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | ita83f.8xk | 15:40ED | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | magyar.8xk | 15:40D3 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | magyar.8xk | 15:40D9 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | magyar.8xk | 15:40E2 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | magyar.8xk | 15:40E8 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | nor83f.8xk | 15:40D2 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | nor83f.8xk | 15:40D8 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | nor83f.8xk | 15:40E1 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | nor83f.8xk | 15:40E7 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | polski.8xk | 15:40D5 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | polski.8xk | 15:40DB | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | polski.8xk | 15:40E4 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | polski.8xk | 15:40EA | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | por83f.8xk | 15:40DB | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | por83f.8xk | 15:40E1 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | por83f.8xk | 15:40EA | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | por83f.8xk | 15:40F0 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | scitools.8xk | 15:588C | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | scitools.8xk | 15:5892 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | scitools.8xk | 15:589B | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | scitools.8xk | 15:58A1 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | spa83f.8xk | 15:40DF | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | spa83f.8xk | 15:40E5 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | spa83f.8xk | 15:40EE | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | spa83f.8xk | 15:40F4 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | startup.8xk | 15:431F | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | startup.8xk | 15:4325 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | startup.8xk | 15:432E | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | startup.8xk | 15:4334 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | studycrd.8xk | 15:623A | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | studycrd.8xk | 15:6240 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | studycrd.8xk | 15:6249 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | studycrd.8xk | 15:624F | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | swe83f.8xk | 15:40D4 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | swe83f.8xk | 15:40DA | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | swe83f.8xk | 15:40E3 | 1 |
| [$47DD](calls/47.md#s47DD) | [04:4025](rom.md#p044025) | swe83f.8xk | 15:40E9 | 1 |
| [$47E0](calls/47.md#s47E0) | [04:4029](rom.md#p044029) | Omnicalc | 15:4579 | 2 |
| [$47E0](calls/47.md#s47E0) | [04:4029](rom.md#p044029) | conicgrz.8xk | 15:4AE1 | 4 |
| [$47E3](calls/47.md#s47E3) | [04:4157](rom.md#p044157) | chihelp.8xk | 15:7FF1 | 1176 |
| [$47E3](calls/47.md#s47E3) | [04:4157](rom.md#p044157) | ctlghelp.8xk | 15:6013 | 1173 |
| [$4840](calls/48.md#s4840) | [04:5E6A](rom.md#p045E6A) | datamin1.8xk | 15:4286 | 1 |
| [$4840](calls/48.md#s4840) | [04:5E6A](rom.md#p045E6A) | datamin2.8xk | 15:4286 | 1 |
| [$4840](calls/48.md#s4840) | [04:5E6A](rom.md#p045E6A) | easydata.8xk | 15:4435 | 1 |
| [$4846](calls/48.md#s4846) | [04:5E85](rom.md#p045E85) | conicgrz.8xk | 15:4ED2 | 1 |
| [$4849](calls/48.md#s4849) | [04:5E92](rom.md#p045E92) | conicgrz.8xk | 15:4ECA | 1 |
| [$486A](calls/48.md#s486A) | [04:61A2](rom.md#p0461A2) | Symbolic | 15:40C9 | 1 |
| [$486A](calls/48.md#s486A) | [04:61A2](rom.md#p0461A2) | areaform.8xk | 15:40E2 | 1 |
| [$486A](calls/48.md#s486A) | [04:61A2](rom.md#p0461A2) | areaform.8xk | 15:40EE | 1 |
| [$486A](calls/48.md#s486A) | [04:61A2](rom.md#p0461A2) | cabrijr200.8xk | 14:403D | 1 |
| [$486A](calls/48.md#s486A) | [04:61A2](rom.md#p0461A2) | easydata.8xk | 13:42BD | 1 |
| [$486A](calls/48.md#s486A) | [04:61A2](rom.md#p0461A2) | puzzpack.8xk | 15:4151 | 28 |
| [$4870](calls/48.md#s4870) | [04:6202](rom.md#p046202) | Graph3 | 15:4500 | 1 |
| [$4876](calls/48.md#s4876) | [04:625E](rom.md#p04625E) | conicgrz.8xk | 15:4ECF | 1 |
| [$4876](calls/48.md#s4876) | [04:625E](rom.md#p04625E) | conicgrz.8xk | 15:4ED7 | 1 |
| [$4876](calls/48.md#s4876) | [04:625E](rom.md#p04625E) | datamin1.8xk | 15:429C | 1 |
| [$4876](calls/48.md#s4876) | [04:625E](rom.md#p04625E) | datamin2.8xk | 15:429C | 1 |
| [$4876](calls/48.md#s4876) | [04:625E](rom.md#p04625E) | easydata.8xk | 15:444A | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | Omnicalc | 15:41C7 | 2 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | Omnicalc | 15:4271 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | Graph3 | 15:44C1 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | EEA | 15:4A37 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | NoteFlio.8xk | 15:7A36 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | PlySmlt2.8xk | 15:4E5E | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | areaform.8xk | 15:7984 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | conicgrz.8xk | 15:4E56 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | dan83f.8xk | 15:40ED | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | dut83f.8xk | 15:40F0 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | fin83f.8xk | 15:40ED | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | fra83f.8xk | 15:4101 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | ger83f.8xk | 15:40EF | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | guescoef019.8xk | 15:664E | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | ita83f.8xk | 15:40F3 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | learnchk.8xk | 15:72AA | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | magyar.8xk | 15:40EE | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | nor83f.8xk | 15:40ED | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | polski.8xk | 15:40F0 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | por83f.8xk | 15:40FF | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | probsi83.8xk | 15:42C2 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | scitools.8xk | 15:5A89 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | solveit.8xk | 15:4B0B | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | spa83f.8xk | 15:4103 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | startup.8xk | 15:41A8 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | studycrd.8xk | 15:407B | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | swe83f.8xk | 15:40EF | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | timespan.8xk | 15:4564 | 1 |
| [$4972](calls/49.md#s4972) | [06:498B](rom.md#p06498B) | worldgeo.8xk | 13:6109 | 1 |
| [$4975](calls/49.md#s4975) | [06:4CA0](rom.md#p064CA0) | chihelp.8xk | 15:5A7A | 1 |
| [$4975](calls/49.md#s4975) | [06:4CA0](rom.md#p064CA0) | ctlghelp.8xk | 15:5B00 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | PlySmlt2.8xk | 15:4F21 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | chihelp.8xk | 15:5EAF | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | dan83f.8xk | 15:4297 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | dut83f.8xk | 15:42A7 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | fin83f.8xk | 15:4294 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | fra83f.8xk | 15:42AB | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | ger83f.8xk | 15:429B | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | ita83f.8xk | 15:429E | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | ita83f.8xk | 15:4073 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | magyar.8xk | 15:4295 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | nor83f.8xk | 15:4297 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | polski.8xk | 15:4297 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | por83f.8xk | 15:42B0 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | scitools.8xk | 15:59D5 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | spa83f.8xk | 15:42AE | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | spa83f.8xk | 15:4072 | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | startup.8xk | 15:443F | 1 |
| [$49FC](calls/49.md#s49FC) | [06:7E59](rom.md#p067E59) | swe83f.8xk | 15:4298 | 1 |
| [$4A14](calls/4A.md#s4A14) | [1C:4F9D](rom.md#p1C4F9D) | datamin1.8xk | 15:5337 | 1 |
| [$4A14](calls/4A.md#s4A14) | [1C:4F9D](rom.md#p1C4F9D) | datamin2.8xk | 15:5337 | 1 |
| [$4A14](calls/4A.md#s4A14) | [1C:4F9D](rom.md#p1C4F9D) | easydata.8xk | 14:60DD | 1 |
| [$4A20](calls/4A.md#s4A20) | [07:7625](rom.md#p077625) | easydata.8xk | 15:43E1 | 1 |
| [$4A20](calls/4A.md#s4A20) | [07:7625](rom.md#p077625) | probsi83.8xk | 15:4121 | 1 |
| [$4A20](calls/4A.md#s4A20) | [07:7625](rom.md#p077625) | startup.8xk | 15:5362 | 1 |
| [$4A32](calls/4A.md#s4A32) | [07:4FE2](rom.md#p074FE2) | Symbolic | 15:483E | 1 |
| [$4A35](calls/4A.md#s4A35) | [07:5027](rom.md#p075027) | Symbolic | 15:48EF | 1 |
| [$4A44](calls/4A.md#s4A44) | [07:5128](rom.md#p075128) | cabrijr200.8xk | 12:51D9 | 1 |
| [$4A44](calls/4A.md#s4A44) | [07:5128](rom.md#p075128) | easydata.8xk | 14:5DFF | 2 |
| [$4A44](calls/4A.md#s4A44) | [07:5128](rom.md#p075128) | startup.8xk | 15:40E2 | 1 |
| [$4A44](calls/4A.md#s4A44) | [07:5128](rom.md#p075128) | startup.8xk | 15:4122 | 1 |
| [$4A44](calls/4A.md#s4A44) | [07:5128](rom.md#p075128) | studycrd.8xk | 15:5410 | 1 |
| [$4A44](calls/4A.md#s4A44) | [07:5128](rom.md#p075128) | timespan.8xk | 15:4CDA | 3 |
| [$4A50](calls/4A.md#s4A50) | [07:534B](rom.md#p07534B) | cabrijr200.8xk | 14:4040 | 1 |
| [$4A50](calls/4A.md#s4A50) | [07:534B](rom.md#p07534B) | easydata.8xk | 15:4B25 | 1 |
| [$4A9B](calls/4A.md#s4A9B) | [18:5932](rom.md#p185932) | Cramer's | 15:411B | 1 |
| [$4A9B](calls/4A.md#s4A9B) | [18:5932](rom.md#p185932) | Cramer's | 15:42D2 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | datamin1.8xk | 15:5636 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | datamin1.8xk | 15:5640 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | datamin1.8xk | 15:5648 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | datamin1.8xk | 15:564D | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | datamin2.8xk | 15:5636 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | datamin2.8xk | 15:5640 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | datamin2.8xk | 15:5648 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | datamin2.8xk | 15:564D | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | easydata.8xk | 13:403D | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | easydata.8xk | 13:4047 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | easydata.8xk | 13:4051 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | easydata.8xk | 13:4056 | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | easydata.8xk | 13:405E | 1 |
| [$4ABC](calls/4A.md#s4ABC) | [18:60E8](rom.md#p1860E8) | easydata.8xk | 13:4063 | 1 |
| [$4AD4](calls/4A.md#s4AD4) | [18:615D](rom.md#p18615D) | conicgrz.8xk | 15:4EC2 | 25 |
| [$4AE6](calls/4A.md#s4AE6) | [18:66BF](rom.md#p1866BF) | conicgrz.8xk | 15:4137 | 12 |
| [$4AEF](calls/4A.md#s4AEF) | [18:71F3](rom.md#p1871F3) | easydata.8xk | 15:4C43 | 1 |
| [$4B73](calls/4B.md#s4B73) | [18:7000](rom.md#p187000) | Cramer's | 15:427A | 1 |
| [$4B79](calls/4B.md#s4B79) | [19:4000](rom.md#p194000) | easydata.8xk | 15:445A | 1 |
| [$4B79](calls/4B.md#s4B79) | [19:4000](rom.md#p194000) | probsi83.8xk | 15:4124 | 1 |
| [$4B7C](calls/4B.md#s4B7C) | [19:403D](rom.md#p19403D) | easydata.8xk | 15:4462 | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | Omnicalc | 15:417F | 2 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | Omnicalc | 15:420C | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | areaform.8xk | 15:7ED9 | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | guescoef019.8xk | 15:65CC | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | probsi83.8xk | 15:4271 | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | puzzpack.8xk | 15:4841 | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | solveit.8xk | 15:40A9 | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | solveit.8xk | 15:40AF | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | solveit.8xk | 15:5798 | 1 |
| [$4BD0](calls/4B.md#s4BD0) | [04:6173](rom.md#p046173) | worldgeo.8xk | 13:608B | 1 |
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | Omnicalc | 15:41F3 | 1 |
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | NoteFlio.8xk | 15:41C0 | 1 |
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | areaform.8xk | 15:4081 | 1 |
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | chihelp.8xk | 15:5EB2 | 1 |
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | guescoef019.8xk | 15:65C5 | 1 |
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | solveit.8xk | 15:5792 | 1 |
| [$4C00](calls/4C.md#s4C00) | [00:0087](rom.md#p000087) | worldgeo.8xk | 13:6085 | 1 |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | PlySmlt2.8xk | 15:4099 | 1 |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | easydata.8xk | 14:57D3 | 1 |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | easydata.8xk | 14:4E94 | 1 |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | easydata.8xk | 14:4E59 | 1 |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | easydata.8xk | 14:4EA6 | 1 |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | easydata.8xk | 14:501F | 1 |
| [$4C30](calls/4C.md#s4C30) | [1B:6D4F](rom.md#p1B6D4F) | puzzpack.8xk | 15:4B58 | 1 |
| [$4C33](calls/4C.md#s4C33) | [1B:6D50](rom.md#p1B6D50) | easydata.8xk | 14:5044 | 1 |
| [$4C36](calls/4C.md#s4C36) | [1B:7035](rom.md#p1B7035) | Cramer's | 15:420D | 1 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | NoteFlio.8xk | 15:79DB | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | PlySmlt2.8xk | 15:41A8 | 359 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | dan83f.8xk | 15:408D | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | dut83f.8xk | 15:4090 | 357 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | fin83f.8xk | 15:408D | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | fra83f.8xk | 15:4090 | 357 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | ger83f.8xk | 15:408F | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | guescoef019.8xk | 15:65F4 | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | ita83f.8xk | 15:4093 | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | learnchk.8xk | 14:58D6 | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | magyar.8xk | 15:408E | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | nor83f.8xk | 15:408D | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | polski.8xk | 15:4090 | 357 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | por83f.8xk | 15:408E | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | scitools.8xk | 15:5856 | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | solveit.8xk | 15:57C0 | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | spa83f.8xk | 15:4092 | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | startup.8xk | 15:42F5 | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | studycrd.8xk | 15:6204 | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | swe83f.8xk | 15:408F | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | timespan.8xk | 15:42DF | 358 |
| [$4C39](calls/4C.md#s4C39) | [04:4155](rom.md#p044155) | worldgeo.8xk | 13:60B3 | 358 |
| [$4C3F](calls/4C.md#s4C3F) | [06:5636](rom.md#p065636) | PlySmlt2.8xk | 15:4FDB | 4 |
| [$4C3F](calls/4C.md#s4C3F) | [06:5636](rom.md#p065636) | conicgrz.8xk | 14:4FA3 | 2 |
| [$4C42](calls/4C.md#s4C42) | [01:5CC0](rom.md#p015CC0) | learnchk.8xk | 14:5DAC | 1 |
| [$4C48](calls/4C.md#s4C48) | [1D:610F](rom.md#p1D610F) | startup.8xk | 15:4101 | 2 |
| [$4C69](calls/4C.md#s4C69) | [00:03A0](rom.md#p0003A0) | PlySmlt2.8xk | 15:4E24 | 1 |
| [$4C69](calls/4C.md#s4C69) | [00:03A0](rom.md#p0003A0) | chihelp.8xk | 15:5A77 | 1 |
| [$4C69](calls/4C.md#s4C69) | [00:03A0](rom.md#p0003A0) | ctlghelp.8xk | 15:5AFD | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | Omnicalc | 15:4212 | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | Cramer's | 15:4070 | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | Graph3 | 15:43B9 | 77 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | EEA | 15:4A1F | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | NoteFlio.8xk | 15:4146 | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | conicgrz.8xk | 15:40F6 | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | easydata.8xk | 13:4154 | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | easydata.8xk | 15:43E9 | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | learnchk.8xk | 15:42C2 | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | studycrd.8xk | 15:6B8D | 1 |
| [$4C6F](calls/4C.md#s4C6F) | [00:01C8](rom.md#p0001C8) | timespan.8xk | 15:4584 | 1 |
| [$4C7B](calls/4C.md#s4C7B) | [19:612E](rom.md#p19612E) | Graph3 | 15:44C9 | 1 |
| [$4C87](calls/4C.md#s4C87) | [1B:767A](rom.md#p1B767A) | puzzpack.8xk | 15:408B | 1 |
| [$4C93](calls/4C.md#s4C93) | [00:02AD](rom.md#p0002AD) | puzzpack.8xk | 15:4851 | 1 |
| [$4CB1](calls/4C.md#s4CB1) | [01:5CE2](rom.md#p015CE2) | easydata.8xk | 12:41F5 | 23 |
| [$4CB1](calls/4C.md#s4CB1) | [01:5CE2](rom.md#p015CE2) | studycrd.8xk | 15:478B | 16 |
| [$4CB1](calls/4C.md#s4CB1) | [01:5CE2](rom.md#p015CE2) | timespan.8xk | 15:467E | 35 |
| [$4CB4](calls/4C.md#s4CB4) | [1B:5DCC](rom.md#p1B5DCC) | Graph3 | 15:4523 | 5 |
| [$4CB4](calls/4C.md#s4CB4) | [1B:5DCC](rom.md#p1B5DCC) | PlySmlt2.8xk | 15:4FE0 | 4 |
| [$4CB4](calls/4C.md#s4CB4) | [1B:5DCC](rom.md#p1B5DCC) | conicgrz.8xk | 15:4AFF | 2 |
| [$4D5C](calls/4D.md#s4D5C) | [1B:6556](rom.md#p1B6556) | Symbolic | 15:4212 | 3 |
| [$4D5C](calls/4D.md#s4D5C) | [1B:6556](rom.md#p1B6556) | easydata.8xk | 12:4087 | 1 |
| [$4D5C](calls/4D.md#s4D5C) | [1B:6556](rom.md#p1B6556) | learnchk.8xk | 15:6E5A | 1 |
| [$4D5C](calls/4D.md#s4D5C) | [1B:6556](rom.md#p1B6556) | puzzpack.8xk | 15:4196 | 1 |
| [$4D5C](calls/4D.md#s4D5C) | [1B:6556](rom.md#p1B6556) | timespan.8xk | 15:4474 | 1 |
| [$4D5F](calls/4D.md#s4D5F) | [1B:655E](rom.md#p1B655E) | areaform.8xk | 15:40EB | 1 |
| [$4D5F](calls/4D.md#s4D5F) | [1B:655E](rom.md#p1B655E) | guescoef019.8xk | 15:6647 | 1 |
| [$4D5F](calls/4D.md#s4D5F) | [1B:655E](rom.md#p1B655E) | solveit.8xk | 15:5817 | 1 |
| [$4D5F](calls/4D.md#s4D5F) | [1B:655E](rom.md#p1B655E) | timespan.8xk | 15:52CA | 1 |
| [$4D5F](calls/4D.md#s4D5F) | [1B:655E](rom.md#p1B655E) | worldgeo.8xk | 13:6102 | 1 |
| [$4D62](calls/4D.md#s4D62) | [1B:655A](rom.md#p1B655A) | Symbolic | 15:41EE | 3 |
| [$4D62](calls/4D.md#s4D62) | [1B:655A](rom.md#p1B655A) | Symbolic | 15:41F7 | 3 |
| [$4D62](calls/4D.md#s4D62) | [1B:655A](rom.md#p1B655A) | Symbolic | 15:4200 | 3 |
| [$4D62](calls/4D.md#s4D62) | [1B:655A](rom.md#p1B655A) | Symbolic | 15:4209 | 3 |
| [$4D62](calls/4D.md#s4D62) | [1B:655A](rom.md#p1B655A) | Omnicalc | 15:4188 | 2 |
| [$4D62](calls/4D.md#s4D62) | [1B:655A](rom.md#p1B655A) | probsi83.8xk | 15:427D | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | Omnicalc | 15:40E3 | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | Omnicalc | 15:40F7 | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | NoteFlio.8xk | 15:7A07 | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | PlySmlt2.8xk | 15:41D2 | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | areaform.8xk | 15:40B2 | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | areaform.8xk | 15:40DF | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | guescoef019.8xk | 15:661F | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | probsi83.8xk | 14:7D37 | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | probsi83.8xk | 14:7D4B | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | probsi83.8xk | 15:4381 | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | solveit.8xk | 15:57EB | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | timespan.8xk | 15:430C | 1 |
| [$4D9B](calls/4D.md#s4D9B) | [1B:668E](rom.md#p1B668E) | worldgeo.8xk | 13:60DE | 1 |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | Omnicalc | 15:4098 | 1 |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | Omnicalc | 15:40B3 | 1 |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | easydata.8xk | 14:5699 | 1 |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | learnchk.8xk | 14:5B41 | 1 |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | learnchk.8xk | 14:5B04 | 1 |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | puzzpack.8xk | 15:4B4D | 1 |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | timespan.8xk | 15:41E8 | 1 |
| [$4E6A](calls/4E.md#s4E6A) | [00:1D1F](rom.md#p001D1F) | timespan.8xk | 15:40F0 | 1 |
| [$4E6D](calls/4E.md#s4E6D) | [00:1D23](rom.md#p001D23) | Cramer's | 15:4300 | 2 |
| [$4F60](calls/4F.md#s4F60) | [1B:78B7](rom.md#p1B78B7) | startup.8xk | 15:537F | 1 |
| [$4F60](calls/4F.md#s4F60) | [1B:78B7](rom.md#p1B78B7) | studycrd.8xk | 15:6BB6 | 1 |
| [$4F66](calls/4F.md#s4F66) | [1B:78C2](rom.md#p1B78C2) | Symbolic | 15:4190 | 1 |
| [$4F66](calls/4F.md#s4F66) | [1B:78C2](rom.md#p1B78C2) | Omnicalc | 15:44C4 | 2 |
| [$4F66](calls/4F.md#s4F66) | [1B:78C2](rom.md#p1B78C2) | Cramer's | 15:40FA | 1 |
| [$4F66](calls/4F.md#s4F66) | [1B:78C2](rom.md#p1B78C2) | NoteFlio.8xk | 15:41AD | 1 |
| [$4F69](calls/4F.md#s4F69) | [1B:76B5](rom.md#p1B76B5) | NoteFlio.8xk | 15:443A | 1 |
| [$4F6C](calls/4F.md#s4F6C) | [1B:76F6](rom.md#p1B76F6) | NoteFlio.8xk | 15:443D | 1 |
| [$4F6F](calls/4F.md#s4F6F) | [1B:7753](rom.md#p1B7753) | NoteFlio.8xk | 15:4461 | 1 |
| [$4F7B](calls/4F.md#s4F7B) | [1B:78A1](rom.md#p1B78A1) | Omnicalc | 15:44D4 | 2 |
| [$4F7B](calls/4F.md#s4F7B) | [1B:78A1](rom.md#p1B78A1) | NoteFlio.8xk | 15:41B7 | 1 |
| [$4F7E](calls/4F.md#s4F7E) | [1B:76E7](rom.md#p1B76E7) | NoteFlio.8xk | 15:445E | 1 |
| [$4F90](calls/4F.md#s4F90) | [1B:76C6](rom.md#p1B76C6) | fra83f.8xk | 15:40F8 | 1 |
| [$4F90](calls/4F.md#s4F90) | [1B:76C6](rom.md#p1B76C6) | por83f.8xk | 15:40F9 | 1 |
| [$4F90](calls/4F.md#s4F90) | [1B:76C6](rom.md#p1B76C6) | spa83f.8xk | 15:40FA | 1 |
| [$4F93](calls/4F.md#s4F93) | [1B:78D8](rom.md#p1B78D8) | fra83f.8xk | 15:40AD | 1 |
| [$4F93](calls/4F.md#s4F93) | [1B:78D8](rom.md#p1B78D8) | por83f.8xk | 15:40AB | 1 |
| [$4F93](calls/4F.md#s4F93) | [1B:78D8](rom.md#p1B78D8) | spa83f.8xk | 15:40AF | 1 |
| [$4F96](calls/4F.md#s4F96) | [1B:7775](rom.md#p1B7775) | fra83f.8xk | 15:40FE | 1 |
| [$4F96](calls/4F.md#s4F96) | [1B:7775](rom.md#p1B7775) | por83f.8xk | 15:40F6 | 1 |
| [$4F96](calls/4F.md#s4F96) | [1B:7775](rom.md#p1B7775) | spa83f.8xk | 15:4100 | 1 |
| [$4F99](calls/4F.md#s4F99) | [1B:78CD](rom.md#p1B78CD) | Symbolic | 15:4198 | 1 |
| [$4F9C](calls/4F.md#s4F9C) | [1B:7762](rom.md#p1B7762) | fra83f.8xk | 15:40FB | 1 |
| [$4F9C](calls/4F.md#s4F9C) | [1B:7762](rom.md#p1B7762) | por83f.8xk | 15:40FC | 1 |
| [$4F9C](calls/4F.md#s4F9C) | [1B:7762](rom.md#p1B7762) | spa83f.8xk | 15:40FD | 1 |
| [$4FAB](calls/4F.md#s4FAB) | [1B:78E3](rom.md#p1B78E3) | Omnicalc | 15:44DC | 2 |
| [$4FAB](calls/4F.md#s4FAB) | [1B:78E3](rom.md#p1B78E3) | Cramer's | 15:40F4 | 1 |
| [$4FAE](calls/4F.md#s4FAE) | [1B:778D](rom.md#p1B778D) | NoteFlio.8xk | 15:4440 | 1 |
| [$4FB1](calls/4F.md#s4FB1) | [1B:78EE](rom.md#p1B78EE) | Graph3 | 15:4140 | 1 |
| [$4FB4](calls/4F.md#s4FB4) | [1B:779F](rom.md#p1B779F) | NoteFlio.8xk | 15:4443 | 1 |
| [$4FB7](calls/4F.md#s4FB7) | [1B:78F9](rom.md#p1B78F9) | Graph3 | 15:4146 | 1 |
| [$4FBA](calls/4F.md#s4FBA) | [1B:77AF](rom.md#p1B77AF) | NoteFlio.8xk | 15:4431 | 1 |
| [$4FCC](calls/4F.md#s4FCC) | [18:4893](rom.md#p184893) | conicgrz.8xk | 15:40CF | 1 |
| [$4FCC](calls/4F.md#s4FCC) | [18:4893](rom.md#p184893) | datamin1.8xk | 15:4297 | 1 |
| [$4FCC](calls/4F.md#s4FCC) | [18:4893](rom.md#p184893) | datamin2.8xk | 15:4297 | 1 |
| [$4FCC](calls/4F.md#s4FCC) | [18:4893](rom.md#p184893) | easydata.8xk | 15:44A4 | 2 |
| [$4FCF](calls/4F.md#s4FCF) | [1B:7904](rom.md#p1B7904) | Graph3 | 15:413A | 1 |
| [$4FD2](calls/4F.md#s4FD2) | [1B:77C1](rom.md#p1B77C1) | NoteFlio.8xk | 15:4446 | 1 |
| [$4FE4](calls/4F.md#s4FE4) | [1B:790F](rom.md#p1B790F) | NoteFlio.8xk | 15:41BD | 1 |
| [$4FE4](calls/4F.md#s4FE4) | [1B:790F](rom.md#p1B790F) | easydata.8xk | 12:483B | 1 |
| [$4FE7](calls/4F.md#s4FE7) | [1B:77D2](rom.md#p1B77D2) | NoteFlio.8xk | 15:4464 | 1 |
| [$4FED](calls/4F.md#s4FED) | [1B:77F4](rom.md#p1B77F4) | NoteFlio.8xk | 15:4449 | 1 |
| [$4FF6](calls/4F.md#s4FF6) | [1B:77E2](rom.md#p1B77E2) | NoteFlio.8xk | 15:4452 | 1 |
| [$501D](calls/50.md#s501D) | [00:01E3](rom.md#p0001E3) | Cramer's | 15:4258 | 20 |
| [$5026](calls/50.md#s5026) | [1B:7930](rom.md#p1B7930) | Symbolic | 15:41A0 | 1 |
| [$5026](calls/50.md#s5026) | [1B:7930](rom.md#p1B7930) | Omnicalc | 15:44CC | 2 |
| [$5026](calls/50.md#s5026) | [1B:7930](rom.md#p1B7930) | Cramer's | 15:4100 | 1 |
| [$5029](calls/50.md#s5029) | [1B:7806](rom.md#p1B7806) | NoteFlio.8xk | 15:444C | 1 |
| [$502C](calls/50.md#s502C) | [1B:793B](rom.md#p1B793B) | Graph3 | 15:414C | 1 |
| [$502F](calls/50.md#s502F) | [1B:7818](rom.md#p1B7818) | NoteFlio.8xk | 15:4434 | 1 |
| [$5035](calls/50.md#s5035) | [1B:782A](rom.md#p1B782A) | NoteFlio.8xk | 15:444F | 1 |
| [$5047](calls/50.md#s5047) | [1B:7843](rom.md#p1B7843) | NoteFlio.8xk | 15:4455 | 1 |
| [$504A](calls/50.md#s504A) | [1B:795C](rom.md#p1B795C) | chihelp.8xk | 15:40A4 | 1 |
| [$504A](calls/50.md#s504A) | [1B:795C](rom.md#p1B795C) | ctlghelp.8xk | 15:40B6 | 1 |
| [$506E](calls/50.md#s506E) | [1B:7865](rom.md#p1B7865) | NoteFlio.8xk | 15:4458 | 1 |
| [$5086](calls/50.md#s5086) | [1B:7877](rom.md#p1B7877) | NoteFlio.8xk | 15:4437 | 1 |
| [$5086](calls/50.md#s5086) | [1B:7877](rom.md#p1B7877) | NoteFlio.8xk | 15:445B | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | Symbolic | 15:40B0 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | NoteFlio.8xk | 15:79B3 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | areaform.8xk | 15:407E | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | cabrijr200.8xk | 13:74ED | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | conicgrz.8xk | 15:40CA | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | datamin1.8xk | 15:4265 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | datamin2.8xk | 15:4265 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | easydata.8xk | 14:5781 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | easydata.8xk | 15:4417 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | guescoef019.8xk | 15:65C8 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | learnchk.8xk | 14:5C30 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | probsi83.8xk | 15:411E | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | puzzpack.8xk | 15:40FF | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | solveit.8xk | 15:5795 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | studycrd.8xk | 15:6BC2 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | timespan.8xk | 15:40B4 | 1 |
| [$508F](calls/50.md#s508F) | [19:692D](rom.md#p19692D) | worldgeo.8xk | 13:6088 | 1 |
| [$50B3](calls/50.md#s50B3) | [00:0AF6](rom.md#p000AF6) | easydata.8xk | 15:440B | 1 |
| [$50BF](calls/50.md#s50BF) | [00:0BA9](rom.md#p000BA9) | Cramer's | 15:4082 | 1 |
| [$50BF](calls/50.md#s50BF) | [00:0BA9](rom.md#p000BA9) | Graph3 | 15:43CB | 77 |
| [$50BF](calls/50.md#s50BF) | [00:0BA9](rom.md#p000BA9) | cabrijr200.8xk | 13:6153 | 1 |
| [$50BF](calls/50.md#s50BF) | [00:0BA9](rom.md#p000BA9) | studycrd.8xk | 15:6B9F | 1 |
| [$50DD](calls/50.md#s50DD) | [07:766F](rom.md#p07766F) | cabrijr200.8xk | 13:6148 | 1 |
| [$50DD](calls/50.md#s50DD) | [07:766F](rom.md#p07766F) | conicgrz.8xk | 15:4107 | 1 |
