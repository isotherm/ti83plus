"""Render physical-address and RAM indexes from firmware evidence."""
import json
import appdocs
from labels import primary
from collections import defaultdict
from pathlib import Path
from relations import targets, ram, title, link, pos, DATA

info=json.loads(Path('relations.json').read_text())
semantics=json.loads(Path('findings.json').read_text())

def call_link(id,base):
    label=title(id)
    return f'[`${id} {label}`]({base}{id[:2]}.md#s{id})'


def rom_anchor(addr):
    return 'p'+addr.replace(':','')


def group(items):
    return ', '.join(items)


def indexes():
    refs=defaultdict(lambda:defaultdict(set))
    with Path('rom.md').open('w') as out:
        print('# ROM entry index\n\n[Reference](README.md) · [RAM index](ram.md) · [Methods](methods.md)\n',file=out)
        print('Each address is a physical Flash bank and a Z80 PC. The file offset points to the implementation. A ◆ marks an observed transfer between consecutive PCs. Other sites are static candidates. Each site links to the enclosing selector where known. Multiple owners can share code.\n',file=out)
        for addr,ids in sorted(targets.items()):
            r=info[ids[0]]
            print(f'<a id="{rom_anchor(addr)}"></a>\n### `{addr}` · offset `${r["file"]}`\n',file=out)
            print('| Selector and name | Provenance |\n|---|---|',file=out)
            for k in ids:print(f'| {call_link(k,"calls/")} | {primary(k)[1]} |',file=out)
            print(file=out)
            for k in ids:appdocs.callers(out,k,'')
            if not r['incoming']:
                print('No incoming transfer resolved in the static ROM walk.\n',file=out)
            for e in r['incoming']:
                text='- '+('◆ ' if e['observed'] else '')+f'`{e["site"]}` {e["kind"]}'
                if e['via']:
                    text+=f' `{e["via"]}`'
                if e['owners']:
                    text+=' · '+group(call_link(k,'calls/') for k in e['owners'])
                if e['site']=='1D:5C2D' and '80AE' in ids:
                    text+=' · [About via 01:6543 → 00:3C73 → 1D:5C08](live.md#about)'
                print(text,file=out)
            print(file=out)
    for id,r in info.items():
        for a in r['ram']:
            refs[a][id].add('operand')
        for token in r['local_access']:
            refs[token[1:]][id].add('local '+token[0])
        for probe in r['comparison']:
            for kind in 'RW':
                for interval in probe['access'][kind]:
                    endpoints=interval.split('–')
                    for n in range(int(endpoints[0],16),int(endpoints[-1],16)+1):
                        a=f'{n:04X}'
                        if a in ram:
                            refs[a][id].add(kind)
    with Path('ram.md').open('w') as out:
        print('# RAM cross-reference\n\n[Reference](README.md) · [ROM index](rom.md)\n\nTI names with derived OP byte offsets and explicitly marked parser inferences. “operand” indicates a static address or pointer literal. Local R and local W come from behavior tests at instruction sites in the selector’s local walk. Plain R and W are reads and writes in the two ordinary CALL fixtures, including helpers. A buffer can have several uses.\n',file=out)
        for a,m in sorted(refs.items()):
            print(f'<a id="m{a}"></a>\n### `${a}` · {group(ram[a])}\n',file=out)
            for kind in ['operand','local R','local W','R','W']:
                ids=[call_link(k,'calls/') for k,v in m.items() if kind in v]
                if ids:
                    print('**'+kind+'** '+group(ids)+'\n',file=out)


def render(out,id):
    r=info[id]
    addr=r['rom']
    print(f'**Implementation** [`{addr}`](../rom.md#{rom_anchor(addr)}) · file `${r["file"]}` · {len(r["incoming"])} incoming sites  ',file=out)
    if r['block']:
        def ending(v):
            action={None:'limit',True:'taken',False:'fall-through'}[v['taken']]
            return f"{v['steps']} {'step' if v['steps']==1 else 'steps'} to `{v['site']} {v['asm']}` ({action}, next `{v['next']}`)"
        a,b=map(ending,r['block'])
        print('**[Entry checks](../methods.md#entry-checks)** '+('Both seeds · '+a if a==b else 'Seed 0 · '+a+' · Seed 1 · '+b)+'  ',file=out)
    if r['session']:
        print('**Booted session** '+group(f'{k} ({v})' for k,v in r['session'].items())+'  ',file=out)
    if r['nested']:
        f=next((f for f in r['nested'] if any(f['site']==e['site'] and f['root'] in e['owners'] for e in r['incoming'])),r['nested'][0])
        diff=group(f'{k} {v}→{f["after"][k]}' for k,v in f['before'].items() if v!=f['after'][k])
        print(f'**[Nested CALL](../methods.md#nested)** During {call_link(f["root"],"")} case {f["case"]} · `{f["site"]}` → `{addr}` · RET at `{f["ret"]}` → `{f["back"]}`  ',file=out)
        print('**On return** '+(diff or 'tracked register pairs unchanged')+'  ',file=out)
    if r['native']:
        f=r['native'][0]
        diff=group(f'{k} {v}→{f["after"][k]}' for k,v in f['before'].items() if v!=f['after'][k])
        mem=group(f['changed'][:6])+(' …' if len(f['changed'])>6 else '')
        print(f'**Native CALL** {f["phase"]} · `{f["site"]}` → `{addr}` · RET at `{f["ret"]}` → `{f["continuation"]}`  ',file=out)
        print(f'**After return** {diff or "tracked registers unchanged"} · RAM {mem or "unchanged below $F000"}  ',file=out)
        frame_summary=group(f["replay"] for f in r["native"])
        print(f'**BCALL replay** ${f["selector"]} · {frame_summary}  ',file=out)
        mismatch=next((x for x in r['native'] if x['differences']),None)
        if mismatch:
            print('**Native / replay difference** '+mismatch['phase']+' · `'+' '.join(mismatch['differences'])+'`  ',file=out)
    if r['flags']:
        effects=[]
        for site,v in r['flags'].items():
            label='/'.join(v['label'])
            effects.append(f'`{site}` {v["op"]} ${v["addr"]}.{v["bit"]} {label}'.strip())
        print('**Flag operands** (IY=$89F0) '+group(effects[:6])+(' …' if len(effects)>6 else '')+'  ',file=out)
    if r['outgoing']:
        edges=[]
        for e in r['outgoing']:
            links=group(call_link(k,'') for k in targets[e['target']])
            edges.append(f'`{e["site"]}` {e["kind"]} '+links)
        print('**Transfers** '+' · '.join(edges[:8])+(' …' if len(edges)>8 else '')+'  ',file=out)
    if r['local_access']:
        seen=[f'[{token[0]} {ram[token[1:]][0]}](../ram.md#m{token[1:]}) at `{event["site"]}` (case {event["case"]})'
              for token,event in r['local_access'].items()]
        print('**[Local RAM accesses](../methods.md#local-access)** '+group(seen[:5])+(' …' if len(seen)>5 else '')+'  ',file=out)
    if r['ram']:
        addrs=[f'[{"/".join(ram[a])} `${a}`](../ram.md#m{a})' for a in r['ram']]
        print('**RAM operands** '+group(addrs[:10])+(' …' if len(addrs)>10 else '')+'  ',file=out)
    print(file=out)
    if r['indirect']:
        print('**Indirect jump tests** · TilEm reached each listed destination. The target bodies were outside this check.\n',file=out)
        print('| Input | Pointer word | Destination |\n|---|---|---|',file=out)
        for t in r['indirect']:
            index=t['input'] if 'input' in t else f'A=${t["a"]:02X}'
            print(f'| {index} | `{t["word"]}` | `{t["target"]}` |',file=out)
        print(file=out)
    if id in DATA:
        return
    print('[Paired runs](../methods.md) · delta from entry to stop for the direct CALL. Values are hexadecimal.\n',file=out)
    print('| Seed | BCALL / direct | Comparison | Changed registers | Changed RAM |\n|---|---|---|---|---|',file=out)
    for i,z in enumerate(r['comparison']):
        regs=group(f'{k} {v.split("→")[1]}' for k,v in z['registers'].items()) or '—'
        mem=group(z['changed'][:5])+(' …' if len(z['changed'])>5 else '')
        print(f'| {i} | {z["public"]} / {z["direct"]} | {z["result"]} | {regs} | {mem or "—"} |',file=out)
    print(file=out)
