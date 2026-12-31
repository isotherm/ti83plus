"""Check direct reachability and actual TilEm solver dispatches and returns."""
from solverruns import app,out,keys,cases,db,cache
from solverflow import analyze
from appflow import decode
from appscan import payload,sha256
from appdata import read_trace
from pathlib import Path
from collections import Counter,defaultdict
import json,re

raw=Path('.cache/ti-iso/software/PlySmlt2.8xk').read_bytes()
assert sha256(raw).hexdigest()==db['apps'][app]['sha256']
pages=payload(raw)
index=json.loads(Path('app-branches.json').read_text())
remaining={k for k,v in index['selectors'].items() if not v['runs']}
goal={k for k,v in index['selectors'].items() if v['paths'] and
      index['edges'][v['paths'][0]]['from'] in ('1:49C5','1:5037','1:511D')}
assert len(goal)==22 and goal<=remaining
sites={int(pc,16):k for k in goal for a,p,pc,t in db['selectors'][k]['sites'] if a==app}
allpc,options,states=analyze(pages,sites)
assert len(sites)==42 and not states[1].intersection(sites)
# MEM_EXEC reports interior bytes of prefixed instructions, including ED nn nn nn.
starts=states[1]
inner={i for a in starts if pages[1][a-16384] in (0xdd,0xfd,0xcb,0xed)
       for i in range(a+1,16384+decode(pages[1],a-16384)[0])}
targets={'3':{k:v['target'] for k,v in json.loads(Path('evidence.json').read_text()).items()},
         '4':dict(line.split()[:2] for line in (cache/'dispatch').read_text().splitlines())}
def addr(s):return s[:2]+':'+s[2:]
def num(x):return int(x,16)
def verify(k,x,y):
    before,after=x[-3],y[-3]
    if k=='4261':
        assert x[7][:2]+x[7][4:18]==y[7][:2]+y[7][4:18] and num(x[7][2:4])-2==num(y[7][2:4])
        return 'OP1 exponent decreased by two. Sign and mantissa stayed fixed.',[x[7][:18],y[7][:18]]
    if k=='4405':
        assert before[4:8]==after[4:8] and before[8:44]==y[7][:18]+after[44:]
        return 'FPS−36 and FPS−27 supplied OP1 and OP2. FPS stayed fixed.',[before[4:8],before[8:44],y[7][:18]+after[44:]]
    if k=='4399':
        assert num(before[4:8])-9==num(after[4:8])
        return 'FPS decreased by nine bytes.',[before[4:8],after[4:8]]
    if k=='463F':
        i=num(x[3])
        assert i in (1,2) and before[8:12]=='0200'
        pair=before[12+36*(i-1):12+36*i]
        assert pair[:18]==y[7][:18] and num(y[3])==num(before[4:8])+2+i*18
        return 'HL selected a complex list element. Its real component reached OP1 and HL advanced past both components.',[before[4:8],x[3],pair,y[7][:18]]
    if k=='4297':
        assert x[7][:4]=='0224' and y[17][:2]=='82'
        return 'OP1 named a temporary matrix. The VAT type byte at returned HL had bit 7 set.',[x[7][:8],y[3],y[17][:2]]
    # Check the named operand, the physical slot and the direction independently.
    name=db['selectors'][k]['name']
    write=k>='4700'
    pattern=r'CPYO(\d)TOES(\d+)' if write else r'CPYTO(\d)ES(\d+)'
    op,depth=map(int,re.fullmatch(pattern,name).groups())
    source,window=(x,before) if write else (y,after)
    operand={1:source[7][:18],2:window[22:],3:source[22][:18]}[op]
    slot=(after if write else before)[4:22]
    assert len(operand)==18 and slot==operand and before[:4]==after[:4]
    assert num(y[1])==9*depth and num(y[2 if write else 3])==num(before[:4])-9*depth
    assert num(y[3 if write else 2])==0x8481+11*(op-1)
    direction=f'OP{op} → ES{depth}' if write else f'ES{depth} → OP{op}'
    return direction+'. Nine bytes matched and the expression stack pointer stayed fixed.',[before[:4],operand,slot]

trials={}
results=defaultdict(list)
notes={}
counts=defaultdict(Counter)
for m,label,control in cases():
    tag=f'{m}-{label}-{control}'
    f=out/tag
    bank='14' if m=='3' else '28'
    ui='15' if m=='3' else '29'
    log=[line.split() for line in (out/(tag+'.flags')).read_text().splitlines()]
    trial=trials[tag]={'writes':[],'entries':[],'gates':{},'exits':[]}
    current=0
    for v in log:
        event,step,pc=v[:3]
        if event=='W':
            assert num(v[3])==current
            current=num(v[4])
            if not control:
                assert v[5:7]==[{'4159':'415D','4754':'4758'}[pc[2:]],'89F0']
                assert pc[:2]==bank and current==(num(v[3])|1 if pc[2:]=='4159' else num(v[3])&~8)
                if pc[2:]=='4754':assert v[8]=='404E'
                counts[m][pc[2:]]+=1
            trial['writes'].append(v)
        elif event=='X':
            assert control and current==num(v[3]) and num(v[4])==current^({'4754':8,'4159':1}[pc[2:]])
            current=num(v[4])
            trial['writes'].append(v)
        elif event=='D':
            assert control==25 and pc=='5BF5'
            trial['writes'].append(v)
        elif event=='P':
            assert num(v[3])==current
            if pc in ('4047','4013'):
                assert v[6]==ui+{'4047':'6102','4013':'610B'}[pc]
                trial['entries'].append(v)
            assert pc!='4261'
            if pc=='4265':assert v[6]==bank+'415D' and v[7]=='4160'
            if pc in ('49C5','5037','511D'):
                bit=8 if pc=='49C5' else 1
                assert bool(num(v[4])&64)==(current&bit==0)
                trial['gates'][pc]=trial['gates'].get(pc,0)+1
                if not control:
                    assert current==1
                    counts[m][pc]+=1
            if not control:counts[m]['visits '+pc]+=1
        elif event=='U':
            assert num(v[3])==current
            trial['exits'].append(v)
        else:raise AssertionError(v)
    if not control:
        seen={i+16384 for i,hit in enumerate((out/(tag+'.map')).read_bytes()[-16384:]) if hit}
        assert seen<=starts|inner,(tag,seen-(starts|inner))
        assert not seen.intersection(sites)
        assert [v[2] for v in trial['exits']]==['6102','6105','610B','610E']*(len(trial['entries'])//2)
        assert len(trial['entries'])%2==0
        if label=='twice':assert [v[3:5] for v in trial['writes']]==[['00','00'],['00','01'],['01','01'],['01','01']]
        assert [v[2] for v in trial['entries']]==['4047','4013']*(len(trial['entries'])//2)
        assert not any(line.split()[2] in remaining for line in f.read_text().splitlines() if line.startswith('E '))
        continue
    trace=read_trace(f)
    for k,site,dest,step,j,x,e,y in trace:
        if k not in remaining:continue
        assert [app,1,site[2:],'RST'] in db['selectors'][k]['sites'] and site[:2]==bank
        assert not j and addr(dest)==targets[m][k] and y and x[6]==y[6],(tag,k,site)
        if k in goal:assert num(site[2:]) in states[1^(control&9)]
        note,proof=verify(k,x,y)
        assert notes.setdefault(k,note)==note
        results[k].append([tag,addr(site),addr(dest),step,x[:7],e[:7],y[:7],proof])
    if control==25:
        assert sum(v[0]=='D' for v in trial['writes'])==1
        assert any(k=='4225' and site[2:]=='5BF8' and num(y[0])&64 for k,site,_,_,_,x,e,y in trace)
        assert any(k=='4261' for k,*_ in trace)
print(len(trials),"solver trials and",sum(map(len,results.values())),"controlled returns")
assert set(results)==goal|{'4297','4399','463F'}
assert sum(not t.endswith('-0') and any(e[2]=='610E' for e in r['exits']) for t,r in trials.items())==116
assert sum(not t.endswith('-0') and any(e[2]=='6133' for e in r['exits']) for t,r in trials.items())==10
assert len({r[1][3:] for k in goal for r in results[k]})==37
assert len(trials)==290 and sum(map(len,results.values()))==1526
for m in '34':
    assert [counts[m][pc] for pc in ('4754','4159','49C5','5037','511D')]==[71,70,229,134,70]
    assert all(any(v[0][0]==m for v in results[k]) for k in results)
    assert {int(v[4],16) for tag,r in trials.items() if tag[0]==m and tag.endswith('-0') for v in r['exits'] if v[2]=='6102'}==set(range(1,11))
    assert {int(v[5],16) for tag,r in trials.items() if tag[0]==m and tag.endswith('-0') for v in r['exits'] if v[2]=='6102'}=={0,1,2}
    for d in range(2,11):
        for path,fmt in [('default','00' if d<=3 else '01'),('alternate','01'),('polar','02')]:
            assert trials[f'{m}-{path}{d}-0']['exits'][0][4:6]==[f'{d:02X}',fmt]
    assert all(v[2]!='4013' or v[3]=='01' or tag[2:-2]=='linear' for tag,r in trials.items()
               if tag[0]==m and tag.endswith('-0') for v in r['entries'])
# The control value is a mask of the bits inverted after the application's writes.
selectors={}
for k,runs in sorted(results.items()):
    observed=sorted({int(r[0].split('-')[2]) for r in runs})
    assert (k=='4261')==(observed==[25])
    selectors[k]={'class':'solver control','primary':k in goal,'check':notes[k],'runs':runs,'controls':observed,
                  'sites':{f'{pc:04X}':[v for v in states if pc in states[v]] for pc in sites if sites[pc]==k}}
from remoteruns import folder,routes
peer={}
for tag in ['3-73','3-23','4-73','4-23','3-keypad','4-keypad','world1','world5','world9','offline']:
    f=folder/tag
    m='4' if '-' not in tag else tag[0]
    a=app if '-' in tag else 'efd47fed5f6c'
    lines=f.read_text().splitlines()
    markers=[v for v in lines if v.startswith(('K ','T ','B ','F '))]
    reply=''.join(v.split()[1] for v in markers if v.startswith('B '))
    hits=[r for r in read_trace(f) if r[0] in remaining]
    peer[tag]={'events':markers,'app':a,'model':m}
    if tag=='offline' or tag.endswith('keypad'):
        assert not reply and not hits
        if tag=='offline':assert 'T 295217 0342' in markers[0]
        continue
    (k,site,dest,step,jump,x,e,y),=hits
    assert [a,0,site[2:],'RST'] in db['selectors'][k]['sites']
    assert not jump and y and y[6]==x[6] and targets[m][k]==addr(dest)
    if tag.startswith('world'):
        assert k=='4A1A' and reply=='73560000' and site=='295219'
        assert markers[1].startswith('T 295217 01') and markers[-1].endswith(f' 0{tag[-1]} 00')
        assert y[0][:2]=='05'
        note='With a remote key pending, World Geography saw port $00 read $01 and called keyscnlnk. The peer received one ACK.'
    else:
        assert k=='4EF1' and site[2:]=='4E53' and reply=='73560000'*2
        pcs=[v.split() for v in markers if v.startswith('T ')]
        assert any(v[1] in ('1C51CA','3C510D') and v[3:] == ['00','05','00'] for v in pcs)
        assert [(v[1][2:],v[3]) for v in pcs if v[1][2:] in ('4E42','4E45','4E53')][:4]==[('4E42','00'),('4E42','20'),('4E45','20'),('4E53','00')]
        entry=next(i for i,v in enumerate(lines) if v.startswith('E ') and v.split()[2]==k)
        assert sum(v.startswith('B ') for v in lines[:entry])==4
        note='PlySmlt2 cleared the pending key flag and sent a second ACK after TI-OS acknowledged the remote key packet.'
    row=selectors.setdefault(k,{'class':'link peer','check':note,'runs':[]})
    row['runs'].append([tag,addr(site),addr(dest),step,x[:7],e[:7],y[:7],reply])
assert set(selectors)<=remaining and len(selectors)==27
report={'app':db['apps'][app]['sha256'],'keys':keys,'world_keys':routes['menu'],'peer':peer,
        'registers':'AF BC DE HL IX IY SP','fields':'trial site target step before entry return evidence',
        'direct_pcs':len(allpc),'constrained_pcs':{n:len(s) for n,s in states.items()},
        'conditions':{bit:[f'{pc:04X}' for pc in pcs] for bit,pcs in options.items()},
        'trials':trials,'selectors':selectors}
Path('app-solver.json').write_text(json.dumps(report,separators=(',',':'),sort_keys=True)+'\n')
print('Control outcomes',Counter('complete' if any(v[2]=='610E' for v in r['exits']) else 'handler' if any(v[2]=='6133' for v in r['exits']) else 'no continuation' for tag,r in trials.items() if not tag.endswith('-0')))
print('Observed sites',len({r[1][3:] for k in goal for r in results[k]}))
def link(k):
    name=db['selectors'][k]['name']
    return f'<a id="solver{k}"></a>[${k}](calls/{k[:2]}.md#s{k}) `{name}`'
def rows_for(keys):
    for k in sorted(keys):
        v=selectors[k]
        runs=v['runs']
        def priority(r):
            tag=r[0]
            if 'controls' not in v:return 0
            _,label,mask=tag.split('-')
            return int(mask),len(report['keys'][label].split()),tag
        samples=[]
        for model in '34':
            hits=[r for r in runs if peer.get(r[0],{}).get('model',r[0][0])==model]
            if hits:
                sample=min(hits,key=priority)
                samples.append(f'{len(hits)} · `{sample[2]}`')
            else:samples.append('—')
        tag,site,*_=min(runs,key=priority)
        yield f'| {link(k)} | `{tag}` · `{site}` | {samples[0]} | {samples[1]} | {v["check"]} |'
table=['| Selector | Example trial and app PC | 1.16 count and ROM | 2.53MP count and ROM | Checked effect |','|---|---|---|---|---|']
lines=['''# Which paths can PlySmlt2 take?

[Reference](README.md) · [Earlier branch trials](app-branches.md) · [Traces, checks and key sequences](app-solver.json) · [Reproduction](ti84plus/README.md#solver)

**No tested mode in TI’s PlySmlt2 2.00 selected the other arithmetic paths.** In the disc build, both direct entry points on the second page are accounted for. The normal solver clears bit 3 of xapFlag0 and sets bit 0 before entering its main calculation. The other entry handles the result after the solve. All 22 selectors ran in separate experiments that changed calculator state. These controls establish what the skipped instructions do. They do not establish a user-selectable mode.

Two other selectors, $4EF1 and $4A1A, ran with ordinary app code and an emulated link peer. That brings the three earlier passes and this study to **206 of 360** selectors with matching bytes observed through unmodified app execution. Of the 149 outstanding after the branch trials, **147 remain without a natural TI entry trace**, including the 25 controls below.

## Who writes xapFlag0?

The TI include defines xapFlag0 at IY+46 decimal. IY was $89F0, so the watched byte was $8A1E. Page 0 is the UI and page 1 is the solver, mapped at $14 on 1.16 or $28 on 2.53MP. TilEm’s memory-write breakpoint fires after the store, including a store that leaves the byte unchanged. The recorder uses the preceding instruction address for the extra callback inside FD CB instructions.

| Step | App address | Instruction or operation | Consequence |
|---|---|---|---|
| Solve | 0:6102 | RST $28 with local vector $0084 | The header at 0:4084 selects 1:4047. |
| Initialize | 1:404B | CALL $4754 | RES 3,(IY+$2E) writes $8A1E. The saved return address was $404E. |
| Select calculation | 1:4159 | SET 0,(IY+$2E) | The next instruction calls $4265 and returns to $4160. Linear input bypassed this step. |
| Alternate entry | 1:4261 | RES 0,(IY+$2E) | A RET at $4260 prevents fall-through. No direct app call, jump or header vector selects this entry. |
| Return to UI | 0:6105, 0:610B | Store the result name and use vector $0087 | The descriptor at 0:4087 selects 1:4013. The UI resumes at 0:610E. |

**The address collision at $4261 matters.** The bytes at 1:5C00 are EF 61 42. RST $28 consumes the following word as the OS selector FDiv100. This does not transfer to the app instruction at 1:4261. No instruction in either app page directly sets bit 3 using the indexed SET encoding.

### What the mode trials covered

On each model, 76 keypad trials produced 71 paired visits to the solver and result routine. The simultaneous-equation route and five attempted coefficient sequences (`odd`, `imaginary`, `imag3`, `imag4` and `imag5`) never entered the polynomial solver. One trial solved twice without restarting. The second invocation started at $01. Both writes stored $01 again. A trace that logged only changes would miss both instructions.

The matrix used orders 2–10 with coefficients 1, 2, intervening zeros and 3. At 0:6102 the selected order was in $9872 and the format in $9873. The REAL, a+bi and polar selections gave $00, $01 and $02 at orders 2 and 3. Orders 4–10 started at $01 and trying Left on the format row still yielded $01. Polar gave $02. Other runs exercised a linear equation, repeated and zero roots, signed coefficients, number display settings and reentry. The linear solve reached 1:4013 with $00 without visiting the three tests below.

| Test | Required for the earlier candidate path | Observed per model |
|---|---|---|
| 1:49C5 after CALL $474F | Bit 3 set, JP NZ to $5608 | 229 visits, bit 3 clear |
| 1:5037 after CALL $5D0E | Bit 0 clear, continue at $5039 | 134 visits, bit 0 set |
| 1:511D after CALL $5D0E | Bit 0 clear, continue at $5120 | 70 visits, bit 0 set |

The [direct branch analysis](ti84plus/solverflow.py) walks 2,972 possible instruction starts from both vectors with unresolved conditions left open. Removing either the call at $404B or the SET at $4159 cuts off all 42 sites for the 22 selectors. Applying the known BIT results at 27 immediate conditional consumers leaves 1,451 instruction starts and **none of the 42 sites**. All page-1 execution callbacks in the natural trials fit this smaller set or the interiors of its prefixed instructions. This is a result about the direct paths in this build. An external caller, code using a constructed return address or another release could behave differently. The flag byte is designated for external applications. No TI meaning for these two bits is assumed.

## Link activity that reached two other calls

**PlySmlt2** · Instead of pressing ENTER on the splash screen, send the remote key packet `73 87 05 00` or `23 87 05 00` over the emulated GrayLink cable. TI-OS sent `73 56 00 00`, stored kEnter at $8444 and set bit 5 of $8A0F at 1C:51CA or 3C:510D. When the app next checked the keyboard, 0:4E42 fell through. The app cleared the flag at $4E45 and called SendAck at $4E53. The peer received the same four-byte ACK a second time. Physical ENTER alone produced no app SendAck.

**World Geography** · On 2.53MP the peer began sending at 0:5213 immediately before IN A,($00). This timing was synchronized to the app PC. Neither register state nor input port values were forced. With the cable idle the read gave $03 and JR Z skipped the call. With the peer active it gave $01 and the app called keyscnlnk. Three packets supplied key codes $01, $05 and $09. The byte at $8444 followed each packet while returned A stayed $05. Do not infer the incoming key from A in these examples.
''',*table,*rows_for(['4A1A','4EF1']),'''
## Controlled tests of the 22 selectors

The control executable changes the byte **after** an app write, without editing ROM, moving PC or forcing the branch flags. The last number in each trial tag identifies the intervention. 1 clears bit 0 after SET. 8 sets bit 3 after RES. 9 does both. The initial number is the model, 3 for 1.16 or 4 for 2.53MP. The middle name identifies a key sequence in the index.

Those three controls reached 21 selectors. For **$4261** a second condition remained. At $5BF5 the app calls CSub, then CkOP1C0 at $5BF8. A nonzero difference skips FDiv100. Control 25 also copied the two stacked components to OP1 and OP2 once before CSub. Subtraction produced complex zero and the app took the zero case. The subsequent real operand came from FPS2. Its exponent stepped from $81 to $7F to $7D with the mantissa intact.

In 138 control trials, 116 reached 0:610E, ten entered the error handler at 0:6133 and twelve did not reach either continuation within the observation window. Some of the latter showed further OS writes after the solver had returned to the result routine. These artificial states are unsuitable as evidence for correct roots. All 1,526 sampled BCALLs across both tables of controls returned to the expected app page, PC and SP. The recorder samples at most two dispatches per site per run.

For the original 22 selectors the controls exercised 37 of 42 sites. The remaining sites are $569A ($46A5), $5264 ($46C3), $5270 ($46D2) and $526D and $5276 ($4732). A selector can have more than one route. For example, $46CC ran with either bit changed.
''',*table,*rows_for(goal),'''
## Three more calls reached in those controls

These selectors originally had different preferred paths. The measurements below came from the same solver experiments and are also excluded from natural coverage.
''',*table,*rows_for(set(results)-goal),'']
Path('app-solver.md').write_text('\n'.join(lines))
