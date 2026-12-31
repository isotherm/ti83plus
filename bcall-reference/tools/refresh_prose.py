"""Refresh only the opening paragraphs and quick index, preserving all trace data."""
import json
import re
from pathlib import Path
from labels import primary, findings
from purpose import contexts, prose, research
import quick

rows=json.loads(Path('evidence.json').read_text())
assert contexts.keys() <= rows.keys() and research.keys()==findings.keys()
opening=re.compile(r'^\*\*Purpose\*\* .+(?:\n\n\*\*Programming context\*\* .+)?(?:\n\n\*\*ROM evidence\*\* .+)?',re.M)
seen=set()
pages={}
for page in Path('calls').glob('*.md'):
    parts=page.read_text().split('<a id="s')
    for i,part in enumerate(parts[1:],1):
        k=part[:4]
        assert k in rows and k not in seen,k
        seen.add(k)
        text=prose(k,primary(k)[0],findings)
        parts[i],count=opening.subn(lambda match:text,part)
        assert count==1,k
    pages[page]='<a id="s'.join(parts)
assert seen==rows.keys()
for page,text in pages.items():
    if page.read_text()!=text:
        page.write_text(text)
quick.build()
