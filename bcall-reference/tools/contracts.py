"""Export fixture inputs and observed register effects separately from assertions."""
from collections import defaultdict
from pathlib import Path
import inspect
import json

PAIRS=('af','bc','de','hl','ix','iy')

def register_bytes(regs):
    for pair in PAIRS:
        if pair[0]=='i':
            yield pair.upper(),regs[pair]
        else:
            yield pair[0].upper(),regs[pair]>>8
            yield pair[1].upper(),regs[pair]&255

def ranges(patches):
    # Keep bulky buffers and OS snapshots local. Always identify their ranges.
    result=[]
    for a,s in patches.items():  # Later overlays win, including over snapshots.
        if isinstance(s,(float,tuple)):
            result.append([f'{a:04X}',9,s])
            continue
        if not len(s):continue
        if result and int(result[-1][0],16)+result[-1][1]==a and isinstance(result[-1][-1],str):
            row=result[-1]
            row[1]+=len(s)
            row[2]=row[2]+s.hex() if row[1]<=16 else ''
        else:
            result.append([f'{a:04X}',len(s),s.hex() if len(s)<=16 else ''])
    return result

def fixture(params):
    f=inspect.currentframe().f_back.f_back
    while f.f_back and f.f_back.f_code.co_name!='verify' and f.f_code.co_name!='verify':
        f=f.f_back
    name=Path(f.f_code.co_filename).name
    v=params
    mode='transfer' if v['until'] else 'handler' if v['error'] else 'returned'
    return dict(source=f'{name}:{f.f_lineno}',outcome=mode,entry='BCALL' if v['native'] is None else 'JP' if v['native'] else 'CALL',
        base='closed' if v['home']=='closed' else 'home' if v['home'] else 'synthetic',
        before={k:f'{v["initial"][k]:04X}' for k in PAIRS},ram=ranges(v['ram'] or {}),
        checks=dict(archive=v['archive'],registers=v['expect'] or {},flags=v['flags'],memory=ranges(v['memory'] or {}),
                    lcd=bool(v['display']),wire=bool(v['peer'])),stop=v['until'],stack=v['native'],key=v['key'])

def save(cases,routes):
    groups=defaultdict(list)
    for case in cases:
        _,k,note,*_,record=case
        record['note']=note
        record['rom']=routes[k]
        groups[k].append(record)
    Path('cases.json').write_text('{\n'+',\n'.join('  "'+k+'": [\n'+',\n'.join(
        '    '+json.dumps(c,ensure_ascii=False,separators=(',',':')) for c in groups[k])+'\n  ]' for k in sorted(groups))+'\n}\n')

def example(k,records):
    if k=='4A4A':
        return next(c for c in records if ['A100',3,'414242'] in c['ram'])
    if k=='4F21':return records[-1]
    return next((c for c in records if c['outcome']=='returned'),records[0])

def describe(out,records,first):
    def changes(record):
        result=[]
        for key in ('before','after'):
            result.append(dict(register_bytes({k:int(v,16) for k,v in record[key].items()})))
        return {k for k,v in result[0].items() if v!=result[1][k]}
    normal=[c for c in records if c['outcome']=='returned']
    if normal:
        changed=set.union(*(changes(c) for c in normal))
        ordered=' '.join(k for k in 'A F B C D E H L IX IY'.split() if k in changed)
        print('**Changed on return** '+(f'`{ordered}`' if changed else 'No tracked register changed')+' · union across checked cases  ',file=out)
    checks=first['checks']
    pairs=' '.join(k.upper()+'=$'+v for k,v in first['before'].items())
    n=records.index(first)+1
    print(f'**Example input** Case {n} · {first["entry"]} · {first["base"]} RAM · `{pairs}`  ',file=out)
    if first['ram']:
        patches=[f'${a} ← '+(bytes.fromhex(v).hex(' ').upper() if v else f'{size} bytes') for a,size,v in first['ram']]
        print('**RAM setup** `'+' · '.join(patches[:4])+(' …' if len(patches)>4 else '')+'`  ',file=out)
    reg=[k.upper()+'=$'+format(v,'02X') for k,v in checks['registers'].items()]
    if checks['flags']:
        mask,val=checks['flags']
        reg.append(f'F & ${mask:02X} = ${val:02X}')
    for a,n,v in checks['memory'][:3]:
        if isinstance(v,list):v=v[0]
        if isinstance(v,float):reg.append(f'(${a}) ≈ {v:g}')
        elif v and n<=9:reg.append(f'(${a}) = '+bytes.fromhex(v).hex(' ').upper())
        else:reg.append(f'{n} bytes at ${a}')
    if checks['lcd']:reg.append('LCD')
    if checks['wire']:reg.append('wire bytes')
    if reg:print('**Example checks** `'+' · '.join(reg)+'`  ',file=out)
    files=sorted({c['source'].split(':')[0] for c in records})
    print('**Test code** '+', '.join(f'[{f}](../tools/{f})' for f in files)+'  ',file=out)
