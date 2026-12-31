"""Replay only passing examples that disagreed in Z or C, with instruction history."""
import json,os,subprocess
from pathlib import Path
from replay import probes,cache,run
from collections import Counter
d=json.loads((cache/'comparison.json').read_text())
selected=[]
for k,v in d.items():
    for r in v:
        delta=r.get('other',{}).get('F')
        if delta:
            a,b=[int(n,16) for n in delta.split('→')]
            if (a^b)&65:selected.append((k,r['n'],a,b))
assert len(selected)==22
cases={}
idx=Counter()
for case in probes.verify(json.loads(Path('sources.json').read_text()),inputs_only=True):
    k=case[1];idx[k]+=1;cases[k,idx[k]]=case
batch=[cases[k,n] for k,n,*_ in selected]
(cache/'fixtures').write_text(''.join(c[0]+'\n' for c in batch))
emu=Path('.cache/tilem-2.0/emu')
subprocess.run(['cc','-O2','-I',emu,'ti84plus/replay.c',emu/'libtilemcore.a','-lm','-o',cache/'replay'],check=True)
for model,rom in [('3','.cache/ti83plus.rom'),('4',cache/'os.bin')]:
    path=cache/('flags'+model)
    os.environ['TI_FLAG_HISTORY']=str(path)
    assert not any(run(model+'flags',rom,'.cache/closed.ram',batch))
    for (k,n,f3,f4),chunk in zip(selected,path.read_text().split('@')[1:],strict=True):
        head,*lines=chunk.splitlines()
        assert head[:4]==k and int(head[-2:],16)==(f3 if model=='3' else f4)
    image=Path(rom).read_bytes()
    for line in Path('ti84plus/flag_notes.txt').read_text().splitlines():
        k,old,new,note=line.split('|')
        pc=old if model=='3' else new
        matching=[chunk for chunk in path.read_text().split('@')[1:] if chunk.startswith(k+' ')]
        assert matching and all('\n'+pc+' ' in chunk for chunk in matching),(model,k,pc)
    if model=='4':
        for off in [0x4483,0x4a0a]:
            p=0x38*16384+off-0x4000
            assert image[p:p+4]==bytes.fromhex('ef4f4b38')
print('Reproduced all 22 flag differences and checked both instruction traces per case')
