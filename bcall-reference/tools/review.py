"""Prioritize unresolved contracts by shared implementations, callers and RAM."""
from pathlib import Path
from labels import primary
import json
from collections import defaultdict

# Group by the observed postcondition. A stopped PC alone does not prove
# that a routine always transfers or that its downstream work succeeded.
STOPS = [
    ('Stack replacement', '4027 402A 402D 4C8A 4C9F 5002 5005',
     'SP was replaced from $85BC. The test checks the destination context or monitor entry. A RET to the original dispatcher frame is no longer an appropriate endpoint.'),
    ('Native continuation', '44DD',
     'The native CALL resumes at the instruction after the call with SP ten bytes lower. The new error frame is the output. A balanced-stack RET would discard that result.'),
    ('Indexed transfers', '4B9A 4B9D 50D7 50DA',
     'The input, table word and reached destination agree. These checks stop before the selected handler executes.'),
    ('Monitor and key handling', '401B 401E 4021 4024 4048 4C90 4E5E 4E61 4FD5 5008',
     'These tests observe entry into a loop, a callback, a context switch or preparation for a power transition. They do not check a complete interactive session.'),
    ('Link protocol prefixes', '4F21 4F2D',
     'The directory test includes all packets and reaches the monitor after the final ACK. The field transfer test checks setup only.'),
    ('Initialization, editor and parser setup', '404E 4C03 4C21 4C3C 4CA8 4D3E 4FC3 50C5',
     'The assertions cover the recorded setup or state change. Check the continuation separately before relying on its final effect.'),
    ('Flash and boot checkpoints', '50CB 8021 8024 802A 804E 8072 8081 8087 8093 8099 80A5 80AE 80D2',
     'The test stops before the certificate write. No verified OS or app workflow in this suite used this entry.'),
]
STOP_GROUP={k:title for title,ids,_ in STOPS for k in ids.split()}

def review(info,rows,sources,targets,ram,call_link,data):
    done={k for k,r in rows.items() if r.get('tested')}
    groups=defaultdict(list)
    open_items=rows.keys()-done-data
    checkpoints={k for k in done if all('(checked on reaching' in n for n in rows[k]['tested'])}
    checkpoints-=set(json.loads(Path('transfers.json').read_text()))
    checkpoints-=set(json.loads(Path("workflows.json").read_text()))
    checkpoints-=set('4B9A 4B9D 50D7 50DA 44DD 4F21 80D2 50CB 8072 8021 8087 8024 8093 8099 80A5'.split())
    limited={'4F2D','804E','8081','80AE'}
    checkpoints-=limited
    assert checkpoints=={'802A'}
    assert checkpoints<=set(STOP_GROUP),checkpoints-set(STOP_GROUP)
    errors={k for k in done if rows[k]['exits']['handler'] and not rows[k]['exits']['returned']}
    errors.discard('4AFE')
    error_entries={k for k in errors if 0x4495<=int(k,16)<=0x44d7 or k in ('4000','4678','4D41','4D44')}
    disconnected={'50CB'}
    for k in sorted(open_items|checkpoints|errors|disconnected|limited):
        r=info[k]
        callers={owner for edge in r['incoming'] for owner in edge['owners']}
        callees={v for edge in r['outgoing'] for v in targets[edge['target']]}
        examples={f['root'] for f in r['nested']}
        linked=(callers|callees|examples)&done-{k}
        other=set(targets[r['rom']])&done-{k}
        src=primary(k)[1]
        group=('Native request replay' if k=='8081' else 'Debugger outcomes with protected reads' if k in limited else 'Link errors only' if k in disconnected else 'Application launch verified separately' if k=='4C51' else 'Explicit error transfers' if k in error_entries else 'Error path without a checked normal return' if k in errors else STOP_GROUP[k] if k in checkpoints else 'Shared physical entry' if other else
               'Observed during an outcome test' if examples else 'Replayed from a live session' if any(
               f['replay']=='match' for f in r['native']) else 'Linked to a tested entry' if linked else
               'Labeled RAM operands' if r['ram'] else 'Other paths')
        neighbors=sorted(other|linked,key=lambda n:(n not in other,n not in examples,n not in callers,n))
        links=', '.join(call_link(n,'calls/') for n in neighbors[:3])
        refs=', '.join(f'[{ram[a][0]}](ram.md#m{a})' for a in list(r['ram'])[:4])
        row=f'| {call_link(k,"calls/")} | [`{r["rom"]}`](rom.md#p{r["rom"].replace(":","")}) | {src} | {links} | {refs} |'
        groups[group].append((src!='Research',r['rom'],row))
    with Path('review.md').open('w') as out:
        print('# Open behavior checks\n\n[Reference](README.md) · [ROM index](rom.md) · [RAM index](ram.md)\n',file=out)
        print(f'[Six contracts remain open](live.md#limits). $802A has an intermediate check, $50CB has two failure cases and three other routines returned with protected-read warnings. [$8081 replayed through Clear to Send](live.md#rts) with no protected reads. Its isolated power-off case remains a separate control. The [official TI transfers](live.md#update) exercised $8072, $8093, $8099 and $80A5. [Nested handlers](live.md#frames), [directory transfer](calls/4F.md#s4F21) and [shutdown](live.md#battery) were checked through their intended outcomes. See the [archive calls](live.md#archive), [TI-BASIC results](live.md#programs), [parser replays](live.md#parser) and [interactive tests](live.md#monitor) for additional outcomes. The [full transfer tests](applications.md#sends) now check normal returns from $4F30, $4F36 and $4F39. The stock image has no app. [Separate launch tests](applications.md) cover the successful path of $4C51. Another {len(error_entries)} explicitly enter the error dispatcher, where an unwind is expected. This index prioritizes test design. Passing one case does not close a contract. Each group lists inferred names first, then physical addresses. Related entries can be callers, callees, enclosing tests or aliases. RAM operands can be pointers.\n',file=out)
        for bucket in ['Shared physical entry','Observed during an outcome test','Replayed from a live session',
                       'Linked to a tested entry','Labeled RAM operands','Other paths','Link errors only','Debugger outcomes with protected reads','Native request replay','Application launch verified separately','Error path without a checked normal return',*(title for title,_,_ in STOPS),'Explicit error transfers']:
            if not groups[bucket]:continue
            explanation=next((msg+'\n\n' for name,_,msg in STOPS if name==bucket),'')
            print(f'## {bucket} · {len(groups[bucket])}\n\n{explanation}| Selector | ROM | Provenance | Related tested entries | RAM leads |\n|---|---|---|---|---|',file=out)
            for _,_,row in sorted(groups[bucket]):print(row,file=out)
            print(file=out)
