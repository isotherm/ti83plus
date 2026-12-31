"""Publish case outcomes without interpreting arbitrary scratch registers as contracts."""
import json
from pathlib import Path
from image import cache
root=Path('ti84plus')

def compare(intro,changed,names):
    flag_notes=(root/'flag_notes.txt').read_text().splitlines()
    flag_ids={row.split('|')[0] for row in flag_notes}
    notes={}
    for line in (root/'findings.txt').read_text().splitlines():
        ids,note=line.split('|')
        for k in ids.split():
            assert k not in notes
            notes[k]=note
    records=json.loads((cache/'comparison.json').read_text())
    assert set(records)=={k for k in changed if not changed[k]} and notes.keys()<=records.keys()
    ui=(cache/'ui.detail').read_text().splitlines()
    for k,start,result in [('474A','03:4056 5654','5654 0003 0601 0106 '+b'WINDOW          \x20Xmin=\x1a10'.hex().upper()),
                           ('49F9','37:5BD0 63A8','63A8 1E00 9D6C 0000 '+'20'*32)]:
        assert any(l.startswith('start '+k+' ') and start in l and ui[i+1].startswith('result '+k+' '+result) for i,l in enumerate(ui))
    out=intro('451 changed entry blocks beyond simple relocations')
    out+=['The [shared index](shared.md) compares the code. This table compares **observed outcomes**. Start with the exceptions, then check the rows where the selected assertions matched. A match covers the specific inputs and outputs checked. It cannot rule out differences on other paths.','',
          'The [replay harness](replay.py) ran 926 examples on both models. All 926 passed on 1.16. On 2.53MP, 844 passed the same assertions. Two graph examples required a longer instruction budget. Another 79 examples use 1.16 program counters and six require the older archive layout. The separate [adaptations](ports.py) passed 142 checks, including revised expectations and replacement checkpoints. These counts overlap. They cannot be added to obtain a pass rate.','',
          'Each row links to both physical addresses. **Original** and **Adapted** give passes / attempts. The last column lists unmatched original examples by their one-based position in the selector’s [case list](../cases.json), including skipped checkpoints and archive cases. Source locations identify the fixture. The old tests use synthetic RAM or a closed TI-83 Plus home screen, sometimes with a complete old editor state overlaid. Selected failures were repeated with both 2.53MP home snapshots, first with the update alone and then with the replacement boot fixture. The six 1.16 archive records were replaced by [native round trips](archive.h) outside the replay totals. The [installed model tests](menu_query.h) also recreate the program and menu state. [Targeted probes](changes.h), [service tests](services.h) and the [native MODE and WINDOW run](run.sh) supply independent checks.','',
          'Link tests synchronized the peer at $6BF4 and $6C03. Some stale inputs caused TilEm execution or read warnings at $42A6, $44F2, $45DF, $4A6E, $4E7C and $5080. Port warnings also occurred at $44F8, $5008, $50B3 and $50B6. The emulator’s protections were left in place.','']
    out+=['**Beyond the assertions.** In 177 passing examples across 105 selectors, at least one of A, F, BC, DE, HL, IX, IY or the LCD image still differed. The table gives the first example and covers further differences in the [case details](observations.md). F includes undocumented flag bits. Scratch registers, addresses and flags can change even when the promised result is preserved. Follow-up [paired tests](paired.py) confirmed additional state changes at $4345, $4348, $4F72 and $4F75.','']
    details=intro('individual differences in the paired examples')
    details+=['[Summary and test conditions](comparison.md) · [Original case definitions](../cases.json)','','The arrow points from 1.16 to 2.53MP. For a missed assertion it compares the expected result with the observed result. A missing return is recorded without interpreting registers at the time limit. For a passing example it compares the final register values and LCD pixels directly. All numbers except case indices are hexadecimal. Checkpoints in adapted tests may precede a return.','','| Selector | Case | Original run | Observed difference | Adapted or native test |','|---|---|---|---|---|']
    groups=[[],[],[]]
    totals=[0]*4
    for k,v in sorted(records.items()):
        cells=[]
        for i,field in enumerate(('diff','retest')):
            results=[r[field] for r in v if field in r]
            hits=results.count([])
            totals[2*i]+=hits
            totals[2*i+1]+=len(results)
            cells.append(f'{hits}/{len(results)}' if results else '—')
        assert any('diff' in r or 'retest' in r for r in v)
        gaps=[str(r['n']) for r in v if r.get('diff')!=[]]
        if gaps:assert k in notes,k
        refs=', '.join(dict.fromkeys(r['source'] for r in v))
        why=notes.get(k,'Selected assertions matched.')
        if k in flag_ids:
            why+=f' [Flag analysis](comparison.md#flags{k}).'
        other=[r for r in v if r.get('other')]
        for r in v:
            if 'skip' in r:
                state='Skipped'
                delta=r['skip']
            elif r['diff']:
                state='Miss'
                delta='No expected exit' if r['diff'][0].startswith('exit ') else ', '.join(r['diff'])
            elif r['other']:
                state='Passed'
                delta=', '.join(label+' '+val for label,val in r['other'].items())
            else:continue
            result='Passed adaptation' if r.get('retest')==[] else '—'
            if 'mp' in r:
                result=', '.join(mode+(' missed' if r[key] else ' passed') for mode,key in [('MathPrint','mp'),('Classic','classic')])
                result='Update only — '+result+'. Installed — '+', '.join(mode+(' missed' if r[key] else ' passed') for mode,key in [('MathPrint','mpboot'),('Classic','classicboot')])
            if r.get('skip')=='archive layout':result='[Native round trip passed](archive.h)'
            if k=='4E7C':result+=' · [Native program passed](menu_query.h)'
            if k=='45DF':result='[Native menus passed](menu_query.h)'
            details.append(f"| <a id=\"obs{k}-{r['n']}\"></a>[${k}](comparison.md#diff{k}) | {r['n']} | {state} | {delta} | {result} |")
        if other:
            r=other[0]
            why+=f" [Case {r['n']}](observations.md#obs{k}-{r['n']}) also differed in "+', '.join(r['other'])+'.'
        gaps=[f'[Case {n}](observations.md#obs{k}-{n})' for n in gaps]
        groups[0 if gaps or k in notes else 1 if other else 2].append(f'| <a id="diff{k}"></a>[${k}](shared.md#os{k}) {names[k]} | {cells[0]} | {cells[1]} | {why} | {refs} · {", ".join(gaps) or "—"} |')
    assert totals==[844,926,142,142],totals
    (root/'observations.md').write_text('\n'.join(details)+'\n')
    assert sum(bool(r.get('other')) for v in records.values() for r in v)==177
    assert sum(any(r.get('other') for r in v) for v in records.values())==105
    flags=[]
    flag_bytes={}
    for k,v in sorted(records.items()):
        for r in v:
            fields=r.get('other',{})
            if 'F' not in fields:continue
            before,after=(int(f,16) for f in fields['F'].split('→'))
            flag_bytes[k,r["n"]]=before,after
            bits=before^after
            flags.append((k,r['n'],bits))
    changed_flags=[(k,n,bits) for k,n,bits in flags if bits&0x41]
    cases={}
    for k,n,bits in changed_flags:
        old,new=flag_bytes[k,n]
        delta=', '.join(('' if old&bit else 'N')+name+'→'+('' if new&bit else 'N')+name
                        for bit,name in [(64,'Z'),(1,'C')] if bits&bit)
        cases.setdefault(k,[]).append(f"[{n} ({delta})](observations.md#obs{k}-{n})")
    incidental=sum(not bits&0xd7 for _,_,bits in flags)
    out += ['## Zero and carry flags in passing examples','',
            f'F differed in {len(flags)} passing examples. In {incidental} of these only the undocumented flag bits changed. The following {len(changed_flags)} examples across {len(cases)} selectors changed Z or carry, which can affect a conditional jump immediately after the call. Check the input and the documented outputs before relying on either flag. Some examples stop at an internal checkpoint.','',
            '| Selector | Case and changed flags (1.16 → 2.53MP) |','|---|---|']
    assert set(cases)==flag_ids and len(changed_flags)==22
    for k,items in cases.items():
        out.append(f'| [${k}](comparison.md#flags{k}) {names[k]} | {", ".join(items)} |')
    out.append('')
    out+=['## Where the flags came from','',
          'The [paired instruction traces](flags.py) rerun those 22 examples and check the final F byte and the cited instruction in both ROMs. Each address identifies an instruction that contributes to the result or a common exit. A CALL can return flags that are incidental to the operation. The notes distinguish an observed branch from one identified in the ROM only.','',
          '| Selector | 1.16 | 2.53MP | Interpretation |','|---|---|---|']
    def loc(pc):return pc[:2]+':'+pc[2:]
    for line in flag_notes:
        k,old,new,note=line.split('|')
        assert k in cases
        for model,pc in [('3',old),('4',new)]:
            examples=[ch for ch in (cache/('flags'+model)).read_text().split('@')[1:] if ch.startswith(k+' ')]
            assert len(examples)==len(cases[k]) and all('\n'+pc+' ' in ch for ch in examples)
        out.append(f'| <a id="flags{k}"></a>[${k}](comparison.md#diff{k}) | {loc(old)} | {loc(new)} | {note} |')
    out.append('')
    for title,rows in zip(['Differences, adaptations and limitations','Assertions passed with other observed differences','Matching examples'],groups):
        out += [f'## {title} ({len(rows)})','','| Selector | Original | Adapted | What the evidence establishes | Fixture · exceptions |','|---|---|---|---|---|',*rows,'']
    (root/'comparison.md').write_text('\n'.join(out))

def trials(intro,seed):
    logs={}
    for mode in ('mp','classic'):
        for line in (cache/(mode+'.walk')).read_text().splitlines():
            path,regs,ram,n=line.split('|')
            k,arg,*calls=path.split()
            pc,sp,af,bc,de,hl,ix,steps=regs.split()
            state='return' if (pc,sp)==('9D8D','FF00') else 'error '+af[:2] if pc=='27F2' else 'stop '+pc
            logs[k,mode,arg]=state,af,bc,de,hl,ram.split(),calls
    assert len(logs)==8*len(seed)
    out=intro('Classic and MathPrint trials for 149 added selectors')
    out+=['[Harness](walk.c) · [Specific assertions](services.h)','',
          'Each run starts from a fresh copy of the model 4 home RAM after closing the editor with $476E. AF starts with A = 0, 1, 2 or 3 and F = 0. BC = 3, HL = $A000, DE = $A100, IX = $A200, IY = $89F0. The operating system dispatches the actual selector. These are exploratory inputs. A normal return alone does not validate an operation.','',
          'These trials use the OS update alone. With the [installed test image](menu_query.h), $52FC also returned normally for A = 1–3. For $5266 only, B starts at $2A for the application search. The four outcomes in each column follow A in ascending order. R means return to $9D8D with SP = $FF00. Other outcomes show A at the error handler or the PC at a stop (context transfer, halt, RAM execution or 400,000 steps). The sample shows MathPrint A = 0 at that boundary, followed by up to three changed bytes in $8000–$FDFF. These may be scratch or dispatcher writes. TilEm warned about port input for $50F2, $5290, $5293 and $530E. Treat those results as inconclusive.','',
          '| Selector | MathPrint | Classic | AF BC DE HL | RAM address and byte |','|---|---|---|---|---|']
    for k in seed:
        def states(mode):
            a=[logs[k,mode,f'{v:02X}'][0].replace('return','R') for v in range(4)]
            return a[0]+' × 4' if len(set(a))==1 else ', '.join(a)
        _,af,bc,de,hl,ram,_=logs[k,'mp','00']
        out.append(f'| <a id="trial{k}"></a>[${k}](added.md#os{k}) | {states("mp")} | {states("classic")} | {af} {bc} {de} {hl} | {" ".join(ram[:3]) or "—"} |')
    (root/'trials.md').write_text('\n'.join(out)+'\n')
