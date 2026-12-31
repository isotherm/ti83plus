"""Direct control flow on the second page of the TI disc's PlySmlt2 2.00."""
from appflow import decode
from collections import defaultdict
from functools import lru_cache

def analyze(pages,sites):
    ui,b=pages[0],pages[1]
    # Find the page-1 app vectors in the header and direct RST 28 uses in the UI.
    vectors={i:int.from_bytes(ui[i:i+2],'little') for i in range(0x80,0x8a)
             if ui[i+2]==1 and 0x40<=ui[i+1]<0x80}
    assert all(bytes.fromhex('fdcb2ede') not in page for page in pages.values())
    assert vectors=={0x84:0x4047,0x87:0x4013}
    calls={i+0x4000:ui[i+1] for i in range(len(ui)-2)
           if ui[i]==0xef and ui[i+1] in vectors and ui[i+2]==0}
    assert calls=={0x6102:0x84,0x610b:0x87}
    assert [i+0x4000 for i in range(len(b)-1) if b[i:i+2]==b'\x61\x42']==[0x5c01]
    assert b[0x1c00]==0xef and b[0x260:0x265]==bytes.fromhex('c9 fd cb 2e 86')
    assert b[0x74f:0x759]==bytes.fromhex('fdcb2e5ec9 fdcb2e9ec9')
    assert b[0x1d0e:0x1d13]==bytes.fromhex('fdcb2e46c9')
    assert b[0x159:0x160]==bytes.fromhex('fdcb2ec6cd6542')
    assert b[0x4b:0x4e]==bytes.fromhex('cd5447')
    refs={i+0x4000:b[i+3] for i in range(len(b)-3) if b[i:i+3]==bytes.fromhex('fdcb2e')}
    assert refs=={0x4159:0xc6,0x4261:0x86,0x4288:0x46,0x42b1:0x46,0x474f:0x5e,0x4754:0x9e,0x5d0e:0x46}
    @lru_cache(None)
    def inst(pc):
        i=pc-0x4000
        n,t,f,k=decode(b,i)
        return b[i],n+0x4000,t+0x4000 if t is not None else None,f,k
    # Assume a call can return. Keep both outcomes of every unknown condition.
    # A known Z only constrains the instruction immediately consuming that test.
    def walk(entries,conditions=None,cut=None):
        if conditions is None:conditions={}
        todo=list(entries)
        seen=set()
        pred=defaultdict(set)
        while todo:
            pc=todo.pop()
            if pc in seen or pc==cut:continue
            seen.add(pc)
            op,n,t,fall,k=inst(pc)
            assert op!=0xe9 and 0x4000<=pc<0x8000
            if pc in conditions:
                assert op in (0x20,0x28,0xc0,0xc8,0xc2,0xca,0xc4,0xcc)
                taken=bool(op&8)==conditions[pc]
                if not taken:t=None
                elif op not in (0xc4,0xcc):fall=False
            for dst in ([n] if fall else [])+([t] if t is not None else []):
                pred[dst].add(pc)
                todo.append(dst)
        return seen,pred
    allpc,pred=walk(vectors.values())
    assert pred[0x4265]=={0x415d} and pred[0x4754]=={0x404b} and 0x4261 not in allpc
    assert not walk([0x4013])[0].intersection(sites)
    assert not walk(vectors.values(),cut=0x404b)[0].intersection(sites)
    assert not walk(vectors.values(),cut=0x4159)[0].intersection(sites)
    assert set(sites)<=allpc
    # Every relevant BIT is downstream of its setter/resetter. For RES 3
    # the sole caller calls a straight-line RES/RET routine.
    options={0:[],3:[]}
    bypass={bit:walk(vectors.values(),cut=pc)[0] for bit,pc in [(0,0x4159),(3,0x404b)]}
    for pc in sorted(allpc):
        op,n,t,fall,k=inst(pc)
        if op==0xcd and t in (0x474f,0x5d0e):
            bit=3 if t==0x474f else 0
        elif pc in (0x4288,0x42b1):bit=0
        else:continue
        if inst(n)[0]==0xf5:continue # PUSH AF and later POP AF. Leave unconstrained.
        assert pred[n]=={pc}
        if pc in bypass[bit]:continue
        options[bit].append(n)
    results={}
    for value in (0,1,8,9):
        z={pc:not(value&(1<<bit)) for bit in options for pc in options[bit]}
        seen,_=walk(vectors.values(),z)
        results[value]=seen
    return allpc,options,results
