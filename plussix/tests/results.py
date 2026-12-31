"""Check live history bytes, LCD geometry, recall and re-entry on the 83+."""
from emu import home,prepare,run
prepare('PlusSix')
def case(name,keys):
    s,e,_=run('result-'+name,home+keys,'history')
    rows=[bytes.fromhex(x[1]) for x in e if x[0]=='history']
    assert s[-1].enabled and s[-1].active and s[-1].stacks[0]==s[-1].stacks[1]
    def newest(raw):
        if not raw[4]: return None
        start=int.from_bytes(raw[21:23],'little')-int.from_bytes(raw[23:25],'little')
        return raw[start:start+3+raw[start+1]+raw[start+2]]
    return s[7:],list(map(newest,rows[1:]))
solve='2f 3 12 28 2d b 14 15 9 '
unsupported='2f 3 1a 28 e 24 15 9 '
s,r=case('solve',solve+'0 4 9 9 0')
want=bytes.fromhex('07 07 06 bb5e580d713911 586a332bb033')
assert r[-1]==r[-5]==want,r[-1]
assert any(s[8].lcd[40*12:49*12]) and any(s[8].lcd[49*12:56*12])
assert s[-3].text[112:].startswith(b'solve(X\x12-9)'),s[-3].text
s,r=case('answer',solve+'36 11 9 0')
assert r[-1]==bytes.fromhex('07 01 06 72 586a332bb033'),r[-1]
s,r=case('roots','2f 3 12 28 2d b 1a 15 9 4 3 9 0')
assert r[-1].endswith(bytes.fromhex('586abc32112bb0bc3211')),r[-1]
assert b'X=' in s[-1].text[112:],s[-1].text
s,r=case('message',unsupported+'0 4 9 0')
assert r[-1]==bytes.fromhex('04 06 00 bb5d58f03711'),r[-1]
assert any(s[8].lcd[40*12:49*12]) and any(s[8].lcd[49*12:56*12])
assert b'factor(' in s[-1].text[112:]
s,r=case('last-good','28 2d 9 '+unsupported+'36 11 a 22 9 0')
assert r[-1].endswith(bytes.fromhex('58f0327031')),r[-1]
print('Solution tokens, input and result recall, and read-only notices passed')
