"""Compare cold stock and PlusSix sessions. No ROM images written to disk."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys
import emu
from os_image import os119

PAGE = 16384
OUT = Path('build/devices')
BOOT = {
    '4': ('bf84pbe.hex','3de07feb5a2a415679cb3976787270a5cb82d0ee9cc97669e24d29f024ab0b85'),
    'z': ('bf84pse.hex','45227fa8c5b04c6630116d91fec37dfe9d415d553e75f38e10e57e901aa62be7'),
    's': ('bf83pse.hex','0e05da31e37b2a10ed119dd9daa2446bad43fa18dedcb50b79455dcfa169e35e'),
}

def fetch():
    revision='48c2dc0e6d1d87bb5cf9611efbeb0d048b19c422'
    for name,digest in BOOT.values():
        path=Path('build',name)
        if path.exists() and sha256(path.read_bytes()).hexdigest()==digest:
            continue
        url=f'https://raw.githubusercontent.com/sputt/wabbitemu/{revision}/gui/ROM/{name}'
        data=subprocess.check_output(['curl','-fsS',url])
        assert sha256(data).hexdigest()==digest, name
        path.write_bytes(data)

def records(rows):
    for line in rows:
        r=bytes.fromhex(line[1:].split()[0].decode())
        assert line.startswith(b':') and not sum(r)%256 and len(r)==5+r[0]
        if r[3]==1:
            return
        yield r[3],int.from_bytes(r[1:3],'big'),r[4:-1]
    raise ValueError('Missing end record')

def image(model,os):
    if model=='p':
        return bytearray(emu.base if os=='116' else os119(emu.base,emu.cache))
    pages=64 if model=='4' else 128
    rom=bytearray(b'\xff'*(pages*PAGE))
    if model=='s':
        base=emu.base if os=='116' else os119(emu.base,emu.cache)
        rom[:8*PAGE]=base[:8*PAGE]
        rom[-8*PAGE:-2*PAGE]=base[24*PAGE:30*PAGE]
    else:
        update=subprocess.check_output(['7z','e','-so','../../TI-83_TI-84Plus_Family_1.5.iso',
                                        'software/TI84_253MP.8XU'])
        assert sha256(update).hexdigest()=='6f73c1168512d1720f202428e0505657306451a77e594c67e5d37e31c575e8a0'
        rows=iter(update[78:].splitlines())
        header=b''.join(d for _,_,d in records(rows))
        for kind,addr,data in records(rows):
            if kind==2:
                page=int.from_bytes(data,'big')
                assert page in (*range(8),*range(20,30))
                if page>=20:
                    page+=pages-32
            else:
                assert kind==0
                start=page*PAGE+addr%PAGE
                rom[start:start+len(data)]=data
        trailer=b''.join(d for _,_,d in records(rows))
        # Same installed-state metadata layout as tests/os_image.py.
        rom[0x56]=emu.base[0x56]
        table=(pages-6)*PAGE
        rom[table:table+256]=header.ljust(256,b'\0')
        rom[table+256:table+321]=trailer[2:67]
    name,digest=BOOT[model]
    boot=Path('build',name).read_bytes()
    assert sha256(boot).hexdigest()==digest
    for kind,addr,data in records(iter(boot.splitlines())):
        if kind==0:
            assert 0x4000<=addr<addr+len(data)<=0x8000
            start=len(rom)-2*PAGE+addr
            rom[start:start+len(data)]=data
    return rom

def session(model,os,mode,case):
    app=case!="stock"
    rom=image(model,os)
    top=21 if model=='p' else len(rom)//PAGE-23
    vector=top*65536+emu.sym['hook']
    hook=(top-1)*PAGE+emu.sym['hook']+1
    if app:
        dest=slice((top-5)*PAGE,(top+1)*PAGE)
        assert rom[dest]==b'\xff'*(6*PAGE)
        payload=emu.rom[16*PAGE:22*PAGE]
        assert all(payload[i*PAGE:(i+1)*PAGE]!=b'\xff'*PAGE for i in range(6))
        rom[dest]=payload
    folder=OUT/f"{model}-{os}-{mode}-{case}"
    folder.mkdir(parents=True,exist_ok=True)
    steps={'boot':'29 0','home':'29 f'}
    if model in '4z':
        steps['mode']='37 4 4 4 4 4 4 '+('3 ' if mode=='classic' else '')+'9 1'
        steps['quit']='36 37 f'
    steps.update(power='1a e 12 9 0',clear='f')
    if app:
        steps.update(menu='27 1 9',enabled='9 f')
    if case in ('stock','fraction'):
        steps.update(third='22 d 12 9 0',ans='36 11 c 12 9 0')
    if case=='factor':
        steps.update(factor='2f 3 1a 28 2d b 14 15 9 0')
    if case=='integral':
        steps.update(integral='2f 3 3 12 28 2d 25 21 25 1a 15 9 0')
    if case=='power':
        steps.update(square='1a e 12 9 0')
    if app:
        steps.update(disabled='f 27 1 9 23 9 f f',restored='22 d 12 9 0')
    keys=' '.join(steps.values()).split()
    raw=subprocess.check_output(['build/device-runner',model,format(hook if app else 0,'x'),*keys],
                                input=rom,timeout=45)
    (folder/'trace.log').write_bytes(raw)
    lines=iter(raw.decode().splitlines())
    results={}
    for label,seq in steps.items():
        events=[]
        for key in seq.split():
            for line in lines:
                if line.startswith('screen '):
                    break
                events.append(line)
            _,code,pc,sp,active,flags,ptr,text,lcd=line.split()
            assert int(code,16)==int(key,16)
        pixels=bytes.fromhex(lcd)
        (folder/f'{label}.pbm').write_bytes(b'P4\n96 64\n'+pixels)
        results[label]=pixels
        assert active=='1', (folder,label,'inactive LCD')
        enabled=app and label in ('menu','enabled','third','ans','factor','integral','square')
        assert bool(int(flags,16)&16)==enabled, (folder,label,flags)
        if enabled:
            assert int(ptr,16)==vector, (folder,label,ptr)
        if label=='menu':
            assert bytes.fromhex(text).startswith(b'PlusSix Auto')
        if label in ('third','ans','square','factor','integral') and app:
            values=[e.split()[-1] for e in events if e.startswith('event 00 ')]
            expected={'third':'007f33333333333333','ans':'007f99999999999999',
                      'square':'008080000000000000'}
            assert len(values)==1, (folder,label,events)
            if label in expected:
                assert values[0]==expected[label], (folder,label,values)
        if label=='restored':
            assert not events, (folder,events)
    assert next(lines,None) is None
    return results

def check(frame,rows,expected,context):
    # Use selected rows for stable regions or 64 for reviewed full frames.
    actual=sha256(frame[:12*rows]).hexdigest()[:12]
    assert actual==expected, (context,actual,expected)

def test(model,os,mode):
    name=f'{model}-{os}-{mode}'
    mp=mode=='mathprint'
    stock=session(model,os,mode,'stock')
    if mode!='linear':
        check(stock['mode'],16,'bbc87b942b3d' if mp else '8bb5aa2af140',name+' MODE')
    check(stock['power'],16,'a38a271273d8' if mp else '9ca65e997460',name+' stock 2^3')
    check(stock['third'],16,'7c1bd9fdf6dc' if mp else '8d806ed933ce',name+' stock 1/3')
    check(stock['ans'],32,'5a3fa05df5c2' if mp else 'bf9fef61de73',name+' stock Ans')
    # Reviewed scanouts in order: 1/3, Ans*3, factor(X^2-9), integral, 2^3.
    # Keep known failures distinct from the working 83 Plus reference.
    expected={
        'linear': ('64b89aea9adc','eefa20ef933f','2bf45802c9a4','c1a1b1ebb790','8789b242951f'),
        'classic': ('5c26ebb3fe76','b40d5b730c44','967137e904d4','017642bae829','cefa128acfb5'),
        'mathprint': ('d379303d5823','0c583ca6c4a0','a09ced863a9a','89b45a14773a','d14ee4457cbd'),
    }
    frames={}
    for case in ('fraction','factor','integral','power'):
        result=session(model,os,mode,case)
        for label in ('mode','power'):
            if label in stock:
                assert result[label][:192]==stock[label][:192], (name,label)
        check(result['menu'],8,'fb4fcb3ae547',name+' menu')
        assert result['restored'][:192]==stock['third'][:192], (name,case,'disable')
        frames.update(result)
    # Classic renders the same math as the 83 Plus before the extra Done.
    if mode=='classic':
        for label,rows,index in [('third',32,0),('factor',16,2),('integral',32,3),('square',16,4)]:
            check(frames[label],rows,expected['linear'][index],name+' result '+label)
    for label,rows,digest in zip(('third','ans','factor','integral','square'),
                                 (32,48,16,32,16),expected[mode]):
        check(frames[label],rows if mode=='linear' else 64,digest,name+' '+label)
    status={'linear':'PASS','classic':'PARTIAL (extra Done after results)',
            'mathprint':'FAIL (missing or corrupted output)'}
    return f'{name}: stock, launch, numeric hook and disable PASS | LCD {status[mode]}'

if __name__=='__main__':
    if sys.argv[1:]==['--fetch']:
        fetch()
        sys.exit()
    OUT.mkdir(parents=True,exist_ok=True)
    (OUT/'results.txt').unlink(missing_ok=True)
    assert emu.base[0x64:0x68]==b'1.16'
    emu.load_package('PlusSix')
    package=Path('build/PlusSix.8xk')
    digest=sha256(package.read_bytes()).hexdigest()
    report=['PlusSix.8xk SHA-256 '+digest]
    for model,os,modes in [(m,'253',('classic','mathprint')) for m in '4z']+[
            (m,o,('linear',)) for m in 'ps' for o in ('116','119')]:
        for mode in modes:
            report.append(test(model,os,mode))
            print(report[-1],flush=True)
    assert sha256(package.read_bytes()).hexdigest()==digest
    (OUT/'results.txt').write_text('\n'.join(report)+'\n')
