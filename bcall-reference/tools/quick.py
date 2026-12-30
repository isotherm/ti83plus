"""Build a compact functional index from the same descriptions as the detailed entries."""
import json
import re
from pathlib import Path

def build():
    rows=json.loads(Path('evidence.json').read_text())
    streams=json.loads(Path('transfers.json').read_text())
    ui=json.loads(Path('workflows.json').read_text())
    headings={}
    for p in sorted(Path('calls').glob('*.md')):
        for part in p.read_text().split('<a id="s')[1:]:
            k=part[:4]
            title=re.search(r'^## .*?`([^`]+)`',part,re.M)[1]
            purpose=re.search(r'^\*\*Purpose\*\* (.+)',part,re.M)[1]
            purpose=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',purpose)
            headings[k]=(title,purpose.replace('|','&#124;'))
    assert headings.keys()==rows.keys()
    with Path('quick-reference.md').open('w') as out:
        print('''# BCALL quick reference

[Detailed reference](README.md) · [Terminology](terminology.md) · [Open questions](review.md) · [Application tests](applications.md)

Find a task or RAM name on this page, then follow the selector for inputs, examples and evidence. The ROM address opens the callers of that implementation on OS 1.16 and boot 1.00. Names without a source label are inferred.

The result column describes the strongest checked exit for the listed test cases. A return can still have untested branches. A transfer can be the intended result, for instance when the monitor takes over. A checkpoint confirms behavior only up to a particular instruction.
''',file=out)
        prefixes=sorted({k[:2] for k in rows})
        print(' · '.join(f'[${p}xx](quick-reference.md#q{p})' for p in prefixes),file=out)
        for p in prefixes:
            print(f'\n<a id="q{p}"></a>\n## ${p}xx\n\n| Selector | ROM | Name | Result | Purpose |\n|---|---|---|---|---|',file=out)
            for k,r in rows.items():
                if not k.startswith(p):continue
                a=r['target']
                name,desc=headings[k]
                if 'data' in r:result='Data'
                elif k in streams:result='[Full send](applications.md#sends)'
                elif k=='4C51':result='[App entry](applications.md)'
                elif k=='4AFE':result='[Replay return](live.md#parser)'
                elif k in ('4B9A','4B9D','50D7','50DA'):result='[Program result](live.md#programs)'
                elif k in ui:result='[UI return](live.md#monitor)' if ui[k]['returned'] else '[Monitor](live.md#monitor)'
                elif r['exits']['returned']:result='Return'
                elif r['exits']['handler']:result='Error handler'
                elif k in ('4027','402A','402D','4C8A','4C9F','5002','5005','4F21'):result='Transfer'
                elif k=='44DD':result='[Nested handlers](live.md#frames)'
                elif k in ('50CB','8072'):result='[Link error](live.md#disconnected)'
                elif k in ('8021','8087'):result='[Archive return](live.md#archive)'
                elif k=='8024':result='[GarbageCollect](live.md#collect)'
                elif k=='80D2':result='[Shutdown](live.md#battery)'
                else:result='Checkpoint'
                print(f'| [${k}](calls/{p}.md#s{k}) | [{a}](rom.md#p{a.replace(":","")}) | `{name}` | {result} | {desc} |',file=out)
if __name__=='__main__':build()
