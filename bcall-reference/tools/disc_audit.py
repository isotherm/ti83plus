"""Inventory all standalone Flash apps and exercise TI-OS's freeware test."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import sys
from app_image import install

if not __debug__:
    raise SystemExit('Run without -O')
cache=Path('.cache')
rom=cache/'ti83plus.rom'
base=rom.read_bytes()
assert sha256(base).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
iso=Path(sys.argv[1] if len(sys.argv)>1 else '../../TI-83_TI-84Plus_Family_1.5.iso')
disc=json.loads(Path('ti-applications.json').read_text())
assert sha256(iso.read_bytes()).hexdigest()==disc['iso_sha256']
root=cache/'disc-audit'
subprocess.run(['7z','x','-y','-o'+str(root),iso,'-ir!*.8xk','-ir!*.html'],
               check=True,stdout=subprocess.DEVNULL)
catalog={}
for model in ['83plus','84plus','84plusse']:
    catalog[model]=set()
    for page in root.glob('*/'+model+'/*.html'):
        catalog[model].update(re.findall(r'href="[^"]*software/([^"/]+\.8xk)"',page.read_text('latin1').lower()))
files=sorted(root.rglob('*.8xk'))
assert len(files)==71 and len(catalog['83plus'])==46
records={}
additional=[]
for f in files:
    data=f.read_bytes()
    assert data[:8]==b'**TIFL**' and data[48:50]==bytes.fromhex('7324')
    row=bytes.fromhex(data[78:].splitlines()[1][1:].decode())
    assert not sum(row)%256 and row[1:4]==bytes.fromhex('400000') and row[10:12]==bytes.fromhex('8012')
    ident=row[12:14].hex().upper()
    assert ident in ('0104','010A')
    catalogs=[model for model in catalog if f.name.lower() in catalog[model]]
    if f.name in disc['apps']:
        assert ident=='0104' and sha256(data).hexdigest()==disc['apps'][f.name]['sha256']
    elif ident=='0104':
        path=root/(f.stem+'.rom')
        install(base,data,path)
        additional.append(path)
    else:
        assert '83plus' not in catalogs
    records[f.name]=dict(identifier=ident,catalogs=catalogs)
assert len(additional)==28
# Exercise $80A8 with the two actual field values, retaining the length byte.
samples={name:bytes.fromhex('02'+r['identifier']) for name,r in records.items()}
for name in json.loads(Path('applications.json').read_text()):
    data=(cache/(name+'.rom')).read_bytes()
    assert data[0x54006:0x5400a]==bytes.fromhex('80120104')
    samples[name]=bytes([2])+data[0x54008:0x5400a]
cmd=''.join('80A8 0100 3 A100 A000 0 89F0 3 '+' '.join(f'{0x838e+i:X} {v:X}' for i,v in enumerate(b))+'\n' for b in samples.values())
lines=subprocess.check_output([cache/'trace',rom],text=True,input=cmd,timeout=30).splitlines()
results=[line.split() for line in lines if line.startswith('80A8 ') and len(line)>100]
assert len(samples)==len(results)==76
for (name,b),result in zip(samples.items(),results):
    assert result[2:5]==['0003','A100','A000']
    z=bool(int(result[1],16)&64)
    assert z==(b==bytes.fromhex('020104'))
    if name in records:
        records[name]['freeware_z']=z

def peer(path):
    run=subprocess.run([cache/'trace',path,'--app-peers',path.with_suffix('.log')],
                       text=True,capture_output=True,stdin=subprocess.DEVNULL,timeout=45)
    print(path.stem,run.returncode,run.stdout.splitlines()[-2:],flush=True)
    assert run.returncode==0 and not run.stderr and run.stdout.splitlines()[-3:]==[
        'lookup FF90 600D FFD7','8096 field=4006 appID=match standard=NZ custom=NZ result=NZ','peer 73 71ECB 71ECE 71F0D'],path
    return path.with_suffix('.8xk').name

with ThreadPoolExecutor(max_workers=3) as pool:
    extra=list(pool.map(peer,additional))
Path('disc-audit.json').write_text(json.dumps(dict(iso_sha256=disc['iso_sha256'],files=records,
    community=sorted(set(samples)-set(records)),extra_peer_skips=extra),indent=2)+'\n')
