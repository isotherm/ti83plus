"""Sweep every BB suffix through the real OS token decoder in TilEm."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'tests'))
from emu import prepare,run,launch
prepare('PlusSix')
_,rows,_=run('tokens',launch+'0 0','tokens')
def table(tag):
    return {int(s[1],16):tuple(int(x,16) for x in s[2:]) for s in rows if s[0]==tag}
hooks=table('token')
strings=table('string')
assert len(hooks)==len(strings)==256
for suffix,(bc,de,hl) in hooks.items():
    assert (de if suffix<=0xce else bc)==0x3aa+2*min(suffix,0xf6),(suffix,bc,de)
    if suffix>0xce: assert de==12
print('Question mark glyphs:',[hex(i) for i,s in strings.items() if s==(63,1)])

def glyphs(events):
    return {int(s[1],16):bytes.fromhex(s[2]) if len(s)>2 else b''
            for s in events if s[0]=='glyphs'}
stock=glyphs(rows)
suffixes=bytes.fromhex('5c 5d 5e 5f 60 61 62 63 6d 7e aa ef bb')
names=b'expand( factor( solve( divide( value( define( F( d( \x08( defInt( limit( taylor( partial('.split(b' ')
assert len(names)==len(suffixes) and all(stock[i]==b'?' for i in suffixes)
for mode in ('Home','Classic'):
    _,events,_=run('tokens'+mode,launch+'0 0','tokens'+mode)
    actual=glyphs(events)
    expected=stock.copy()
    if mode=='Home': expected.update(zip(suffixes,names))
    assert actual==expected,[(hex(i),expected[i],actual.get(i)) for i in expected if expected[i]!=actual.get(i)]
print('All 256 BB spellings checked in CAS Home and Classic')
