"""Publish a model-specific comparison from decoded instructions and TilEm logs."""
from collections import Counter,defaultdict
from pathlib import Path
import json,re
from image import cache,P

root=Path('ti84plus')
base=json.loads(Path('evidence.json').read_text())
sources=json.loads(Path('sources.json').read_text())
blocks=json.loads((cache/'blocks.json').read_text())
rom=(cache/'os.bin').read_bytes()
oldrom=Path('.cache/ti83plus.rom').read_bytes()
table=rom[59*P:60*P]
selectors=[f'{v:04X}' for v in range(0x4000,0x544c,3)]
shared=[k for k in selectors if k in base]
added=[k for k in selectors if k not in base]
assert len(shared)==1444 and len(added)==288 and list(blocks)==selectors
assert all(k in shared or k>='8000' for k in base)
assert table[0x144c:0x1451]==bytes.fromhex('fe03ca3555')
assert table[0x1377:0x137a]==bytes.fromhex('4c547b')
assert rom[0x28:0x2b]==bytes.fromhex('c3482a')
assert rom[0x2ab0]==0xc9
rows={}
locations=defaultdict(list)
for line in (cache/'dispatch').read_text().splitlines():
    k,addr,*out=line.split()
    i=int(k,16)-P
    page=table[i+2]
    pc=int.from_bytes(table[i:i+2],'little')
    assert addr==f'{page&63:02X}:{pc:04X}'
    assert k not in rows
    rows[k]=(addr,f'{page:02X}',out)
    locations[addr].append(k)
assert list(rows)==selectors
assert [k for k in shared if rows[k][2] and blocks[k][1][0]!='ret']==['4F2A','50E6']
assert [rows[k][2] for k in added[-3:]]==[['ret',x] for x in ('0044','42C5','42C4')]

def data(buf,address,n):
    p,a=(int(x,16) for x in address.split(':'))
    i=p*P+a%P
    return buf[i:i+n]

def anchor(k):
    return f'<a id="os{k}"></a>'

def url(k):
    return ('added.md' if k in added else 'shared.md')+'#os'+k

names={line[4:8]:line.split(chr(96))[1] for line in Path('quick-reference.md').read_text().splitlines() if line.startswith('| [$')}
notes={}
for line in (root/'roles.txt').read_text().splitlines():
    if line.startswith('#'):continue
    k,label,note=line.split('|')
    src=sources.get(k,{})
    name=label or src.get('wiki') or src['wilson'][0].lstrip('_')
    origin=[]
    if label:origin.append('Research')
    if src.get('wiki'):
        origin.append(f"[WikiTI{(' '+src['wiki']) if label else ''}](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:{k})")
    for w in src.get('wilson',[]):
        origin.append('Wilson'+(' '+w.lstrip('_') if w.lstrip('_')!=name else ''))
    notes[k]=(name,', '.join(origin),note)
seed=[]
for line in (root/'partial.txt').read_text().splitlines():
    k,note=line.split(' ',1)
    assert k not in notes
    notes[k]=(None,'Research',note)
    seed.append(k)
verified=set()
for line in (root/'verified.txt').read_text().splitlines():
    k,name,note=line.split('|')
    assert k in seed and k not in verified
    notes[k]=(name,'Research',note)
    verified.add(k)
assert notes.keys()==set(added)
assert not any(sources.get(k,{}).keys() & {'sdk','ti'} for k in added)

traces={}
for trial in ['mp','classic','wide']:
    log=defaultdict(list)
    for l in (cache/trial).read_text().splitlines():
        k,addr,prev,step,*regs=l.split()
        assert k in added and addr==rows[k][0] and k==locations[addr][0]
        log[k].append((prev,int(step),regs))
    for line in (cache/(trial+'.detail')).read_text().splitlines():
        if line.startswith('hit '):
            _,k,*counts=line.split()
            assert k==locations[rows[k][0]][0]
            log[k]=sum(map(int,counts))
    traces[trial]=log

def visits(k):
    first=locations[rows[k][0]][0]
    return [len(t[first]) if first in added else t.get(first,0) for t in traces.values()]
mp=traces['mp']
assert [int(row[2][0][:2],16) for row in mp['5350'][:4]]==[0x90,0x84,0x91,1]
assert [len(t['5350']) for t in traces.values()][:2]==[19,0]
assert traces['wide']['53BC'][0][0]=='34:60F3' and traces['wide']['53B9'][0][0]=='00:2AB0'
detail=(cache/'mp.detail').read_text().splitlines()
assert 'field 18 91 9DFD' in detail
parts=[l for l in detail if l.startswith('@ 30 ')]
assert '37:6F36 AF=1818 BC=0005 HL=848E' in parts[1] and 'src=848E 313233F63400' in parts[1]
assert '37:7164' in parts[2] and 'src=86F5 0600313233EF2E34' in parts[2]
assert '34:4DD7' in parts[3] and 'OP1=18FFFFF586 src=86F5 0600313233EF2E34' in parts[3]
wide=(cache/'wide.detail').read_text()
assert 'pen=0,3' in wide and 'src=61B4 040002060E060200' in wide
assert 'pen=91,3' in wide and 'src=61BC 0400040607060400' in wide
tested=set('5122 5146 5149 5155 5161 51A6 51F1 5200 5203 520F 5242 528A 528D 52E1 530B 5314 5317 531A 5329 5350 5371 5380 538F 53EF 53FB 541C 5434 543D 5443 5446 5449'.split())
tested.update(verified)
changes={
'45D3':'MenuCurrent ← $46 (was $45).',
'49E4':'Default error target now $27F2, still the $44DA entry.',
'4C6F':'A/B = $02/$35 (was $01/$10). Minor version is binary 53.',
'4F2A':'Immediate return. The former conditional transfer is absent here.',
'50E0':'Same instructions, different hardware. Model 4 returns Z, the 83 Plus returned NZ.',
'50E6':'Immediate return. The former variable request branch is absent here.'}
def intro(title):
    return [f'# Monochrome TI-84 Plus · {title}','','[2.53MP overview](README.md) · [Quick reference](quick.md) · [Added selectors](added.md) · [Shared selectors](shared.md) · [MathPrint traces](mathprint.md) · [ROM index](rom.md) · [Changed calls](comparison.md) · [Caller replays](callers.md) · [Trials](trials.md)','']

def code(k):
    return blocks[k][0][0]

# Explicit probe assignment avoids matching addresses used as data or as callees.
test_files={}
for file,keys in {
    'lists.h':'518B 51AC 51AF 51B2',
    'plots.h':'522A 523F 529F 52A2 52A8 52AB 52AE 52BA 52C6',
    'device.h':'50F2 5263 5266 5269 5290 5293 530E',
    'scroll.h':'5383 5392 53A1 53E6 53F2 5404 5419 5431',
    'focused.h':'51B5 51BB 51C1 51C4 51D6 51D9 51EE 5206 5209 520C 5212 52B4 52C3 5347 534A 53F8 53FE 5410 541F 5425',
    'state.h':'5215 5218 521B 521E 523C 524B 524E 52A5 52FC 532F 5341 534D 5359 536B 5374 537A 5395 5398 539B 53A4 53AA 53BF 53E3 53E9 540A 542E',
    'graph.h':'510D 518E 51A3 51F7',
    'walk.c':'52DE 53EC',
    'numeric.h':'50FE 511C 511F 514C 516A 5170 53E0',
    'display.h':'5104 5107 5113 5125 513A 52D8 5305 5188 5194 51D0 51F4 52DB 5323 5335 536E',
    'editor.h':'51DF 51E2 51E5 51E8 51EB 5239 5245',
    'fields.h':'50EF 50F5 50F8 5101 5134 513D 5140 51D3 522D 5257 5260 5308 5311 5365 53CB 53CE',
    'services.h':'5119 5197 519A 5230 526C 526F 5272 5275 5278 527B 527E 5281 5296 52B7 52C0 52CC 52F3 535F 5362 5368 53A7 5401 5413 5437',
}.items():
    for k in keys.split():
        assert k not in test_files
        test_files[k]=file
assert test_files.keys()==verified==set(seed)
# Describe the boundary of the evidence independently of the proposed name.
from caller_report import runs,kind,publish
assert set(runs)==set('510D 5134 513D 5140 518E 51A3 51B5 51BB 5206 520C 5215 5218 521B 521E 523C 524E 52A5 52C3 532F 5341 534A 534D 536B 5374 5398 539B 53A4 53AA 53E3 53F2 53F8 53FE 5410 5419 541F 5425'.split())
limits={k:kind(k) for k in runs}
assert limits.keys()<=verified
for label,keys in {
    'Simulated USB':'50F2 5290 5293 530E',
    'No peer':'50F5 50F8 5308',
    'No matching app':'50EF 5263 5266',
    'Default state only':'52FC',
}.items():
    for k in keys.split():
        assert k in verified and k not in limits
        limits[k]=label
scope='**Probe** means a specific test passed. The [caller replays](callers.md) distinguish keypad sessions, TI-BASIC parser runs and TI Catalog Help calls. Device labels identify missing hardware or application fixtures. **Default state only** means only the initial configuration was checked. Even an ordinary return covers only the inputs tested.'
solver=json.loads(Path('app-solver.json').read_text())['selectors']
branches=json.loads(Path('app-branches.json').read_text())['selectors']
followup=json.loads(Path('app-routes.json').read_text())['selectors']
study=json.loads(Path('app-sites.json').read_text())['selectors']
def study_link(k):
    row=study.get(k)
    if not row or not row['sites']:return ''
    if k in solver:
        label='Link peer' if solver[k]['class']=='link peer' else 'Altered solver state'
        return f'[{label}](../app-solver.md#solver{k})'
    if k in branches:
        runs=branches[k]['runs']
        label='2.53MP app trace' if any(r[0][13]=='4' for r in runs) else '1.16 trace only' if runs else branches[k]['classification']
        return f'[{label}](../app-branches.md#gate{k})'
    if k in followup:
        runs=followup[k]['runs']
        label='2.53MP app trace' if any(r[0].split('-')[1]=='4' for r in runs) else '1.16 trace only' if runs else followup[k]['class']
        return f'[{label}](../app-routes.md#route{k})'
    label='App traces' if row['samples'] else 'Candidate sites'
    if row.get('controlled'):label='Prepared caller' if not row['samples'] else 'App and prepared tests'
    return f'[{label}](../app-callers.md#app{k})'

a=intro('288 additions relative to TI-83 Plus 1.16')
a+=['All entries reached the listed physical address through RST $28. '+scope+' Source labels and provisional research names do not guarantee a calling convention. Counts are visits to the implementation, including internal calls, in the three [key sequences](mathprint.md).','']
a+=[' · '.join(f'[${k}xx](added.md#os{next(s for s in added if s.startswith(k))})' for k in ('50','51','52','53','54')),'']
for k in added:
    name,origin,role=notes[k]
    addr,page,_=rows[k]
    a.extend([anchor(k),f"## ${k} · "+(f'`{name}`' if name else 'Partial')+'','',role,'',
              f"**Physical ROM** [`{addr}`](rom.md#p{addr.replace(':','')}) · **Page byte** `${page}` · **Name / note source** {origin}"+(' · **Probe** passed' if k in tested else '')+(f' · **{limits[k]}**' if k in limits else ''),'',
              f'**Entry** `{code(k)}`',''])
    if study_link(k):a.extend([study_link(k),''])
    if k in seed:
        test=test_files.get(k)
        extra=' · [Caller and layout tests](layout.h)' if k in ('5437','53BF','51E5') else ''
        if k=='52FC':extra=' · [Menu caller and boot fixture](menu_query.h)'
        if k in runs:extra+=f' · [Caller replay](callers.md#capture{k})'
        a += [f'[Eight exploratory calls](trials.md#trial{k})'+(f' · [Targeted test]({test})' if k in verified else '')+extra,'']
    aliases=[s for s in locations[addr] if s!=k]
    if aliases:
        a+=['**Same implementation** '+', '.join(f'[${s}]({url(s)})' for s in aliases)+'. Visits cannot identify a unique selector.','']
    counts=visits(k)
    if any(counts):
        sites=sorted({p for t in traces.values() for p,_,_ in t[k]})
        previous=' Previous instructions at '+', '.join(f'`{p}`' for p in sites)+'.' if sites else ''
        a.extend([f'**Stock visits** MathPrint {counts[0]}, Classic {counts[1]}, wide field {counts[2]}.'+previous,''])
    if k in '5350 537D 5380 538F 53B9 53BC 53C8 543D'.split():
        a+=['[Registers, example and caller context](mathprint.md)','']
(root/'added.md').write_text('\n'.join(a).rstrip()+'\n')
report=intro('1,444 shared selectors')
report+=['The name links to the **TI-83 Plus 1.16** record for comparison. It is a baseline label, not a verified TI-84 Plus contract. The final column contains the **2.53MP** opening instructions. A matching block can still have different callees or hardware results. Changed bytes can be a simple relocation. Visits count stock executions at the address, summed across all three runs. Aliases share the same count.','','| Selector | 1.16 name | 1.16 ROM | 2.53MP ROM | Page byte | Entry comparison | Visits | 1.16 opening block | 2.53MP opening block |','|---|---|---|---|---|---|---|---|---|']
from mapping import classify
from studies import compare,trials
changed=classify(base,blocks,{k:v[0] for k,v in rows.items()})
publish(intro,rom,notes)
compare(intro,changed,names)
trials(intro,seed)

stats=Counter()
relocated=0
for k in shared:
    addr,page,_=rows[k]
    old=base[k]['target']
    newblock,oldblock=blocks[k]
    if newblock is None:
        n=9 if k<'4249' else 7
        assert data(rom,addr,n)==data(oldrom,old,n)
        state='Same data'
        asm=f'{n} constant bytes'
    else:
        state='Same bytes' if newblock[1]==oldblock[1] else 'Changed bytes'
        asm=newblock[0]
        for buf,site,block in [(rom,addr,newblock),(oldrom,old,oldblock)]:
            assert data(buf,site,len(block[1])//2).hex()==block[1]
    stats[state]+=1
    comparison=state+('. '+changes[k] if k in changes else '')
    if state=='Changed bytes':
        same=changed[k]
        if not same:
            comparison+=f' · [Tests](comparison.md#diff{k})'
        if same:
            comparison+=' · Same target '+', '.join(f'[${t}]({url(t)})' for t in same)
            relocated+=1
    before=oldblock[0] if oldblock else asm
    if k=='4573':comparison+=' · Grammer saved the 128 text cells in Classic. In MathPrint it saved the 768 LCD bytes to RAM page 3 at offset $1A7E.'
    if study_link(k):comparison+=' · '+study_link(k)
    report.append(f"| {anchor(k)}${k} | [`{names[k]}`](../calls/{k[:2]}.md#s{k}) | {old} | [`{addr}`](rom.md#p{addr.replace(':','')}) | ${page} | {comparison} | {sum(visits(k))} | `{before}` | `{asm}` |")
(root/'shared.md').write_text('\n'.join(report)+'\n')
index=intro('physical ROM addresses')
index+=['Each physical address links back to every selector that reaches it on this image. The CPU address alone is ambiguous for banked code.','','| Physical page and PC | 2.53MP selectors |','|---|---|']
for addr,ks in sorted(locations.items()):
    index.append(f"""| <a id="p{addr.replace(':','')}"></a>`{addr}` | """+', '.join(f'[${k}]({url(k)})' for k in ks)+' |')
(root/'rom.md').write_text('\n'.join(index)+'\n')
print("Same selector after relocation",relocated)
print(stats,len(tested),len(locations),sum(n[0] is None for n in notes.values()),sum('wiki' in sources.get(k,{}) for k in added))
print('Stock targets',len({rows[k][0] for k in selectors if sum(visits(k))}),len({rows[k][0] for k in added if sum(visits(k))}))
short=intro('quick reference for additions')
short+=['Follow a selector for the assembly, provenance and execution counts. '+scope+' All addresses are physical page and logical PC.','','| Selector | ROM | Name | Provenance | Evidence | Purpose or observed step |','|---|---|---|---|---|---|']
for k in added:
    name,src,role=notes[k]
    tags=[]
    if k in tested:tags.append('Probe')
    if sum(visits(k)):tags.append('Stock visit')
    if k in limits:tags.append(limits[k])
    label=f'`{name}`' if name else '—'
    short.append(f"| [${k}]({url(k)}) | {rows[k][0]} | {label} | {src} | {', '.join(tags) or 'Dispatch'} | {role} |")
(root/'quick.md').write_text('\n'.join(short)+'\n')
