"""Compare original, unabridged assertions on TilEm models + and 4."""
import json,math,subprocess,sys
from collections import Counter,defaultdict
from pathlib import Path
sys.path.insert(0,'tools')
import probes
from image import cache

def check(case,line,ram,lcd):
    _,k,note,expected,memory,flags,screen,wire,rec=case
    id,ok,site,sp,*fields=line.decode().split()
    assert id==k and len(ram)==32768 and len(lcd)==768
    regs=dict(zip(('af','bc','de','hl','ix','iy'),[int(v,16) for v in fields[:6]],strict=True))
    regs.update(a=regs['af']>>8,b=regs['bc']>>8)
    errors=[]
    if ok!='1': errors.append('exit '+site+' SP='+sp)
    if wire and fields[6]!=wire:errors.append('link')
    if screen and screen!=lcd:errors.append('LCD')
    for reg,value in (expected or {}).items():
        if regs[reg]!=value:errors.append(f'{reg.upper()} {value:X}→{regs[reg]:X}')
    if flags and regs['af']&flags[0]!=flags[1]:
        errors.append(f'F&{flags[0]:02X} {flags[1]:02X}→{regs["af"]&flags[0]:02X}')
    for addr,v in (memory or {}).items():
        tol=2e-11
        if isinstance(v,tuple):v,tol=v
        x=addr-32768
        if isinstance(v,float):
            raw=ram[x:x+9]
            if raw[0] in (0,128,12,140) and raw[2:].hex().isdecimal():
                value=(-1 if raw[0]&128 else 1)*int(raw[2:].hex())*10.**(raw[1]-141)
                if math.isclose(value,v,rel_tol=tol,abs_tol=1e-12):continue
            errors.append(f'${addr:04X} numeric')
        else:
            diff=next((i for i,b in enumerate(v) if b!=ram[x+i]),None)
            if diff is not None:errors.append(f'${addr+diff:04X} {v[diff]:02X}→{ram[x+diff]:02X}')
    return errors

def run(which,rom,snapshot,cases,observed=None):
    with (cache/f'replay{which}.err').open('w') as err, (cache/'fixtures').open('rb') as inp:
        with subprocess.Popen([cache/'replay',which,rom,snapshot],stdin=inp,stdout=-1,stderr=err) as proc:
            for case in cases:
                line=proc.stdout.readline()
                assert line,(case[1],case[2],proc.poll())
                ram=proc.stdout.read(32768)
                lcd=proc.stdout.read(768)
                if observed is not None:
                    af,bc,de,hl,ix,iy=line.decode().split()[4:10]
                    observed.append([af[:2],af[2:],bc,de,hl,ix,iy,lcd])
                yield check(case,line,ram,lcd)
            assert not proc.stdout.read() and proc.wait()==0

def compare():
    emu=Path('.cache/tilem-2.0/emu')
    subprocess.run(['cc','-O2','-I',emu,'ti84plus/replay.c',emu/'libtilemcore.a','-lm','-o',cache/'replay'],check=True)
    from mapping import classify
    targets=dict(l.split()[:2] for l in (cache/'dispatch').read_text().splitlines())
    changed=classify(json.loads(Path('evidence.json').read_text()),json.loads((cache/'blocks.json').read_text()),targets)
    selected={k for k,v in changed.items() if not v}
    assert len(selected)==451
    from ports import adapt
    cases=[]
    ported=[]
    index=Counter()
    records=defaultdict(list)
    for case in probes.verify(json.load(open('sources.json')),inputs_only=True):
        _,k,_,*_,rec=case
        if k not in selected:continue
        index[k]+=1
        record=dict(n=index[k],source=rec['source'],base=rec['base'])
        records[k].append(record)
        adapted=adapt(case)
        if adapted:
            record['port']=len(ported)
            ported.append(adapted)
        if rec['checks']['archive']:
            record['skip']='archive layout'
        elif rec['stop']:
            record['skip']='1.16 PC'
        else:
            cases.append(case)
            record['index']=len(cases)-1
    assert set(records)==selected
    (cache/'fixtures').write_text(''.join(c[0]+'\n' for c in cases))
    for model,rom in [('3','.cache/ti83plus.rom'),('4',cache/'os.bin')]:
        observed=[]
        results=list(run(model,rom,'.cache/closed.ram',cases,observed))
        if model=='3':baseline=observed
        print(model,len(cases),sum(not r for r in results))
        for k,items in records.items():
            for r in items:
                if 'index' not in r:continue
                errors=results[r['index']]
                if model=='3':assert not errors,(k,r,errors)
                else:
                    r['diff']=errors
                    if not errors:
                        j=r['index']
                        r['other']={label:(f'{a}→{b}' if label!='LCD' else 'pixels') for label,a,b in
                                    zip(('A','F','BC','DE','HL','IX','IY','LCD'),baseline[j],observed[j],strict=True)
                                    if a!=b}

    (cache/'fixtures').write_text(''.join(c[0]+'\n' for c in ported))
    results=list(run('4p',cache/'os.bin','.cache/closed.ram',ported))
    for k,items in records.items():
        for r in items:
            if 'port' in r:
                r['retest']=results[r['port']]
                if r['retest']:print(k,r['n'],r['retest'][:3])
    print('retests',len(results),sum(not v for v in results))
    native=[(r,cases[r['index']]) for items in records.values() for r in items
            if r.get('diff') and r['base']=='closed' and 'port' not in r]
    (cache/'fixtures').write_text(''.join(c[0]+'\n' for r,c in native))
    for mode in ('mp','classic'):
        results=run('4'+mode,cache/'os.bin',cache/(mode+'.closed'),[c for r,c in native])
        for (r,c),errors in zip(native,results,strict=True):
            r[mode]=errors
            print(mode,c[1],r['n'],errors[:2])
        installed=run('4'+mode+'boot',cache/'model4.bin',cache/(mode+'.closed'),[c for r,c in native])
        for (r,c),errors in zip(native,installed,strict=True):
            r[mode+'boot']=errors
            print(mode+'boot',c[1],r['n'],errors[:2])
    from paired import examples
    for model,rom in [('3','.cache/ti83plus.rom'),('4',cache/'os.bin')]:
        pairs=list(examples(model))
        (cache/'fixtures').write_text(''.join(c[0]+'\n' for c in pairs))
        for case,diff in zip(pairs,run(model+'extra',rom,'.cache/closed.ram',pairs),strict=True):
            assert not diff,(model,case[1],diff)
    (cache/'comparison.json').write_text(json.dumps(records,indent=1))
if __name__=='__main__':compare()
