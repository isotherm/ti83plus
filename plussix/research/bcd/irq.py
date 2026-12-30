"""After home.py --fast, observe real IM 1 entries and returns on long products."""
import os,sys,re
from pathlib import Path
from shutil import copy
from gaps import offsets

base=Path.cwd()
sys.path.insert(0,str(base/'tests'))
from stack_cases import native,sequence
import emu

probe=r"""
        static unsigned resume,af,bc,de,hl,mask,hits,off,cols;
        if(active_math && pc==COL) {
            ++cols;
            if(!calc->z80.r.iff1)++off;
        }
        if(active_math && pc==0x38 && word_at(R(sp))>=COL && word_at(R(sp))<=LAST) {
            resume=word_at(R(sp));
            if(GUARDED && resume!=COL)exit(91);
            af=R(af2); bc=R(bc2); de=R(de2); hl=R(hl2);
        } else if(resume && pc==resume) {
            mask|=(af!=R(af2)) | ((bc!=R(bc2))<<1) |
                  ((de!=R(de2))<<2) | ((hl!=R(hl2))<<3);
            ++hits;
            resume=0;
        }
        if(active_math && pc==EVALUATED)printf("irq %u %u %u %u\n",cols,off,hits,mask);
"""
for sub in ("build","tests"): (base/"build/bcd/irq"/sub).mkdir(parents=True,exist_ok=True)
a,b=int('9'*50),int('8'*50)
for name in ('mainb','shadowb','mainc','shadowc'):
    root=base/'build/bcd'/name
    listing=root/'build/arithmetic.lst'
    col=0x4400+offsets(listing)['qs_col']
    last=0x4400+int(re.search(r'^ +([0-9A-F]{6}) .*djnz\s+qs_col',listing.read_text(),re.M)[1],16)
    os.chdir(base/'build/bcd/irq')
    for ext in ('.8xk','.sym'):
        copy(root/('build/PlusSix'+ext),'build')
    copy(base/'tests/probe.inc','tests')
    src=(base/'tests/runner.c').read_text()
    marker='        unsigned pc=R(pc);'
    Path('tests/runner.c').write_text(src.replace(marker,marker+probe.replace('GUARDED',str(int(name.startswith('shadow')))).replace('COL',str(col)).replace('LAST',str(last))))
    emu.prepare('PlusSix')
    for fixture in (None,'general'):
        _,events,_=emu.run(name,emu.home+sequence(f'{a}*{b}'),fixture)
        stats,=[list(map(int,e[1:])) for e in events if e[0]=='irq']
        print(name,fixture,stats,flush=True)
        row,=[l.split() for l in Path('build/'+name+'.log').read_text().splitlines() if l.startswith('math ')]
        assert stats[2]>0
        if name.startswith('shadow'): assert stats[3]!=0
        assert bytes.fromhex(row[8])==native(a*b) and stats[:2]==[625,0]
