"""Focused assertions from keyboard-driven native CALL entry states."""
from pathlib import Path

def from_session(test,word):
    rows={}
    for line in Path('.cache/native.log').read_text().splitlines():
        row=line.split()
        rows.setdefault(int(row[2],16),row)
    def replay(k,offset,note,source=None,**kw):
        row=rows[offset]
        x=Path('.cache/entry-'+(source or k)+'.ram').read_bytes()
        assert len(x)==32768
        x=x[16384:]+x[:16384]
        regs=dict(zip(['af','bc','de','hl','ix','iy'],[int(v,16) for v in row[6:12]],strict=True))
        test(k,'From '+row[0]+' session registers and RAM. '+note,home='closed',regs=regs,
             ram={0x8000:x[:0x1d8a],0x9d8d:x[0x1d8d:0x7eb0]},**kw)
    replay('4FBD',0xca97,'Closed the Xmin field containing −10, removed @ and reclaimed the edit gap. Preserved Xmin at −10',
           memory={0x89f1:b'\0',0x9820:word(0x9e03)*3,0x8f50:bytes.fromhex('808110000000000000'),0x8478:b'\3@'})
    replay('474A',0xc4f5,'Rendered Xmin= and −10 at row 1, positioned cursor on sign',
           memory={0x8518:b' Xmin=\x1a10',0x844b:b'\1\6'})
    replay('49C3',0x1af50,'Opened Y1, saved VAT address and initialized empty gap between $9DCD and $FCB5',
           memory={0x96f4:word(0x9dcd)*2+word(0xfcb5)*2,0x9706:word(0xfd73),0x89f1:b'$'})
    for k,offset in [('496C',0x18844),('49C6',0x1af7a)]:
        replay(k,offset,'Closed Y1 and committed two tokens X², released edit gap and reset editOpen',
               memory={0x9dcb:word(2)+b'X\r',0x9820:word(0x9e03)*3,0x89f1:b'\0'})
    replay('49C9',0x1af81,'Selected nonempty Y1. VAT byte changed $03 → $23 and marker $7F appeared after Y1',
           memory={0xfd73:b'#',0x8519:b'Y\x81\x7fX'})
    replay('49F9',0x1b7e7,'Mode descriptor at IX=$78F4. Drew Normal in row zero and advanced six columns',
           memory={0x8508:b'Normal',0x844b:b'\0\6'},expect=dict(ix=0x78f4,bc=0x1e00))
    for k in ['4A44','4A47']:
        replay(k,0x1d128,'Used FindAlphaUp input for both directions. Both returned carry, DE=$FCF1 and HL preserved',
               source='4A44',memory={0x84e3:word(0xfcf9)},expect=dict(de=0xfcf1,hl=0x55aa),flags=(1,1))
