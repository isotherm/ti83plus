"""Read-only app and archive checks for the debugger image and prompt state."""
from pathlib import Path

def archive83(test,op,real,word):
    group=b'\x17ABC'+bytes(7)
    def t(k,note,ram=None,regs=None,**kw):
        test(k,note,home='closed',ram={op(1):group,**(ram or {})},regs=dict(dict(af=256,bc=0,hl=0x4000),**(regs or {})),**kw)
    for k in ['4C48','4C4B','4C4E']:
        t(k,'No installed app. Exhausted scan at page 7, returned carry'+('' if k=='4C4E' else ', saved OP1 name in OP3'),
          memory={0x82a3:b'\7',**({op(3):group[:9]} if k!='4C4E' else {})},flags=(1,1))
    t('4DCB','Page 1 with no matching app, returned carry. Entire Flash image unchanged',flags=(1,1),expect=dict(a=1))
    t('500E','Group ABC absent, returned carry with D=$17',flags=(1,1),expect=dict(de=0x1703))
    t('5011','On this app-free image the table maps pages 8…21 to themselves. Verified lower guard',
      ram={0x8237:b'X'*15},memory={0x8237:b'X'+bytes(range(8,22))},expect=dict(de=0x8237))
    t('5014','Invalidated both cache bits, recomputed 163840 bytes and set bits 6 and 7. Verified 32-bit big-endian value',
      ram={0x8a14:b'\0'},memory={0x8a14:b'\xc0',0x839f:(163840).to_bytes(4,'big')},expect=dict(de=0x839e))
    t('5014','Both caches valid. Added $01020304 and $030201FF with carry across the low byte',
      ram={0x8a14:b'\xc0',0x9c96:bytes.fromhex('01020304030201ff')},memory={0x839f:bytes.fromhex('04040503')})
    t('5095','No $FE marker at sector starts. Returned A=8, the first erased sector, preserving OP1[0]',
      expect=dict(a=8,hl=0x4000,bc=0),memory={op(1):b'\x17'})
    t('509B','Page 21 erased, missing $8080 tag gave C=0, preserved AF and HL',
      regs=dict(af=0x1500,bc=0x1256),expect=dict(bc=0x1200,af=0x1500,hl=0x4000))
    t('50B0','App-free image. Upper boundary A=B=21 returned with carry',expect=dict(a=21,b=21),flags=(1,1))
    t('50C8','Missing group ABC. Staged eight name bytes and displayed Done even with no variables restored',
      memory={0x85e7:group[:8],0x8524:b'Done'})
    for bits in [1,2,3]:
        t('508F','Cleared split bits 0 and 1, requested redraw',ram={0x8a04:bytes([bits]),0x89f3:b'\0'},
          memory={0x8a04:b'\0',0x89f3:b'\1'})
    t('50A4','Key $0C in prompt state returned Z, cleared $8A04 bit 5',
      regs=dict(af=0xc00),ram={0x8a01:b'\1',0x8a04:b' '},flags=(64,64),memory={0x8a04:b'\0'})
    for k in ['4A6B','4A6E']:
        t(k,'Opened Rcl prompt on bottom row with cursor at column 4',regs=dict(af=0xc00),
          memory={0x8578:b'Rcl ',0x844b:b'\7\4'})
    for k in ['4A71','4A74']:
        t(k,'Searched for RegEQ, OP1 becomes 03 62 01, carry when absent',memory={op(1):b'\3b\1'},flags=(1,1))
    t('4A77','Drew Name= on row 1 and positioned cursor in column 5',memory={0x8518:b'Name=',0x844b:b'\1\5'})
    for a in (1,12,21):
        t('4A7D','Keys 1, 12 and 21 returned in both A and B without taking the $3E branch',regs=dict(af=a<<8),expect=dict(a=a,b=a))
    for k in ['4A1A','4F4B']:
        for e in [0,5]:
            t(k,'Idle link lines, returned A=3 with NZ. Comparison byte at $867D is '+('A+E' if k=='4F4B' else 'A'),
              regs=dict(de=e),expect=dict(a=3,bc=15,hl=0x867d),memory={0x867d:bytes([1+(e if k=='4F4B' else 0)])},flags=(64,0))
    t('4F3C','Port $14 received zero, AF and other main pairs preserved',
      expect=dict(af=256,bc=0,de=0xa100,hl=0x4000))
    for a in [0,1,2,3,4]:
        t('4816','Trace code zero exits with Z. Cleared $89F2 bit 3 and preserved the other low bits',
          ram={0x8d17:b'\0',0x89f2:bytes([a+8])},memory={0x89f2:bytes([a])},flags=(64,64))
    for c,base in [(1,0x4000),(2,0x46ba),(3,0x6edd)]:
        rom=Path('.cache/ti83plus.rom').read_bytes()
        for a in ((0x93,0x94) if c==2 else (1,2)):
            at=23*16384+base+2*a
            target=int.from_bytes(rom[at:at+2],'little')
            assert 0x4000<=target<0x8000
            test('50D7',f'C={c}, A={a}. Called handler through table at 18:{base:04X}, pushed return $6E99',
                 regs=dict(bc=c,af=a<<8),expect=dict(hl=target),until=(24,target,0xfef8))
