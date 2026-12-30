"""Import one pinned TI Flash Application per isolated TilEm image and boot it."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
from zipfile import ZipFile

if not __debug__:raise SystemExit('Run without -O')
cache=Path('.cache')
apps={
    'symbolic':('Symbolic',0x4070,'defd9a4ab4e53c16d2c798e607796c2d9bb6dee5ccbfa9f52dedf80560481b00'),
    'omnicalc':('Omnicalc',0x4070,'aa36acc9bea25f883a8e7cee6a1444962155ff4b23ef71e5411e2ecf38a5f7c7'),
    'cramers':("Cramer's",0x4070,'fd2c9ee1958e650ea15dfb07895fb504b95ca65ef9488c638e688576ae4b5a90'),
    'graph3':('Graph3',0x4073,'291c245cfbe606d2c424e9efd612cbb0c5a5ec1852b96940be81e896882bedac'),
    'eea':('EEA',0x4070,'f61f73d7e0e4ed4606be0c8c17544d2ca2847a2c68d7229c8e8a723f336483e9')}
base=(cache/'ti83plus.rom').read_bytes()
assert sha256(base).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
assert base[0x54000:0x58000]==bytes([255])*16384
subprocess.run(['cc','-O2','-I.cache/tilem-2.0/emu','tools/apps.c',
                '.cache/tilem-2.0/emu/libtilemcore.a','-lm','-o',cache/'apps-test'],check=True)

def image(key,name,digest):
    with ZipFile(cache/(key+'.zip')) as z:
        member,=[f for f in z.namelist() if f.lower().endswith('.8xk')]
        data=z.read(member)
    assert sha256(data).hexdigest()==digest
    assert data[:8]==b'**TIFL**' and data[17:25]==name
    lines=data[78:].splitlines()
    assert lines[0]==b':020000020000FC' and lines[-1]==b':00000001FF'
    copy=bytearray(base)
    for line in lines[1:-1]:
        row=bytes.fromhex(line[1:].decode())
        assert line.startswith(b':') and sum(row)%256==0 and len(row)==5+row[0] and row[3]==0
        a=int.from_bytes(row[1:3],'big')
        assert 0x4000<=a<=0x8000-row[0]
        copy[0x50000+a:0x50000+a+row[0]]=row[4:-1]
    assert copy[0x54012:0x5401a]==name
    path=cache/(key+'.rom')
    path.write_bytes(copy)
    return path

def check(path,k,name):
    arg=0x1500 if k=='509B' else 256
    fields=[26<<16|int(k,16),arg,0,0xa100,0x4000,0,0x89f0,12]
    for i,b in enumerate(b'\x14'+name+bytes(2)):fields.extend([0x8478+i,b])
    fields.extend([0x8a14,0])
    out=subprocess.run([cache/'trace',path,cache/(path.stem+'-'+k+'.log')],
        input=' '.join(f'{n:x}' for n in fields)+'\n',capture_output=True,text=True,check=True)
    row=out.stdout.splitlines()[-1].split()
    assert row[0]==k
    return [int(v,16) for v in row[1:5]],bytes.fromhex(row[7])

scripts={
 'cramers':'f 1a a 12 9',
 'symbolic': '9 9 9 f f 1a a 12 9',
 'omnicalc': '9 22 f f 1a a 12 9',
 'graph3': '9 35 1 34 1 31 1 36 37'}
# selector, descriptor address, flag byte, bit
controls={'4F66':(0x9b84,1,5),'4F7B':(0x9b88,1,0),'4FAB':(0x9b8c,1,4),
          '4FB1':(0x9b90,2,2),'4FB7':(0x9b94,2,3),'4FCF':(0x9b98,2,4),
          '4F99':(0x9bc8,2,0),'5026':(0x9bac,3,1),'502C':(0x9bb0,3,2)}
expected={'cramers':{'4FAB','4F66','5026'},'symbolic':{'4F66','4F99','5026'},'omnicalc':{'4F66','4F7B','4FAB','5026'},
          'graph3':{'4FB1','4FB7','4FCF','502C'}}
def inspect_hooks(key,lines,path):
    hooks={}
    rom=path.read_bytes()
    for line in lines:
        if not line.startswith('bcall '):continue
        _,step,site,k,a,hl=line.split()
        if k not in controls:continue
        ptr,flag,bit=controls[k]
        address=int(hl[3:],16)
        at=0x50000+int(site,16)
        assert rom[at:at+3]==b'\xef'+int(k,16).to_bytes(2,'little')
        assert a=='A=15' and rom[0x50000+address]==0x83
        saved=next(t for t in lines if t.startswith(f'state {step} '))
        assert f'{ptr:04X}={address:04X}' in saved
        assert bytes.fromhex(saved.split()[2])[flag]&(1<<bit)
        hits=[t for t in lines if t.startswith('callback ') and t.split()[2]==f'{ptr:04X}'
              and int(t.split()[1])>int(step)]
        assert (hits or (key,k)==('cramers','4FAB')) and all(t.split()[5]==f'15:{address+1:04X}' for t in hits),hits[:2]
        trace={}
        if hits:
            pos=next(i for i,t in enumerate(lines) if t.startswith(f'prepare 769E HL={address:04X} B=83 '))
            assert lines[pos+1].startswith(f'prepare 769F HL={address+1:04X} B=83 ')
            assert lines[pos+2].startswith(f'prepare 76A5 HL={address+1:04X} ') and lines[pos+2].endswith(f'A=83 vector={address+1:04X}')
            index=next(i for i,t in enumerate(lines) if t.startswith(f'step {ptr:04X} '))
            assert pos+2<index and '00:2B9D -> ' in lines[index-1]
            v=[x.split('=')[1] for x in lines[index].split()[2:]]
            ret,old,first,op,af,sp,nxt,after,endsp=v
            assert int(ret,16)==int(first,16)==address+1 and int(old,16)+2==int(sp,16)
            data=rom[0x50000+address+1:0x50000+address+5]
            assert int(op,16)==data[0]
            lengths={0xfe:2,0xe5:1,0xb7:1,0x5f:1,0xf5:1,0xfd:4}
            nextpc=int.from_bytes(data[1:3],'little') if op=='C3' else address+1+lengths[data[0]]
            assert nxt==f'15:{nextpc:04X}'
            if op in ('E5','F5'):assert endsp==old
            if op=='FE':assert af[:2]==after[:2]
            trace=dict(stack_word=ret,sp_before_ret=old,sp_at_entry=sp,opcode=op,next_pc=nxt,af_in=af,af_out=after)
        hooks[k]=dict(trace=trace,site='15:'+site,pointer=f'{ptr:04X}',stored=f'15:{address:04X}',
                      callback=hits[0].split()[5] if hits else None,count=len(hits),flag=f'{0x8a23+flag:04X}.{bit}')
    assert set(hooks)==expected.get(key,set())
    if key in ('symbolic','omnicalc'):
        assert any(t.startswith('key 09 pc ') and t[15:].strip().rstrip('.').split()==['2+3','5'] for t in lines)
    return hooks

def dispatches(log):
    rows=json.loads(Path('evidence.json').read_text())
    sites={}
    for line in log.splitlines():
        if not line.startswith('dispatch '):continue
        _,site,k,target=line.split()
        if k not in rows:continue
        assert rows[k]['target']==target,(site,k,target)
        callers=sites.setdefault(k,{})
        callers[site]=callers.get(site,0)+1
    return sites

def community():
    results={}
    
    for key,(title,entry,digest) in apps.items():
        name=title.encode().ljust(8)
        path=image(key,name,digest)
        regs,m=check(path,'4C4E',name)
        assert regs==[0x1500,8,0x70,entry] and m[0x2a3]==21
        assert check(path,'509B',name)[0][1]&255==1
        free=int.from_bytes(check(path,'5014',name)[1][0x39f:0x3a3],'big')
        assert free==163840-16384
        keys=scripts.get(key,'').split()
        run=subprocess.run([cache/'apps-test',path,'1',*keys],capture_output=True,text=True,check=True)
        assert not run.stderr,run.stderr
        (cache/(key+'.log')).write_text(run.stdout)
        target=f'15:{entry:04X}'
        execute=f'execute 00:2B9D -> 1B:763C name {name.hex().upper()}'
        launch=f'launch 00:2BBC -> {target} vector {target} flags 50'
        assert execute in run.stdout and launch in run.stdout and run.stdout.index(execute)<run.stdout.index(launch)
        warning='You must have' in run.stdout
        assert warning==(key=='eea')
        results[key]=dict(dispatch=dispatches(run.stdout),keys=keys,hooks=inspect_hooks(key,run.stdout.splitlines(),path),name=title,sha256=digest,source='https://www.ticalc.org/pub/83plus/flash/'+('programs' if key in ('symbolic','omnicalc') else 'math')+f'/{key}.zip',
            found=target,launched=target,descriptor='843C',flags='50',pages=1,free=free,version_warning=warning)
        print(title,execute,launch)
    assert (cache/'ti83plus.rom').read_bytes()==base
    Path('applications.json').write_text(json.dumps(results,indent=2)+'\n')

if __name__=='__main__':community()
