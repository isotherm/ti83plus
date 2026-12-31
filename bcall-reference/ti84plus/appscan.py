"""Scan Intel HEX and binary app payloads locally without extracting or running archives."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
from collections import Counter
from image import cache
import json,subprocess
folder=cache/'appscan'
def payload(data):
    assert data.startswith(b'**TIFL**')
    if data[78:80]==b'\x80\x0f':
        assert len(data)-78==int.from_bytes(data[74:78],'little')<=16384
        return {0:data[78:].ljust(16384,b'\xff')}
    blocks={}
    page=0
    for line in data[78:].splitlines():
        if not line:continue
        row=bytes.fromhex(line[1:].decode())
        assert line.startswith(b':') and len(row)==row[0]+5 and sum(row)%256==0
        if row[3]==1:break
        if row[3]==2:
            page=int.from_bytes(row[4:-1],'big')
            continue
        assert row[3]==0
        a=int.from_bytes(row[1:3],'big')-0x4000
        assert 0<=a<=16384-row[0]
        blocks.setdefault(page,bytearray(b'\xff'*16384))[a:a+row[0]]=row[4:-1]
    else:raise ValueError('No EOF')
    assert blocks
    return blocks

def inputs():
    for f in sorted(Path('.cache/ti-iso').rglob('*.8xk')):
        yield 'TI',f.name,f.read_bytes()
    for line in Path('ti84plus/app-archives.txt').read_text().splitlines():
        digest,filename,path=line.split()
        f=folder/filename
        assert sha256(f.read_bytes()).hexdigest()==digest
        with ZipFile(f) as archive:
            for i in archive.infolist():
                if not i.filename.startswith('__MACOSX/') and i.filename.lower().endswith('.8xk') and i.file_size<4000000:
                    yield 'ticalc',path+'!'+i.filename,archive.read(i)
def install():
    data=subprocess.check_output(['7z','e','-so','../../TI-83_TI-84Plus_Family_1.5.iso','software/ctlghelp.8xk'])
    assert sha256(data).hexdigest()=='23e381d66794da85b2d926686e85f5e15177c520005f03a173690b4def9c4e8e'
    image=bytearray((cache/'model4.bin').read_bytes())
    pages=payload(data)
    assert set(pages)=={0,1}
    assert pages[0][0x1bad:0x1bb0]==bytes.fromhex('eff853')
    assert pages[0][0x1c03:0x1c08]==bytes.fromhex('cd5000fe53')
    for n,page in pages.items():
        start=(0x29-n)*16384
        assert image[start:start+16384]==b'\xff'*16384
        image[start:start+16384]=page
    (cache/'ctlg.bin').write_bytes(image)

if __name__=='__main__':
    report=[]
    for source,name,data in inputs():
        pages=payload(data)
        hits=[]
        for page,b in pages.items():
            for k in [0x53f8,0x53fe]:
                literal=k.to_bytes(2,'little')
                p=-1
                while (p:=b.find(literal,p+1))>=0:
                    hits.append([f'{k:04X}',page,f'{0x4000+p:04X}',b[max(0,p-6):p+7].hex(),b[p-1:p]==b'\xef' or b[p-3:p]==b'\xcd\x50\x00'])
        report.append([source,name,sha256(data).hexdigest(),len(pages),hits])
        if any(h[-1] for h in hits):print(name,[h for h in hits if h[-1]])
    assert Counter(r[0] for r in report)=={'TI':71,'ticalc':169}
    assert len({r[2] for r in report})==235 and sum(r[3] for r in report)==414
    callers=[(r[1],r[2],[(h[0],h[1],h[2]) for h in r[4] if h[-1]]) for r in report]
    found=[r for r in callers if r[2]]
    assert len(found)==2 and found[0][1]==found[1][1]
    assert all(name.endswith('ctlghelp.8xk') and hits==[('53F8',0,'5BAE'),('53FE',0,'5C06')] for name,_,hits in found)
    print(Counter(r[0] for r in report),sum(r[3] for r in report),Counter(h[0] for r in report for h in r[4]))
    (folder/'report.json').write_text(json.dumps(report,indent=1))
