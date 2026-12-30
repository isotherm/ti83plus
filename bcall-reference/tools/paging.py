"""Mapped ROM reads, hook descriptors, flag decisions and LCD clipping."""
from pathlib import Path


def paging(test,word):
    rom=Path('.cache/ti83plus.rom').read_bytes()
    for page,pc in [(1,0x4100),(2,0x7fff),(0x1a,0x7ff8)]:
        start=page*16384+pc-16384
        a=rom[start]
        test('4F54',f'Page ${page:02X} at HL=${pc:04X} → B=${a:02X}, C holds previously mapped page',
             regs={'hl':pc,'af':page<<8},expect={'hl':pc,'b':a})
        test('501D',f'B=${page:02X}, HL=${pc:04X} → C=${a:02X}, AF preserved',
             regs={'hl':pc,'bc':page<<8},expect={'hl':pc,'bc':page<<8|a,'af':0x3411})
        test('501A',f'Little-endian DE from ${page:02X}:${pc:04X}, B:HL advanced to high byte',
             regs={'hl':pc,'bc':page<<8},expect={'hl':0x4000 if pc==0x7fff else pc+1,
             'de':int.from_bytes(rom[start:start+2],'little'),'b':page+(pc==0x7fff)})
        test('5020','B and DE become the source page and pointer at $9835, count cleared, AF preserved',
             regs={'bc':page<<8,'de':pc},ram={0x9834:b'XXXX'},
             memory={0x9834:bytes([0,page])+word(pc)},expect={'af':0x3411})
        test('5023',f'Refilled 16 bytes starting at ${page:02X}:${pc:04X}, returned first in A and advanced page and buffer pointers',
             ram={0x9834:bytes([0,page])+word(pc)},expect={'a':a,'hl':0xa000,'de':0xa100,'bc':0x1234},
             memory={0x9834:bytes([15,page+(pc+16>=32768)])+word((pc+16)%16384+16384)+word(0x983b)+rom[start:start+16]})
        test('5017',f'Copied 12 bytes of Flash from ${page:02X}:${pc:04X} to DE with adjacent guards',
             regs={'af':page<<8,'hl':pc,'bc':12,'ix':0xabcd},ram={0xa0ff:b'X'*14},
             memory={0xa0ff:b'X'+rom[start:start+12]+b'X'},expect={'ix':0xabcd})
    test('5023','Read a buffered byte without refilling, advanced read pointer and reduced count',
         ram={0x9834:b'\x02',0x9838:word(0xa100),0xa100:b'QR'},memory={0x9834:b'\x01',0x9838:word(0xa101)},expect={'a':81})
    test('4F54','Page zero short-circuits with Z and preserves BC',regs={'af':0},flags=(64,64),expect={'bc':0x1234})
    for marker in (0x82,0x83,0x84):
        test('4F51',f'Hook marker ${marker:02X} → A, Z only for $83. Cached address+1 and page, preserved BC and DE',
             ram={0xa000:word(0xa100)+b'\x02',0xa100:bytes([marker])},
             expect={'a':marker,'bc':0x1234,'de':0xa100},flags=(64,64*(marker==131)),
             memory={0x9b75:word(0xa101)+b'\x02'})
    test('4F51','Page $FF rejected before read, descriptor cache unchanged',ram={0xa000:b'AB\xff',0x9b75:b'XYZ'},
         expect={'a':255,'hl':0xa002},flags=(64,0),memory={0x9b75:b'XYZ'})
    data=bytes(range(92))
    test('4F72','Copied page to shadow in all 23 four-byte hook descriptors. Address bytes unchanged',
         ram={0x9b78:data},memory={0x9b78:bytes(data[i-1] if i%4==3 else data[i] for i in range(92))})
    for a,c in [(15,3),(12,2)]:
        old=bytes([0,1,7,8,9,10,11,12,13,14,15,16,255]+list(range(10)))
        src=b''.join(b'XY'+bytes([v,v]) for v in old)
        dest=b''.join(b'XY'+(b'\xff\xff' if a-c<v<=a else bytes([v+c,v]) if 8<=v<=a-c else bytes([v,v])) for v in old)
        test('4F75',f'A={a}, C={c}. Invalidated shadow pages in (A−C,A], adjusted pages 8…A−C and preserved others',
             regs={'af':a<<8,'bc':c},ram={0x9b78:src},memory={0x9b78:dest})
    for a in (0,31,32,33,100):
        p=(0x8230 if a<32 else 0x9c06)+a
        test('50BC',f'A={a} → byte from ${p:04X}, HL points to entry',regs={'af':a<<8},ram={p:b'Y'},expect={'hl':p,'a':89})
    for b in (0,1):
        addrs=(0x92d9,0x92ea,0x92fb)
        test('4FCC','Set low nibble of all three 17-byte plot entries to B, retained high nibble',
             regs={'bc':b<<8},ram={a:b'\xaf' for a in addrs},memory={a:bytes([0xa0|b]) for a in addrs},expect={'hl':0x930c})
    test('4FE1','With IY+40 bit 0 set, cleared bits 1 and 2 and returned A+E',
         regs={'de':3},ram={0x8a18:b'\xff'},memory={0x8a18:b'\xf9'},expect={'a':0x37})
    test('5041','Bit 6 at IY+51 set → cleared that bit and returned NZ immediately',ram={0x8a23:b'\xff'},
         memory={0x8a23:b'\xbf'},flags=(64,0))
    test('50E0','TilEm 83 Plus port 2 test returned NZ and preserved A and BC',expect={'a':52,'bc':0x1234},flags=(64,0))
    test('50E3','With idle link, returned Z and preserved A and BC',expect={'a':52,'bc':0x1234},flags=(64,64))
    test('50E9','Idle link and standard model → A=0, Z set',expect={'a':0},flags=(64,64))
    test('50B3','TilEm default battery set IY+24 bit 5 and returned NZ',memory={0x8a08:b'\x20'},flags=(64,0))
    for a in (0,1):
        test('50BF','Standard model preserved A for both speed requests',regs={'af':a<<8},expect={'a':a})
    for a in (0,3):
        test('4F4E',f'Idle link against A={a} → '+('completed 15 polls' if a else 'mismatch at first poll'),
             regs={'af':a<<8},memory={0x867d:bytes([a])},expect={'bc':0 if a else 15,'hl':0x867d},flags=(64,64 if a else 0))
    test('45EB','Cleared appFlags bits 1, 2 and 5, graph bit 2, cursor bit 3 and curGStyle',
         ram={0x89fc:b'\xff\xff',0x89f3:b'\xff',0x8d17:b'X'},memory={0x89fc:b'\xf7\xd9',0x89f3:b'\xfb',0x8d17:b'\0'})
    for id in ('4DB3','4DB6','4DB9','4DBC'):
        test(id,'At ($8101)+C=$2C the clipping branch returns Z before LCD I/O',
             regs={'bc':1},ram={0x8101:b'\x2b',0x986d:b'\x3e',0xa001:b'Q'},
             flags=(64,64),expect={'a':44,'hl':0xa001 if id in ('4DB3','4DBC') else 0xa000})
