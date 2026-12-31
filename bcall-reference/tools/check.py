"""Check the reference, including live execution against saved path fingerprints."""
from pathlib import Path
import hashlib
import json
import re
import sys

if not __debug__:
    sys.exit('Run without -O')
rows = json.loads(Path('evidence.json').read_text())
sources = json.loads(Path('sources.json').read_text())
coverage = json.loads(Path('coverage.json').read_text())
assert len(rows)==1507 and set(rows)==set(coverage)
assert [sum(k in v for v in sources.values()) for k in ('ti','sdk','wiki','wilson')] == [537,533,454,1191]
assert len(sources.keys()-rows.keys())==78
assert all(k in rows for k,v in sources.items() if 'ti' in v)
assert len({r['target'] for r in rows.values()})==1496
samples = Path('.cache/sample.log').read_bytes().split(b'@')[1:]
assert len(samples)==3006
observed = {}
for sample in samples:
    key = sample.splitlines()[0].decode()
    observed[key] = hashlib.sha256(sample).hexdigest()
baseline = Path('paths.sha256')
if sys.argv[1:]==['--record']:
    baseline.write_text(''.join(f'{digest}  {key}\n' for key,digest in observed.items()))
expected = {s[66:]:s[:64] for s in baseline.read_text().splitlines()}
assert len(expected)==len(observed)==3006
bad = [key for key,digest in expected.items() if observed.get(key)!=digest]
assert not bad, bad[:15]
anchors = set()
docs = {p.resolve():p.read_text() for p in [*Path('.').glob('*.md'),*Path('calls').glob('*.md')]}
anchors_by_file={p:set(re.findall(r'<a id="([^"]+)">',s)) for p,s in docs.items()}
anchors_by_file.update({p.resolve():set(re.findall(r'<a id="([^"]+)">',p.read_text())) for p in Path('ti84plus').glob('*.md')})
relations=json.loads(Path('relations.json').read_text())
assert relations.keys()==rows.keys()
known_targets={x['target'] for x in rows.values()}
findings=json.loads(Path('findings.json').read_text())
assert findings.keys()<=rows.keys()
unlabeled={k for k in rows if not any(t in sources.get(k,{}) for t in ('ti','wiki','wilson'))}
assert len(unlabeled)==170 and unlabeled<=findings.keys()
assert {k:len(r['indirect']) for k,r in relations.items() if r['indirect']}=={'4B9A':15,'4B9D':21,'50D7':6,'50DA':21}
cases=json.loads(Path('cases.json').read_text())
assert set(cases)=={k for k,v in rows.items() if 'data' not in v}
for k,records in cases.items():
    assert len(records)==coverage[k]['cases']>0
    assert rows[k]['exits']==coverage[k]['exits']
    for kind,num in rows[k]['exits'].items():
        assert sum(c['outcome']==kind for c in records)==num
    for c in records:
        assert c['rom']==rows[k]['target']
        assert set(c['before'])==set(c['after'])=={'af','bc','de','hl','ix','iy'}
        assert c['note'] in rows[k]['tested']
        assert bool(c['stop'])==(c['outcome']=='transfer')
        assert any(c['checks'].values())
        path,line=c['source'].split(':')
        assert 1<=int(line)<=len((Path('tools')/path).read_text().splitlines())
assert all(x['target']==y['target'] for x,y in zip(relations['50DA']['indirect'][5:7],relations['50DA']['indirect'][6:8]))
assert any(e['site']=='02:6AF3' and '4E97' in e['owners'] for e in relations['4E9A']['incoming'])
assert any('4F57' in e['owners'] for e in relations['4F51']['incoming'])
assert any('497B' in e['owners'] for e in relations['470E']['incoming'])
assert relations['49F0']['flags']['00:183A']['label']==['grfSplitOverride']
frames=[f for k,r in relations.items() for f in r['native'] if f['selector']==k]
assert len(frames)==684 and sum(f['replay']=='match' for f in frames)==656
for k,v in relations.items():
    assert len(v['block'])==(0 if 'data' in rows[k] else 2)
    assert all(0 < b['steps'] <= 1024 and (b['taken'] is not None or b['steps']==1024) for b in v['block'])
    for token,event in v['local_access'].items():
        assert token[0] in 'RW' and len(token)==5 and 1<=event['case']<=len(cases[k])
        assert event['site'][:2] in ('00',v['rom'][:2])
    for f in v['nested']:
        assert 'tested' in rows[f['root']] and f['count']>0
        assert len(f['before'])==len(f['after'])==6
        assert any(e['observed'] and e['site']==f['site'] for e in v['incoming'])
    assert v['rom']==rows[k]['target']
    bank,pc=map(lambda s:int(s,16),v['rom'].split(':'))
    assert int(v['file'],16)==bank*16384+pc%16384
    assert len(v['comparison'])==(0 if 'data' in rows[k] else 2)
    assert all(e['target'] in known_targets for e in v['outgoing'])
for k in ('4C57','4C5A'):
    assert relations[k]['local_access']['W9652']==dict(site='1B:7049',case=1)
for k,site in [('4FDB','07:671A'),('4FDE','07:6712')]:
    assert any(e['site']==site and e['observed'] and '50B9' in e['owners'] for e in relations[k]['incoming'])
for k,action in [('4FDB','store'),('4FDE','recall')]:
    for entry in (k,'4FD8','50B9'):
        assert any(c['checks']['archive']==action and c['outcome']=='returned' for c in cases[entry])
assert any('400F' in e['owners'] for e in relations['4012']['incoming'])
assert any(e['site']=='00:3CA9' for e in relations['450A']['incoming'])
assert any('4C03' in e['owners'] for e in relations['4D3E']['incoming'])
assert len({v['rom'] for v in relations.values() if v['session']})>=453
for path,text in docs.items():
    ids = re.findall(r'<a id="s([A-F0-9]{4})">',text)
    for id in ids:
        assert id not in anchors
        anchors.add(id)
    for dest in re.findall(r'\]\(([^)]+)\)',text):
        if dest.startswith('https://'):
            continue
        file,_,anchor = dest.partition('#')
        t = (path.parent/file).resolve()
        assert t.is_file(),t
        if anchor:
            assert anchor in anchors_by_file[t], dest
# Check the extra app trials from the published evidence without the private packages.
baseline_apps=json.loads(Path('app-sites.json').read_text())['selectors']
routes=json.loads(Path('app-routes.json').read_text())
follow=routes['selectors']
assert set(follow)=={k for k,v in baseline_apps.items() if v['sites'] and not v['samples'] and not v.get('controlled')}
assert len(follow)==251 and len(set(routes['trials']))==394
assert sum(bool(v['runs']) for v in follow.values())==83
assert sum(len(v['runs']) for v in follow.values())==3805
assert sum(bool(r[-1]) for v in follow.values() for r in v['runs'])==3788
for k,v in follow.items():
    assert sorted(t[1:4] for t in v['sites'])==sorted(t[:3] for t in baseline_apps[k]['sites'])
    assert (v['class']=='Executed')==bool(v['runs'])
    assert 'route'+k in anchors_by_file[Path('app-routes.md').resolve()]
    for tag,site,step,target,form,x,y in v['runs']:
        app,model,route=tag.split('-')
        assert tag in routes['trials'] and route in routes['keys']
        if model=='3':assert rows[k]['target']==target
        page={'3':21,'4':41}[model]-int(site[:2],16)
        assert [app,page,site[2:],form] in baseline_apps[k]['sites']
        if y:assert form=='RST' and x[-1]==y[-1]
print('251 follow-up selectors and 3,805 app dispatches checked')
branch=json.loads(Path('app-branches.json').read_text())
unseen=branch['selectors']
assert set(unseen)=={k for k,v in follow.items() if not v['runs']}
assert len(unseen)==168 and len(branch['trials'])==389 and len(branch['edges'])==202
assert sum(t['entered'] for t in branch['trials'].values())==382
assert sum(bool(v['paths']) for v in unseen.values())==103
assert {k for k,v in unseen.items() if 'fixture' in v}=={'805A','80AB'}
assert {k for k,v in unseen.items() if v['classification']=='Indexed displacement'}=={'4D26','4CDB'}
assert sum(bool(v['runs']) for v in unseen.values())==19
for k,v in unseen.items():
    assert 'gate'+k in anchors_by_file[Path('app-branches.md').resolve()]
    for key in v['paths']:
        g=branch['edges'][key]
        assert g['examples'] and all(0<=hits<=count for hits,count in g['models'].values())
        assert any(t[1]==g['app'] and t[4][:2]==[g['from'],g['to']] for t in follow[k]['sites'])
        for example in g['examples']:
            assert len(example)==len(branch['branch_fields']) and example[0] in branch['trials']
    for tag,site,step,target,x,e,y,details in v['runs']:
        a,model,r=tag.split('-')
        trial=branch['trials'][tag]
        assert trial['entered'] and r in branch['keys']
        assert [a,int(trial['first_page'],16)-int(site[:2],16),site[3:],'RST'] in baseline_apps[k]['sites']
        if model=='3':assert rows[k]['target']==target
        else:assert 'p'+target.replace(':','') in anchors_by_file[Path('ti84plus/rom.md').resolve()]
        assert len(x)==len(e)==7
        if y:assert x[-1]==y[-1] and len(y)==7
        else:assert k=='4C51' and details['next_selector'] in ('4BD0','42F1')
for m,distinct,total,returned in [('3',14,61,61),('4',16,56,46)]:
    found=[(k,r) for k,v in unseen.items() for r in v['runs'] if r[0][13]==m]
    assert (len({k for k,r in found}),len(found),sum(bool(r[6]) for k,r in found))==(distinct,total,returned)
print('168 branch results, 202 first edges and 117 TI entries checked')
study_solver=json.loads(Path('app-solver.json').read_text())
solver_rows=study_solver['selectors']
solver_tests=study_solver['trials']
natural={tag:v for tag,v in solver_tests.items() if tag.endswith('-0')}
assert len(solver_tests)==290 and len(natural)==152
assert set(solver_rows)<={k for k,v in unseen.items() if not v['runs']}
assert {k for k,v in solver_rows.items() if v['class']=='link peer'}=={'4EF1','4A1A'}
assert len(solver_rows)==27 and sum(bool(v.get('primary')) for v in solver_rows.values())==22
assert sum(len(v.get('sites',{})) for v in solver_rows.values())==42
assert all(1 not in variants for v in solver_rows.values() for variants in v.get('sites',{}).values())
assert {v['class'] for v in solver_rows.values()}=={'link peer','solver control'}
for model,bank in [('3','14'),('4','28')]:
    runs=[v for t,v in natural.items() if t[0]==model]
    assert sum(len(v['entries']) for v in runs)==142
    assert [sum(v['gates'].get(pc,0) for v in runs) for pc in ('49C5','5037','511D')]==[229,134,70]
    assert sum(len(v['writes']) for v in runs)==141
    for r in runs:
        for event in r['writes']:
            assert event[0]=='W' and event[2] in (bank+'4754',bank+'4159')
            assert event[4] in ('00','01')
        assert [e[2] for e in r['entries']]==['4047','4013']*(len(r['entries'])//2)
assert sum(len(v['runs']) for v in solver_rows.values() if v['class']=='solver control')==1526
assert sum(len(v['runs']) for v in solver_rows.values() if v['class']=='link peer')==7
for k,v in solver_rows.items():
    assert 'solver'+k in anchors_by_file[Path('app-solver.md').resolve()]
    for tag,site,target,step,x,e,y,proof in v['runs']:
        if v['class']=='solver control':
            assert tag in solver_tests and tag not in natural
            assert any(w[0]=='X' for w in solver_tests[tag]['writes'])
            model=tag[0]
            package=study_solver['app'][:12]
            page=1
            if k=='4261':assert tag.endswith('-25') and any(w[0]=='D' for w in solver_tests[tag]['writes'])
            if '4681'<=k<='473B':assert proof[1]==proof[2] and len(proof[1])==18
        else:
            peer=study_solver['peer'][tag]
            package,model,page=peer['app'],peer['model'],0
            assert proof=='73560000'*(2 if k=='4EF1' else 1)
        assert [package,page,site[3:],'RST'] in baseline_apps[k]['sites']
        assert len(x)==len(e)==len(y)==7 and x[-1]==y[-1]
        if model=='3':assert rows[k]['target']==target
        else:assert 'p'+target.replace(':','') in anchors_by_file[Path('ti84plus/rom.md').resolve()]
print('Solver writes, 22 selectors at 42 sites, 1,526 controlled returns and seven link returns checked')
assert anchors == rows.keys() | sources.keys()
print(f'{len(anchors)} records, all internal links and {len(samples)} path fingerprints checked')
from purpose import descriptions, contexts, research, prose
from labels import primary
assert contexts.keys() <= rows.keys()
assert research.keys() == findings.keys()
assert descriptions.keys()<=rows.keys()
purposes={}
for file in Path('calls').glob('*.md'):
    for section in file.read_text().split('<a id="s')[1:]:
        k=section[:4]
        desc,=re.findall(r'^\*\*Purpose\*\* (.+)$',section,re.M)
        assert desc.strip() and k not in purposes,k
        assert section.count('**Programming context**')==1,k
        assert section.count('**ROM evidence**')==int(k in findings),k
        assert '\n'+prose(k,primary(k)[0],findings)+'\n\n' in section,k
        purposes[k]=desc
assert purposes.keys()==rows.keys()
disc=json.loads(Path('ti-applications.json').read_text())['apps']
community=json.loads(Path('applications.json').read_text())
assert len(disc)==32 and len(community)==5
installed=[*disc.values(),*community.values()]
for r in installed:
    assert r['found']==r['launched'] and r['free']==163840-16384*r['pages']
    assert r['dispatch'].keys()<=rows.keys()
    for k,h in r['hooks'].items():
        assert h['site'] in r['dispatch'][k]
        if h['callback']:
            assert int(h['callback'][3:],16)==int(h['stored'][3:],16)+1
            if 'trace' in h:assert h['trace']['stack_word']==h['callback'][3:]
assert sum(len(v['hooks']) for v in installed)==19
assert sum(bool(h['callback']) for v in installed for h in v['hooks'].values())==18
assert len(set().union(*(r['dispatch'] for r in installed)))==138
streams=json.loads(Path('transfers.json').read_text())
assert streams['4F30'].keys()==community.keys()|{'ti-'+Path(k).stem for k in disc}
assert all(t['returned'] and t['bytes']==154*t['blocks'] for t in streams['4F30'].values())
assert all(t['returned'] and t['bytes']==282*64 for t in streams['4F36'].values())
assert set(streams['4F36'])=={'0','3','26'}
assert streams['4F39']['returned'] and streams['4F39']['bytes']==898*282+4
print('1507 purposes, 37 launches, 19 hook registrations, 18 callbacks and 41 full sends checked')
quick=Path('quick-reference.md').read_text()
assert re.findall(r'^\| \[\$([A-F0-9]{4})\]',quick,re.M)==sorted(rows)
for k in ['4A11','4C75','4C78']:
    assert any(c['outcome']=='returned' and c['checks']['wire'] and
               ['9DB7',9,'008070000000000000'] in c['checks']['memory'] for c in cases[k])
assert sum(c['outcome']=='returned' for c in cases['50C2'])==2
assert {c['after']['af'][:2] for c in cases['4AFE'] if c['outcome']=='handler'}=={'89','8A','8D'}
assert any(c['stop']==[0,0x5f7,0xfefa] and c['checks']['wire'] for c in cases['4F21'])
print('Quick reference, parser exits, prompt callbacks, variable and directory exchanges checked')
parser=json.loads(Path('parser-live.json').read_text())
assert len(parser)==12 and len({r['expression'] for r in parser})==10
for index,r in enumerate(parser,1):
    assert r['snapshot']==f'parser-{index:02d}.sav'
    assert hashlib.sha256((Path('.cache')/r['snapshot']).read_bytes()).hexdigest()==r['sha256']
    assert r['before']['sp']=='FFE9' and r['after']['sp']=='FFEB'
    assert r['before']['current']==r['before']['bc']
    assert r['program_name_checked']==(r['expression']=='prgmABC')
ui=json.loads(Path('workflows.json').read_text())
assert len(ui)==25 and sum(r['returned'] for r in ui.values())==10
for k,r in ui.items():
    assert r['target']==rows[k]['target'] and r['note'] in Path('calls/'+k[:2]+'.md').read_text()
assert '[Replay return](live.md#parser)' in quick
print('12 parser snapshots and 25 interactive outcomes checked')
programs=json.loads(Path('programs.json').read_text())
assert set(programs)=={'display','normal','student','zero','one','input','prompt','string','collect','cancel'}
for k in ('4B9A','4B9D','50D7','50DA'):
    page,pc=map(lambda x:int(x,16),rows[k]['target'].split(':'))
    assert any(int(s['offset'],16)==page*16384+pc%16384 for r in programs.values() for s in r['steps'])
assert quick.count('[Program result](live.md#programs)')==4
print('Ten programs cover four native dispatchers, two input modes and both garbage collection choices')
continuations=json.loads(Path('continuations.json').read_text())
assert continuations['caught']==continuations['removed']==dict(handler='A234',sp='FF00',fps='A012',ops='B006')
assert [continuations[k]['scans'] for k in ('09','0F','00')]==[1,1,100]
print('Error frame and power-off outcomes checked')
assert continuations['50CB']==dict(a='23',errNo='23',sp='FF00')
assert continuations['8072']['halt_pc']=='00:0AA8'
assert quick.count('[Link error](live.md#limits)')==1
print('Disconnected link error paths checked')
archive_calls=json.loads(Path('archive-calls.json').read_text())
assert len(archive_calls)==6
assert [sum(r['selector']==k for group in archive_calls.values() for r in group) for k in ('8021','8087')]==[12,9]
assert quick.count('[Archive return](live.md#archive)')==2
assert 'Six contracts remain open' in Path('review.md').read_text()
print('Archive byte and block returns checked')
# Reconcile the public index with the supplementary evidence. Baseline
# coverage.json deliberately remains a record of the isolated cases only.
results={line[4:8]:line.split(' | ')[4] for line in quick.splitlines() if line.startswith('| [$')}
assert results.keys()==rows.keys()
assert {k for k,v in results.items() if v=='Checkpoint'}=={'802A'}
assert {k for k,v in results.items() if v.startswith('[Link error]')}=={'50CB'}
assert results['8024']=='[GarbageCollect](live.md#collect)'
normal={'Return','[Debugger return](live.md#limits)','[TI transfer return](live.md#update)','[UI return](live.md#monitor)','[Full send](applications.md#sends)',
        '[Replay return](live.md#parser)','[Archive return](live.md#archive)',results['8024']}
count=sum(v in normal for v in results.values())
assert count==1449 and f'normal-return total to **{count:,}**' in Path('README.md').read_text()
print('All 1507 outcome labels reconciled, including 1449 checked returns')
from labels import aliases
names=Path('names.md').read_text()
seeds={line.split()[2]:line.split()[3] for line in Path('.cache/flow/seeds').read_text().splitlines()}
assert len(findings)==187 and len(seeds)==len(rows)
detail={}
for path in Path('calls').glob('*.md'):
    for record in path.read_text().split('<a id="s')[1:]:
        detail[record[:4]]=record
quick_lines=quick.splitlines()
for line in quick_lines:
    if line.startswith('| [$'):
        k=line[4:8]
        plain=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',purposes[k]).replace('|','&#124;')
        assert line.endswith(' | '+plain+' |'),k
print('Checked programming context and quick-reference wording for all 1,507 entries')
for k in rows:
    label,origin=primary(k)
    assert f'## ${k} · `{label}`' in detail[k],k
    assert f'| `{label}` | {origin} |' in next(line for line in quick_lines if line.startswith(f'| [${k}]')),k
    assert seeds[k]==re.sub(r'\W','_',label),k
    for alias,origins in aliases(k).items():
        assert alias and not alias.startswith('_') and f'| `{alias}` |' in detail[k],k
        assert f'| `{alias}` | [${k}](calls/{k[:2]}.md#s{k}) | {", ".join(origins)} |' in names,k
    if k in findings:assert not findings[k]['name'].startswith('_') and 'Research' in aliases(k)[findings[k]['name']]
    if k in unlabeled:assert origin=='Research'
    if 'ti' in sources.get(k,{}):assert label==sources[k]['ti'][0].lstrip('_') and 'TI' in aliases(k)[label]
print('187 inferred names, 1507 primary spellings, sources and Ghidra seeds checked')
update=json.loads(Path('update.json').read_text())
assert update['matched_replay'] and update['version']=='1.19' and update['answer']==5
assert update['os']['visits']['8072']==898 and update['areaform']['blocks']==128
assert set(update['os']['returns'])=={'8093','8099'} and set(update['areaform']['returns'])=={'80A5'}
assert hashlib.sha256(Path('.cache/update-8072.sav').read_bytes()).hexdigest()==update['snapshot_sha256']
assert results['8072']=='[OS installed](live.md#update)'
print('OS receive, replay and AreaForm transfer outcomes checked')
# Compare source spelling before the SDK cross-reference normalizes names.
ti_names=[name for row in sources.values() for name in row.get('ti',[])]
wiki_names=list(json.loads(Path('wikiti.json').read_text()).values())
wilson_names=[name for row in sources.values() for name in row.get('wilson',[])]
assert len(ti_names)==537 and all(n.startswith('_') for n in ti_names)
assert len(wiki_names)==454 and not any(n.startswith('_') for n in wiki_names)
assert len(wilson_names)==1193 and {n for n in wilson_names if not n.startswith('_')}=={'CUMSUM','INITNSEQ','keyscnlnk','cxRedisp'}
import subprocess
sdk_text=subprocess.check_output(['pdftotext','-layout','.cache/sdk.pdf','-'],text=True)
sdk_labels=[n for i,page in enumerate(sdk_text.split('\f'),1) if i>=8 and 'Category:' in page
            for n in re.findall(r'\w+',' '.join(page.split('Category:',1)[0].strip().splitlines()[1:]))]
assert len(sdk_labels)==533 and not any(n.startswith('_') for n in sdk_labels)
print('Original TI include, SDK, WikiTI and Wilson underscore conventions checked')
extended=json.loads(Path('outcomes.json').read_text())
assert extended['image']==dict(sha256='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123',
                               loader_identical=True,page='1E',erased_bytes=16380,page_size=16384,
                               areaform_page_identical=True)
assert extended['50CB']['home']==dict(pc='9D8D',sp='FFE5',af='2320',errNo='23',
                                     intermediate='9F',target=rows['50CB']['target'],flash_unchanged=True)
assert extended['50CB']['counter']==dict(inputs=256,zero=50,one=0,three=2,first_saturated=51,maximum=50)
native8081=extended['native8081']
assert native8081['caller']==extended['dispatch8081']['bcall'] and native8081['target']==rows['8081']['target']
assert native8081['flash_readable'] and native8081['flash_unchanged'] and not native8081['payload_sent']
assert (native8081['first_read'],native8081['protected_reads'],native8081['replay_steps'],
        native8081['reply'])==('00',0,149162,'7356000073090700')
assert extended['4F2D']['request_control']==dict(command='A2',type='27',reply='ACK VAR',var_length=0,entered=False)
assert extended['dispatch8081']==dict(direct='1F:5B22',bcall='1C:596D',command='C9',field='8681',
                                     comparison='25',os_command='06',os_type='23',app_type='24')
assert (extended['4F2D']['command'],extended['4F2D']['type'])==('06','25')
assert extended['4F2D']['transmitted']==68510 and extended['4F2D']['data_frames']==283
assert extended['50CB']['receive_calls']==17 and extended['50CB']['status']=='23'
assert [(x['key'],x['scans']) for x in extended['8081']]==[('0',100),('9',1),('F',1)]
assert extended['reset']['visits']==[] and extended['reset']['cleared_bytes']==16384
for k in ['804E','80AE']:
    entry,=extended[k]
    assert entry['flash_unchanged'] and entry['protected_reads'] and entry['sp']=='FF00'
for k in ['4F2D','50CB','802A','804E','8081','80AE']:
    name,origin=primary(k)
    assert f'| [${k}](calls/{k[:2]}.md#s{k}) | `{name}` | {origin} |' in Path('live.md').read_text()
print('Six open contracts matched provenance and extended debugger evidence')
callers=json.loads(Path('callers.json').read_text())
assert callers['4F2D']['apps']==sorted(streams['4F30']) and not callers['4F2D']['entered']
assert callers['4F2D']['destination']=='1C:5F0D' and callers['4F2D']['installed_separately']=='AreaForm'
assert callers['804E']==dict(command='06',type='25',reply=['ACK','CTS'],last_branch='1C:57EF',
                              payload_sent=False,entered=False)
nested=callers['80AE']
assert nested['outer_input']=='isolated' and nested['caller']=='1F:49BE' and nested['target']==rows['80AE']['target']
assert nested['returned_to']=='1F:49C1' and nested['return_af']==extended['80AE'][0]['af']
assert nested['flash_locked'] and nested['flash_unchanged'] and nested['steps']==40142025
assert nested['warnings_inside']==nested['warnings_replay']==extended['80AE'][0]['protected_reads']
assert nested['warnings_before']+nested['warnings_inside']==extended['804E'][0]['protected_reads']
print('Paired LINK send decisions, VAR prefix and nested boot replay checked')
assert native8081['initially_locked'] and native8081['access_changes']==1
assert callers['about']==dict(ui='2nd MEM > About',serial='807E',af='0100',branch='01:6515',
                             taken='01:654E',skipped_call='01:6543',gate='00:3C73',
                             routine='1D:5C08',lookup='8027',field='0410',site='1D:5C2D',entered=False)
audit=json.loads(Path('disc-audit.json').read_text())
assert audit['iso_sha256']==json.loads(Path('ti-applications.json').read_text())['iso_sha256']
assert audit['community']==sorted(community) and len(audit['files'])==71
free={k for k,v in audit['files'].items() if v['identifier']=='0104'}
assert all(v['freeware_z']==(k in free) for k,v in audit['files'].items())
assert len(free)==60 and set(disc)<=free and set(audit['extra_peer_skips'])==free-set(disc)
assert sum('83plus' in v['catalogs'] for v in audit['files'].values())==46
assert all(v['identifier']=='010A' and '83plus' not in v['catalogs'] for k,v in audit['files'].items() if k not in free)
print('About caller, Flash transition and 71 disc files checked, including 28 additional LINK tests')
assert callers['8096']==dict(header='15:4006',appID='838D',copied_bytes=4,
                            standard='NZ',custom='NZ',returned='NZ',compared_candidate=False)
assert callers['about_after_install']==dict(app='AreaForm',af='0100',before_hl='6001',
                                            after_hl='604C',taken='01:654E',entered=False)
assert primary('8096')==('FindAppKeyHeader','Research')
print('Application ID copy, both certificate searches and post-install About checked')
