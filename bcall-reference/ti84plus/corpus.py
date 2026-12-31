"""Collect direct BCALL and B_JUMP operands from each distinct Flash package."""
from appscan import inputs,payload,sha256,cache
from pathlib import Path
import json,re
def packages():
    unique={}
    for source,name,data in inputs():
        digest=sha256(data).hexdigest()
        if digest not in unique:
            pages=payload(data)
            assert set(pages)==set(range(len(pages)))
            unique[digest]=(pages,[])
        unique[digest][1].append(name)
    assert len(unique)==235
    return unique
def sites(pages,known):
    for page,b in pages.items():
        for match in re.finditer(rb'(?=(\xef|\xcd\x50\x00)(..))',b,re.S):
            op,operand=match.groups()
            k=operand[::-1].hex().upper()
            if k in known:
                yield k,page,match.start()+0x4000,'RST' if len(op)==1 else 'JUMP'
def selectors():
    return set(json.loads(Path('evidence.json').read_text()))|{f'{n:04X}' for n in range(0x50ec,0x544c,3)}
if __name__=='__main__':
    from collections import Counter
    apps=packages()
    print(Counter((p[0][8:10].hex(),len(p)) for p,n in apps.values()))
    known=selectors()
    s=json.loads(Path('sources.json').read_text())
    hits=[h for p,n in apps.values() for h in sites(p,known)]
    print(len(hits),len(set(h[0] for h in hits)),Counter(h[-1] for h in hits))
    print(Counter(k for k,*_ in hits if 'sdk' not in s.get(k,{})).most_common(25))
    print(Counter(k for k,*_ in hits if '50EC'<=k<'8000').most_common(40))
    print([n[0][-45:] for p,n in apps.values() if len(p)>10])
