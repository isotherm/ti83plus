"""Rebuild source candidates from the pinned editions and WikiTI index snapshot."""
from collections import defaultdict
from pathlib import Path
import hashlib
import json
import re
import subprocess
import zipfile

cache = Path('.cache')
if hashlib.sha256((cache/'ti83plus.zip').read_bytes()).hexdigest() != '1c680d09f88513adcd5029d5627c84c013fd7f7121a97ea4c2603f15721dcab3':
    raise SystemExit('Unexpected Wilson include archive')
sources = defaultdict(dict)
for src, lines, start, end in [
    ('ti', (cache/'ti83plus.inc').read_bytes(), 101, 661),
    ('wilson', zipfile.ZipFile(cache/'ti83plus.zip').read('ti83plus.inc'), 79, 1429),
]:
    for i, line in enumerate(lines.decode('latin1').splitlines(), 1):
        if not start <= i <= end or line.startswith('bootbtf'):
            continue
        match = re.match(r'(\w+)\s+equ\s+([\da-f]{4})h\b', line, re.I)
        if match:
            sources[match[2].upper()].setdefault(src, []).append(match[1])

wiki = json.loads(Path('wikiti.json').read_text())
assert len(wiki) == 454
for address, name in wiki.items():
    sources[address]['wiki'] = name
for page, also in [('8033', '8036 8039 803C 803F 4F2A 50A7'),
                   ('50B3', '50B6 80F0 80F3'),
                   ('8114', '80ED 8117 811A 811D 8120 8123 8126 8129')]:
    for address in also.split():
        sources[address]['also'] = page

pdf = subprocess.check_output(['pdftotext', '-layout', cache/'sdk.pdf', '-'], text=True)
names = {name.lstrip('_').lower(): address for address, row in sources.items()
         for name in row.get('ti', [])}
for page, text in enumerate(pdf.split('\f'), 1):
    if page < 8 or 'Category:' not in text:
        continue
    heading, body = text.split('Category:', 1)
    for name in re.findall(r'\w+', ' '.join(heading.strip().splitlines()[1:])):
        key = name.lower()
        if key not in names:
            hits = [k for k in names if k.replace('_','') == key.replace('_','')]
            assert len(hits) == 1, (page, name)
            key = hits[0]
        row = sources[names[key]]
        assert 'sdk' not in row
        row['sdk'] = page
        row['sdk_name'] = name
        row['topic'] = body.strip().splitlines()[0].strip()
Path('sources.json').write_text(json.dumps(sources, indent=2, sort_keys=True) + '\n')
