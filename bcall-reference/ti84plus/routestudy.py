"""Check and publish follow-up observations independently of the baseline study."""
import json
from pathlib import Path
from collections import Counter
from routes import routes,db,pending,trials
from corpus import cache,packages
from appflow import first_edge
images={a[:12]:pages for a,(pages,names) in packages().items()}
from routechecks import verify

sites,records=json.loads((cache/'analysis.json').read_text())
assert set(sites)==set(records)==set(pending)
assert sum(map(len,sites.values()))==1419
labels={'entry':'Executed','path':'Branch path','table':'Pointer table','stub':'Stub sequence','operand':'Operand','overlap':'Branch byte','data':'Data likely','unknown':'Unresolved'}
def name(a):
    return db['apps'][a]['sources'][0].split('!')[-1].split('/')[-1].replace('|','&#124;')
def addr(site):return site[:2]+':'+site[2:]
def link(k):
    page=f'calls/{k[:2]}.md#s{k}' if k<'50EC' or k>='8000' else 'ti84plus/added.md#os'+k
    return f'<a id="route{k}"></a>[${k}]({page}) `{pending[k]["name"]}`'
data={}
live=[]
static=[]
for k in sorted(sites):
    assert sorted((a,p,pc) for _,a,p,pc,_,_ in sites[k])==sorted((a,p,pc) for a,p,pc,_ in pending[k]['sites'])
    chosen=min(sites[k],key=lambda s:(list(labels).index(s[0]),len(s[4])))
    status,a,p,pc,chain,why=chosen
    row=data[k]={'class':labels[status],'sites':sites[k],'runs':[]}
    samples=records[k]
    assert bool(samples)==(status=='entry')
    if samples:
        counts=Counter()
        for tag,site,step,jump,target,x,y in samples:
            app,model,route=tag.split('-')
            counts[model]+=1
            note=verify(k,site,jump,x,y)
            if note:assert row.setdefault('check',note)==note
            row['runs'].append([tag,site,step,target,'JUMP' if jump else 'RST',x[:7],y[:7] if y else None])
        tag,site,step,jump,target,x,y=min(samples,key=lambda s:(len(routes[s[0].split('-')[2]].split()),s[2]))
        app,m,route=tag.split('-')
        live.append(f'| {link(k)} | {name(app)} `{addr(site)}` · {route} · step {step} | {counts["3"]} | {counts["4"]} | {row["check"]} |')
    else:
        if status=='path':
            edge=first_edge(images[a],chain)
            why=f'{edge} at `{chain[0]}` to reach `{chain[1]}`. Path length {len(chain)-1}.'
            row['first_edge']=edge
        if status=='operand':
            why=f'Inside the instruction at `{chain[-1]}`. '+(why or 'The observed LD HL,$EF40 uses $EF as the high byte.')
        static.append(f'| {link(k)} · [Branch trial](app-branches.md#gate{k}) | {labels[status]} | {name(a)} `{p}:{pc}` | {why or "No trace or direct branch path. Check indirect dispatch or data use."} |')
counts=Counter(v['class'] for v in data.values())
assert sum(s[0]=='entry' for group in sites.values() for s in group)==197
assert len({v[0][:12] for group in records.values() for v in group})==33
for m,total,returned in [('3',1858,1850),('4',1947,1938)]:
    hits=[(k,v) for k,l in records.items() for v in l if v[0].split('-')[1]==m]
    assert (len(set(k for k,_ in hits)),len(hits),sum(bool(v[-1]) for _,v in hits))==(81,total,returned)
assert sum(1 for v in records.values() if any(r[-1] for r in v))==80
print(counts)
assert len(live)==83 and len(static)==168
assert sum(len(row['runs']) for row in data.values())==3805
assert sum(bool(run[-1]) for row in data.values() for run in row['runs'])==3788
assert sum(len(row['runs'])for k,row in data.items() if '4681'<=k<='4717')==2632
schema={'sites':'class code, app ID, zero-based page, PC, path of page:PC from observed instruction (for operand matches, ends at containing instruction), local evidence',
        'runs':'appID-model-route, mapped site, step, ROM target, form, registers before, registers after or null. AF BC DE HL IX IY SP. Model 3 = 1.16 and 4 = 2.53MP.',
        'classes':labels,'steps':'Hex TilEm key codes, 0 means wait. Step counts include boot and APPS. See apptrace.c for the initial sequence.'}
with Path('app-routes.json').open('w') as f:
    header=dict(schema=schema,keys=routes,trials=['%s-%s-%s'%c for c in trials()])
    print(json.dumps(header,indent=1)[:-2]+',\n "selectors": {',file=f)
    print(',\n'.join(f'  "{k}": '+json.dumps(row,separators=(',',':')) for k,row in data.items()),file=f)
    print(' }\n}',file=f)
out=['# Following app branches to undocumented BCALLs','',
'[Latest results for the remaining 168](app-branches.md) · [235-app baseline](app-callers.md) · [All paths, keys and registers](app-routes.json) · [Package IDs](app-sites.json) · [Reproduction](ti84plus/README.md#routes)','',
'The first scan left 251 selectors with matching bytes only. The follow-up checked each of their 1,419 candidate sites in 125 packages. Across 394 keypad runs, **83 more selectors reached their mapped ROM entry** at 197 distinct app sites in 33 packages. Including the original 102, that gives 185 selectors observed through normal app execution. Seven other selectors still have prepared tests only.','',
'| Model | Additional selectors | Dispatch samples | Matched returns |','|---|---:|---:|---:|',
'| TI-83 Plus 1.16 | 81 | 1,858 | 1,850 |','| TI-84 Plus 2.53MP | 81 | 1,947 | 1,938 |','',
'Every sample matched the ROM page and PC for its selector. AF, BC, DE, HL, IX and IY matched at dispatch. The stack was six bytes deeper at RST $28 destinations and unchanged at B_JUMP destinations. The 3,788 returns across 80 selectors matched the app page, next instruction and original SP. Fifteen B_JUMPs have no local return. Two dialog calls had no matched return before the run ended. Checks below cover the stated effects only.','',
'## Reproducing the useful paths','',
'* **PlySmlt2** · Dismiss the splash, choose Polynomial Root Finder, select order 1, then NEXT. Enter 2 and 4 and choose SOLVE. This reached $5077 with opcode $B0 and changed +4 to −4 in OP1. Quadratic and higher orders exercised expression-stack copies. All 2,632 sampled copies matched all nine operand bytes and left the stack pointer at ($9302) unchanged. ES0 here means the top entry, also called EST.',
'* **Graph3** · Dismiss the message, press Y= twice and choose 2 for differential equations. This enters the equation editor. Choose 3 instead and press GRAPH, then TRACE to reach the coordinate display. The standard mode alone missed those calls.',
'* **Norwegian language apps** · Select 1 to enable Norwegian, then open CATALOG with 2nd 0 and choose Tegn. It was first in nor83f on 1.16. Norsk v2.40 on 2.53MP required 20 Down presses. Press Right then Down in the symbol grid. Both ROMs loaded a 23-cell table, then selected cells 2 and 10 from cell 1. The app registered the CATALOG 2 hook through $4F8D. The callback tested A = 8, B = 5 or 6 and the selected catalog pointer before opening this grid.',
'* **Nspire8x** · Install usb8x below Nspire8x in the private 2.53MP image. Dismiss the splash and choose 6 (Dummy Test). After waiting, the app cleared the USB activity hook through $528D. No external USB device participated.',
'* **CBL/CBR** · After the splash, 2 opens Data Logger and 3 selects Ranger. Data Logger handed keys to the dialog by B_JUMP. Ranger used a different B_JUMP with HL pointing to its program name.',
'* **Chinese Help** · After the introduction, open MATH and press + for help. Closing help from a function menu took the branch at $40EC to $40F4. That reached $5053, $505F and $5065 on both models. The CATALOG route alone reached $5050.',
'* **EasyData** · Quit the disconnected prompt to reach $4CA2. Choosing None and File → Save As opened the name field but did not execute the nearby small-editor jump table. A visible text field alone does not prove which editor implements it.','',
'## New executions','',
'Counts are samples, limited to two dispatches per site per run. The example uses the mapped app page. The route name identifies the exact post-launch sequence in the [key index](app-routes.json). The machine-readable records retain each model’s physical destination.','',
'| Selector | Example caller and route | 1.16 | 2.53MP | What the trial checked |','|---|---|---:|---:|---|',*live,'',
'## Remaining matches','',
'Each row shows the strongest evidence for one selector. Other sites for that selector can have different explanations. Page zero here is the first page of the package. The [full index](app-routes.json) records the path for every candidate.','',
'| Best evidence | Selectors |','|---|---:|',*[f'| {label} | {counts[label]} |' for label in list(labels.values())[1:]],'',
'The [Z80 decoder](ti84plus/appflow.py) starts at observed app instruction addresses, follows direct calls and branches, and reads the three-byte page descriptors for app-local calls. It consumes inline operands of RST $28 and CALL $0050. A path can include untaken branches or a presumed return from a call. The first edge identifies where to inspect the condition or callee. It does not guarantee that the state is feasible. Indirect jumps, RAM copies and callbacks can hide valid callers.','',
'In PlySmlt2, the call at app page 1, $49C2 tests bit 3 of (IY+$2E) at $474F before JP NZ at $49C5. The path toward $46CC needs that bit set. A second group, including $46D5, needs a different test at $511A to return Z. The callee at $5D0E checks bit 0 of the same byte. These conditions identify where the sampled solver paths diverge. They do not establish which coefficients will take the later branches.','',
'EasyData has a run of B_JUMP stubs at $4850–$4869. Its pointer list skips $4855, so the apparent $4CC0 call has weaker support than its neighbors. In DataMate, the apparent $474A begins one byte into ConvOP1 ($4AEF). In Swords2, $48CD starts inside a load instruction. The apparent $802A in the math trainers uses the displacement byte of DJNZ. Such interpretations apply to the specific path and do not rule out a separate overlapping entry.','',
'| Selector | Evidence | Example page and PC | Control flow or data |','|---|---|---|---|',*static,'']
Path('app-routes.md').write_text('\n'.join(out))
