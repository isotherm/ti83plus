"""Join execution and control-flow by physical Flash address, never by PC alone."""
from collections import defaultdict, Counter
from pathlib import Path
import json
import re
from compare import DATA, CACHE

FLOW=CACHE/'flow'
ROM=(CACHE/'ti83plus.rom').read_bytes()
entries=json.loads(Path('evidence.json').read_text())
sources=json.loads(Path('sources.json').read_text())
targets=defaultdict(list)
for selector,entry in entries.items():
    targets[entry['target']].append(selector)


def pos(addr):
    bank,pc=(int(x,16) for x in addr.split(':'))
    return 16384*bank+pc%16384


def address(bank,pc):
    if pc<0x4000:
        return f'00:{pc:04X}'
    if bank and pc<0x8000:
        return f'{bank:02X}:{pc:04X}'


def title(id):
    rec=sources.get(id,{})
    return (rec.get('ti') or [rec.get('wiki')] if 'ti' in rec or 'wiki' in rec
            else rec.get('wilson',['Unnamed']))[0]


def link(id,base=''):
    return f'[{id} {title(id).lstrip("_")}]({base}{id[:2]}.md#s{id})'


def short(values):
    numbers=sorted(set(int(x,16) for x in values))
    result=[]
    while numbers:
        first=last=numbers.pop(0)
        while numbers and numbers[0]==last+1:
            last=numbers.pop(0)
        result.append(f'{first:04X}' if first==last else f'{first:04X}–{last:04X}')
    return result


def parse_runs():
    runs=defaultdict(list)
    transitions=set()
    for line in (CACHE/'compare.log').open():
        if line.startswith('@'):
            key,seed,direct,*inputs=line[1:].split()
            assert len(runs[key])==int(seed)*2+int(direct)
            prev=None
            visited=set()
            access=set()
            path=[]
        elif line.startswith('='):
            outcome,stop,*end=line[1:].split()
            assert path[0]==entries[key]['target']
            if outcome=='return':
                assert end[6]=='FF00' and stop.endswith(':9D98')
            # Ignore dispatcher frame unwinding for comparison against a native CALL.
            if not int(direct) and outcome=='return' and '00:2B9E' in path:
                path=path[:len(path)-1-path[::-1].index('00:2B9E')]
            change={k:f'{x}→{y}' for k,x,y in zip(('AF','BC','DE','HL','IX','IY','SP','IFF1'),inputs,end)
                    if x!=y and k!='SP'}
            runs[key].append(dict(status=outcome,stop=stop,registers=change,
                                   changed=end[8:],path=path,access=sorted(access)))
        else:
            pc,*events=line.split()
            if prev and pc in targets:
                transitions.add((prev,pc))
            if prev is None or pc!=prev:
                path.append(pc)
            prev=pc
            for x in events:
                if x[0] in 'RW' and int(x[1:],16)<0xf000:
                    access.add(x)
                elif x[0] in 'IO' and x[-2:]!='06':
                    access.add(x[0]+x[-2:])
    from nested import collect
    sites={k:{pc for pc,_,_ in local(k)} for k in entries if k not in DATA}
    nested,accesses=collect(CACHE/'execution.log',targets,ROM,pos,transitions,sites,ram)
    assert set(runs)==entries.keys()-DATA
    results={}
    for key,group in runs.items():
        assert len(group)==4
        paired=[]
        for public,near in (group[:2],group[2:]):
            status=public['status']
            same=all(public[k]==near[k] for k in ('registers','changed','access','path'))
            verdict=('agree' if same else 'different') if status==near['status']=='return' else 'incomplete'
            changes=near['changed']
            paired.append(dict(result=verdict,public=status,direct=near['status'],
                               registers=near['registers'],changed=short(x[:4] for x in changes),
                               examples=changes[:8],access={k:short(x[1:] for x in near['access'] if x.startswith(k))
                                                           for k in 'RWIO'}))
        results[key]=paired
    return results,transitions,nested,accesses


ram=defaultdict(list)
for line in (FLOW/'ram').read_text().splitlines():
    addr,label=line.split()
    ram[addr].append(label)
# Infer the byte ranges of OP slots from TI's spacing; retain exact names first.
for n in range(6):
    for off in range(1,11):
        a=f'{0x8478+n*11+off:04X}'
        if not ram[a]:
            ram[a].append(f'OP{n+1}+{off}')

# Derived from Y1, parser-save and parser-restore tests. These are inferred.
for addr,label in [('9652','source type'),('965B','first token'),('965D','parser cursor'),('965F','last token')]:
    ram[addr].append(label+' (inferred)')

# Only assign bit names inside known flag groups in this edition.
flagbits=defaultdict(list)
group_names=set("""trigFlags kbdFlags doneFlags ioDelFlag editFlags monFlags plotFlags grfModeFlags
graphFlags grfDBFlags textFlags ParsFlag2 newDispF apdFlags onFlags statFlags fmtFlags numMode
fmtOverride fmtEditFlags curFlags appFlags seqFlags promptFlags indicFlags shiftFlags tblFlags
sGrFlags newIndicFlags newFlags2 smartFlags more_Flags getSendFlg appLwrCaseFlag apiFlg3 apiFlg4
groupFlags fontFlags plotFlag3 DBKeyFlags""".split())
for line in (CACHE/'ti83plus.inc').read_text(encoding='latin1').splitlines()[1065:1302]:
    m=re.match(r'(\w+)\s+equ\s+(\d+)\b',line,re.I)
    if not m:
        continue
    name,n=m[1],int(m[2])
    if name in group_names:
        offset=n
    elif n<8 and name not in ('fmtBaseShift','smarter_mask','smarter_test'):
        flagbits[offset,n].append(name)


def flag_access(asm):
    m=re.fullmatch(r'(SET|RES|BIT) 0x([0-7]),\(IY\+0x([0-9a-f]+)\)',asm)
    if m:
        bit,off=int(m[2]),int(m[3],16)
        if off<128:
            return dict(op=m[1],bit=bit,offset=off,label=flagbits[off,bit],addr=f'{0x89f0+off:04X}')


instructions={}
for path in FLOW.glob('??.map'):
    for line in path.read_text().splitlines():
        pc,length,asm=line.split(' ',2)
        site=path.stem+':'+pc
        if site[:2]=='00' and 0x15b0<=int(pc,16)<0x160b:
            continue
        instructions[site]=(int(length),asm)
# Include TI's fixed-page internal bank gates even if no exported entry reached them.
for pc in range(0x2bbd,0x3fff):
    if ROM[pc:pc+3] not in (b'\xcd\x71\x2b',b'\xcd\xa6\x2b'):
        continue
    if 0x4000<=int.from_bytes(ROM[pc+3:pc+5],'little')<0x8000 and ROM[pc+5] in range(0x78,0x80):
        instructions.setdefault(f'00:{pc:04X}',(3,f'CALL 0x{int.from_bytes(ROM[pc+1:pc+3],"little"):04x}'))


def resolve(site,asm):
    """Return the edge class, physical address and intermediate gate if resolved."""
    op=asm.split()[0]
    if op not in ('CALL','JR','JP','DJNZ','RST'):
        return
    match=re.search(r'0x([a-f0-9]+)$',asm,re.I)
    if not match:
        return
    bank=int(site[:2],16)
    dest=int(match[1],16)
    loc=pos(site)
    if op=='RST' and dest==0x28 or op=='CALL' and dest==0x50:
        at=loc+(1 if op=='RST' else 3)
        sel=f'{int.from_bytes(ROM[at:at+2],"little"):04X}'
        if sel in entries:
            return ('BCALL' if op=='RST' else 'BJUMP',entries[sel]['target'],sel)
        return
    if op=='RST' and dest in (8,16,24,32,48) and ROM[dest]==0xc3:
        return ('RST',address(0,int.from_bytes(ROM[dest+1:dest+3],'little')),f'00:{dest:04X}')
    if op=='CALL' and dest in (0x2b71,0x2ba6):
        word=int.from_bytes(ROM[loc+3:loc+5],'little')
        if 0x4000<=word<0x8000:
            return ('FARCALL' if dest==0x2b71 else 'FARJUMP',address(ROM[loc+5]&31,word),None)
        return
    target=address(bank,dest)
    if target is None:
        return
    if target.startswith('00:') and target in instructions:
        gate=instructions[target][1]
        if gate in ('CALL 0x2b71','CALL 0x2ba6'):
            resolved=resolve(target,gate)
            if resolved:
                return (op+' via gate',resolved[1],target)
    return op,target,None


def local(id):
    """Keep direct relationships local. Stop following paths on another entry."""
    start=entries[id]['target']
    todo=[start]
    seen=set()
    while todo:
        site=todo.pop()
        if site not in instructions or site in seen:
            continue
        seen.add(site)
        length,asm=instructions[site]
        op=asm.split()[0]
        edge=resolve(site,asm)
        yield site,asm,edge
        if edge and op in ('JP','JR','DJNZ') and edge[1] not in targets and not edge[2]:
            todo.append(edge[1])
        if op in ('RETI','RETN','HALT') or asm=='RET' or op in ('JP','JR') and ',' not in asm:
            continue
        if asm in ('CALL 0x2b71','CALL 0x2ba6','CALL 0x0050'):
            continue
        if op=='RST' and ROM[pos(site)]==0xef:
            length=3
        nxt=address(int(site[:2],16),int(site[3:],16)+length)
        if nxt in targets and nxt!=start:
            yield site,asm,('fallthrough',nxt,None)
        elif nxt:
            todo.append(nxt)


def build():
    comparisons,transitions,nested,accesses=parse_runs()
    audited=json.loads((CACHE/"blocks.json").read_text())
    tables=json.loads((CACHE/'indirect.json').read_text())
    # Two more indirect jumps are reached with full application fixtures.
    cases=json.loads(Path('cases.json').read_text())
    for k in ('4B9A','50D7'):
        tables[k]=[]
        for case in cases[k]:
            if not case['stop']:continue
            page,dest,sp=case['stop']
            reg={r:int(value,16) for r,value in case['before'].items()}
            if k=='4B9A':
                idx=reg['de']&255
                word=0x5d29+2*(idx-0x22)
                label=f'E=${idx:02X}'
            else:
                c=reg['bc']&255
                idx=reg['af']>>8
                word={1:0x4000,2:0x46ba,3:0x6edd}[c]+2*idx
                label=f'C={c}, A=${idx:02X}'
            addr=f'{page:02X}:{word:04X}'
            off=pos(addr)
            assert int.from_bytes(ROM[off:off+2],'little')==dest==int(case['after']['hl'],16)
            tables[k].append(dict(input=label,word=addr,target=f'{page:02X}:{dest:04X}'))
    phases=defaultdict(Counter)
    def physical(offset):
        offset=int(offset,16)
        return address(offset//16384,offset if offset<16384 else 16384+offset%16384)
    for line in (CACHE/'session.log').open():
        if line.startswith('#'):
            continue
        phase,previous,here,*regs=line.split()
        dest=physical(here)
        phases[dest][phase]+=1
        transitions.add((physical(previous),dest))
    native=defaultdict(list)
    for line,replay in zip((CACHE/'native.log').open(),(CACHE/'replay.log').open(),strict=True):
        phase,site,entry,ret,back,sp,*values=line.split()
        src,dst=physical(site),physical(entry)
        selector,caller,offset,hit,returned,*diff=replay.split()
        assert caller==site and offset==entry and hit=='1' and entries[selector]['target']==dst
        status='incomplete' if returned=='0' else 'different' if diff else 'match'
        assert (src,dst) in transitions and dst in targets
        assert int(back,16)==int(site,16)+3 or int(site,16) in (0x3ffd,0x3ffe,0x3fff)
        assert ROM[int(ret,16)]==201 or ROM[int(ret,16)]&199==192
        names=('AF','BC','DE','HL','IX','IY')
        native[dst].append(dict(selector=selector,replay=status,differences=diff,phase=phase,site=src,ret=physical(ret),continuation=physical(back),sp=sp,
                                before=dict(zip(names,values[:6])),after=dict(zip(names,values[6:12])),
                                changed=short(v[:4] for v in values[12:]),examples=values[12:20]))
    flags=defaultdict(dict)
    labels=defaultdict(set)
    incoming=defaultdict(dict)
    outgoing=defaultdict(dict)
    relatives=defaultdict(set)
    local_refs=defaultdict(lambda:defaultdict(set))
    for site,(_,asm) in instructions.items():
        edge=resolve(site,asm)
        if edge and edge[1] in targets:
            incoming[edge[1]][site]=edge
    for dst,frames in list(native.items())+list(nested.items()):
        for frame in frames:
            incoming[dst].setdefault(frame['site'],('CALL',dst,None))
    for id,r in entries.items():
        if id in DATA:
            continue
        for site,asm,edge in local(id):
            effect=flag_access(asm)
            if effect:
                flags[id][site]=effect
            if edge and edge[1] in targets and edge[1]!=r['target']:
                outgoing[id][site]=edge
                incoming[edge[1]][site]=edge
                relatives[site].add(id)
            for m in re.finditer(r'0x([89a-f][a-f0-9]{3})\b',asm,re.I):
                addr=m[1].upper()
                if addr not in ram or not ('('+m[0]+')' in asm or re.match('LD (HL|DE|BC|IX|IY),',asm)):
                    continue
                local_refs[id][addr].add(site)
                labels[addr].add(id)
    def edges(mapping):
        return [dict(site=site,kind=op,target=dest,via=via,observed=(site,dest) in transitions,
                     owners=sorted(relatives[site])) for site,(op,dest,via) in sorted(mapping.items())]
    info={}
    for id,r in entries.items():
        dest=r['target']
        info[id]=dict(nested=nested.get(dest,[]),block=audited.get(id,[]),indirect=tables.get(id,[]),native=native[dest],flags=flags[id],session=dict(phases[dest]),rom=dest,file=f'{pos(dest):05X}',incoming=edges(incoming[dest]),
                      outgoing=edges(outgoing[id]),ram={a:sorted(v) for a,v in sorted(local_refs[id].items())},
                      local_access=accesses[id],comparison=comparisons.get(id,[]))
    Path('relations.json').write_text(json.dumps(info,indent=1,ensure_ascii=False)+'\n')
    print('Transfer sites',Counter(e[0] for m in incoming.values() for e in m.values()))
    print('Comparison',Counter(case['result'] for cases in comparisons.values() for case in cases))
    return info,labels


if __name__=='__main__':
    build()
