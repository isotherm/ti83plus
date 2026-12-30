"""Join source candidates, static paths, and two kinds of live evidence."""
import json
import contracts
from purpose import explain
import appdocs
appdocs.index()

from render import indexes, render, semantics, DATA, info
indexes()
import re
import subprocess
from collections import defaultdict, Counter
from pathlib import Path

program_notes={
    '4B9A':'E=$22 led to 1A:5061 for Z-Test. Changing the sample mean from 0 to 1 changed z from 0 to 1 and the upper-tail probability from .4999999995 to .1586552596.',
    '4B9D':'normalpdf(0) used A=$0C and returned .3989422804 through 1A:441A. tpdf(0,1) used A=$08 and returned .3183098862 through 1A:4766.',
    '50D7':'Disp 3+2 selected 18:452C with A=$10. Z-Test selected 18:498A with A=$36. Both handlers returned to 18:6E99 before evaluation continued.',
    '50DA':'For Z-Test the parser entered with A=$22 and passed six arguments to 18:4EBD. The handler returned to 18:6844 after the statistical calculation.'}
ui=json.loads(Path('workflows.json').read_text())
cache = Path('.cache')
fixtures=json.loads(Path('cases.json').read_text())
sources = json.loads(Path('sources.json').read_text())
rows = json.loads(Path('evidence.json').read_text())
subprocess.run([cache/'trace',cache/'ti83plus.rom','--sample',cache/'sample.log'],check=True)
reached = defaultdict(set)
outcomes = defaultdict(list)
activity = defaultdict(set)
for line in (cache/'sample.log').open():
    if line.startswith('@'):
        id,seed = line[1:].split()
        first = True
        assert int(seed) == len(outcomes[id])
    elif line.startswith('='):
        outcomes[id].append(line[1:].strip())
    else:
        pc,*events = line.split()
        if first:
            assert pc == rows[id]['target']
            first = False
        reached[id].add(pc)
        for event in events:
            # Exclude stack area and the bank latch used by BCALL itself.
            addr = int(event[1:],16)
            if event[0] in 'RW':
                if addr < 0xf000:
                    activity[id].add(event)
            elif addr%256 != 6:
                activity[id].add(event[0]+event[-2:])

tested = Counter()
for line in (cache/'execution.log').open():
    if line.startswith('@'):
        id = line[1:].strip()
        tested[id] += 1
        first = True
    else:
        pc = line.split()[0]
        if first:
            assert pc == rows[id]['target']
            first = False
        reached[id].add(pc)
assert set(tested) == {k for k,v in rows.items() if 'tested' in v}
for id in DATA:
    assert id not in outcomes
    outcomes[id]=['data','data']
assert set(outcomes)==set(rows) and all(len(v)==2 for v in outcomes.values())
targets = defaultdict(list)
for id, row in rows.items():
    targets[row['target']].append(id)
    bank = row['target'][:2]
    lines = (cache/'flow'/(id+'.asm')).read_text().splitlines()
    assert lines[0][:4] == row['target'][3:]
    local = {('00' if int(s[:4],16)<0x4000 else bank)+':'+s[:4] for s in lines if not s.startswith('!')}
    if id in DATA: local.clear()
    row.setdefault('exits',dict(returned=0,handler=0,transfer=0))
    assert sum(row['exits'].values())==tested[id]
    row.update(local=len(local),seen=len(local & reached[id]),stops=outcomes[id],cases=tested[id])
    row['limits'] = [s[2:] for s in lines if s.startswith('!')]
    row['access'] = sorted(activity[id])
    row['calls'] = sorted({s[5:] for s in lines if re.match(r'^.... (BCALL|BJUMP|CALL|RST) ',s)})
Path('coverage.json').write_text(json.dumps({k:{f:v[f] for f in
    ('local','seen','stops','cases','exits','limits','access','calls')} for k,v in rows.items()},indent=2)+'\n')

warnings = {
    '43CC':'TI’s September include corrects the June address. This entry loads HL with OP1 before falling through to the HL variant. See [analysis](../analysis.md#complex).',
    '43CF':'Uses the caller’s HL. The June TI include incorrectly assigned _PushMCplxO1 here. See [analysis](../analysis.md#complex).',
    '4012':'**Incorrect results possible for A > 128.** See [division analysis](../analysis.md#division).',
    '400F':'Shares the division loop with $4012 after loading 10. See [division analysis](../analysis.md#division).',
    '4972':'See [keyboard analysis](../analysis.md#keyboard).',
    '500B':'See [keyboard analysis](../analysis.md#keyboard).',
    '4018':'See [scan-code analysis](../analysis.md#keyboard).',
    '450A':'See [string analysis](../analysis.md#text).',
    '4F2A':'WikiTI groups this with immediate returns. Here the first instruction calls $2C89. A conditional return follows, then a longer path.',
    '4FE1':'WikiTI’s heading points to $4C18. Here the code adds E to A and clears two bits at IY+$28. It differs from the override reset.',
    '4C18':'Confirmed reset of bit 5 at IY+$2D. See the conflicting WikiTI label at $4FE1.',
    '4C2D':'The WikiTI page body says $4C2C. Only $4C2D is aligned. The copy goes from slot B to slot C.',
    '4621':'Incoming flags select the operation. Carry selects division. With carry clear, Z selects addition and NZ subtraction.',
    '4BA0':'The positive integer examples agree with log10(Γ(x)).',
    '4F1E':'See the [receive and compaction test](../analysis.md#receiving-a-list).',
    '4786':'**Width is in B on the no-hook path.** See [small font analysis](../analysis.md#width).',
    '4A4A':'**Borrow changes the count.** See [the comparison counterexample](../analysis.md#compare-names).',
    '467B':'See the [normal distribution comparison](../analysis.md#cdf).',
    '4F00':'[First-bit precondition](../analysis.md#wire) applies even when the link handshake completes.',
    '4A7A':'Wilson and WikiTI assign CatalogChk to different slots. Compare $4A7D before relying on either label.',
    '4A7D':'Wilson calls this _clrTR and places CatalogChk at $4A7A. The two destinations differ.',
    '46F0':'Wilson supplies two incompatible labels here. Cursor hook registration was tested at $4F60.',
    '4CED':'Only the WikiTI index was available for this page. Its detail URL returned an internal error.',
    '45D3':'The routine stores $45 at $85DE and returns without testing for equality. Treat the Wilson name with caution.',
}
for id in ("47CB","47C8","42E2","4BA9"):
    warnings[id]="See [indirect sorting and order statistics](../analysis.md#indirect-sort)."
for id in ("80B4","8030","805A"):
    warnings[id]="See [tagged fields and length decoding](../analysis.md#tags)."
for id in ['4000']+[f'{a:04X}' for a in range(0x4495,0x44d8,3)]:
    warnings[id]='Transfers control to a saved error handler. See [error frame](../analysis.md#errors).'

def link(id):
    return f'calls/{id[:2]}.md#s{id}' if id in rows else 'outside.md#s'+id

def candidates(id):
    r = sources.get(id,{})
    items = []
    if 'ti' in r:
        items.append('TI '+', '.join('`'+n+'`' for n in r['ti']))
    if 'sdk' in r:
        items.append(f'[SDK p. {r["sdk"]}](https://archive.org/download/83psdk/83psysroutines.pdf#page={r["sdk"]}) · {r["topic"]}')
    wiki = id if 'wiki' in r else r.get('also')
    if wiki:
        name = r.get('wiki','see $'+wiki)
        items.append(f'[WikiTI `{name}`](https://wikiti.brandonw.net/index.php/83Plus:BCALLs:{wiki})')
    if 'wilson' in r:
        items.append('Wilson '+', '.join('`'+n+'`' for n in r['wilson']))
    return ' · '.join(items) or 'No source label'

def name(id):
    if id in semantics and not any(t in sources.get(id,{}) for t in ('ti','wiki','wilson')):
        return semantics[id]["name"]
    r = sources.get(id,{})
    return (r.get('ti') or [r.get('wiki')] if 'ti' in r or 'wiki' in r else r.get('wilson',['Unnamed']))[0]

Path('calls').mkdir(exist_ok=True)
for prefix in sorted({i[:2] for i in rows}):
    with Path(f'calls/{prefix}.md').open('w') as out:
        print(f'# BCALLs · ${prefix}xx\n\n[Reference and evidence key](../README.md) · [Name index](../names.md) · [Terminology](../terminology.md) · [Applications](../applications.md)\n', file=out)
        print('OS 1.16, boot 1.00. Names are source claims. Descriptive names for unlabeled entries are inferred. See [methods](../methods.md).\n',file=out)
        for id,r in rows.items():
            if id[:2]!=prefix:
                continue
            print(f'<a id="s{id}"></a>\n## ${id} · `{name(id)}`\n\n{candidates(id)}\n',file=out)
            desc=semantics[id]['summary'] if id in semantics else explain(id,name(id))
            assert desc,id
            print('**Purpose** '+desc+'\n',file=out)
            if id=='4AFE':
                print('**[Live parser replay](../live.md#parser)** All 12 captured entries returned through the BCALL dispatcher with matching results. For example, prgmABC built the name in OP1, ran 3+2 and displayed 5.\n',file=out)
            if id in ('44DD','44E0','4495','4498'):
                print('**[Nested handlers](../live.md#frames)** After either removing the inner frame or catching division by zero, the outer handler caught overflow and restored the original stack pointers.\n',file=out)
            if id=='8024':
                print('**[GarbageCollect](../live.md#collect)** Confirming the command removed a deleted variable record on user page $0C. Declining preserved it. Both paths returned to the home screen.\n',file=out)
            if id in ('8021','8087','4FD8','4FDB','4FDE','50B9'):
                print('**[Archive round trip](../live.md#archive)** Six TI-OS archive operations checked 12 byte writes and 9 block writes through the return to 00:2B9E. The final record and RAM copy of Q=7 were checked separately.\n',file=out)
            if id in ('50CB','8072'):
                print('**[Disconnected link](../live.md#disconnected)** '+('Returned with A and errNo both $23 and the original SP restored.' if id=='50CB' else 'Displayed the receive error. ENTER led to power-off at 00:0AA8.')+' Successful reception remains untested.\n',file=out)
            if id=='80D2':
                print('**[Power-off test](../live.md#battery)** ENTER, CLEAR and a 100-scan timeout all reached HALT at 00:0AA8 with SP=$FFC5.\n',file=out)
            if id in ('4E5E','4E61'):
                print('**[Running program](../live.md#input)** Disp of the destination variable confirmed that 2+3 remained text in Str1 and evaluated to 5 in X. The isolated editor test below has no assignment destination.\n',file=out)
            if id in program_notes:
                print('**[TI-BASIC execution](../live.md#programs)** '+program_notes[id]+'\n',file=out)
            if id in ui:
                print('**[Live keypad test](../live.md#monitor)** '+ui[id]['note']+'\n',file=out)
            appdocs.render_apps(out,id)
            first=None
            if id in fixtures:
                example=contracts.example(id,fixtures[id])
                first=example['note']
                print(('**Isolated test** ' if id=='4AFE' else '**Example checked** ')+first.rstrip('.')+'.\n',file=out)
                contracts.describe(out,fixtures[id],example)
                print(file=out)
            render(out,id)
            if id in DATA:
                continue
            if id in warnings:
                print('> '+warnings[id]+'\n',file=out)
            print(f'**Dispatch** `{r["target"]}` · table offset `${r["offset"]}` · bank byte `${r["bank"]}`  ',file=out)
            print('**Entry** `'+'  →  '.join(r['entry'])+'`\n',file=out)
            if len(targets[r['target']])>1:
                print('Shared destination with '+', '.join('$'+k for k in targets[r['target']] if k!=id)+'.\n',file=out)
            if 'static' in r:
                print('**Static finding** '+r['static']+'.\n',file=out)
            if r['cases']:
                e=r['exits']
                print(f'**Baseline exits** · {e["returned"]} normal returns · {e["handler"]} error unwinds · {e["transfer"]} intermediate stops  ',file=out)
            for note in r.get('tested',[]):
                if note==first:continue
                print('**Tested** '+note+'.\n',file=out)
            if 'tested' not in r and 'static' not in r:
                print('Purpose or calling convention still under review.\n',file=out)
            print(f'**Observed PCs** {r["seen"]}/{r["local"]} in local walk · **Samples** {" / ".join(r["stops"])} · **Behavior tests** {r["cases"]}  ',file=out)
            if r['limits']:
                print('Walk stopped on '+', '.join(r['limits'])+'.  ',file=out)
            if r['access']:
                print('Sample accesses `'+' '.join(r['access'][:12])+'`'+(' …' if len(r['access'])>12 else '')+'  ',file=out)
            print('',file=out)
with Path('outside.md').open('w') as out:
    print('# Source candidates outside the 1.16 tables\n\n[Reference](README.md)\n\nThese are not verified BCALL selectors for this image. An out-of-range entry may belong to a different OS or model.\n',file=out)
    for id in sorted(sources.keys()-rows.keys()):
        why = 'Misaligned within the OS table' if id<'50EC' else 'Outside the observed tables'
        print(f'<a id="s{id}"></a>\n### ${id} · {why}\n\n{candidates(id)}\n',file=out)
with Path('names.md').open('w') as out:
    print('# BCALL name index\n\n[Reference](README.md) · Source labels are unverified unless the linked record provides supporting evidence.\n',file=out)
    aliases = defaultdict(list)
    for id,r in sources.items():
        for src in ('ti','wiki','wilson'):
            if src in r:
                for label in ([r[src]] if src=='wiki' else r[src]):
                    aliases[label.lstrip('_').casefold(),id].append((label,src))
    for id,record in semantics.items():
        aliases[record['name'].casefold(),id].append((record['name'],'analysis'))
    for (_,id),group in sorted(aliases.items()):
        print(f'- [`{group[0][0]}` · ${id}]({link(id)})'+(' · outside table' if id not in rows else ''),file=out)
print('Samples',Counter(v for pair in outcomes.values() for v in pair))
print('Tests',sum(tested.values()),len(tested),'walk limitations',sum(bool(r['limits']) for r in rows.values()))
print('local PCs sampled',sum(r['seen'] for r in rows.values()),'/',sum(r['local'] for r in rows.values()))

from review import review
from relations import ram
from render import call_link
review(info,rows,sources,targets,ram,call_link,DATA)

# Keep the review counts synchronized with the fixtures.
p=Path("README.md")
readme=p.read_text()
for label,n in [("Selectors with specific behavior tests",len(tested)),
                ("Of those, selectors without an SDK routine heading",sum("sdk" not in sources.get(i,{}) for i in tested))]:
    readme=re.sub(r'(?<='+re.escape(label)+r' \| )[0-9,]+',f'{n:,}',readme)
start=readme.index("**Behavior review")
end=readme.index("## Browse",start)
frames=[f for k,v in info.items() for f in v["native"] if k==f["selector"]]
replays=Counter(f["replay"] for f in frames)
matched={f["selector"] for f in frames if f["replay"]=="match"}
waypoints={k for k,r in rows.items() if r.get("tested") and all("(checked on reaching" in t for t in r["tested"])}
unnamed={k for k in rows if not any(t in sources.get(k,{}) for t in ("ti","wiki","wilson"))}
nested={v["rom"]:v["nested"] for v in info.values() if v["nested"]}
handlers={k for k,r in rows.items() if r['exits']['handler'] and not r['exits']['returned']}
normal={k for k,r in rows.items() if r['exits']['returned']}
assert len(handlers)+len(normal)+len(waypoints)==len(tested)
full_sends=set(json.loads(Path("transfers.json").read_text()))
assert full_sends<=waypoints
assert ui.keys()<=waypoints-full_sends and '4AFE' in handlers
archive_calls={r['selector'] for group in json.loads(Path('archive-calls.json').read_text()).values() for r in group}
assert archive_calls=={'8021','8087'} and archive_calls<=waypoints
gc=json.loads(Path('programs.json').read_text())
assert gc['collect']['archive']=='erased' and gc['cancel']['archive']=='unchanged'
archive_calls.add('8024')
returns=normal|full_sends|archive_calls|{k for k,v in ui.items() if v['returned']}|{'4AFE'}
assert program_notes.keys()<=waypoints-full_sends-ui.keys()
summary=f"""**Behavior review is ongoing.** {sum(tested.values()):,} assertions-based test cases cover {len(tested):,} code selectors, including the eight immediate returns. Four slots address numeric data. In this baseline suite, {len(normal):,} have a checked normal return, {len(handlers)} have a checked error unwind but no normal return, and {len(waypoints)} have only intermediate or nonreturning transfer checks. Of the {len(unnamed)} unlabeled slots, {len(unnamed & tested.keys())} have dedicated cases and {len(unnamed & DATA)} are data. Even tested routines can have unresolved paths and side effects.

The [archive operations](live.md#archive), [full link transfers](applications.md#sends), [parser replays](live.md#parser) and [keypad tests](live.md#monitor) bring the normal-return total to **{len(returns):,}**. In addition, four [TI-BASIC dispatchers](live.md#programs) have checked native continuations. Another {sum(not v['returned'] for v in ui.values())} tests reached a working monitor, 27 entries explicitly dispatch errors and [$4C51 launched installed applications](applications.md). Three more tests verify [nested error frames](live.md#frames), [directory transfer](calls/4F.md#s4F21) and [low-battery shutdown](live.md#battery). Two [disconnected link tests](live.md#disconnected) verify failure paths only. The remaining {len(waypoints-full_sends-ui.keys()-program_notes.keys()-archive_calls-{'44DD','4F21','80D2','50CB','8072'})} selectors have intermediate checks only. See the [review queue](review.md) for limitations.

The outcome tests also contain {sum(f["count"] for group in nested.values() for f in group):,} matched internal calls and returns at {len(nested)} physical destinations. See the [remaining work](review.md) by ROM neighborhood and source coverage.

Of 3,006 paired runs, 1,709 agreed on tracked effects and paths, 8 returned with differences and 1,289 stopped before both calls returned. Of {len(frames)} native CALL frames replayed through the dispatcher, {replays['match']} matched, {replays['different']} differed and {replays['incomplete']} did not complete within the budget. {len(matched)} selectors have at least one match, with an observed native caller. See [methods](methods.md) for limits and [relationships](relations.json) for the detailed observations.

"""
p.write_text(readme[:start]+summary.replace('assertions-based test cases','behavior tests')+readme[end:])

import quick
quick.build()
