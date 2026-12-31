"""Check keypad trials and publish the observations independently of the path hypotheses."""
from branchruns import db,cache,packages,replay,experiments,routes,out,left,offset,prep
from appdata import read_trace
from appflow import decode,first_edge
from collections import defaultdict,Counter
from pathlib import Path
import json,struct

images={a[:12]:v[0] for a,v in packages().items()}
targets={'3':{k:r['target'] for k,r in json.loads(Path('evidence.json').read_text()).items()},
         '4':dict(line.split()[:2] for line in (cache/'dispatch').read_text().splitlines())}
def addr(pc):return pc[:2]+':'+pc[2:]
def base(tag):
    a,m,r=tag.split('-')
    return (21 if m=='3' else 41)-int(r.startswith('mirageBack'))
def mapped(tag,node):
    p,pc=node.split(':')
    return f'{base(tag)-int(p):02X}'+pc
def title(a):return db['apps'][a]['sources'][0].split('!')[-1].split('/')[-1].replace('|','&#124;')
checks={
'4F54':'NoShell read the archived program name. B returned the length 1 and then $41 (A). C returned the app page.',
'8042':'The second BM entry in zStart produced HL=9 for 1 × 9 and HL=$54 for 1 × $54.',
'4036':'ON+MATH in zStart reached prompt cleanup with B=C=$32 (kMath) on 2.53MP.',
'4039':'Quick APPS called PPutAway before relaunching Omnicalc. A returned $29.',
'45A9':'Enter 1 in the molweight Moles field. DE advanced one byte and HL returned the same pointer.',
'45CD':'PlySmlt2 passed kList ($3A) from Load after 2nd STAT. zStart also calls PullDownChk when switching contexts.',
'45DF':'Quick APPS passed kClear ($09) to dismiss an open menu. Carry was set on return.',
'4933':'2nd Right in molweight checked the cursor twice. Both checks returned Z clear and left the four buffer pointers intact.',
'495A':'CLEAR after 2nd Right moved the cursor back to the buffer start and left both outer bounds unchanged.',
'4963':'zStart selected program A with ON+1 in PRGM EDIT. DE advanced to the start of its edit buffer.',
'4A65':'ON+APPS in Omnicalc checked the recall handler. Z was clear before the app lookup.',
'4A7D':'zStart called CatalogChk with A=$46 (kPrgmEd). AF and HL survived the call.',
'4B82':'zStart called ResetStacks when changing contexts. HL returned $FFED.',
'4C51':'ExecuteApp transferred control to MirageOS or relaunched Omnicalc. The next app dispatch came from the selected page.',
'4D29':'A long sum in Science Tools reached the scroll routine at penRow=$25. B went from 4 to 0 and C stayed 7.',
'5014':'VARS in MirageOS opened the memory display. ArcChk returned with Z set and BC=0.',
'50BC':'Reopen Graph3 from APPS. A and E identified its installed base page, $15 or $29.',
'5125':'zStart returned to Home with cxCurApp=$40 and a different set of edit-buffer pointers.',
'80B1':'MirageOS formatted memory sizes. Dividing the unsigned 32-bit value at OP1 by DE=10 gave the observed quotient twice.'}
def check(k,site,x,y,after,tag):
    if k=='4C51':
        assert not y
        mirage=site[2:]!='64C9'
        if mirage:assert bytes.fromhex(x[7])[:9]==b'\x14MirageOS'
        other=41 if 'Back' in tag else 40
        expected=f'{other:02X}65F6' if mirage else '294090'
        assert after[:2]==(['4BD0',expected] if mirage else ['42F1',expected])
        return {'next_selector':after[0],'next_site':addr(expected),'OP1':x[7][:18]}
    assert y and x[6]==y[6]
    start,cur,end,limit=struct.unpack('<4H',bytes.fromhex(x[20]))
    new=struct.unpack('<4H',bytes.fromhex(y[20]))
    if k=='4F54':
        assert x[7][:4]=='0541' and x[0][:2]==x[1][:2]==('0C' if tag[13]=='3' else '08')
        assert y[1]=={'400A':'01','400B':'41'}[x[3]]+site[:2]
    if k=='8042':assert int(y[3],16)==int(x[0][:2],16)*int(x[2][2:],16)
    if k=='4036':assert x[1]=='3232'
    if k=='4039':assert y[0][:2]=='29'
    if k=='45A9':assert y[2]==y[3] and int(y[2],16)==int(x[2],16)+1
    if k=='45CD':assert x[0][:2] in {'3A','05','46','40'}
    if k=='45DF':assert x[0][:2]=='09' and int(y[0],16)&1
    if k=='4933':assert x[20]==y[20] and not int(y[0],16)&64
    if k=='495A':assert cur==start+2 and new==(start,start,limit-2,limit)
    if k=='4963':assert x[7][:4]=='0541' and int(y[2],16)==int(x[2],16)+1==new[0]
    if k=='4A65':assert x[1][:2]=='27' and not int(y[0],16)&64
    if k=='4A7D':assert x[0]==y[0]=='4600' and x[3]==y[3]
    if k=='4B82':assert y[3]=='FFED'
    if k=='4D29':assert x[10][:2]=='25' and x[1]=='0407' and y[1]=='0007'
    if k=='5014':assert int(y[0],16)&64 and y[1]=='0000'
    if k=='50BC':assert x[0][:2]==y[0][:2]==y[2][2:]==site[:2]
    if k=='5125':assert y[19][12:14]=='40' and x[20]!=y[20]
    if k=='80B1':assert x[2]=='000A' and int(x[7][:8],16)//10==int(y[7][:8],16)
    if k in ('4933','495A','4963','5125'):return {'edit_before':x[20],'edit_after':y[20],'context':y[19][12:14]}
    if k=='80B1':return {'before':x[7][:8],'after':y[7][:8]}
    if k=='4D29':return {'penRow':x[10][:2]}
    return {}

prior=replay()
tags=prior+experiments()
assert len(set(tags))==len(tags)
events=defaultdict(list)
rows={k:dict(runs=[],classification=v['class']) for k,v in sorted(left.items())}
maps={}
for tag in tags:
    a,m,r=tag.split('-')
    pages=len(images[a])+int(r.startswith(('mirage','parser')))
    maps[tag]=(out/(tag+'.map')).read_bytes()[-16384*pages:]
    for line in (out/(tag+'.edge')).read_text().splitlines():
        v=line.split()
        assert len(v)==36
        if v[-1]!=mapped(tag,v[0]):events[a,v[0]].append((tag,v))
    trace=read_trace(out/tag)
    for i,(k,site,dest,step,jump,x,e,y) in enumerate(trace):
        if k not in left:continue
        if m=='4' and k in ('805A','80AB'):
            assert r=='parserOne' and not jump and y and x[6]==y[6] and x[0][:2]=='28'
            if k=='80AB':
                assert dest=='3F447C' and x[2:4]==['8040','4000'] and y[3]=='4010' and int(y[0],16)&64
            else:
                assert dest=='3F449C' and x[3]=='4011' and y[1]=='0008' and y[3]=='4012'
                assert any(bytes.fromhex(t[5][7])[:8]==b'Omnicalc' for t in trace[i+1:])
            rows[k]['fixture']=[tag,addr(site),step,addr(dest),x[:7],e[:7],y[:7]]
            continue
        assert not jump and targets[m][k]==addr(dest)
        assert [a,base(tag)-int(site[:2],16),site[2:],'RST'] in db['selectors'][k]['sites']
        extra=check(k,site,x,y,trace[i+1] if not y else None,tag)
        rows[k]['check']=checks[k]
        rows[k]['runs'].append([tag,addr(site),step,addr(dest),x[:7],e[:7],y[:7] if y else None,extra])
assert {r[4][3] for r in rows['4F54']['runs']}=={'400A','400B'}
assert {'0009','0054'}<={r[6][3] for r in rows['8042']['runs']}
assert checks.keys()=={k for k,v in rows.items() if v['runs']}
print(len(tags),len(checks),sum(len(v['runs']) for v in rows.values()))
# Keyed by page-relative PC in the selected example, with the selector identifying the app.
notes={
'5B7C':'Hold ON during the key scan. Port $04 bit 3 must read zero. The MATH shortcut then checks the OS version.',
'4395':'BIT 4,(IY+$01) needs a set bit. The live call came from Omnicalc instead.',
'6A35':'The key code must be at least $8F. Try a digit shortcut in the active menu.',
'50E8':'The call to $4F0B must return. Data Logger reached the callee with no attached probe.',
'46B6':'TimeSpan needs a nonzero byte at $8B03. The empty session kept it zero.',
'49C5':'BIT 3 of xapFlag0 must be set. The solver cleared it during initialization.',
'42DE':'BIT 0 of (IY+$21) must be set after $44E3.',
'4172':'The low bit of OP2 ($8483) must be clear. The masked value was always 1.',
'545B':'A must survive the two local calls with a nonzero value after POP AF.',
'6475':'ChkFindSym returned carry. The requested VAT entry must exist.',
'4478':'Local routine $45D6 must return NZ. The tested LearningCheck menus returned Z.',
'724D':'The call to $5925 must return NZ. Check with a populated LearningCheck assignment.',
'4898':'B must be nonzero after $68B4. The desktop returned zero.',
'5F4B':'PRGM sets $85DE to 3. EDIT sets $85DF to 1. ENTER supplies B=5. At $731B the restored cursor still equalled the edit-buffer start, so zStart printed a colon instead of calling $459D.',
'4C79':'This path needs bit 1 of (IY+$21) clear. Moles reached a different site at $4C48.',
'5BB3':'Press 2nd STAT for kList ($3A) in Load.',
'6279':'APPS gives A=$2C. ON and Quick APPS select different paths after the conditional call.',
'727B':'The Weather handler compares A with kPrgm ($2D).',
'5037':'$5D0E tests bit 0 of xapFlag0. It must be clear.',
'511D':'$5D0E tests bit 0 of xapFlag0. It must be clear.',
'7643':'$5359 must return NZ for A=$0B. Test with a connected data collection device.',
'5C2A':'cxCurApp needs $48 (WINDOW). The paste handler ran in Home ($40) and Y= ($49). Opening WINDOW did not reach this comparison there.',
'51EA':'The logger reached $5221. The later call at $5250 led back to $4F0B with no device connected.',
'4391':'Local routine $6C67 must clear carry. LearningCheck returned A=$15 with carry set.',
'4DEB':'Use 2nd Right for kEOL ($0F).',
'4DFA':'CLEAR supplies kClear ($09).',
'4134':'Chinese Help needs cxCurApp=$52 (error context). Creating an error elsewhere did not put this callback in that context.',
'577C':'$5359 must return Z for A=2. The disconnected test returned NZ.',
'5217':'Port $00 must read a value other than 3. Both link lines read high.',
'78C5':'$85DE must equal 2 here. The successful handoffs came from other sites.',
'4092':'TestUSBStatus6 must see bit 6 of USB port $81 set. The stock image returned Z.',
'47D2':'Save As saw $19 at $8A13. Bit 1 must be set.',
'4A17':'Displacement $30 in RES 1,(IY+$30) at $4A15. The next PC was $4A19.',
'452B':'Displacement $30 in BIT 7,(IY+$30) at $4529. The next PC was $452D.',
'4A72':'This build needs penRow=$25. The long sum reached that row in a different build.',
'47D8':'Save As saw $19 at $8A13. Bits 1 and 0 must both be clear for this path.',
'43E6':'The call to $4598 must clear carry. Try a project with source present.',
'4E42':'BIT 5 of (IY+$1F) must be set. The tested solver screens took JR Z.',
'4B23':'B holds the archive page. A program in RAM gave B=0. Archiving it gave $0C on 1.16 and $08 on 2.53MP.',
'43C4':'The localization callback needs A=$4C. Entering the MEMORY menus did not supply this value.',
'437F':'Mimas needs $988C nonzero. The tested project left it zero.',
'5AC4':'Press VARS ($17) from the MirageOS manager.',
'4265':'The RAM routine at $88C9 must return to $4268.',
'51D5':'TRACE ($32) entered the graph path. The test at $5F21 redirected it to $60EC without a data set.',
'40D6':'Relaunch with the hook already installed. For $8075 the page check at $40E2 must also report a mismatch.',
'726F':'$5925 must return NZ. The tested assignment menus returned Z.',
'52ED':'HL must be zero after $6564. Inspect the related lookup at $5805.',
'525D':'Carry must be clear after $471F to avoid returning to $4183.',
'5159':'DE scans the zero-terminated BM pattern. The data at HL must match both characters for DE to reach the terminator.',
'41BF':'The + key reached ChkFindSym at $65D0. OP1 requested protected program ZHELP and carry reported it missing. Later checks also inspect the program header.',
'5FFD':'Omnicalc set bit 1 of (IY+$36) by installing a parser hook. NoShell then read its name on the replacement boot page.',
'4476':'The call to $44D6 must return to $4479.',
'44E9':'The local comparison at $62AE must return Z.',
'5805':'HL must be zero after $6564. MirageOS supplied the independent $80B1 example.'}
fields='node step AF BC DE HL IX IY SP 8A1E 86D8 8444 859A 8A99 (HL) (DE) 985F 85DA 85DE 85DF 85E2 8A11 8A13 8A25 8A26 8483 9703 988C 8B03 8A1F prev5 prev4 prev3 prev2 prev1 next'.split()
def probe(a,h):
    node,want=h[:2]
    p,i=divmod(offset(node),16384)
    b=images[a][p]
    end,t,fall,sel=decode(b,i)
    direction=first_edge(images[a],h)
    observed=events[a,node]
    overlap=b[i-2:i+1]==bytes.fromhex('fdcb30') and all(v[-2]==mapped(tag,f'{p}:{i+16382:04X}') and v[-1]==mapped(tag,f'{p}:{i+16386:04X}') for tag,v in observed)
    def hits(tag,v):
        if direction.startswith('Resume'):
            # The next callback belongs to the callee. Only check continuation coverage.
            return bool(maps[tag][offset(want)+(16384 if 'mirageBack' in tag else 0)])
        return v[-1]==mapped(tag,want)
    result={'app':a,'from':node,'to':want,'action':direction,'models':{},'examples':[]}
    if overlap and observed:result['action']='Indexed displacement'
    for m in '34':
        trials=[(tag,v) for tag,v in observed if tag[13]==m]
        if not trials:continue
        yes=[pair for pair in trials if hits(*pair)]
        result['models'][m]=[len(yes),len(trials)]
        for tag,v in [min(yes or trials,key=lambda item:len(routes[item[0][15:]].split()))]:
            result['examples'].append([tag,*v])
    return result
gates={}
groups=defaultdict(list)
for k,row in rows.items():
    paths=sorted((t for t in left[k]['sites'] if t[0]=='path'),key=lambda t:len(t[4]))
    row['paths']=[]
    for _,a,p,pc,h,_ in paths:
        key=a+'-'+h[0]+'-'+h[1]
        if key not in gates:gates[key]=probe(a,h)
        if key not in row['paths']:row['paths'].append(key)
    if paths:
        key=row['paths'][0]
        g=gates[key]
        assert g['examples']
        g['note']=notes[g['from'][2:]]
        groups[key].append(k)
        if g['action']=='Indexed displacement':row['classification']='Indexed displacement'
assert sum(map(len,groups.values()))==103
print(len(groups),len(gates),Counter(v['classification'] for v in rows.values()))
def edge(prefix,node,route,m):
    matches=[v for (a,n),samples in events.items() if a.startswith(prefix) and n==node
             for tag,v in samples if tag[13:]==m+'-'+route]
    assert matches
    return matches[0]
for m,minor,pc in [('3','10','5F9F'),('4','35','5E33')]:
    v=edge('72cdea','0:5E30','shortcut',m)
    assert v[2][:2]==minor and v[-1][2:]==pc and v[3]=='3232'
    for node in ['1:49C5','1:5037','1:511D']:
        assert {v[9] for (a,n),samples in events.items() if a.startswith('0e760c') and n==node
                for tag,v in samples if tag[13]==m}=={'01'}
for name,value in [('home','00'),('prgm','03'),('stat','07'),('math','08'),('vars','0B')]:
    v=edge('a45d54','0:64B7','from'+name,'4')
    assert v[18]==value and v[-1][2:]==('64BE' if value=='00' else '64B9')
assert edge('22b629','0:5FFD','parserOne','4')[24]=='02'
assert {k for k,v in rows.items() if 'fixture' in v}=={'805A','80AB'}
assert {k for k,v in rows.items() if v['classification']=='Indexed displacement'}=={'4D26','4CDB'}
controls=['0:5E30','0:64B7','0:40E2','0:731B','0:62AE','0:5F21','0:5250','0:65BE']
# Retain a compact witness of each distinct outcome at the later checks.
later={}
for (a,node),observed in sorted(events.items()):
    if node not in controls:continue
    cases={}
    for tag,v in observed:
        cases.setdefault((v[-1],v[2][:2]),[tag,*v])
    later[a+'-'+node]=list(cases.values())
trials={}
for tag in tags:
    a,m,r=tag.split('-')
    companion='a1ec155203e1' if r.startswith('mirage') else 'a45d54ad32a9' if r.startswith('parser') else None
    trials[tag]={'first_page':f'{base(tag):02X}','companion':companion,
        'second_item':r.startswith(('mirageDown','mirageBack','parser')),'program_A':r in prep,'BM_programs':{'bmprefix':1,'twoBM':2}.get(r,0),
        'entered':bool((out/tag).stat().st_size)}
data={'trials':trials,'keys':{r:routes[r].strip() for r in sorted({t[15:] for t in tags})},
      'branch_fields':['tag',*fields],'run_fields':['tag','caller','step','target','before','entry','return','observations'],
      'registers':'AF BC DE HL IX IY SP','edges':gates,'later':later,'selectors':rows}
Path('app-branches.json').write_text(json.dumps(data,indent=1)+'\n')
def link(k):
    return f'<a id="gate{k}"></a>[$%s](app-routes.md#route%s) `%s`'%(k,k,db['selectors'][k]['name'])
def summary(v,m):
    if m not in v['models']:return '—'
    return '%d/%d'%tuple(v['models'][m])
def display(tag):
    return f'{title(tag[:12])} · `{tag[15:]}`'
live=[]
for k,row in rows.items():
    if not row['runs']:continue
    counts=Counter(r[0][13] for r in row['runs'])
    tag,site,step,dest,*_=min(row['runs'],key=lambda r:len(routes[r[0][15:]].split()))
    live.append(f'| {link(k)} | {display(tag)} · step {step} · `{site} → {dest}` | {counts["3"]} | {counts["4"]} | {checks[k]} |')
lines=['''# What makes the apps take the branch?

[Reference](README.md) · [Later solver and link evidence](app-solver.md) · [Earlier paths](app-routes.md) · [Keys, branch samples and registers](app-branches.json) · [Reproduction](ti84plus/README.md#branches)

Of 168 outstanding selectors, **19 more reached a mapped TI ROM entry** through ordinary keypad input. The recorder replayed 194 earlier sequences and tried 195 additional runs across 104 packages. Seven launch attempts on 1.16 never entered app code. Of 117 dispatches, 107 returned to the matching app page, PC and SP. Ten ExecuteApp calls transferred control to another launch. Two further boot calls ran on a replacement boot page only.

At the end of these three passes, 204 of the 360 selectors with matching bytes now have natural TI entry traces. Seven others have prepared tests. **149 lacked a natural TI entry trace at this stage**, including the two replacement-only results. Some byte sequences are operands or data. These counts measure app evidence, not completeness of the OS reference.

| Image | New selectors | Dispatches | Returns | App transfers |
|---|---:|---:|---:|---:|
| TI-83 Plus 1.16 | 14 | 61 | 61 | 0 |
| TI-84 Plus 2.53MP | 16 | 56 | 46 | 10 |

## Reproducing the inputs

* **NoShell** · Create prgmA containing 1 and install NoShell. In 2nd + → Mem Mgmt/Del → Prgm, press ENTER to archive A. Quit to Home and run A from PRGM (`manage`). With A in RAM the app reads it directly. With A archived, the same code calls GetBytePaged to read the length and first letter of its name at $400A and $400B.
* **zStart picture list** · Press 2 then 4 in zStart. A program containing 1 failed the comparison (`piccontrol`). Writing BM as the first two tokens in prgmA satisfied it (`bmprefix`). With prgmB also beginning BM (`twoBM`), the list used Mult8By8 to compute a nine-byte record offset. Moving down exercised a second multiply with E=$54. The test opened and left the list without loading an image. Matching the prefix does not validate a bitmap.
* **Omnicalc 1.26** · Install, open General Settings, press GRAPH for page two and enable Quick APPS and Hide Finance APP. Leave with CLEAR and 4. Press APPS and ENTER from Home (`fromhome`). Repeat with PRGM, STAT, MATH or VARS open first. At $64B7, MenuCurrent ($85DE) was $00 at Home and $03, $07, $08 or $0B in those menus. Only the menu cases loaded kClear and called $45DF. All five called $4039 and $4C51.
* **Omnicalc and MirageOS** · With both installed, use ON+APPS after enabling Omnicalc (`mirageDown`). The handler tests port $04, calls $4A65 and looks up MirageOS. Without MirageOS (`onApps`), FindApp returned carry. With it, the next app call after $4C51 came from MirageOS at $65F6. Swapping the two Flash pages moved the caller and recipient together with their packages. Both builds of Omnicalc did this on 2.53MP.
* **zStart** · Enable its key handling with the `shortcut` sequence, exit and press ON+MATH. At $5B7C the ON input cleared bit 3 of port $04. B held kMath ($32). At $5E30 the minor version returned in B by GetBaseVer had been copied to A. TI-OS 1.16 supplied $10 and branched to $5F9F. On 2.53MP, $35 passed the comparison and led to $4036. No user program was needed. For `editprog` and `onprgm` first create prgmA containing 1, then exercise PRGM → EDIT, ENTER and the ON shortcuts.
* **molweight** · In `ends` press ^, 2, 7, Left twice, 2nd Right, CLEAR. The key handler compares against kEOL and kClear. For `moles` type ALPHA PRGM (C), ENTER, WINDOW, 1, ENTER. This reaches $45A9 from a different instruction than the original prediction.
* **Graph3** · Start the app and launch it again from APPS in the same session. On the second pass the hook is active. GetAppBasePage identified the same app page, so JP NZ at $40E2 still skipped the conflict path to $8075.
* **PlySmlt2** · Select Load and press 2nd STAT. Separately, the coefficient, degree and complex-root trials kept xapFlag0 ($8A1E) at $01 at all three solver tests. At $4754 the app clears bit 3. At $4159 it sets bit 0 and calls $4265, skipping the clear at $4261. The selected paths for 22 selectors need one of those bits reversed. The trials do not establish that another solver entry cannot do this.

## Confirmed TI entries

The two counts are dispatch samples for each model. Each example shows one mapped caller and destination. The index preserves all three register snapshots and the actual package, including cases where another app supplied the successful caller.

| Selector | Example trial and mapped addresses | 1.16 | 2.53MP | Observation |
|---|---|---:|---:|---|''',*live,'''
## NoShell and the replacement boot page

Launch Omnicalc first, install its parser hook, quit, open NoShell and choose 1 (Install). In `parserOne` bit 1 at $8A26 was now set and the branch at $5FFD fell through. NoShell read the hook owner page $28 from $9BAE. At $6035 it asked $80AB for field $8040 at $4000 and received HL=$4010 with Z set. At $603E it passed HL=$4011 to $805A and received BC=8 and HL=$4012. The warning named Omnicalc. These are genuine app calls to the **replacement** routines at 3F:447C and 3F:449C. The 1.16 APPS menu listed only the first installed app in this layout.

## Branch observations

The recorder sampled all 202 distinct first edges from 439 candidate paths, including alternate sites. The 103 selectors with paths share 54 preferred starting tests. The table shows the preferred path even when a different site succeeded. Counts show the requested successor over sampled visits. A dash means no observation on that model. For a CALL continuation the test is whether the continuation PC appeared in the same run. It cannot prove a matched return. For a displacement the counts show that the inferred jump never occurred.

Page numbers here start at zero within each package. TilEm sometimes reports an interior byte of a prefixed instruction or repeats a PC. The recorder stores the previous five app callbacks and the next mapped PC. The analysis excludes immediate repeats. For the two LearningCheck displacements the preceding and following addresses identify the complete four-byte instruction.

| Selectors | App and wanted edge | 1.16 | 2.53MP | What controls it |
|---|---|---:|---:|---|''']
for key,ks in groups.items():
    g=gates[key]
    names=', '.join(f'[$%s](app-branches.md#gate%s)'%(k,k) if rows[k]['runs'] else link(k) for k in ks)
    lines.append(f'| {names} | {title(g["app"])} `{g["from"]} → {g["to"]}` · {g["action"]} | {summary(g,"3")} | {summary(g,"4")} | {g["note"]} |')
lines+=['','## Matches without a direct path','',
'These 65 selectors had no observed predecessor to instrument. The earlier report links each example to its app and records the possible table, stub, operand or data interpretation. No new dispatch was recorded for these matches.','']
for label in sorted({v['classification'] for v in rows.values() if not v['paths']}):
    group=[link(k) for k,v in rows.items() if v['classification']==label]
    lines.append(f'* **{label} ({len(group)})** · '+', '.join(group))
Path('app-branches.md').write_text('\n'.join(lines)+'\n')
