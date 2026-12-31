"""Compare terminal behavior on the pinned TI debugger image, including warnings."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

if not __debug__:raise SystemExit('Run without -O')
cache=Path('.cache')
rom=cache/'ti83plus.rom'
digest='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
assert sha256(rom.read_bytes()).hexdigest()==digest

def run(*args):
    proc=subprocess.run([cache/'trace',rom,*args],stdin=subprocess.DEVNULL,capture_output=True,
                        text=True,timeout=90,check=True)
    warnings=proc.stderr.splitlines()
    assert all(w=='Reading from read-protected sector' for w in warnings)
    return proc.stdout.splitlines(),len(warnings)

out={}
lines,warnings=run('--count-transfer')
assert warnings==5 and lines[:2]==['cmd=06 length=10 blocks=0','cmd=92 length=0 blocks=283']
assert lines[2].split()[:6]==['stop','9D8D','sp=FF00','n=68510','sent=2276','blocks=283']
out['4F2D']=dict(command='06',type='25',pc='21:9D8D',sp='FF00',data_frames=283,bytes_per_frame=232,
                 transmitted=68510,received=2276,protected_reads=warnings)
for k,key in [('804E','0'),('80AE','0'),('8081','0'),('8081','9'),('8081','F')]:
    lines,warnings=run('--stock-check',k,key)
    ident,pc,sp,af,scans,steps,preserved=lines[0].split()
    assert ident==k and warnings=={'804E':16402,'80AE':16396,'8081':2}[k]
    if k=='8081':
        assert (pc,sp)==('00:0AA8','FFC5') and int(scans)==(100 if key=='0' else 1)
    else:
        assert (pc,sp)==('21:9D98','FF00')
        assert (af,preserved)==(('FF90','1') if k=='804E' else ('1F08','0'))
    out.setdefault(k,[]).append(dict(pc=pc,sp=sp,af=af,steps=int(steps),key=key,scans=int(scans),
                                     protected_reads=warnings,flash_unchanged=True))
wire=(cache/'area.wire').read_bytes()
assert sha256(wire[:-4]).hexdigest()==json.loads(Path('transfers.json').read_text())['4F30']['ti-areaform']['sha256']
path=cache/'header-comparison.log'
_,warnings=run('--compare-header',path)
assert not warnings and path.read_text().strip()=='request 16 reads 17 reply 7 status 23 sp FFE5'
out['50CB']=dict(request_bytes=16,receive_calls=17,reply_bytes=7,status='23',sp='FFE5')
assert sha256(rom.read_bytes()).hexdigest()==digest
app=cache/'ti-areaform.rom'
app_digest=sha256(app.read_bytes()).hexdigest()
lines,warnings=run('--link-counter')
counters=[50 if c==0 else min(c-1,50) for c in range(256)]
assert not warnings and lines==[f'{c} {value}' for c,value in enumerate(counters)]
out['50CB']['counter']=dict(inputs=len(lines),zero=counters[0],one=counters[1],
                             three=counters[3],first_saturated=51,maximum=max(counters))
page=rom.read_bytes()[0x78000:0x7c000]
assert page.count(255)==16380 and app.read_bytes()[0x78000:0x7c000]==page
assert run('--check-load')==(['identical'],0)
lines,warnings=run('--home-timeout',cache/'home-timeout.log')
assert not warnings and any(x.startswith('answer 2+3                            5') for x in lines)
assert lines[-1]=='home PC=9D8D SP=FFE5->FFE5 AF=2320 err=23 entry=1 interim=1'
out['50CB']['home']=dict(pc='9D8D',sp='FFE5',af='2320',errNo='23',intermediate='9F',
                         target='1D:76C6',flash_unchanged=True)
watch=cache/'reset-watch.log'
rows=json.loads(Path('evidence.json').read_text())
targets=[]
for k in [*out,'802A']:
    bank,pc=(int(x,16) for x in rows[k]['target'].split(':'))
    targets.append(f'{bank*16384+pc%16384:X} {k}')
reset=subprocess.run([cache/'trace',app,'--app-reset',watch],text=True,input='\n'.join(targets),
                     check=True,capture_output=True,timeout=30)
assert 'after-reset 2+3                            5' in reset.stdout
assert not watch.read_text() and sha256(app.read_bytes()).hexdigest()==app_digest
# Verify both incoming sites and the two command branches in ReceiveOS.
image=rom.read_bytes()
assert image[0x7dab0:0x7dacf]==bytes.fromhex(
    'fe06 200d cd8f56 3a7f86 fe23 ca485b 18d5 fec9 2072 cd8f56 3a8186 fe25 20c7')
assert image[0x7db22:0x7db25]==bytes.fromhex('cd055d')
assert image[0x7194a:0x71952]==bytes.fromhex('3a8186 fe25 c2c925')
assert image[0x7196d:0x71970]==bytes.fromhex('ef8180')
update=(cache/'update.wire').read_bytes()
assert (update[1],update[6],wire[1],wire[6])==(6,0x23,6,0x24)
out['dispatch8081']=dict(direct='1F:5B22',bcall='1C:596D',command='C9',field='8681',
                         comparison='25',os_command='06',os_type='23',app_type='24')
prefix=cache/'getcert-prefix.log'
_,warnings=run('--request-prefix',prefix)
assert not warnings and prefix.read_text().strip()=='request 17 ACK VAR 0'
out['4F2D']['request_control']=dict(command='A2',type='27',reply='ACK VAR',var_length=0,entered=False)
snapshot=cache/'rts.log'
_,warnings=run('--native-rts',snapshot)
assert not warnings
assert snapshot.read_text().splitlines()==[
    'access 0 1 1',
    'entry 7196D 7DD05 FFBD FF90 FCF1 0A10 6001 0000 89F0 1',
    'read 7DD0D 00','match 149162 7D67B 7356000073090700']
out['native8081']=dict(sender='synthetic 68k-style RTS',caller='1C:596D',target='1F:5D05',
    sp='FFBD',af='FF90',bc='FCF1',de='0A10',hl='6001',ix='0000',iy='89F0',
    first_read='00',protected_reads=warnings,flash_readable=True,initially_locked=True,access_changes=1,flash_unchanged=True,
    replay_steps=149162,stop='1F:567B',reply='7356000073090700',payload_sent=False)
out['image']=dict(sha256=digest,loader_identical=True,page='1E',erased_bytes=page.count(255),
                  page_size=len(page),areaform_page_identical=True)
out['reset']=dict(app='AreaForm',cleared_bytes=16384,visits=[],expression='2+3',answer=5)
Path('outcomes.json').write_text(json.dumps(out,indent=2)+'\n')
print('Link framing, request comparison, two boot returns and three power-off paths checked')
