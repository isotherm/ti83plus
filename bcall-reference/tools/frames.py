"""Frame-sensitive continuations and saved display state."""
from pathlib import Path

def frames(test,op,real,word):
    rom=Path('.cache/ti83plus.rom').read_bytes()
    test('50AD','FormBase zero path. Restored IX from the frame, cleared IX−20 and formatted 37 into OP3',
         native=0xfe90,regs=dict(af=0,ix=0xfefc),ram={0xfee7:b'\x0e\xff',0xfefc:word(0x1234)+word(0x9d8d),op(1):real(37)},
         expect=dict(ix=0x1234,bc=2),memory={op(3):b'37\0',0xfee8:b'\0'},home='closed')
    test('4FC3','Installed context descriptor and loaded 16 bytes from 03:595D into OP3 onward before calling 03:43BE',
         until=(3,0x5747,0xfefa),memory={0x848e:rom[0xd95d:0xd96d],0x858d:rom[0xd814:0xd81b]})
    test('50CB','Saved C and cleared two status bytes. Prepared HL=$8000 and DE=$100 for 1D:77EC',
         regs=dict(bc=0x1203),ram={0x843b:b'X',0x86dd:b'X'},until=(29,0x76e1,0xfef0),
         expect=dict(bc=0xb003,hl=0x8000,de=256),memory={0x8437:b'\3',0x843b:b'\0',0x86dd:b'\0'})
    test('50C2','Restored cursor, eight edit pointer bytes and fourteen context bytes from saved prompt state',
         until=(7,0x5aab,0xfede),display=b"",ram={0x85c0:b'\3\7',0x85c8:bytes(range(8)),0x859b:bytes(range(14))},
         memory={0x844b:b'\3\7',0x96f4:bytes(range(8)),0x858d:bytes(range(14))})
    test('4AFE','Token $5F followed by ABC. Built a program name in OP1 before transfer to 18:5ECA',
         regs=dict(af=0x5f00),home='closed',ram={0x965b:word(0xa000)+word(0x9fff)+word(0xa003),0xa000:b'ABC?'},
         until=(24,0x5def,0xfef8),memory={op(1):b'\5ABC\0'})
    for n in [1,2,3]:
        test('4EAF',f'Popped AF then consumed two stacked values. For equal values {n} obtained {n} raised to {n} with zero imaginary component',
             native=0xfefc,ram={0xfefc:word(0)+word(0x9d98),0x9824:word(0xa21b),0xa200:real(n)*3},
             memory={op(1):float(n**n),op(2):b'\x0c'+real(0)[1:],0x9824:word(0xa209)})
    for a in range(1,5):
        test('47B9','With plot 1 enabled, bit zero of $8E64 is set for types 2 and 4 and clear for 1 and 3',
             ram={0x92c9:bytes([a]),0x92d9:b'\1',0x8e64:b'X'},memory={0x8e63:bytes([0,int(a in (2,4))])})
        size={1:0,2:54,3:36,4:54}[a]
        test('47C2',f'Plot 1 type {a}. Released {size} bytes from FPS and returned saved plot number 3',
             regs=dict(af=256),ram={0x92c9:bytes([a]),0x8e63:b'\3'},expect=dict(a=3),memory={0x9824:word(0xa200-size)})
    def t(k,note,ram=None,a=1,**kw):
        test(k,note,home='closed',display=b'',regs=dict(af=a*256,bc=0,hl=0xa000,de=0xa100),
             ram={op(1):real(7),0x844b:b'\2\3',**(ram or {})},**kw)
    for k in ['465A','465D']:
        for n in [3,7]:
            t(k,'From OP1=n, initialized two consecutive n,n−1 pairs at $8E2D and set $89F7 bit zero',
              ram={op(1):real(n)},memory={0x8e2d:(real(n)+real(n-1))*2,0x89f7:b'\1'})
    for k in ['49F3','49F6']:
        t(k,'Rendered END BEGIN on bottom row. '+('Restored cursor' if k=='49F3' else 'Left cursor at row 7 column 14'),
          memory={0x857d:b'END BEGIN',0x979f:word(0x7ca5)+b'\2',0x844b:b'\2\3' if k=='49F3' else b'\7\x0e'})
    for k,start in [('49CC',35),('49CF',48)]:
        t(k,'Filled text shadow with spaces from '+('current cursor through end, preserving cursor' if start==35 else 'next row through end, cursor moved to start of that row'),
          ram={0x8508:b'X'*128},memory={0x8508:b'X'*start+b' '*(128-start),0x844b:b'\2\3' if start==35 else b'\3\0'})
    t('49D8','A=$10 rendered Y₁= at row 2 column 3 and advanced three columns',a=16,
      memory={0x852b:b'Y\x81=',0x844b:b'\2\6',op(1):b'\3^\x10'})
    t('49BA','Formatted the real pair 2,5 into parenthesized interval text',ram={0x8bea:real(2)+real(5)},memory={0x97b1:b'(2,5)\0'})
    t('4900','Cursor key 1 cleared bit 4 of $89F5, unchanged position in empty editor',ram={0x89f5:b'\x10'},memory={0x89f5:b'\0',0x844b:b'\2\3'})
    t('4963','Opened edit variable ! with empty gap, moved working boundaries and set editOpen',
      memory={op(1):b'\5!\0',0x89f1:b'\4',0x9820:word(0xfcf2)*3,0x96f4:word(0x9db7)*2+word(0xfcb4)*2})
    t('42AC','Cleared bit 1 of $89F2 and bit 2 of $8A04. Preserved context word, staged X in OP1',
      ram={0x89f2:b'\x12',0x8a04:b'\4',0x8595:word(0x1234)},memory={0x8595:word(0x1234),0x89f2:b'\x14',0x8a04:b'\0',op(1):b'\0X\0'})
    t('499C','Real OP1 path, $847A cleared, cursor and BC DE HL preserved',
      expect=dict(bc=0,de=0xa100,hl=0xa000),memory={0x844b:b'\2\3',0x847a:b'\0'})
    for k,i in [('49BD',0),('48D0',2)]:
        t(k,f'List display ended with L{i+1} in OP1, pen column '+str([8,0,90][i]),
          memory={op(1):bytes([1,93,i]),0x86d7:bytes([8 if i==0 else 90])})
    t('48D9','Copied ABC to text shadow and consumed terminating zero',ram={0xa000:b'ABC\0'},expect=dict(hl=0xa004),memory={0x852b:b'ABC',0x844b:b'\2\6'})
    for k in ['48DC','48DF']:
        t(k,'Table display initialized offsets −2 and −7, '+('saved cursor restored' if k=='48DF' else 'cursor on bottom row'),
          memory={0x97a8:word(65534)+word(65529),0x844b:b'\2\3' if k=='48DF' else b'\7\2',0x86d7:b'\x1e\x0a'})
    for k in ['48EB','48E8']:
        t(k,'Selected Y₁ in OP1, '+('drew X in header' if k=='48EB' else 'positioned cursor at start of bottom row'),
          memory={op(1):b'\3^\x10',0x844b:b'\0\6' if k=='48EB' else b'\7\0',**({0x850a:b'X'} if k=='48EB' else {})})
    t('48EE','Restored both table pointer words and left pen at (66,46)',memory={0x86d7:b'B.',0x91db:bytes(4)})

def continuations(test,op,real,word):
    # The saved context's sixth vector is the resize entry. Deliberately
    # clobber both ends of the OP1/OP2 pair and write an independent marker.
    for n in (0x37,0xaa):
        context=bytes(10)+word(0xa000)+bytes([1,0])
        callback=bytes([0x3e,n])+bytes.fromhex('327884328d843200a1c9')
        test('50C2','Restored the saved context and called its window-size routine. The callback wrote a marker and overwrote the first and last operand bytes. All 22 OP1/OP2 bytes were restored on return',
             display=b'',ram={0x85c0:bytes([3,7]),0x85c8:word(0x9db7)*4,0x859b:context,
                             0x97a6:bytes([8]),op(1):bytes(range(22)),0xa000:callback},
             memory={0x844b:bytes([3,7]),0x96f4:word(0x9db7)*4,0x858d:context,0xa100:bytes([n]),op(1):bytes(range(22))},
             expect=dict(a=0x34,hl=0xa000))
    for token,data,code,name in [(0x5f,b'ABC?',0x89,b'\5ABC\0'),(0x5d,b'\0?',0x8a,b'\1\x5d\0'),(0x62,b'\1?',0x8d,b'\0\x62\1')]:
        test('4AFE',f'Token ${token:02X} in an isolated parser frame. Verified the name in OP1 and the saved error exit ${code:02X}. No surrounding expression was supplied',
             regs=dict(af=token<<8),display=b'',home='closed',error=True,
             ram={0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d'),
                  0x965b:word(0xa000)+word(0x9fff)+word(0x9fff+len(data)),0xa000:data},
             memory={op(1):name,0x86dd:bytes([code,0xaa,0xaa])},expect=dict(a=code))
