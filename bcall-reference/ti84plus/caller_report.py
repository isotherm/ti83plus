"""Validate the 36 follow-up studies and publish their entry and exit states."""
import json
from pathlib import Path
from image import cache

sessions={
    'table':'51B5 520C 532F 534D 539B 53A4',
    'forms':'521B 521E 523C 52C3',
    'plot':'51BB 524E',
    'group':'5134',
    'window':'5206 5398 53AA',
    'scale':'534A',
    'history':'536B 5374 5419 5425',
    'tip':'5410',
    'program':'541F',
    'finance':'513D 5140',
    'basic':'510D 518E 51A3 5215 5218 5341',
    'sequence':'53E3',
    'classicmenu':'53F2',
    'graphcontrol':'',
    'graphinput':'','context':'','digits':'','zoom':'',
    'manual':'52A5','catalog':'53F8 53FE','catalogY':'','catalogClassic':'',
}
runs={k:s for s,keys in sessions.items() for k in keys.split()}
def kind(k):
    if runs[k]=='basic':return 'Parser replay'
    if runs[k]=='catalog':return 'TI app replay'
    return 'Keypad replay'

def publish(intro,rom,notes):
    data=json.loads((cache/'callers.json').read_text())
    assert set(data)==set(sessions)
    assert all(len(r)==35 and r[0]=='ok' and int(r[16])>0 for rows in data.values() for r in rows)
    def rows(k):
        return [r for r in data[runs[k]] if r[1]==k]
    assert all(rows(k) for k in runs)
    assert not data['graphcontrol'] and [r[5][:2] for r in rows('52A5')]==['90','05']
    assert [r[2] for r in rows('52A5')]==['30','31']
    assert rows('53F8')[0][3]=='295BAD' and rows('53FE')[0][3]=='295C03'
    for session in ['digits','zoom','manual']:
        row,=[r for r in data[session] if r[1]=='5215']
        assert row[10]=='068E' and int(row[16])>1000000
    for session in ['digits','zoom']:
        log=(cache/(session+'.skew.log')).read_text()
        assert 'skew effect 1 4A2F 60 40' in log and 'diverged 341844 0649B5' in log
    assert all(r[3]=='384B83' and r[10]=='4B68' and r[12]=='6F49' for r in rows('52A5'))
    assert [r[21:23] for r in rows('536B')]==[['0000','577E'],['0001','5794'],['0002','57AA']]
    assert [r[21] for r in rows('5374')][:3]==['0003','0103','0003']
    assert rows('5419')[0][21]=='0003' and rows('5425')[0][28:30]==['0007','0012']
    assert [r[11] for r in rows('52C3') if r[2]=='40']==['0044','5B08','0044']
    assert {r[34] for r in rows('524E')}=={'015D','005D'}
    assert rows('5206')[0][20]=='0901' and rows('53AA')[0][26:28]==['9E4F','0015']
    assert rows('539B')[0][30:32]==['FCAA']*2 and rows('5398')[0][11]=='0100'
    assert rows('532F')[0][26]=='9DCD' and rows('534D')[0][23:26]==['9DE0','9DE0','FC45']
    assert [r[5][:2] for r in rows('541F')]==['8F','80','91']
    assert rows('5410')[1][16]=='6' and rows('53E3')[0][24:26]==['9E48','FCA1']
    assert rows('53F2')[0][20:22]==['0002','0002']
    assert all(r[3]=='066ED2' and r[11]=='0044' for r in rows('53E3'))
    for k,s,pc,op in [('4BC7','window','08EA','F1'),('4366','history','12F1','C9'),('4B3D','history','6933','C8')]:
        assert any(r[1]==k and r[10]==pc and r[19]==op and (k!='4B3D' or r[6]=='5AB9') for r in data[s])
    assert [r[5][:2] for r in rows('510D')]==['86','8E','01','01','65']
    assert rows('5218')[0][10]=='9D8D' and rows('5215')[0][10]=='9D8D'
    assert [r[3] for r in rows('5341')]==['027D9F','027DFC']
    for k in ('53F8','53FE'):
        n=int(k,16)
        desc=rom[58*16384+n:58*16384+n+3]
        bank=desc[2]&63
        assert desc[:2] not in rom[:16384] and desc[:2] not in rom[bank*16384:(bank+1)*16384]
        assert rom.count(desc)==1
        for op in ('ef','cd5000'):
            assert bytes.fromhex(op)+n.to_bytes(2,'little') not in rom
        for op in (0xcd,0xc3):
            assert bytes([op])+desc[:2] not in rom[bank*16384:(bank+1)*16384]
    total=sum(r[1] in runs for group in data.values() for r in group)
    out=intro('Caller state and replay on 2.53MP')
    out += [f'All **{total} completed visits** to these 36 destinations matched their in-memory replays. The keypad reached 28, TI-BASIC test programs supplied six more and TI Catalog Help called the last two. All 36 have actual caller states. The totals include supplemental direct and prepared tests. The two deliberately offset clock controls are counted separately.','',
        '## Why the $5215 replay differed','',
        'The digits and zoom sessions create prgmA with graphical Input and use TRACE before entering digits or opening ZOOM. While waiting for a key, $06:49B3 executes IN A,($45). TilEm 2.0 reads host time here when the RTC is enabled. The next instruction masks the low two bits. Zero takes a path that can set bit 5 of $8A2F. A nonzero value clears it.','',
        'With only the replay clock advanced one second, both runs first diverged at recorded boundary 341,844. At $06:49B5 the clock read had produced A = $80 versus $81 at the same CPU cycle. Both returned to $068E with exactly one different RAM byte, $8A2F = $60 versus $40. This reproduces the original physical RAM offset $4A2F. The bit belongs to the clock check during the wait. It does not report a parser error.','',
        'The [harness](caller.c) fixes host time for this test and reproduces complete press, release and idle intervals, including the timer already active at entry. This also avoids the old single-step loop changing HALT timing or exhausting its step limit. At each recorded execution boundary inside $5215 it checks mapped PC, CPU clock, SP and AF. The comparison below ends with the full state checks described next. It does not test real-time clock accuracy.','',
        '| Session | Matched execution boundaries | Exit PC | RAM bytes different with +1 second |','|---|---:|---|---|']
    for session in ['digits','zoom','manual']:
        r,=[r for r in data[session] if r[1]=='5215']
        control='1 ($8A2F)' if session!='manual' else 'Not run'
        out.append(f'| {session} | {int(r[16]):,} | ${r[10]} | {control} |')
    out+=['','## Manual-Fit and numerical graph entry','',
          'Open STAT → CALC → Manual-Fit, move down and right, press ENTER, move right and up, then press ENTER. Typing 1 starts editing the slope. The next key 2 reaches [$52A5](added.md#os52A5) with A = $90 and the text shadow shows m:12. ENTER reaches it with A = $05 and the graph redraws with slope 12. The test checks the LCD and both flag transitions. The original graphical Input comparison remains a separate control. Its ordinary arrow keys left the bit clear.','',
        '## How to read the evidence','',
        'The [recorder](caller.c) stops at the physical address **before** the first instruction, including when TI-OS reaches it by a jump or by falling through. It copies the calculator and replays later key transitions at their recorded CPU times. At the same PC and stack depth it compares the Z80 register file, 128 KiB of RAM, LCD memory and bank mapping. This checks reproducibility. The separate checks on screen contents, variables and control flow test what the routine accomplished. Changed RAM bytes count locations whose values differ between entry and exit, including stack scratch space. Peripheral timing and untested inputs remain outside the comparison.','',
        'The predecessor is the last instruction observed, tracing back through recognized bank dispatchers to the issuing instruction. It need not be a CALL. A shared address such as $5206/$4780 cannot identify which spelling the caller intended. Most banked routines return first to $00:2B5A. For a parser continuation with no return word, $9D8D is the end of the entire test program. For $52A5 the endpoint is the graph loop with the original SP. Registers at these later endpoints belong to the enclosing operation.','',
        'Run [captures.py](captures.py) to regenerate the sessions. Steps are one-based, including the 16 startup events (17 for classicmenu) for keypad runs. The recorder samples up to six entries per destination per run and skips recursive entries while a copy is active. Only completed visits count. The first snapshot per session and destination is saved locally as `.cache/84/entry-SESSION-XXXX.sav` for inspection with the same installed image. Replays use live copies. The saved files and raw logs stay local.','']
    for label,explanation in [
        ('Keypad replay','The calculator started from reset. The key sequences opened ordinary TI-OS screens and supplied the input.'),
        ('Parser replay','The [program harness](parse_run.h) creates prgmTEST in RAM, enables statements and invokes ParseInp. TI-OS selects the handlers. Each numbered program starts independently.'),
        ('TI app replay','[The scan](appscan.py) checked 71 TI CD packages and 169 app files in [147 ticalc.org archives](app-archives.txt), covering 235 distinct files by SHA-256. Only CtlgHelp 1.1 contained either literal call form (RST $28 or CALL $0050 followed by a selector). The [zStart archive](https://www.ticalc.org/pub/83plus/flash/programs/zstart.zip) includes a byte-identical copy. Indirect calls and other app versions remain possible. The two app pages were loaded at $29 and $28 in a private emulator image. Both calls executed from the first page. The [direct fixtures](contexts.h) still check the two LCD sources independently.')]:
        out+=['## '+label,'',explanation,'']
        for k in sorted(k for k in runs if kind(k)==label):
            s=runs[k]
            count=sum(r[1]==k for group in data.values() for r in group)
            out += [f'<a id="capture{k}"></a>','',f'### [${k}](added.md#os{k}) · {notes[k][0]}','',notes[k][2],'',
                    f'**{count} matched** across all runs. Selected session `{s}` follows. Register pairs are hexadecimal.','',
                    '| Step | Predecessor | Entry AF BC DE HL IX | End PC | End AF BC DE HL IX | Changed RAM bytes |','|---|---|---|---|---|---|']
            for r in rows(k):
                source=r[3][:2]+':'+r[3][2:] if r[3]!='000000' else 'RAM harness'
                out.append(f'| {r[2]} | {source} | `{" ".join(r[5:10])}` | {r[10]} | `{" ".join(r[11:16])}` | {r[17]} |')
            out.append('')
            if label=='TI app replay':
                out+=['In CATALOG, highlight abs( and press + for help, then ENTER to paste. On MathPrint home, moving left into the template and entering 2 produced the result 2. In Y=, the same action with X put the absolute value of X in Y1. In Classic, the app pasted abs( as text.','',
                      '| Other app session | Step | Caller | Entry AF BC DE HL | End AF BC DE HL |','|---|---|---|---|---|']
                for other in ('catalogY','catalogClassic'):
                    more=[r for r in data[other] if r[1]==k]
                    assert len(more)==int(other!='catalogClassic' or k=='53F8')
                    for r in more:
                        out.append(f'| {other} | {r[2]} | {r[3][:2]}:{r[3][2:]} | `{" ".join(r[5:9])}` | `{" ".join(r[11:15])}` |')
                    if not more:out.append(f'| {other} | — | No call | — | — |')
                out.append('')
    Path('ti84plus/callers.md').write_text('\n'.join(out).rstrip('\n')+'\n')
