"""Test every application linked by the English TI-83 Plus catalog on TI's CD."""
from hashlib import sha256
from pathlib import Path
import subprocess,json,re
import sys
from apps import base,cache,check,community,dispatches
community()

iso=Path(sys.argv[1] if len(sys.argv)>1 else '../../TI-83_TI-84Plus_Family_1.5.iso')
digest=sha256(iso.read_bytes()).hexdigest()
assert digest=='6f99f68c482642bd4153a4dec90866e17c5d7cc827cb021c98fab25738582ca9'
root=cache/'ti-iso'
subprocess.run(['7z','x','-y','-o'+str(root),iso,'-ir!*.8xk','en/83plus/*'],check=True,stdout=subprocess.DEVNULL)
catalog=''.join(f.read_text('latin1') for f in (root/'en/83plus').glob('*.html')).lower()
names=set(re.findall(r'href="[^"]*software/([^"/]+\.8xk)"',catalog))
def install(data,path):
    assert data[:8]==b'**TIFL**'
    copy=bytearray(base)
    lines=data[78:].splitlines()
    assert lines[-1]==b':00000001FF'
    page=-1
    for line in lines[:-1]:
        row=bytes.fromhex(line[1:].decode())
        assert line.startswith(b':') and sum(row)%256==0 and len(row)==5+row[0]
        if row[3]==2:
            page+=1
            assert row[:4]==bytes.fromhex('02000002') and int.from_bytes(row[4:6],'big')==page<10
            start=(21-page)*16384
            assert copy[start:start+16384]==bytes([255])*16384
            continue
        assert page>=0 and row[3]==0
        a=int.from_bytes(row[1:3],'big')-16384
        assert 0<=a<=16384-row[0]
        copy[start+a:start+a+row[0]]=row[4:-1]
    path.write_bytes(copy)
    length=copy[0x54011]-0x40
    assert 1<=length<=8
    return bytes(copy[0x54012:0x54012+length]).ljust(8,b'\0'),page+1
records={}
for f in sorted((root/'software').glob('*.8xk')):
    if f.name.lower() not in names:continue
    path=cache/('ti-'+f.stem+'.rom')
    data=f.read_bytes()
    name,n=install(data,path)
    regs,m=check(path,'4C4E',name)
    pages=check(path,'509B',name)[0][1]&255
    free=int.from_bytes(check(path,'5014',name)[1][0x39f:0x3a3],'big')
    run=subprocess.run([cache/'apps-test',path,str(n)],capture_output=True,text=True,timeout=30)
    (cache/(path.stem+'.log')).write_text(run.stdout+run.stderr)
    launch=re.search(r'^launch 00:2BBC -> (15:....) vector (15:....) flags (..)',run.stdout,re.M)
    target=f'{regs[0]>>8:02X}:{regs[3]:04X}'
    print(f.name,n,pages,free,target,launch.groups() if launch else 'no launch',run.returncode,flush=True)
    assert run.returncode==0 and launch and launch[1]==launch[2]==target and launch[3]=='50'
    assert 'execute 00:2B9D -> 1B:763C name '+name.hex().upper() in run.stdout
    assert pages==n and not regs[0]&1 and m[0x2a3]==21 and free==163840-16384*n
    calls={}
    for line in run.stdout.splitlines():
        if not line.startswith('step '):continue
        h=line.split()[1]
        k={'9B9C':'4FE4','9B88':'4F7B','9BCC':'4F93'}[h]
        match=re.search(r'bcall (\d+) (....) '+k+r' A=15 HL=(....)',run.stdout)
        assert match
        step,site,address=match.groups()
        dest=int(address,16)+1
        raw=path.read_bytes()
        assert raw[0x50000+dest-1]==0x83
        assert f'op={raw[0x50000+dest]:02X}' in line
        assert f'prepare 769E HL={address} B=83' in run.stdout
        assert f'prepare 769F HL={dest:04X} B=83' in run.stdout
        assert f'{h}={address}' in run.stdout
        assert f'return={dest:04X} ' in line and f'first={dest:04X} ' in line
        assert f'00:2B9D -> 15:{dest:04X}' in run.stdout
        calls[k]=dict(site='15:'+site,stored='15:'+address,callback=f'15:{dest:04X}',step=line)
    records[f.name]=dict(dispatch=dispatches(run.stdout),hooks=calls,name=name.hex(),pages=n,count=pages,free=free,found=target,
      launched=launch[1] if launch else None,sha256=sha256(data).hexdigest())
assert len(names)==len(records)==32
assert (cache/'ti83plus.rom').read_bytes()==base
Path('ti-applications.json').write_text(json.dumps(dict(iso_sha256=digest,apps=records),indent=2)+'\n')
