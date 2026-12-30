"""Check calculator interaction after the transfer points in the isolated fixtures."""
from pathlib import Path
import json,re,subprocess,hashlib
if not __debug__:raise SystemExit('Run without -O')
cache=Path('.cache')
rom=cache/'ti83plus.rom'
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
rows=json.loads(Path('evidence.json').read_text())
run=subprocess.run([cache/'trace',rom,'--workflows',cache/'ui.log'],stdin=subprocess.DEVNULL,
                   capture_output=True,text=True,check=True,timeout=60)
assert not run.stderr,run.stderr[:200]
notes={
'401B':'The monitor accepted a new calculation after clearing the pending key.',
'401E':'The monitor waited for new keys and evaluated the expression.',
'4021':'The supplied key $28 inserted prgm before CLEAR.',
'4024':'The main handler inserted prgm for key $28 before CLEAR.',
'4027':'The command screen opened without forwarding $28.',
'402A':'The command screen opened with prgm already inserted for $28.',
'402D':'Entered the error context ($52). CLEAR returned to the command screen.',
'4048':'Entered the error context ($52) with a new error frame. CLEAR returned to the command screen.',
'404E':'Initialized RAM, discarded the caller and returned to an interactive command screen.',
'4C8A':'Reached the command screen without forwarding $28.',
'4C9F':'Reached the command screen without forwarding $28.',
'4C90':'Returned to the caller in command context $40 with the original stack pointer.',
'4C03':'ENTER accepted item 0 in the two-item dialog. A returned zero.',
'4D3E':'With A=1, ENTER accepted item 1 in the same two-item dialog. A returned zero.',
'4C21':'The installed key override received ENTER ($05). The callback recorded it and returned to the caller with A=$05.',
'4CA8':'After InitSmallEditLine, entering 2+3 and pressing ENTER returned through the dispatcher with A=$05 and OP1 holding the real 5.',
'4E5E':'Accepted 2+3 in the program input context ($50), restored $9653 and returned to the caller in context $40. OP1 contained zero.',
'4E61':'Accepted 2+3 in the program input context ($50), restored $9653 and returned to the caller in context $40. OP1 contained zero.',
'4FD5':'Rendered the Y= editor heading and returned with A=$10 and OP1 starting with the equation descriptor 03 5E 16.',
'5002':'Entered graph context $44. CLEAR returned to the command screen.',
'5005':'Forwarding key $28 led to the command screen displaying prgm.',
'5008':'Halted at 00:08E9. ON woke the calculator and it accepted a fresh expression.',
'4FC3':'Displayed WINDOW with Xmin set to −10. OP1 contained the matching TI real on return.',
'50C5':'With group name ABC, displayed Copying Variables to and returned. The test does not check the contents of a resulting group.',
'4C3C':'Created and ran prgmABC containing 3+2. Its result was 5. The monitor then accepted another calculation.'}
returned=set('4C03 4D3E 4C21 4CA8 4C90 4E5E 4E61 4FD5 4FC3 50C5'.split())
def capture(raw):
    done,page,pc,sp,cx,a,screen=raw.split(':',6)
    assert len(screen)==32
    return dict(returned=done=='1',pc=page+':'+pc,sp=sp,context=cx,a=a,screen=screen)
records={}
for line in run.stdout.splitlines()[2:]:
    request,target,sp,body=line.split(' ',3)
    k,a=request.split('/')
    assert target==rows[k]['target'] and k not in records and sp=='FFE5'
    states,rest=body.split(' op=')
    events=[capture(part) for part in re.findall(r'[01]:..:....:....:..:..:.{32}',states)]
    assert ' '.join(re.findall(r'[01]:..:....:....:..:..:.{32}',states))==states
    details=dict(pair.split('=') for pair in ('op='+rest).split())
    first,last=events[0],events[-1]
    assert details['hit']=='1' and last['returned']==(k in returned)
    assert details['err']==('BB' if k in ('402D','4048') else '00')
    if k in returned:
        assert last['sp']==sp and last['pc']=='21:9D8D' and details['prev']=='2BA5'
        assert last['context']=='40'
    else:
        assert last['context']=='40' and last['pc']=='00:02A3'
        assert last['screen']==('2+3'.ljust(31)+'5')
    if k in ('4C03','4C21','4D3E'):
        assert details['item']==('01' if k=='4D3E' else '00')
        assert last['a']==details['override']==('05' if k=='4C21' else '00')
        assert first['screen'][16:].strip()=='TWO'
    if k=='4CA8':assert details['op']=='008050000000000000' and last['a']=='05'
    if k in ('4E5E','4E61'):
        assert first['context']=='50' and last['screen'].strip()=='2+3'
        assert details['saved']=='58' and details['op']=='00'*9
    if k=='4C3C':assert first['screen']=='prgmABC'.ljust(31)+'5'
    if k=='4FC3':assert first['screen'].startswith('WINDOW') and 'Xmin=.10' in first['screen'] and details['op']=='808110000000000000'
    if k=='4FD5':assert 'Y.=' in first['screen'] and last['a']=='10' and details['op'].startswith('035E16')
    if k=='50C5':assert first['screen'].split()==['Copying','Variables','to']
    if k=='5008':assert first['pc']=='00:08E9'
    if k=='5002':assert first['context']=='44'
    if k in ('402D','4048'):assert first['context']=='52'
    if k in ('4021','4024','402A','5005'):assert first['screen'].startswith('prgm')
    if k in ('4027','4C8A','4C9F'):assert not first['screen'].strip()
    note=notes[k]+(' The next expression, 2+3, displayed 5.' if k not in returned else '')
    records[k]=dict(target=target,a=a,returned=k in returned,note=note,observations=events,**details)
assert records.keys()==notes.keys()
Path('workflows.json').write_text(json.dumps(records,indent=2,sort_keys=True,ensure_ascii=False)+'\n')
print(len(records),'UI workflows checked,',len(returned),'dispatcher returns')
