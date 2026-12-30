"""Check complete Flash sends against the installed bytes, without retaining payloads."""
from pathlib import Path
from hashlib import sha256
import subprocess,json
if not __debug__:raise SystemExit('Run without -O')
cache=Path('.cache')
def word(n):return n.to_bytes(2,'little')
def packet(cmd,data):
    return bytes([115,cmd])+word(len(data))+data+word(sum(data)&65535)
def block(tag,flags,addr,page,data):
    request=word(len(data))+bytes([tag,0,0,flags])+word(addr)+word(page)
    return packet(6,request)+bytes.fromhex('73560000')+packet(21,data)

def transfer(path,k,page,expected):
    run=subprocess.run([cache/'trace',path,'--stream',k,f'{page:x}'],capture_output=True,timeout=90)
    print(path,k,run.stderr.decode().strip(),flush=True)
    run.check_returncode()
    assert run.stdout==expected,(path,len(run.stdout),len(expected),next((i for i,(x,y) in enumerate(zip(run.stdout,expected)) if x!=y),None))
    return dict(bytes=len(expected),sha256=sha256(expected).hexdigest(),returned=True)

def application(path,n):
    rom=path.read_bytes()
    length=int.from_bytes(rom[0x54002:0x54006],'big')
    count=min(n*128,1+(length+75)//128)
    assert (n-1)*128<count<=n*128
    expected=bytearray()
    for i in range(count):
        page,offset=divmod(i*128,16384)
        start=(21-page)*16384+offset
        expected+=block(36,4,0x4000+offset,page,rom[start:start+128])
    return dict(blocks=count,**transfer(path,'4F30',21,expected))

def os_page(p):
    result=bytearray()
    for offset in range(0,16384,256):
        start=p*16384+offset
        data=bytearray(rom[start:start+256])
        if not p and not offset:data[0x56]=255
        if p==26 and offset<512:data[:]=bytes([255])*256
        result+=block(35,0,offset+(16384 if p else 0),p,data)
    return result

path=cache/'ti83plus.rom'
rom=path.read_bytes()
pages=[*range(8),*range(24,30)]
first=block(35,128,16384,26,rom[0x68000:0x68100])
last=block(35,128,16384,26,b'\x02\x0d'+rom[0x68100:0x681fe])
apps={key:r for key,r in json.loads(Path('applications.json').read_text()).items()}
apps.update({'ti-'+Path(key).stem:r for key,r in json.loads(Path('ti-applications.json').read_text())['apps'].items()})
results={'4F30':{key:application(cache/(key+'.rom'),a['pages']) for key,a in apps.items()},
         '4F36':{str(p):transfer(path,'4F36',p,os_page(p)) for p in (0,3,26)},
         '4F39':transfer(path,'4F39',0,first+b''.join(map(os_page,pages))+last+bytes.fromhex('73920000'))}
Path('transfers.json').write_text(json.dumps(results,indent=2)+'\n')
