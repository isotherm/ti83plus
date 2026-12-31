"""Check published pages, cross-model links and counts against the saved trace runs."""
from pathlib import Path
import re
import subprocess
import sys

root=Path('ti84plus')
docs={p:p.read_bytes() for p in root.glob('*.md')}
assert len(docs)==10
assert docs[root/'added.md'].count(b'[Caller replay]')==36
for label,n in [('Keypad replay',28),('Parser replay',6),('TI app replay',2)]:
    assert docs[root/'quick.md'].count((', '+label).encode())==n
subprocess.run([sys.executable,root/'build.py'],check=True)
anchors={}
for p,raw in docs.items():
    assert p.read_bytes()==raw,f'Stale generated page {p}'
    text=raw.decode()
    assert text.startswith('# Monochrome TI-84 Plus')
    for dest in re.findall(r'\]\(([^)]+)\)',text):
        if dest.startswith('https://'):continue
        file,_,tag=dest.partition('#')
        target=(root/file).resolve()
        assert target.is_file(),target
        if tag:
            if target not in anchors:
                ids=re.findall(r'<a id="([^"]+)">',target.read_text())
                assert len(set(ids))==len(ids),target
                anchors[target]=set(ids)
            assert tag in anchors[target],(p,dest)
for file,start,stop in [('shared',0x4000,0x50ec),('added',0x50ec,0x544c)]:
    ids=re.findall(r'<a id="os(....)">',docs[root/(file+'.md')].decode())
    assert ids==[f'{k:04X}' for k in range(start,stop,3)]
assert docs[root/'shared.md'].count(b'Same target')==369
assert docs[root/'quick.md'].count(b'| [$')==288
assert docs[root/'rom.md'].count(b'<a id="p')==1722
new=len((root/'verified.txt').read_text().splitlines())
assert docs[root/'added.md'].count(b'**Probe** passed')==31+new
assert f'marks {31+new} additions' in docs[root/'README.md'].decode()
assert new==149 and docs[root/'added.md'].count(b'[Targeted test]')==new
assert docs[root/'added.md'].count(b' \xc2\xb7 Partial\n')==149-new
for page,tag,count in [('callers','capture',36),('comparison','flags',12),('comparison','diff',451),('trials','trial',149)]:
    assert docs[root/(page+'.md')].count(f'<a id="{tag}'.encode())==count
for line in docs[root/'mathprint.md'].decode().splitlines():
    if re.fullmatch(r'\| \$.... \| \d+ \| \d+ \| \d+ \|',line):
        k,*counts=line.strip('| ').split(' | ')
        for mode,n in zip(['mp','classic','wide'],counts,strict=True):
            assert sum(l.startswith(k[1:]+' ') for l in (Path('.cache/84')/mode).read_text().splitlines())==int(n)
print('Monochrome TI-84 Plus pages, anchors, selector coverage and stock visit counts passed')
