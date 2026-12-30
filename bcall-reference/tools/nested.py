"""Recover direct CALL/RET pairs inside the per-selector outcome tests."""
from collections import Counter,defaultdict
from functools import lru_cache

def collect(log,targets,rom,pos,transitions,sites,ram):
    accesses=defaultdict(dict)
    frames=defaultdict(dict)
    counts=Counter()
    @lru_cache(None)
    def decode(addr):
        if int(addr[:2],16)>=32:return None,None,None
        at=pos(addr)
        op=rom[at]
        pc=int(addr[3:],16)
        if (op==0xcd or op&199==196) and pc<0x7ffd and pc not in (0x3ffd,0x3ffe,0x3fff):
            dest=int.from_bytes(rom[at+1:at+3],'little')
            return 'call',dest,addr[:3]+f'{pc+3:04X}'
        if op==201 or op&199==192:return 'ret',None,None
        return None,None,None
    names=['AF','BC','DE','HL','IX','IY']
    for line in log.open():
        if line.startswith('@'):
            root=line[1:5]
            counts[root]+=1
            local_sites=sites[root]
            events=accesses[root]
            prev=None
            stack=[]
            continue
        pc=line[:7]
        if pc in local_sites and len(line)>43:
            for token in line[43:].split():
                if token[0] in 'RW' and token[1:] in ram and token not in events:
                    events[token]=dict(site=pc,case=counts[root])
        if not prev and pc not in targets: raise AssertionError((root,pc))
        if prev and (stack or pc in targets):
            sp=int(line[38:42],16)
            op,dest,back=decode(prev)
            while stack and stack[-1][0]<sp:
                old,entry,site,cont,regs=stack.pop()
                if op!='ret' or pc!=cont or sp!=old+2 or prevsp!=old:continue
                key=root,site
                if key not in frames[entry]:
                    frames[entry][key]=dict(root=root,case=counts[root],site=site,ret=prev,back=pc,
                        before=dict(zip(names,regs)),after=dict(zip(names,line[8:37].split())),count=0)
                frames[entry][key]['count']+=1
            if pc in targets:
                transitions.add((prev,pc))
                if op=='call' and int(pc[3:],16)==dest and prevsp==sp+2:
                    stack.append((sp,pc,prev,back,line[8:37].split()))
        prev=pc
        prevsp=int(line[38:42],16)
    return {addr:list(f.values()) for addr,f in frames.items()},accesses
