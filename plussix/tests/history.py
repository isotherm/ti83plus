"""Audit packed TI token records directly in RAM, across eviction."""
from emu import home,prepare,run,third
prepare('PlusSix')

def audit(name,keys):
    s,e,_=run(name,home+keys,'history')
    rows=[bytes.fromhex(r[1]) for r in e if r[0]=='history']
    return s,rows

s,r=audit('packed',third+'28 2d 9')
assert len(r[0])==63
assert r[-4][63:]==bytes.fromhex('02 03 03 318333 318333')
assert r[-1][63:71]==bytes.fromhex('01 02 03 580d 58f032')
s,r=audit('eviction','22 9 1a 9 12 9 '+'9 '*97+'36 11 1d 14 14 15 9 0')
assert r[-1][4]==99 and len(r[-1])<600
assert s[-1].text.rstrip().endswith(b'2 \xe0')
s,r=audit('missing','22 9 36 11 1d 1a 15 9 0')
assert b'Unevaluated' in s[-1].text
s,r=audit('long-recall','21 '*55+'22 a 12 9 4 9 0 0 0 0 0 0 9 0')
assert r[-1][4]==2 and s[-1].text.rstrip().endswith(b'4 \xe0')
print('Packed records, age 99, eviction, missing index and >40-byte recall passed')
