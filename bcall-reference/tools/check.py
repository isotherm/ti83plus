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
assert anchors == rows.keys() | sources.keys()
print(f'{len(anchors)} records, all internal links and {len(samples)} path fingerprints checked')
from purpose import descriptions
assert descriptions.keys()<=rows.keys()
purposes={}
for file in Path('calls').glob('*.md'):
    for section in file.read_text().split('<a id="s')[1:]:
        k=section[:4]
        desc,=re.findall(r'^\*\*Purpose\*\* (.+)$',section,re.M)
        assert desc.strip() and k not in purposes,k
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
assert quick.count('[Link error](live.md#disconnected)')==2
print('Disconnected link error paths checked')
archive_calls=json.loads(Path('archive-calls.json').read_text())
assert len(archive_calls)==6
assert [sum(r['selector']==k for group in archive_calls.values() for r in group) for k in ('8021','8087')]==[12,9]
assert quick.count('[Archive return](live.md#archive)')==2
assert '8 selectors have only intermediate checks.' in Path('review.md').read_text()
print('Archive byte and block returns checked')
# Reconcile the public index with the supplementary evidence. Baseline
# coverage.json deliberately remains a record of the isolated cases only.
results={line[4:8]:line.split(' | ')[3] for line in quick.splitlines() if line.startswith('| [$')}
assert results.keys()==rows.keys()
assert {k for k,v in results.items() if v=='Checkpoint'}==set('4F2D 802A 804E 8081 8093 8099 80A5 80AE'.split())
assert {k for k,v in results.items() if v.startswith('[Link error]')}=={'50CB','8072'}
assert results['8024']=='[GarbageCollect](live.md#collect)'
normal={'Return','[UI return](live.md#monitor)','[Full send](applications.md#sends)',
        '[Replay return](live.md#parser)','[Archive return](live.md#archive)',results['8024']}
count=sum(v in normal for v in results.values())
assert count==1443 and f'normal-return total to **{count:,}**' in Path('README.md').read_text()
print('All 1507 outcome labels reconciled, including 1443 checked returns')
