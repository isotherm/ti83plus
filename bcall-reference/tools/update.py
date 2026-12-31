"""Send the CD's unmodified TI-83 Plus update to a disposable TilEm instance."""
import hashlib,subprocess,json
from pathlib import Path
if not __debug__:raise SystemExit('Run without -O')
cache=Path('.cache')
rom=cache/'ti83plus.rom'
image=cache/'TI83Plus_OS119.8Xu'
if not image.exists():
    subprocess.run(['7z','e','-y','-o.cache','../../TI-83_TI-84Plus_Family_1.5.iso','software/'+image.name],check=True)
data=image.read_bytes()
assert hashlib.sha256(data).hexdigest()=='f28ae5ac0390590f20d30d04bce3fa1a443155126024fe4338ba912f365adecb'
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
assert data[:8]==b'**TIFL**' and data[48:50]==b'\x73\x23'
parts=[bytearray()]
pages=[]
for line in data[78:].splitlines():
    if line==b'\x1a':break
    record=bytes.fromhex(line.split()[0][1:].decode())
    assert line.startswith(b':') and sum(record)%256==0 and len(record)==5+record[0]
    addr=int.from_bytes(record[1:3],'big')
    if record[3]==1:
        assert record[0]==0
        parts.append(bytearray())
    elif record[3]==2:
        assert len(parts)==2 and len(parts[1])==16384*len(pages)
        pages.append(int.from_bytes(record[4:-1],'big'))
    else:
        assert record[3]==0 and addr==len(parts[-1])%16384+(16384 if len(parts)==2 and pages[-1] else 0)
        parts[-1].extend(record[4:-1])
assert pages==[*range(8),*range(24,30)] and list(map(len,parts))==[24,229376,96,0]
def word(n):return n.to_bytes(2,'little')
def packet(cmd,payload):
    return bytes([0x73,cmd])+word(len(payload))+payload+word(sum(payload)&65535)
def block(flags,page,address,payload):
    assert len(payload)==256
    header=word(256)+bytes([35,0,0,flags])+word(address)+word(page)
    return packet(6,header)+bytes.fromhex('73560000')+packet(21,payload)
wire=block(128,26,16384,parts[0].ljust(256,b'\xff'))
for i,p in enumerate(pages):
    for j in range(0,16384,256):
        start=i*16384+j
        wire+=block(0,p,j+(16384 if p else 0),parts[1][start:start+256])
wire+=block(128,26,16384,parts[2].ljust(256,b'\xff'))+bytes.fromhex('73920000')
(cache/'update.wire').write_bytes(wire)

# The already checked SendApp trace is an independent byte-level source for
# the second exchange. The reference image was extracted by tiapps.py.
import sys
if sys.argv[1:] not in ([],['--reuse']):raise SystemExit('usage: update.py [--reuse]')
reuse=bool(sys.argv[1:])
expected=json.loads(Path('transfers.json').read_text())['4F30']['ti-areaform']
app=subprocess.check_output([cache/'trace',cache/'ti-areaform.rom','--stream','4F30','15'],timeout=30)
assert hashlib.sha256(app).hexdigest()==expected['sha256'] and len(app)==128*154
(cache/'area.wire').write_bytes(app+bytes.fromhex('73920000'))
targets=json.loads(Path('evidence.json').read_text())
watched='4F2D 50CB 802A 804E 8072 8081 8093 8099 80A5 80AE'.split()
def physical(target):
    page,pc=[int(x,16) for x in target.split(':')]
    return f'{page*16384+pc%16384:05X}'
labels={physical(targets[k]['target']):k for k in watched}
def run(mode):
    log=cache/(mode+'.log')
    res=subprocess.run([cache/'trace',rom,'--'+mode,log],stdin=subprocess.DEVNULL,capture_output=True,text=True,timeout=240)
    assert res.returncode==0,(mode,res.returncode,res.stderr[-250:])
    lines=log.read_text().splitlines()
    if mode not in ('receive-area','silent-area'):
        assert 'answer119 2+3                            5' in res.stdout
        assert lines[-2:]==['stop 00AAD 253240 10780 1','version 01 13']
    else:
        assert lines[-2:]==['stop 002A3 19716 1540 1','installed AreaForm 16384']
    return lines

def check(lines,app=False,silent=False):
    count,stride=(128,154) if app else (898,282)
    replies=bytes(int(l.split()[2],16) for l in lines if l.startswith('rx '))
    assert replies==bytes.fromhex('7356000073090A0073560000')*count+bytes.fromhex('73560000')
    visits={k:[] for k in watched}
    exits={}
    for l in lines:
        v=l.split()
        if v[0]=='visit':
            visits[labels[v[2]]].append(v[1:])
        elif v[0]=='return':
            exits[labels[v[1]]]=v[2:4]
    # Compare CPU addresses, stack depths relative to the originating context,
    # and wire positions. Silent link has a different caller stack.
    if silent:
        delta=20 if app else 22
        for group in visits.values():
            for row in group:row[2]=f'{int(row[2],16)+delta:04X}'
        for row in exits.values():row[1]=f'{int(row[1],16)+delta:04X}'
    if app:
        assert visits['80A5']==[['02B1C','7EA8F','FFCB','19716','1536']]
        assert exits=={'80A5':['02B9E','FFCD']}
    else:
        assert visits['8072']==[['7DABC' if i else '02B1C','7DB48','FFD5',str(i*stride+16),str(12*i+4)] for i in range(count)]
        assert visits['8093']==[['7D810','7D183','FFD1','282','8']]
        assert visits['8099']==[['7DCD8','7D16B','FFD3','253240','10776']]
        assert exits=={'8093':['7D813','FFD3'],'8099':['7DCDB','FFD5']}
    assert {k for k,v in visits.items() if v}==set(exits)|({'8072'} if not app else set())
    return dict(blocks=count,sent=count*stride+4,received=len(replies),visits={k:len(v) for k,v in visits.items()},returns=exits)

if reuse:
    original=(cache/'update.log').read_text().splitlines()
    old=json.loads(Path('update.json').read_text())
    assert hashlib.sha256((cache/'update-8072.sav').read_bytes()).hexdigest()==old['snapshot_sha256']
else:
    original=run('update')
result=check(original)
assert original[4].startswith('snapshot ')
assert original[4].split()[1]==(cache/'update-delay').read_text()
assert run('update-replay')==original[5:]
area=check(run('receive-area'),True)
record=dict(update_sha256=hashlib.sha256(data).hexdigest(),snapshot_sha256=hashlib.sha256((cache/'update-8072.sav').read_bytes()).hexdigest(),
            version='1.19',expression='2+3',answer=5,matched_replay=True,os=result,areaform=area)
if reuse:assert record==old
else:Path('update.json').write_text(json.dumps(record,indent=2)+'\n')
print('OS 1.19 boot and calculation, independent receive replay, AreaForm install and three native returns checked')

for mode,expected_result in [('silent-area',area),('silent-os',result)]:
    assert check(run(mode),mode=='silent-area',True)==expected_result
print('Silent link from home matched both LINK menu transfers')
