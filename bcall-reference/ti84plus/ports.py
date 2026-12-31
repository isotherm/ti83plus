"""Explicit adaptations for internal addresses, hardware and revised data layouts."""
from image import cache,P
from pathlib import Path

rom=(cache/'os.bin').read_bytes()
def at(page,addr,n):
    x=page*P+addr%P
    return rom[x:x+n]
def word(x):return x.to_bytes(2,'little')

def adapt(case):
    line,k,note,regs,memory,flags,screen,wire,rec=case
    fields=[int(x,16) for x in line.split()]
    regs=dict(regs or {})
    memory=dict(memory or {})
    def patch(a,data):
        i=8+2*fields[7]
        fields[i:i]=[x for j,b in enumerate(data) for x in (a+j,b)]
        fields[7]+=len(data)
    def stop(page,pc,sp=None):
        assert rec['stop'] and not rec['key']
        fields[-3:]=[page,pc,rec['stop'][2] if sp is None else sp]
    if k in ('44F2','44F8'):
        patch(0xa120,word(0x269))
    elif k in ('4AA4','4AA7'):
        if k=='4AA7':
            patch(0x9ccd,b'R')
            del memory[0xafff]
            memory[0xaffe]=word(5)+b'R'
            memory[0x9828]=word(0xaffd)
        else:
            patch(0x9828,word(0xfcee));patch(0xfcef,word(1)+b'R')
            memory[0x9ccd]=bytes(1) # The Y1 lookup refreshes B before $5B4B.
    elif k=='4A65':
        patch(0x858d,word((0x5b49+regs['hl'])%65536))
    elif k in ('4EFA','4EFD','4F00','4F03'):
        regs['bc']|=0x800 if k=='4F03' else 0x1200
    elif k in ('401B','401E'):stop(0,0x539)
    elif k in ('4027','402A'):stop(0,0x786)
    elif k=='4048':stop(0,0x4f9)
    elif k=='404E':
        stop(0,0xbe1)
        data=bytearray(memory[0x8000]);data[0xa2f]=0x40;memory[0x8000]=bytes(data)
    elif k=='5008':stop(0,0xa51)
    elif k in ('4A11','4C75','4C78') and rec['stop']:stop(60,0x4e76)
    elif k=='4AFE' and rec['stop']:stop(56,0x5ffd)
    elif k=='50C2' and rec['stop']:stop(7,0x5b08,0xfef6)
    elif k in ('4984','4987','498A','498D') and rec['stop']:stop(6,0x547d)
    elif k=='4789':memory[0x858d]=at(3,0x5632,12)+bytes([3])
    elif k=='49F6':memory[0x979f]=word(0x681c)+bytes([2])
    elif k in ('4CA5','4CDB'):
        memory[0x843e]=bytes([59]);memory[0x9870]=word(0x6036 if k=='4CA5' else 0x6850)
    elif k=='4E1F':memory[0x818b]=word(0x2b5a)+memory[0x818b][2:]
    elif k=='4597':
        old=regs['hl'];regs['hl']+=0x2d2
        baseline=Path('.cache/ti83plus.rom').read_bytes()
        n=baseline[old]+1
        assert baseline[old:old+n]==at(1,regs['hl'],n)
    elif k in ('5062','5065'):regs['hl']-=0x495
    elif k in ('4A89','4A8C') and 'hl' in regs:regs['hl']=0x43d9
    elif k=='5098':memory[0x9867]=at(fields[1]>>8,0x4000,1)
    elif k=='5014' and 'de' in regs:memory[0x839f]=(34*16384).to_bytes(4,'big')
    elif k=='4FC3':
        stop(3,0x5581)
        memory[0x858d]=at(3,0x5632,7)
    elif k in ('4FDB','4FDE') and rec['stop']:
        if k=='4FDB':
            # Keep a real variable at the supplied VAT address so the OS can resolve its data pointer.
            patch(0xfd38,bytes.fromhex('009db7000000'))
            memory[0x83f7]=word(9)
        stop(7,0x614e if k=='4FDB' else 0x61f6)
    elif k=='4F21':
        patch(0x8a15,bytes([32]))
        if rec['stop'][0]==28:stop(60,0x6240)
        else:stop(0,0x073f,0xfefa)
    elif k=='50CB':
        stop(61,0x6e36,0xfefa)
        regs={'a':0x34}
        memory={0x843b:b'X',0x86dd:b'X'}
    elif k in ('4B9A','4B9D','50DA'):
        if k=='4B9A':page,addr=58,0x5d2f+2*((fields[3]&255)-0x22)
        elif k=='4B9D':page,addr=58,0x5efa+(fields[1]>>8)
        else:page,addr=56,0x4fdb+2*(fields[1]>>8)
        target=int.from_bytes(at(page,addr,2),'little')
        assert 0x4000<=target<0x8000
        regs['hl']=target
        stop(page,target)
    elif k=='4A20':
        memory[0x8a3a]=bytes.fromhex('0e8000000000000000')*53
    elif k in ('49E4','482B'):
        memory[0x8595]=word(0x27f2)
    elif k=='4C36':
        memory[0x858d]=at(59,0x7752,8)+word(0x27f2)+at(59,0x775c,2)+bytes([59])
    elif k=='4C54':
        memory[0x858d]=at(59,0x7720,len(memory[0x858d]))
    elif k=='50B0':regs.update(a=41,b=41)
    elif k=='4C6F':regs.update(a=2,b=53)
    elif k=='45D3':memory[0x85de]=b'F'
    elif k=='501D':
        page=fields[2]>>8; addr=fields[4]
        if page!=1:return
        regs['bc']=256+at(page,addr,1)[0]
    else:return
    return ' '.join(format(x,'x')for x in fields),k,note,regs,memory,flags,screen,wire,rec
