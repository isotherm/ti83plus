"""Import one CPU view per bank into an analysis-only local Ghidra project."""
import os
import subprocess
import json
import re
from pathlib import Path

root = Path('.cache').resolve()
flow = root/'flow'
banks = root/'banks'
for d in (flow,banks,root/'home',root/'projects'):
    d.mkdir(exist_ok=True)
rom = (root/'ti83plus.rom').read_bytes()
sources = json.loads(Path('sources.json').read_text())
routes = json.loads(Path('evidence.json').read_text())
# Feed fixed-page bank stubs and executed instructions to the helper walk.
observed={v['target'] for table in json.loads((root/'indirect.json').read_text()).values() for v in table}
for a in range(0x2bbd,0x3ffb):
    if rom[a:a+3] in (bytes.fromhex('cd712b'),bytes.fromhex('cda62b')):
        dest=int.from_bytes(rom[a+3:a+5],'little')
        if 0x4000<=dest<0x8000 and 0x78<=rom[a+5]<=0x7f:
            observed.add(f'00:{a:04X}')
            observed.add(f'{rom[a+5]&31:02X}:{dest:04X}')
for line in (root/'session.log').open():
    if line.startswith('#'):
        off=int(line[1:],16)
        observed.add(f'{off//16384:02X}:{off if off<16384 else 16384+off%16384:04X}')
for logfile in ['sample.log','execution.log']:
    if (root/logfile).exists():
        for line in (root/logfile).open():
            if line.startswith('@'):
                data=line[1:5] in ('4243','4246','4249','424C')
            elif not data and re.match(r'^[0-9A-F]{2}:[0-7][0-9A-F]{3}',line):
                observed.add(line[:7])
(flow/'observed').write_text(''.join(addr+'\n' for addr in sorted(observed)))
with (flow/'ram').open('w') as f:
    for line in (root/'ti83plus.inc').read_text(encoding='latin1').splitlines()[663:1013]:
        m=re.match(r'(\w+)\s+equ\s+0?([8-F][0-9A-F]{3})h\b',line,re.I)
        if m:
            print(m[2].upper(),m[1],file=f)
findings = json.loads(Path('findings.json').read_text())
written = set()
with (flow/'seeds').open('w') as f:
    for id,row in routes.items():
        bank,pc = row['target'].split(':')
        page = int(bank,16)
        image = banks/(bank+'.bin')
        if bank not in written:
            written.add(bank)
            image.write_bytes(rom[:16384]+(rom[page*16384:(page+1)*16384] if page else b''))
        source = sources.get(id,{})
        name = source.get('ti', [source.get('wiki', source.get('wilson',[findings.get(id,{}).get('name','unknown')])[0])])[0]
        print(bank,pc,id,re.sub(r'\W','_',name),file=f)
os.environ['JAVA_TOOL_OPTIONS'] = '-Duser.home='+str(root/'home')+' -Djava.awt.headless=true'
project = 'TI83Plus116'
n = 1
while (root/'projects'/(project+'.gpr')).exists():
    n += 1
    project = f'TI83Plus116_{n}'
print('Creating', project)
import time
start = time.time_ns()
subprocess.run([os.environ.get('GHIDRA_HEADLESS','/opt/ghidra/support/analyzeHeadless'),
    root/'projects',project,'-import',banks,'-processor','z80:LE:16:default',
    '-loader','BinaryLoader','-noanalysis','-scriptPath',Path('tools').resolve(),
    '-postScript','BcallFlow.java',flow], check=True)
for id, row in routes.items():
    path = flow/(id+'.asm')
    assert path.stat().st_mtime_ns >= start, id
    assert path.read_text().startswith(row['target'][3:]+' '),id
print('All', len(routes), 'entries decoded')
