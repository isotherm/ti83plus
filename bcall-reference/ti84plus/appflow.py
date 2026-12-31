"""Conservative Z80 branch walk from observed Flash PCs, with TI inline operands."""
from collections import deque
def decode(b,i):
    # Return the end offset and any direct target. Keep offsets relative to $4000.
    start=i
    while i<len(b) and b[i] in (0xdd,0xfd):i+=1
    if i>=len(b):return len(b),None,False,None
    op=b[i];x=op>>6;y=(op>>3)&7;z=op&7
    word=int.from_bytes(b[i+1:i+3],'little')
    idx=i!=start
    target=selector=None
    fall=True
    n=1
    if op==0xef or op==0xcd and word==0x50:
        n=3 if op==0xef else 5
        selector=int.from_bytes(b[i+n-2:i+n],'little')
        fall=n==3 and selector not in (0x401e,0x402a,0x5008)
    elif op==0xcb:n=3 if idx else 2
    elif op==0xed:
        n=4 if i+1<len(b) and b[i+1]&0xc7==0x43 else 2
        fall=i+1<len(b) and b[i+1]&0xc7!=0x45
    elif x==0:
        if z==0 and y>=2:
            n=2;target=i+2+int.from_bytes(b[i+1:i+2],'little',signed=True);fall=op!=0x18
        elif z==1 and y%2==0 or z==2 and y>=4:n=3
        elif z==6:n=2
        if idx and y==6 and z in (4,5,6):n+=1
    elif x in (1,2):
        if idx and op!=0x76 and (z==6 or x==1 and y==6):n=2
    elif z in (2,4) or op in (0xc3,0xcd):
        n=3;target=word-0x4000;fall=op!=0xc3
    elif z==6 or op in (0xd3,0xdb):n=2
    elif op in (0xc9,0xe9):fall=False
    return i+n,target,fall,selector

def walk(pages,seeds):
    # All directly observed instructions are roots. Reject inferred instructions
    # that straddle an observed boundary. Never assume JP (HL) falls through.
    pred=dict.fromkeys(seeds)
    work=deque(sorted(pred))
    inside={}
    while work:
        p,i=cur=work.popleft()
        b=pages[p]
        end,t,fall,k=decode(b,i)
        if end>len(b) or any((p,j) in seeds for j in range(i+1,end)):continue
        for j in range(i+1,end):
            inside.setdefault((p,j),cur)
        dest=[]
        if fall:dest.append((p,end))
        if t is not None:dest.append((p,t))
        if k is not None and 0x80<=k<0x4000 and k+3<=16384:
            header=pages[0]
            dest.append((header[k+2],int.from_bytes(header[k:k+2],'little')-16384))
        for q,j in dest:
            if q in pages and 0<=j<16384 and (q,j) not in pred:
                pred[q,j]=cur
                work.append((q,j))
    return pred,inside

def local_evidence(b,i,k):
    """Recognize structures independently of a branch path. Keep ambiguity visible."""
    if k=='434E' and b[i-10:i+5]==bytes.fromhex('be4ec84ed24edc4ee54eef4e434833'):
        return 'data','Word $4EEF ends a pointer table. CH3 starts the following text.'
    if k=='50EF' and b[i-4:i+9]==b'Lab\0\xef\xefPortal\0':
        return 'data','The apparent selector consumes the P of Portal in a list of titles.'
    if k=='435D' and b[i-8:i]==b'\xff'*8 and b[i+3:i+11]==b'\xff'*8:
        return 'data','Isolated between runs of at least eight erased bytes.'
    if k=='474A' and b[i-1:i+3]==bytes.fromhex('efef4a47'):
        return 'overlap','The inline operand of ConvOP1 ($4AEF) starts with $EF. The next byte after that call is LD B,A.'
    if b[i-1:i+1] in (b'\x10\xef',b'\x18\xef') and k in ('802A','4FC3','52ED'):
        return 'overlap','The $EF fits the preceding relative branch as a displacement of −17.'
    if b[i:i+3]==b'\xcd\x50\0':
        ptr=(i+16384).to_bytes(2,'little')
        # A table can skip a stub, as EasyData does for $4855.
        for j in range(max(i-128,0),i-1):
            if b[j:j+2]==ptr and any(0<=i+n*5<16384 and b[i+n*5:i+n*5+3]==b'\xcd\x50\0' and b[j+2*n:j+2*n+2]==(16384+i+n*5).to_bytes(2,'little') for n in [-1,1]):
                return 'table',f'Pointer at ${j+16384:04X} and an adjacent pointer address consecutive B_JUMP stubs.'
        if b[i-5:i-2]==b'\xcd\x50\0' and b[i+5:i+8]==b'\xcd\x50\0':
            return 'stub','Between two other B_JUMP instructions spaced five bytes apart. Entry through a pointer is unconfirmed.'
    return None,None

def test_decode():
    for raw,n in [('fdcb1796',4),('dd360007',4),('ed538481',4),('efef4a',3),('cd5000c04c',5),('edb0',2),('dd7e02',3),('dd213412',4)]:
        assert decode(bytes.fromhex(raw),0)[0]==n
    assert decode(b'\x10\xef',0)[1]==-15
    assert decode(b'\xcd\x50\x00\xc0\x4c',0)[2:]==(False,0x4cc0)
    assert decode(b'\xfd\xe9',0)[2] is False

def first_edge(pages,chain):
    """Explain the first inferred edge following a PC seen in the emulator."""
    (p,i),(q,j)=[(int(t.split(':')[0]),int(t.split(':')[1],16)-16384) for t in chain[:2]]
    b=pages[p]
    end,target,fall,k=decode(b,i)
    op=b[i]
    branch=p==q and j==target
    flags=['NZ','Z','NC','C','PO','PE','P','M']
    if op in (0x20,0x28,0x30,0x38) or op&0xc7 in (0xc0,0xc2,0xc4):
        cond=(op>>3)&(3 if op<0x40 else 7)
        form='JR' if op<0x40 else {0:'RET',2:'JP',4:'CALL'}[op&7]
        if form=='CALL' and not branch:return 'Resume after CALL '+flags[cond]
        return ('Take ' if branch else 'Fall through ')+form+' '+flags[cond]
    if op==0x10:return 'Take DJNZ' if branch else 'Fall through DJNZ'
    if k is not None:
        return f'Resume after ${k:04X}' if p==q and j==end else f'Follow app vector ${k:04X}'
    if op==0xcd:return 'Enter CALL target' if branch else 'Resume after CALL'
    if op in (0x18,0xc3):return 'Follow unconditional jump'
    return 'Continue'
