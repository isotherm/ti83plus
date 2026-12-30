"""Audit packed TI token records directly in RAM, across eviction."""
from emu import home,launch,prepare,run,third
prepare('PlusSix')

def audit(name,keys):
    s,e,_=run(name,home+keys,'history')
    rows=[bytes.fromhex(r[1]) for r in e if r[0]=='history']
    return s,rows

def pairs(raw):
    def word(i): return int.from_bytes(raw[i:i+2],'little')
    assert raw[:4]==b'P6J\x03'
    end,head,tail,wrap=map(word,(21,23,25,27))
    assert 29<=end<=len(raw)
    base=29+raw[20]
    while base<end and raw[base]&128:
        base+=12+raw[base+2]
    assert max(head,tail,wrap)<=end-base
    if wrap: assert head<=tail<wrap
    else: assert tail<=head
    out=[]
    for _ in range(raw[4]):
        if not head:
            assert wrap
            head,wrap=wrap,0
        start=end-head
        size=3+raw[start+1]+raw[start+2]+9*(raw[start]>=65)
        assert size<=head and raw[start+1]
        out.append(raw[start:start+size])
        head-=size
    assert head==tail and not wrap
    return out

s,r=audit('packed',third+'28 2d 9')
assert len(r[0])==29
assert pairs(r[-4])==[bytes.fromhex('02 03 03 318333 318333')]
assert pairs(r[-1])==[bytes.fromhex('01 02 03 580d 58f032')]+pairs(r[-4])
s,r=audit('eviction','22 9 1a 9 12 9 '+'9 '*97+'36 11 1d 14 14 15 9 0')
assert r[-1][4]==99 and len(r[-1])<600
assert s[-1].text.rstrip(b' \xe0').endswith(b'2')
s,r=audit('missing','22 9 36 11 1d 1a 15 9 0')
assert b'Unevaluated' in s[-1].text
s,r=audit('long-recall','21 '*55+'22 a 12 9 4 9 0 0 0 0 0 0 9 0')
assert r[-1][4]==2 and s[-1].text.rstrip(b' \xe0').endswith(b'4')
print('Packed records, age 99, eviction, missing index and >40-byte recall passed')
# Cross the physical seam twice. Check every retained age rather
# than relying on one recent answer or repeated identical values.
keys=['22','1a','12','23','1b','13','24','1c','14']
seq=''.join(k+' 9 ' for k in keys)*26
s,r=audit('ring',seq)
sizes=set()
wraps=0
for i,raw in enumerate(r[3::2],1):
    got=pairs(raw)
    assert [rec[3] for rec in got]==[49+(i-j-1)%9 for j in range(min(i,99))],i
    if i>110: sizes.add(len(raw))
    if raw[27:29]!=bytes(2): wraps+=1
assert len(sizes)==1 and wraps>99
print('Two full revolutions, all ages, stable allocation',sizes)

# Grow after crossing the seam, including a larger-than-block input.
s,r=audit('mixed-ring','22 9 '+'9 '*104+'21 '*58+'12 9 36 11 1d 1a 15 9 0')
got=pairs(r[-1])
assert len(got)==99 and got[1][1]==59 and got[2][3]==49
assert s[-1].text.rstrip(b' \xe0').endswith(b'1')
# Reach the payload cap with fewer than 99 records.
s,r=audit('byte-limit','21 '*112+'22 9 '+'9 '*78)
got=pairs(r[-1])
assert 60<len(got)<79 and all(x[1]==113 for x in got)
assert len(r[-1])<=8192
s,r=audit('upgrade',third+'legacy '+launch+'23 9 '+home+'f 36 11 1d 22 15 9 0')
assert any(x[:4]==b'P6J\x02' for x in r)
assert pairs(r[-1])[1]==bytes.fromhex('02 03 03 318333 318333')
assert s[-1].text.replace(b' ',b'').rstrip(b'\xe0').endswith(b'1-3')
print('Variable-width wrap, payload cap and v2 migration passed')
