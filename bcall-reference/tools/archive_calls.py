"""Follow the nested boot calls in the checked TI-OS archive round trip."""
from pathlib import Path
import json
if not __debug__:raise SystemExit('Run without -O')
cases=json.loads(Path('cases.json').read_text())
# verify.py already checks the complete final archive record and all other
# Flash bytes. Keep input and output registers for each nested operation.
seen={}
visits={}
watch=False
with Path('.cache/execution.log').open('rb') as log:
    for line in log:
        if line[:1]==b'@':
            k=line[1:].strip().decode()
            number=seen.get(k,0)
            seen[k]=number+1
            watch=k in ('4FD8','4FDB','4FDE','50B9') and cases[k][number]['checks']['archive']
            if watch:
                name=k+'-'+watch
                assert name not in visits
                visits[name]=[]
                prev=None
                active=None
            continue
        if not watch:continue
        row=line.decode().split()
        if row[0] in ('1F:4BDB','1F:4BE2') and prev[0]=='00:2B1C':
            assert active is None and row[1][:2]=='0C'
            single=row[0]=='1F:4BDB'
            active=dict(selector='8021' if single else '8087',dest=row[3],source=row[2][:2] if single else row[4],
                        count=1 if single else int(row[2],16),sp=row[7],ix=row[5])
        if active and row[0]=='00:2B9E':
            assert prev[0]=='1F:4BF1' and prev[7]==active['sp'] and prev[5]==active['ix']
            assert int(row[7],16)==int(active['sp'],16)+2
            assert row[1:3]==['0044','0000']
            assert int(row[3],16)==int(active['dest'],16)+active['count']
            assert int(row[4],16)==(0x8478 if active['selector']=='8021' else int(active['source'],16))+active['count']
            active.update(end_de=row[3],end_hl=row[4])
            visits[name].append(active)
            active=None
        prev=row
assert len(visits)==6
for name,v in visits.items():
    expected=[('8021','4001','F0',1)]
    if name.endswith('store'):
        expected=[('8021','4000','F0',1),('8021','4001','FE',1),('8087','4002','83F9',2),
                  ('8087','4004','8478',9),('8087','400D','9DB7',9),('8021','4001','FC',1)]
    assert [(x['selector'],x['dest'],x['source'],x['count']) for x in v]==expected,name
Path('archive-calls.json').write_text(json.dumps(visits,indent=2)+'\n')
print('21 nested returns in six archive operations checked')
