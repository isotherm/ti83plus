"""Capture the TI-OS expression evaluator and replay each live $4AFE entry."""
from hashlib import sha256
from pathlib import Path
import subprocess,json
if not __debug__:raise SystemExit('Run without -O')
cache=Path('.cache')
rom=cache/'ti83plus.rom'
assert sha256(rom.read_bytes()).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
log=cache/'parser.log'
run=subprocess.run([cache/'trace',rom,'--live',log],stdin=subprocess.DEVNULL,capture_output=True,text=True,check=True)
assert not run.stderr,run.stderr
screens=dict(s.split(' ',1) for s in run.stdout.splitlines())
# The 16-column text shadow uses glyphs for the store arrow, square and list subscript.
cases={
 'store':('4→X','4.X','4','340458',[2]),
 'recall':('X²','X.','16','580D',[0]),
 'twice':('X+X','X+X','8','587058',[0,2]),
 'nested':('(X+1)×2','(X+1)*2','10','10587031118232',[1]),
 'answer':('Ans+1','Ans+1','11','727031',[0]),
 'assignA':('7→A','7.A','7','370441',[2]),
 'mixed':('A−X','A-X','3','417158',[0,2]),
 'setlist':('{1,2}→L₁','{1,2}.L.','{1 2}','08312B3209045D00',[6]),
 'list':('L₁(2)','L.(2)','2','5D00103211',[0]),
 'run':('prgmABC','prgmABC','5','5F414243',[0])}
entries={}
for line in log.read_text().splitlines():
    kind,num,*fields=line.split()
    if kind=='in':
        phase,site,sp,af,bc,de,hl,ix,iy,start,cur,end,fps,ops,data=fields
        expr,text,result,tokens,positions=cases[phase]
        offset=int(cur,16)-int(start,16)
        assert data==tokens and offset==positions.pop(0)
        assert int(end,16)-int(cur,16)==int(hl,16)==len(data)//2-1-offset
        assert cur==bc and data[offset*2:offset*2+2]==af[:2] and sp=='FFE9'
        assert site==('619E3' if phase=='answer' else '619DE')
        state=cache/f'parser-{int(num):02d}.sav'
        assert state.is_file() and num not in entries
        entries[num]=dict(expression=expr,phase=phase,source=tokens,site=f'18:{int(site,16)-0x5c000:04X}',
            before=dict(af=af,bc=bc,de=de,hl=hl,ix=ix,iy=iy,sp=sp,start=start,current=cur,end=end,fps=fps,ops=ops),
            snapshot=state.name,sha256=sha256(state.read_bytes()).hexdigest())
    else:
        assert kind=='out'
        steps,sp,af,bc,de,hl,ix,iy,diff,low,program,display=fields
        rec=entries[num]
        phase=rec['phase']
        expr,text,result,*_=cases[phase]
        assert 'result' not in rec and sp=='FFEB' and int(program)==int(phase=='run')
        shadow=bytes.fromhex(display)
        assert shadow[16:].strip().decode()==result
        assert screens[phase][:16].strip()==text and screens[phase][16:32].strip()==result
        rec.update(result=result,steps=int(steps),discarded_stack_differences=int(diff),lowest_sp=low,
            program_name_checked=bool(int(program)),after=dict(af=af,bc=bc,de=de,hl=hl,ix=ix,iy=iy,sp=sp))
assert len(entries)==12 and all('result' in r for r in entries.values()) and all(not c[-1] for c in cases.values())
Path('parser-live.json').write_text(json.dumps(list(entries.values()),indent=2,ensure_ascii=False)+'\n')
print('12 saved parser entries, native paths, BCALL replays and 10 expression results verified')
