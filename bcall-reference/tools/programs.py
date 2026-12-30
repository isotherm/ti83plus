"""Check real TI-BASIC dispatch decisions, frame exits and numerical answers."""
from pathlib import Path
import hashlib,json,math,subprocess
if not __debug__:raise SystemExit('Run without -O')
cache=Path('.cache')
rom=cache/'ti83plus.rom'
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
log=cache/'programs.log'
subprocess.run([cache/'trace',rom,'--programs',log],stdin=subprocess.DEVNULL,
               stdout=subprocess.DEVNULL,timeout=60,check=True)
runs={}
for line in log.read_text().splitlines():
    name,kind,*values=line.split()
    if kind=='source':
        assert name not in runs
        runs[name]=dict(tokens=values[0],steps=[])
    elif kind=='archive':
        runs[name]['archive']=values[0]
    elif kind=='input':
        runs[name].setdefault('input',[]).append(dict(zip(('from','offset','sp','top','flag'),values,strict=True)))
    elif kind=='step':
        runs[name]['steps'].append(dict(zip(('from','offset','sp','top','af','bc','de','hl'),values,strict=True)))
    else:
        assert kind=='screen'
        data=bytes.fromhex(values[0])
        assert len(data)==128
        runs[name]['screen']=[data[i:i+16].strip().decode('latin1').replace('Ã','μ').replace('Ë','x̄') for i in range(0,128,16)]
assert set(runs)=={'display','normal','student','zero','one','input','prompt','string','collect','cancel'}
for name,r in runs.items():
    s=r['steps']
    screen=r['screen']
    def frame(i,j):
        offset=int(s[j]['offset'],16)
        assert int(s[i]['top'],16)==(offset if offset<0x4000 else 0x4000+offset%0x4000) and int(s[i]['sp'],16)+2==int(s[j]['sp'],16)
    def transfer(i,origin,dest):
        assert s[i]['from']==origin and s[i]['offset']==dest and int(s[i]['hl'],16)==0x4000+int(dest,16)%0x4000
    assert s[-1]['from']=='007A8' and s[-1]['offset']=='00546' and s[-1]['sp']=='FFEB'
    if name in ('collect','cancel'):
        assert r['tokens']=='BBCE' and r['archive']==('erased' if name=='collect' else 'unchanged')
        assert screen[:2]==['prgmABC','Done']
    elif name in ('input','prompt','string'):
        literal=name=='string'
        entry,common,exit=r['input']
        assert entry['from']==('60473' if literal else '604D7')
        assert entry['offset']==('63EF5' if literal else '63EFB')
        assert common['offset']=='63EFF' and int(common['flag'],16)&2==(0 if literal else 2)
        assert exit['offset']==('60476' if literal else '604DA')
        assert int(entry['top'],16)==int(exit['offset'],16)%16384+16384
        assert int(exit['sp'],16)==int(entry['sp'],16)+2
        assert screen[:4]==['prgmABC','X=?2+3' if name=='prompt' else '?2+3','2+3' if literal else '5','Done']
    elif name in ('normal','student'):
        normal=name=='normal'
        assert len(s)==4 and s[0]['offset']=='69EE2' and s[0]['from']=='02B9D'
        assert s[0]['af'][:2]==('0C' if normal else '08')
        transfer(1,'69EEC','6841A' if normal else '68766')
        frame(0,2)
        assert screen[:2]==['prgmABC','.3989422804' if normal else '.3183098862']
        assert abs(float(screen[1])-(1/math.sqrt(2*math.pi) if normal else 1/math.pi))<1e-10
    else:
        disp=name=='display'
        assert s[0]['offset']=='62E69' and s[0]['from']=='62E4C' and s[0]['bc'][2:]=='01'
        assert s[0]['af'][:2]==('10' if disp else '36')
        transfer(1,'62FFC','6052C' if disp else '6098A')
        frame(1,2)
        frame(0,-1)
        if disp:
            assert len(s)==4 and screen[:3]==['prgmABC','5','Done']
        else:
            assert len(s)==10 and s[3]['offset']=='62FE2' and s[3]['af'][:2]=='22'
            transfer(4,'62FFC','60EBD')
            assert s[4]['af'][:2]=='06' and s[5]['offset']=='69D01' and s[5]['de']=='0022'
            transfer(6,'69D28','69061')
            frame(5,7)
            frame(3,8)
            z=int(name=='one')
            assert screen[:6]==['Z-Test','μ>0',f'z={z}','p=.1586552596' if z else 'p=.4999999995',f'x̄={z}','n=1']
            assert abs(float(screen[3][2:])-math.erfc(z/math.sqrt(2))/2)<1e-8
Path('programs.json').write_text(json.dumps(runs,indent=2,ensure_ascii=False)+'\n')
print('Ten programs checked through handler returns, screen results and monitor recovery')
