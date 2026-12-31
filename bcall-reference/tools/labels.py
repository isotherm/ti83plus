"""Resolve display names without changing the original source records."""
import json
from pathlib import Path

sources=json.loads(Path('sources.json').read_text())
findings=json.loads(Path('findings.json').read_text())

def aliases(k):
    """Preserve spelling differences and list every source for each name."""
    row=sources.get(k,{})
    result={}
    for source,labels in (
        ('TI',row.get('ti',[])),
        ('TI SDK',[row.get('sdk_name')]),
        ('WikiTI',[row.get('wiki')]),
        ('Wilson',row.get('wilson',[])),
        ('Research',[findings.get(k,{}).get('name')])):
        for raw in labels:
            if not raw:continue
            origins=result.setdefault(raw.lstrip('_'),[])
            if source not in origins:origins.append(source)
    return result

def primary(k):
    name,origins=next(iter(aliases(k).items()))
    return name,', '.join(origins)
