"""Render the separately booted application trials alongside stock-image cases."""
from pathlib import Path
import json
solver=json.loads(Path('app-solver.json').read_text())['selectors']
branches=json.loads(Path('app-branches.json').read_text())['selectors']
followup=json.loads(Path('app-routes.json').read_text())['selectors']
study=json.loads(Path('app-sites.json').read_text())['selectors']
apps=json.loads(Path('applications.json').read_text())
ti=json.loads(Path("ti-applications.json").read_text())["apps"]
hooks={'4F66':'raw key','4F7B':'GetCSC','4FAB':'home screen','4FB1':'window',
       '4FB7':'graph','4FCF':'Y= editor','4F99':'token','5026':'parser','502C':'application change'}

from collections import defaultdict
sites=defaultdict(list)
for title,r in [*((a['name'],a) for a in apps.values()),*ti.items()]:
    for k,locations in r['dispatch'].items():
        for site,n in locations.items():sites[k].append((title,site,n))

def callers(out,k,base):
    if k not in sites:return
    examples=', '.join(f'{app} at `{site}` ({n}×)' for app,site,n in sites[k][:3])
    unit='site' if len(sites[k])==1 else 'sites'
    print(f'**[Application callers]({base}applications.md#sitelist)** {len(sites[k])} {unit} for ${k}, including {examples}.\n',file=out)

def render_apps(out,k):
    callers(out,k,'../')
    row=study.get(k)
    if row and row['sites']:
        n=sum(s[1]=='3' for s in row['samples'])
        text=f'OS 1.16 recorded {n} app dispatches to this ROM entry.' if n!=1 else 'OS 1.16 recorded one app dispatch to this ROM entry.'
        if not n:
            extra=branches.get(k,followup[k])
            count=sum(run[0].split('-')[1]=='3' for run in extra['runs'])
            detail=extra['check'] if count else ('Execution observed only on 2.53MP.' if extra['runs'] else extra.get('classification',extra.get('class'))+'. No dispatch observed.')
            unit='sample' if count==1 else 'samples'
            text=f'[Follow-up on 1.16](../app-routes.md#route{k}) · {count} {unit}. {detail}'
            if k in branches:
                if 'fixture' in extra:detail='Only the TI-84 Plus replacement boot page was exercised.'
                text=f'[Branch trials on 1.16](../app-branches.md#gate{k}) · {count} {unit}. {detail}'
            if k in solver:
                result=solver[k]
                label='Link peer' if result['class']=='link peer' else 'PlySmlt2 control with altered state'
                count=sum(r[0].startswith('3-') for r in result['runs'])
                detail=result['check'] if count else 'App execution observed only on 2.53MP.'
                text=f'[{label}](../app-solver.md#solver{k}) · {count} samples on 1.16. {detail}'
        print(f'**[235-app study](../app-callers.md#app{k})** {text}\n',file=out)
    intro={
        '4C51':'The OS launched all 37 applications through the APPS menu. The stored vector at $843C matched the first application PC in every run.',
        '4C4E':'A returned page $15 and HL matched the first instruction on all 37 launches. Names shorter than eight bytes require attention to the encoded field length.',
        '5014':'Each installed page reduced the reported free space by 16,384 bytes from a baseline of 163,840.',
        '509B':'C agreed with the application page count for all 37 apps, ranging from one to five pages. The erased baseline page returned zero.',
        '4F51':'The stored pointer selects a marker byte. The OS increments it before transferring to the app. Both TI and community applications exercised this path.'}
    streams={'4F30':'Sent all 37 installed applications in 128-byte blocks. Each stream matched the application bytes and ended with a normal return.',
             '4F36':'Sent 64 blocks per page on pages $00, $03 and $1A. All three returned normally.',
             '4F39':'Sent 898 blocks and the end-of-transmission command, received the final ACK and returned with A=$56 and Z set.'}
    if k in streams:print('**[Full link test](../applications.md#sends)** '+streams[k]+'\n',file=out)
    if k in intro:print('**[Installed applications](../applications.md)** '+intro[k]+'\n',file=out)
    for title,record in ti.items():
        h=record['hooks'].get(k)
        if h:print(f"**[TI disc trace](../applications.md)** {title} at `{h['site']}` registered `{h['stored']}`. The OS called `{h['callback']}`.\n",file=out)
    for app in apps.values():
        h=app['hooks'].get(k)
        if h:
            action=f"entered `{h['callback']}` {h['count']} times" if h['count'] else 'did not enter this callback during the test'
            print(f"**[App trace](../applications.md)** {app['name']} called this entry at `{h['site']}`, registering the {hooks[k]} hook at `{h['stored']}`. The OS {action}.\n",file=out)

def index():
    path=Path('applications.md')
    with path.open('w') as out:
        print("""# Flash applications and system hooks

[Reference](README.md) · [Machine-readable results](applications.json) · [Test driver](tools/apps.py) · [TilEm recorder](tools/apps.c)

Each run starts with one application in a separate copy of OS 1.16. The importer checks the disc or application hash and Intel HEX records and loads the application into the erased page at $15. This tests use of an installed app. It does not test transfer from a PC over the link port.

## Finding and launching an application

The APPS menu is opened with scan code $27, followed by Down and Enter. The OS dispatches [ExecuteApp](calls/4C.md#s4C51) at 1B:763C. It sets bits 4 and 6 at $8A18, stores the address and page at $843C, and transfers through 00:2BBC. In an independent [FindApp](calls/4C.md#s4C4E) test the eight-byte application name field followed type $14 in OP1. The bank and address in A and HL agreed with the first app instruction.

### Community apps

| Application archive | FindApp | First PC | Outcome |
|---|---|---|---|""",file=out)
        for a in apps.values():
            result='OS-version warning after entry' if a['version_warning'] else 'Reached application code'
            print(f"| [{a['name']}]({a['source']}) | {a['found']} | {a['launched']} | {result} |",file=out)
        print("""
EEA displayed a request for TI-OS 1.13 or newer on this 1.16 image. Entry is verified. Full EEA compatibility is unresolved. These tests run separately from the stock image, where a missing application produced error $28.

## What the OS calls

A hook lets an application receive control later, when the OS processes an event. For example, Symbolic can examine a key or an expression after its setup screen has closed. Symbolic and Omnicalc ran in separate sessions. Both received parser callbacks while evaluating 2+3 and the home screen showed 5. Graph3 received callbacks while switching between Y=, WINDOW and GRAPH. Counts depend on the keys and time spent in each screen.

| App | App call site | BCALL | RAM pointer | Enable bit | Stored address | First PC | Visits |
|---|---|---|---|---|---|---|---:|""",file=out)
        for a in apps.values():
            for k,h in a['hooks'].items():
                print(f"| {a['name']} | {h['site']} | [${k} {hooks[k]}](calls/{k[:2]}.md#s{k}) | ${h['pointer']} | ${h['flag']} | {h['stored']} | {h['callback'] or 'unobserved'} | {h['count']} |",file=out)
        print("""
Cramer's installed the home-screen hook but no invocation of that pointer was observed. Omnicalc supplied a live invocation for the same selector. Calls in different images can have identical addresses. Always keep the application name with the page and PC.

## Why execution starts one byte later

Symbolic registers its raw-key routine with [$4F66](calls/4F.md#s4F66) at 15:4190. Its source uses the mnemonic `ADD A,E` to emit byte $83. The OS reads this byte as a marker. The following checks distinguish this from logging PC after executing the first instruction.

1. [$4F51](calls/4F.md#s4F51) loads the pointer from $9B84. At 1B:769E, B=$83 and HL=$43B7. The ROM executes `INC HL`. At 1B:769F, HL=$43B8. The OS stores this address at $9B75 and checks the marker against $83.
2. **Before** the dispatcher executes `RET` at 00:2B9D, SP=$FFDB and the word at SP is already $43B8.
3. At 15:43B8, SP=$FFDD. The opcode is $FE, a two-byte immediate comparison. One step advances PC to $43BA, leaving A=$09 and changing F from $01 to $8B.
4. The token hook gives a second check. Its first opcode at 15:43E2 is `PUSH HL`. The next PC is $43E3 and SP drops by two. Graph3 starts its hooks with three-byte absolute jumps, and the recorded destinations agree with the encoded addresses.

The recorder reads registers before each step. For the community apps, the checker also verifies the original marker, selected enable bit, pre-return stack word and next PC for each distinct callback seen. App source and manuals identify intended features. The addresses and behavior above come from running the binaries.
""",file=out)
        print("""
## TI-83 Plus family disc

[Disc tests](tools/tiapps.py) · [Results and hashes](ti-applications.json) · [Freeware checks for all 71 disc files](live.md#disc)

The English TI-83 Plus pages on TI’s Family 1.5 disc link 32 of the 71 application files. Each was installed separately. No Windows installer was run. For every launch the program recorded the lookup result, observed the transfer from 00:2BBC, and checked the bank and PC against the vector in RAM. The table records successful entry, without assuming that every feature works on OS 1.16.

Nine short names occupy fewer than eight bytes inside the Flash header. Reading eight bytes unconditionally included the start of the next field. Using the declared length and zero-filling the remaining name bytes made those lookups agree with the APPS menu. Explicit spaces in names are retained.

| Disc file | Pages | Free bytes | Lookup and entry | Hook BCALL → callback |
|---|---:|---:|---|---|""",file=out)
        for name,r in ti.items():
            observed=', '.join(f'[${k}](calls/{k[:2]}.md#s{k}) → {v["callback"]}' for k,v in r['hooks'].items())
            print(f"| {name} | {r['pages']} | {r['free']:,} | {r['found']} | {observed or '—'} |",file=out)
        print("\nA dash means the launch test did not observe a callback. NoteFolio used the font and GetCSC hooks. The French, Portuguese and Spanish applications used the localization hook. Each of their first observed callbacks began one byte after the registered pointer.",file=out)

    with path.open('a') as out:
        transfers=json.loads(Path("transfers.json").read_text())
        print("""
<a id="sends"></a>
## Complete sends to an emulated peer

[Packet checks](tools/transfers.py) · [GrayLink peer](tools/stream.h) · [Counts and SHA-256 hashes](transfers.json)

The test starts with a real RST $28 instruction in RAM. TilEm’s virtual cable delivers ACK, CTS (clear to send) and a final ACK for each block. The sender transmits a request, acknowledges CTS and sends the data. The tests compare the entire outgoing stream, including headers, addresses, payloads and checksums. Each run must resume at $9D98 with SP=$FF00, page 1 mapped and Flash unchanged. The receiving end is a test peer. These checks establish the sender’s behavior and do not install an OS on another calculator.

* [SendApplication](calls/4F.md#s4F30) takes the first application page in A. It sends 128 bytes per block. The first request describes page zero at $4000. After $7F80 the wire page number increases and the physical Flash page decreases. The routine can finish partway through the last page. For these applications the count matches one plus the integer quotient of (header length field + 75) divided by 128, capped by the allocated pages. The Symbolic trace shows additions of 6 and 69 at 1D:5764 and the subtraction of 128 at 1C:6F7C.
* [SendOSPage](calls/4F.md#s4F36) sends 64 blocks of 256 bytes. Page 0 starts at $0000 and other pages at $4000. The sender substitutes $FF at page 0 offset $56 and fills the first two blocks of page $1A with $FF. The tests compare both special pages and ordinary page 3.
* [SendOS](calls/4F.md#s4F39) sends the header, pages $00–$07 and $18–$1D in order, then a final 256-byte record. That makes 898 blocks. A four-byte end command (`73 92 00 00`) brings the outgoing total to 253,240 bytes. The OS waits for the final acknowledgment before it returns.

| Application image | Blocks | Outgoing bytes |
|---|---:|---:|""",file=out)
        for app,row in transfers['4F30'].items():
            print(f"| {app} | {row['blocks']} | {row['bytes']:,} |",file=out)
        n=sum(len(v) for v in sites.values())
        hits=sum(count for v in sites.values() for _,_,count in v)
        print(f'\n<a id="sitelist"></a>\n## Calls made by installed applications\n\nAcross the scripted sessions, {hits:,} transfers from {n} application sites reached {len(sites)} distinct selectors. Counts include repeated keyboard polls. Each site is identified by application, Flash page and instruction address. The recorder requires an executed RST $28 followed by entry to the dispatcher and a visit to the bank and PC from the table within 512 steps, before the app resumes. This checks entry, without assuming a successful return.\n',file=out)
        rows=json.loads(Path('evidence.json').read_text())
        print('| Selector | OS entry | Application | Caller | Visits |\n|---|---|---|---|---:|',file=out)
        for k in sorted(sites):
            addr=rows[k]['target']
            for app,site,n in sites[k]:
                print(f'| [${k}](calls/{k[:2]}.md#s{k}) | [{addr}](rom.md#p{addr.replace(":","")}) | {app} | {site} | {n} |',file=out)
