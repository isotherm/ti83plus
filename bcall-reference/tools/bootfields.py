"""Boot bank data formats. All reads use the unmodified emulator image or RAM."""
from pathlib import Path

def bootfields(test,op,real,word):
    rom=Path('.cache/ti83plus.rom').read_bytes()
    for page,addr,n in [(3,0x4000,3),(5,0x5151,17),(1,0x7ff0,16)]:
        offset=page*16384+addr-0x4000
        data=rom[offset:offset+n]
        regs=dict(af=page<<8,hl=addr,bc=n,de=0xa100)
        test('8051','A selects flash page. Returned byte at HL in A and first byte of OP1, preserved HL, DE and BC',
             regs=regs,expect=dict(a=data[0],hl=addr,de=0xa100,bc=n),memory={op(1):data[:1]})
        test('8054','Compared BC bytes from A:HL with physical image, guarded both destination edges, checked pointer advances',
             regs=regs,ram={0xa0ff:b'X'*(n+2)},memory={0xa0ff:b'X'+data+b'X'},expect=dict(bc=0,hl=addr+n,de=0xa100+n))
    for desc,size in [('50',0),('5c',12),('5d34',52),('5e1234',4660),('5f12345678',0x1250)]:
        hdr=bytes.fromhex(desc)
        test('805A',f'Descriptor {desc.upper()} at HL → BC=${size:04X}, E=$50, HL advances {len(hdr)}',
             regs=dict(af=0x100),ram={0xa000:hdr},expect=dict(bc=size,hl=0xa000+len(hdr),de=(0xa150 if len(hdr)==1 else (size&0xff00)|80)))
    fields=bytes.fromhex('12210112320304ff')
    for tag,i,n in [(0x1220,0,1),(0x1230,3,2),(0x1240,7,None)]:
        for k in ['8030','80B4','805D','8075','80AB']:
            hdr=bytes.fromhex('100d07') if k in ('8075','80AB') else b'\x10\x07' if k=='805D' else b''
            if n is None and k in ('8075','80AB'): continue
            target=0xa000+len(hdr)+i
            expect=dict(hl=target,de=tag)
            if n and k=='8030': expect.update(hl=target+2,bc=n)
            test(k,f'Search for ${tag:04X} '+('reached $FF with Z clear' if not n else
                 f'→ Z set, HL at payload, BC={n}' if k=='8030' else '→ Z set, HL at field header'),
                 regs=dict(af=0x300,de=tag),ram={0xa000:hdr+fields},expect=expect,flags=(64,64 if n else 0))
    for k in ['8027','802D','8057','8066','8069','807E','809C']:
        expect=dict(a=255,hl=0x4000)
        if k=='802D': expect.update(de=65535)
        if k=='8069': expect.update(ix=0,hl=0xa000)
        if k=='807E': expect.update(a=1,hl=0x6001,de=0xa10)
        if k=='809C': expect.update(hl=0xa000)
        test(k,'Debugger image, no active certificate marker. OP1 byte 0=$FF, Z clear, '+
             ', '.join(f'{r.upper()}=${v:X}' for r,v in expect.items()),
             regs=dict(af=0x100,ix=0xa300),expect=expect,flags=(64,0),memory={op(1):b'\xff'})
    for k in ['806C','806F']:
        for offset in [7,7*65,7*66]:
            start=31*16384+0x2d7a+offset
            glyph=bytes((v*2)&255 for v in rom[start:start+7])
            test(k,'HL byte offset from 1F:6D7A, wrote width 6, seven rows shifted left and zero terminator',
                 regs=dict(hl=offset),memory={0x845a:b'\6'+glyph+b'\0'},expect=dict(hl=0x845a,de=0x8462))
    test('808A','Reset cursor and printed the boot version to column 14',display=b'',ram={0x844b:b'\3\4'},
         memory={0x844b:b'\0\x0e'},expect=dict(hl=0x4014))
    def big(n):return n.to_bytes(4,'big')
    for x,y in [(0,1),(1,2),(0x12345678,1000),(0xffffffff,65535),(0x87654321,0x8001),(1234,0)]:
        q,r=divmod(x,y) if y else (x,987)
        test('80B1','Unsigned big-endian OP1 ÷ DE → quotient OP1 and remainder OP2, checked with divmod' if y else
             'DE=0 returns Z without changing OP1 or OP2',regs=dict(de=y),ram={op(1):big(x),op(2):big(987)},
             memory={op(1):big(q),op(2):big(r)},expect=dict(de=y),flags=None if y else (64,64))
    for d,i in [(0x1230,3),(0x1240,7)]:
        test('8078','Starting at the first field, skipped its payload and '+('found the second header' if i==3 else 'stopped at $FF'),
             regs=dict(de=d),ram={0xa000:fields},expect=dict(hl=0xa000+i,de=d),flags=(64,64 if i==3 else 0))
