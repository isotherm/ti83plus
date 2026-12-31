"""Publish a deduplicated selector index and compare app evidence with ROM tests."""
from appdata import folder,traces
from corpus import packages,selectors,sites,cache
from appchecks import check
from pathlib import Path
from collections import Counter,defaultdict
import json

apps=packages()
known=selectors()
src=json.loads(Path('sources.json').read_text())
old=json.loads(Path('evidence.json').read_text())
new={line[:4]:line.split()[1] for line in (cache/'dispatch').read_text().splitlines()}
assert set(old)|set(new)==known
scope={k for k in known if 'sdk' not in src.get(k,{})}-{ '4243','4246','4249','424C'}
assert len(scope)==970+288
labels={}
for p in ('quick-reference.md','ti84plus/quick.md'):
    for line in Path(p).read_text().splitlines():
        if line.startswith('| [$'):labels[line[4:8]]=line.split('`')[1]
assert known<=labels.keys()
index={k:{'name':labels[k],'sites':[],'samples':[]} for k in sorted(scope)}
catalog={}
counts=Counter()
trials=Counter()
for digest,(pages,names) in sorted(apps.items()):
    app=digest[:12]
    assert app not in catalog
    meta=catalog[app]={'sha256':digest,'sources':names,'pages':len(pages),'launch':{}}
    static=set(sites(pages,known))
    counts['all']+=len(static)
    for k,n,pc,op in sorted(static):
        if k in scope:
            index[k]['sites'].append([app,n,f'{pc:04X}',op])
    for m,top in [('3',21),('4',41)]:
        if m=='3' and pages[0][8:10]==b'\x01\x0a':continue
        path=folder/f'{digest}-{m}'
        first=path.read_text().splitlines()[:1]
        meta['launch'][m]=first[0].split()[1] if first else None
        if first:assert first[0].startswith('L ')
        trials[m]+=1
        for k,site,dest,step,jump,x,e,y in traces(digest,m):
            if k not in scope:continue
            target=old[k]['target'] if m=='3' else new[k]
            assert dest==target.replace(':',''),(k,dest,target)
            page=top-int(site[:2],16)
            assert (k,page,int(site[2:],16),'JUMP' if jump else 'RST') in static
            assert x[:6]==e[:6] and int(x[6],16)-int(e[6],16)==(0 if jump else 6)
            row=index[k]
            if y:
                assert not jump and x[6]==y[6]
                ok,note=check(k,m,x,y)
                assert ok,(app,k,m,site)
                assert row.setdefault('check',note)==note
            row['samples'].append([app,m,site,step,'JUMP' if jump else 'RST',target,x[:7],y[:7] if y else None])
assert trials=={'3':224,'4':235}
assert [(a[:8],m)for a,r in catalog.items() for m,v in r['launch'].items() if v is None]==[('24eff2cf','3')]
# Same app instruction on both modes of the same OS.
grammer,=[a for a in apps if a.startswith('1fe74462')]
for suffix,expected in [('-4',0),('-4-classic',282)]:
    log=(folder/(grammer+suffix+'.check')).read_text().splitlines()
    assert [int(t.split()[2]) for t in log]==[282,282,expected]
    assert log[-1].endswith('5E1E')
classic,=[r for r in traces(grammer,'4-classic') if r[0]=='4573']
assert classic[1]=='295E1B' and classic[-1][25][3:6]=='000'
supplement=defaultdict(list)
for i,expected in enumerate(['526C 527B 526F','5254','525D','525A','5260','5257','525D','525A'],1):
    title='SmartPad_v21.8xk' if i==1 else 'easydata.8xk'
    pages,=[p for p,n in apps.values() if n[0]==title]
    prepared_sites={(k,41-page,f'{pc:04X}') for k,page,pc,op in sites(pages,scope) if op=='RST'}
    lines=(cache/f'block{i}').read_text().splitlines()
    entries=[r.split() for r in lines if r.startswith('E ')]
    assert [r[2] for r in entries]==expected.split()
    for r in entries:
        _,num,k,site,dest=r[:5]
        assert dest==new[k].replace(':','')
        after,=[s.split() for s in lines if s.startswith(f'R {num} ')]
        assert after[8]=='FF00' and (k,int(site[:2],16),site[2:]) in prepared_sites
        supplement[k].append([i,site,r[7:11],after[2:6]])
        index[k]['controlled']=supplement[k]
hit={k for k,v in index.items() if v['sites']}
live={k for k in hit if index[k]['samples']}
total=sum(len(v['sites']) for v in index.values())
matched=sum(len(v['samples'])for v in index.values())
returns=sum(r[-1]!=None for v in index.values()for r in v['samples'])
checked=sum('check' in v for v in index.values())
assert len(live)==102 and checked==96 and matched==1533
assert set(supplement)<=hit
assert (total,len(hit),returns,len(set(supplement)-live))==(3424,360,1446,7)
observed={(app,{'3':21,'4':41}[m]-int(site[:2],16),site[2:]) for v in index.values() for app,m,site,*_ in v['samples']}
assert len(observed)==618 and len({a for a,_,_ in observed})==146
for k,forms in {'401E':{'RST'},'402A':{'RST','JUMP'},'4C8A':{'JUMP'},'4CAB':{'JUMP'},'5008':{'RST'},'53FE':{'JUMP'}}.items():
    assert {r[4] for r in index[k]['samples']}==forms and all(r[-1] is None for r in index[k]['samples'])
assert {r[6][0][:2] for r in index['4CAB']['samples']}=={'00','04','05'}
print(total,len(hit),len(live),matched,returns,checked,counts,trials)
schema={'models':{'3':'TI-83 Plus OS 1.16','4':'monochrome TI-84 Plus OS 2.53MP'},
        'sites':'app ID, zero-based app page, PC, instruction form. Includes unconfirmed matches.',
        'samples':'app ID, model, mapped site, key step, instruction form, ROM target, registers before, registers after or null. Register order AF BC DE HL IX IY SP.',
        'controlled':'appblocks trial, mapped site, AF BC DE HL before and after. Separate from launch samples.'}
Path('app-sites.json').write_text(json.dumps(dict(schema=schema,apps=catalog,selectors=index),ensure_ascii=False,indent=1)+'\n')
def filename(app):
    return catalog[app]['sources'][0].split('!')[-1].split('/')[-1].replace('|','&#124;')
def addr(v):return v[:2]+':'+v[2:]
def link(k):
    page=f'calls/{k[:2]}.md#s{k}' if k in old else f'ti84plus/added.md#os{k}'
    return f'[${k}]({page}) `{labels[k]}`'
solver=json.loads(Path('app-solver.json').read_text())['selectors']
branches=json.loads(Path('app-branches.json').read_text())['selectors']
followup=json.loads(Path('app-routes.json').read_text())['selectors']
out=['# Flash app callers of undocumented BCALLs','',
     '**[Follow-up on all 251 outstanding selectors](app-routes.md)** · 83 more reached their ROM entries. [Branch trials](app-branches.md) added 19 more, then [link trials](app-solver.md) added two. Of 360 selectors with candidate sites, 206 have natural app traces. The seven original prepared callers and 25 solver controls are separate. The tables below preserve the first pass.','',
     '[TI-83 Plus](README.md) · [TI-84 Plus](ti84plus/README.md) · [All sites and register samples](app-sites.json) · [Checks](ti84plus/appchecks.py) · [Reproduction](ti84plus/README.md#appstudy)','',
     f'The scan covered **235 distinct app packages** and **{len(scope):,} code selectors**. It found {total:,} candidate sites for {len(hit)} selectors. TilEm confirmed **{len(live)} selectors** during app launches and keypad use. Prepared tests ran the original app instructions for {len(set(supplement)-live)} more.','',
     'Undocumented here means no routine heading in the TI SDK used by this project. That includes 970 code entries on 1.16 and all 288 additional entries on 2.53MP. Include-only, WikiTI and Wilson names are retained. Each selector links to its name sources. The four numeric data slots are excluded. Shared selectors are counted once, with separate physical targets and results by model. A selector present only in 1.16 is never assigned a 2.53MP target.','',
     'Of the 3,424 candidate sites, 3,184 use shared selectors, 161 use TI-84 Plus additions and 79 use TI-83 Plus boot selectors. Launch and keypad runs confirmed 618 distinct sites in 146 packages, counting the same instruction on both machines once. These reached 95 shared selectors and seven TI-84 Plus additions. None of the boot matches executed in these runs. The prepared tests add seven TI-84 Plus selectors. The first pass left 251 selectors with matching bytes only and 898 with no matching operand.','',
     '| Model | Launch attempts | Reached app code | Selectors reached | Entry samples | Matched app returns |','|---|---:|---:|---:|---:|---:|']
for m,label in [('3','TI-83 Plus 1.16'),('4','TI-84 Plus 2.53MP')]:
    data=[(k,r)for k in live for r in index[k]['samples'] if r[1]==m]
    out.append(f'| {label} | {trials[m]} | {sum(bool(a["launch"].get(m)) for a in catalog.values())} | {len(set(k for k,r in data))} | {len(data)} | {sum(r[-1]!=None for k,r in data)} |')
out+=['',f'The {matched:,} entries preserved AF, BC, DE, HL, IX and IY through dispatch. At the first ROM instruction the stack was six bytes deeper for RST $28. CALL $0050 transferred with the original SP. The {returns:,} matched returns across {checked} selectors resumed on the original page at the instruction after the operand with SP restored. Each has a register, memory or display check below. Some checks concern only a side effect. A sampled value is not a general preservation guarantee.','',
      'The recorder samples up to two dispatches per app site per run. The 11 apps with header ID $010A were tested only on the TI-84 Plus. The other 224 were tried on both machines. The TI-83 Plus run of usb8x did not reach app code. On the TI-84 Plus it installed the USB activity hook at $29:4B18. The other apps reaching their entry does not imply full compatibility.','',
      '## Calling conventions that matter','',
      '* **HomeUp ($4558)** uses winTop. In molweight the active window began at row 1, so HomeUp changed (row 0, column 15) to (row 1, column 0) on both machines.',
      '* **saveCmdShadow ($4573)** behaves differently in MathPrint. Grammer calls at PC $5E1B on page $15 for 1.16 and $29 for 2.53MP. Both 1.16 and 2.53MP Classic copied all 128 text cells. On 2.53MP MathPrint, all 128 still differed from cmdShadow. Instead the 768 LCD bytes matched RAM page 3 at offset $1A7E, up from 486 matching bytes before the call. The mode check is at $01:5EBA. The extra Classic run is separate from the counts above.',
      '* **TokToKey ($4A0B)** translated DE = $00B2 (`abs(`) to A = $FE and keyExtend = $09 in Catalog Help. C was $5F. Use the extension byte at $8446 for this key.',
      '* **Small-font editing** passed through $4D2F, $4CA8 and $4CAB. The callback address returned in A:HL changed with the model. The applications used a tail transfer for $4CAB inside the active editor, so expecting a local RET at that site would miss the continuation.',
      '* **Catalog Help** uses $53FB to load $46 on the newer path. The BCALL is at app PC $443D. The alternate branch loads $45 at $4442. The app compares the selected value with C. See the [paste tests](ti84plus/callers.md#capture53FE) for the enclosing operation.','',
      '<a id="blocks"></a>','## Prepared app callers on 2.53MP','',
      'These tests boot the app, stop at its first USB check, supply SP = $FF00 and start at the indicated block in the installed app. They verify the app’s actual instructions and ROM results. They do not establish that a connected device selected this path.','',
      'SmartPad started at $29:446D. It claimed the timer, copied B to A, waited with DE = 100 decimal and then used B again to release it. The emulated hardware timer caused one visit to the OS expiration handler at $03:7F25. The app reached $29:448B with the timer free. No assertion about elapsed wall time is made.','',
      'EasyData supplied A:HL = $28:6EA7 to $5254. The normal disconnected run returned $FC and carry. With simulated port status, $FE and carry instead returned the three saved words in BC, HL and DE. The app explicitly tests $FD and $FE. It compares BC with $08F7 in the $FE path. $525A wrote the eight-byte USB setup request `21 09 00 02 00 00 08 00`. $525D marked a receive record pending. Neither test includes a peer completing the transfer.','',
      '| Trial | BCALL | App PC | Before AF BC DE HL | After AF BC DE HL |','|---|---|---|---|---|']
for k,rows in supplement.items():
    for i,site,x,y in rows:out.append(f'| {i} | {link(k)} | {addr(site)} | `{" ".join(x)}` | `{" ".join(y)}` |')
out+=['','## Verified entries by selector','',
      'The example shows one observed app and issuing address. Counts are samples on 1.16 and 2.53MP, respectively. The [site index](app-sites.json) includes both model traces, every static candidate and empty lists for selectors without a match.','',
      '| Selector | App and call site | 1.16 | 2.53MP | What the callers verified |','|---|---|---:|---:|---|']
nonreturn={'401E':'The applications entered the monitor via RST $28. No local return was observed.',
'402A':'Both RST $28 and CALL $0050 reached the command-screen entry. Neither resumed at the next app instruction.',
'4C8A':'All sites used CALL $0050 to transfer control to the monitor.',
'4CAB':'Editors used CALL $0050 to hand off a key, including A = 0, kDown and kEnter.',
'5008':'The apps entered the power-off path. No local return was observed.',
'53FE':'Catalog Help tail-transferred to the MathPrint display routine. The [editor replay](ti84plus/callers.md#capture53FE) checks the continuation.'}
for k in sorted(live):
    v=index[k];r=v['samples'][0]
    nums=Counter(a[1] for a in v['samples'])
    note=v['check'] if 'check'in v else nonreturn[k]
    out.append(f'| <a id="app{k}"></a>{link(k)} | {filename(r[0])} `{addr(r[2])}` | {nums["3"]} | {nums["4"]} | {note} |')
out+=['','## Other matching bytes','',
      'The scanner checks RST $28 plus a little-endian selector and CALL $0050 plus a selector at every byte, including across Intel HEX records. It can match text, compressed bytes or operands inside another instruction. For example, the apparent $50EF in CookClik overlaps text. Exclude these rows from live call counts. The page number is relative to the app’s first page. Any prepared checks are linked separately.','',
      '| Selector | Distinct packages | Sites | First candidate | Evidence |','|---|---:|---:|---|---|']
for k in sorted(hit-live):
    v=index[k]['sites'];a,p,pc,op=v[0]
    tag='[Prepared caller](app-callers.md#blocks)' if k in supplement else f'[{followup[k]["class"]}](app-routes.md#route{k})'
    if k in branches:
        label='App dispatch' if branches[k]['runs'] else 'Replacement boot only' if 'fixture' in branches[k] else branches[k]['classification']
        tag=f'[{label}](app-branches.md#gate{k})'
    if k in solver:
        label='Link peer' if solver[k]['class']=='link peer' else 'Solver control'
        tag=f'[{label}](app-solver.md#solver{k})'
    out.append(f'| <a id="app{k}"></a>{link(k)} | {len(set(t[0] for t in v))} | {len(v)} | {filename(a)} page {p}, ${pc} | {tag} |')
Path('app-callers.md').write_text('\n'.join(out)+'\n')
