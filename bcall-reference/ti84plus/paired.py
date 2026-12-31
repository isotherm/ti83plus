"""Additional paired tests for changes beyond the original assertions."""
def examples(model):
    newer=model=='4'
    def case(k,ram,memory,af=0x3411,bc=3,de=0xa100,regs=None):
        pairs=[(a+i,b) for a,data in ram.items() for i,b in enumerate(data)]
        fields=[int(k,16),af,bc,de,0xa000,0,0x89f0,len(pairs),*(v for pair in pairs for v in pair)]
        return (' '.join(format(x,'x') for x in fields),k,'paired',regs,memory,None,None,None,{})
    def word(n):return n.to_bytes(2,'little')
    for k in ['4345','4348']:
        for n in [-1,0,1]:
            old=0xa100+n
            yield case(k,{0x9d1e:word(old)},{0x9d1e:word(old-3 if newer and n>0 else old)})
    for v in [7,8,12,15,16]:
        yield case('4F72',{0x9bd4:b'XY'+bytes([v,71])},{0x9bd4:b'XY'+bytes([v,v if newer else 71])})
        move=8<=v<=12
        gone=12<v<=15
        result=(255,255) if gone else (v+3,v) if move else (v,v)
        yield case('4F75',{0x9bd4:b'XY'+bytes([v,v])},{0x9bd4:b'XY'+bytes(result if newer else (v,v))},af=15<<8)
