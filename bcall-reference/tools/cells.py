"""One-cell application UI fixture and related internal dispatch tests."""
from pathlib import Path

def cells(test,word,real):
    rom=Path('.cache/ti83plus.rom').read_bytes()
    record=bytes(range(43))
    base={0x8156:b'\1'+word(0xa000),0xa000:b'\x01\x01abc\0'+record,
          0x8160:word(0x0200)+b'\1'+word(0xa100),0x8171:b'\1',0xa100:b'\x80\x37',0x86d7:b'AB'}
    loaded=record[:1]+word(0x0401)+record[3:]
    for k in ('4DDD','4E49','4DE6'):
        test(k,'Selected record 1 from a table with one string. Checked all 43 staged bytes and relocation by $0200',
             regs={'af':0x100},ram=base,memory={0x812b:loaded})
    for index in (1,7,8,9):
        test('4E19',f'With first group size 1 and index {index}, B=index, C=MSB-first mask and A=bitmap byte',
             ram={**base,0x8162:bytes([index])},expect={'bc':index*256+(128>>(index%8)),'hl':0xa100+index//8,
             'a':128 if index<8 else 0x37})
    for key in range(1,7):
        test('4E25',f'Key {key} → '+(f'selected neighbor {key+2}, returned $28' if key<5 else 'returned $29 with DE=$0807' if key==5 else 'returned $04'),
             regs={'af':key<<8},ram=base,memory={0x816c:bytes([key+2])} if key<5 else {},
             expect={'a':40 if key<5 else 41 if key==5 else 4,**({'de':0x807} if key==5 else {})})
    test('4E1C','CLEAR scan returned A=4 through the selection loop with Z set',display=b'',irq=True,ram={**base,0x843f:b'\x0f'},expect={'a':4},flags=(64,64))
    test('4E34','A stored as count and selection cleared. B=1 staged record 1',
         regs={'af':0x100,'bc':0x100},ram=base,memory={0x8170:b'\1',0x8162:b'\0',0x812b:loaded})
    for k in ('4D74','4DA1','4DEC'):
        test(k,'Selected record 1 with override disabled. Staged record and preserved both pen coordinates',
             regs={'af':0x100,'bc':0x100,'de':0x050c},ram=base,memory={0x812b:loaded,0x86d7:b'AB'})
    test('4E37','Saved upper left and lower right, cleared selection and initialized a one-record box',
         regs={'hl':0x0205,'de':0x050c},ram=base,
         memory={0x8160:word(0x205)+b'\0',0x8172:word(0x50c),0x8170:b'\1',0x812b:record[:1]+word(0x406)+record[3:]})
    test('4D56','Set initial position ($1F,$30) and copied 26 template bytes from 1B:7154',
         ram={0x80ff:b'X'*28},memory={0x986d:b'\x1f\x30',0x80ff:b'X'+rom[0x6f154:0x6f16e]+b'X'})
    test('4E55','A=9 → A=$0C, saved position, cleared wait bit and shift bit 3',
         regs={'af':0x900},ram={0x986d:b'AB',0x8a1c:b'\x01',0x8a02:b'\x08'},
         memory={0x8122:b'AB',0x8a1c:b'\0',0x8a02:b'\0'},expect={'a':12})
    test('4DAA','Row 61 skipped outgoing writes. With refill suppressed, shifted seven saved bytes up one slot',
         ram={0x986d:b'=',0x8a1c:b'\x18',0x811a:b'abcdefgh'},memory={0x811a:b'aabcdefg'})
    test('4DC2','Empty mask returned Z with HL at $8102 without changing mode flags',
         ram={0x8a1c:b'\x18'},expect={'hl':0x8102},flags=(64,64),memory={0x8a1c:b'\x18'})
    for v in (0,1,2):
        p=0x92c9+17*v
        test('4FA2',f'Index {v} selects ${p:04X}, tested low nibble against 2',
             ram={0x92fc:bytes([v]),p:bytes([0xf0+v])},expect={'a':v,'hl':p},flags=(64,64*(v==2)))
    test('4CCF','Beyond the right edge, preserved pen position and AF, BC, DE, HL',
         ram={0x8179:b'\x10',0x86d7:b'\x14\x0a'},memory={0x86d7:b'\x14\x0a'},
         expect={'af':0x3411,'bc':0x1234,'de':0xa100,'hl':0xa000})
    for k,count in [('4A89',2),('4A8C',3)]:
        test(k,f'Walked {count} real FPS entries down from $A200, HL ends one entry below the last, FPS unchanged',
             regs={'bc':0x300},ram={0xa200-9*count:real(-1)*count},expect={'hl':0xa200-9*(count+1),'b':0},memory={0x9824:word(0xa200)})
        test(k,'Least recent checked slot has a complex tag → non-real error $89',
             regs={'bc':0x300},ram={0xa200-9*count:b'\x0c',0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')},
             error=True,expect={'a':0x89},memory={0x86dd:b'\x89'})
    for k in ('4D71','4D77','4D80','4D83','4DF2','4DF5','4DF8','4DFB'):
        current=k.startswith('4DF')
        test(k,('Current cell from $8162' if current else 'Cell from A')+
             ' → $8175=1, staged record 1, pen position restored',
             regs={'af':0x200 if current else 0x100},ram=base,memory={0x812b:loaded,0x8175:b'\1',0x86d7:b'AB'})
    for k in ('4DD1','4DD4','4DD7','4DDA','4E3D'):
        for old in (0x80,0xff):
            x=old|64 if k=='4DD1' else old&191 if k=='4DD4' else old
            a=old&64 if k in ('4DD7','4E3D') else old if k=='4DDA' else x
            test(k,f'Cell 1, initial bitmap ${old:02X}, mask $40 → A=${a:02X}, bitmap ${x:02X}',
                 regs={'af':0x200 if k=='4E3D' else 0x100},ram={**base,0xa100:bytes([old])},
                 memory={0xa100:bytes([x])},expect={'a':a,'hl':0xa100,'bc':0x140})
    for k in ('4DFE','4E01','4E04','4E07','4E0A','4E0D','4E10','4E13','4E16'):
        lookup=k not in ('4E01','4E0A','4E13')
        data={**base,0xa006:b'\x20',0x812b:b'\x20',0x8176:b'X'}
        b=0x23 if '4E07'<=k<='4E0D' else 0x24 if k>='4E10' else 1 if k=='4E01' else 0x1b
        test(k,'Record bit 5 selected callback path, override disabled. A=$2A, B='+
             f'${b:02X}. '+('Saved index 1 at $8176' if lookup else 'No record lookup, saved index unchanged'),
             regs={'af':0x100},ram=data,memory={0x8176:b'\1' if lookup else b'X'},expect={'a':42,'b':b})
    test('4DE9','Current index staged at $8176. Callback record returned caller B in A and preserved BC',
         ram={**base,0xa006:b'\x20'},memory={0x8176:b'\1'},expect={'a':0x12,'bc':0x1234})
    test('4D53','Empty masks, reset bit 1 and set bit 2 of IY+44',ram={0x8a1c:b'\x1a'},memory={0x8a1c:b'\x1c'})
    for carry in (0,1):
        test('4D6E',f'Saved corners, mode bitmap address and cursor flags. Carry {carry} → $8174={1-carry}',
             regs={'hl':0x205,'de':0x50c,'bc':0xa100,'af':carry},ram={**base,0x89fc:b'\x04'},
             memory={0x8160:word(0x205)+b'\0'+word(0xa100),0x8171:b'\1'+word(0x50c)+bytes([1-carry]),0x816b:b'\4'})
    test('4E2E','Rebuilt one-cell box from stored corners and restored current index',
         ram={**base,0x8160:word(0x205)+b'\1',0x8172:word(0x50c)},memory={0x8162:b'\1',0x8170:b'\1',0x812c:word(0x406)})
    test('4E3A','Cleared one cell and selected index 1',ram={**base,0x8170:b'\1',0x8162:b'\x02'},
         memory={0x8162:b'\1',0x8175:b'\1'})
    test('4E43','A:DE table, HL top left, BC extent. Stored bottom right at HL+BC, selected first cell and set plotLoc',
         regs={'af':0x100,'de':0xa000,'hl':0x205,'bc':0x307},ram={**base,0x8156:bytes(3)},
         memory={0x8156:b'\1'+word(0xa000),0x8172:word(0x50c),0x8162:b'\1',0x89f2:b'\2'})
    test('4E58','Requested initial center H=31, L=48, position initialized without moving',
         display=b'',regs={'hl':0x1f30},memory={0x986d:b'\x1f\x30'},flags=(64,64))
    for k in ('4E4C','4E4F','4E52'):
        test(k,'Used saved blink index 1 at $8176 rather than current index 2 and restored pen position',
             ram={**base,0x8176:b'\1',0x8162:b'\2'},memory={0x8175:b'\1',0x812b:loaded,0x86d7:b'AB'})
    for k in ('4E28','4E22'):
        test(k,'Key 5, cell bit 3 clear. Reached record flag check and returned without changing selection',
             regs={'af':0x900},ram={**base,0x8444:b'\x05'},expect={'hl':0x812b,'a':5 if k=='4E28' else 40},
             memory={0x8162:b'\1'},flags=(64,64))
    test('4E5B','Key 9 → A=$0C, B=9, HL restored',regs={'af':0x900},expect={'hl':0xa000,'a':12,'b':9})
    for n in (0,34,255):
        test('4FA5',f'A={n} → last digit in A and cursor column {len(str(n))}',regs={'af':n<<8},
             ram={0x97a6:b'\x08'},expect={'a':ord(str(n)[-1])},memory={0x844b:bytes([0,len(str(n))])})
    for v in (0,1,0x1200,0x1234):
        test('5056','No hooks, loaded BC through ($85DA), A=low byte, Z iff whole word is zero',
             ram={0x85da:word(0xa000),0xa000:word(v)},expect={'bc':v,'a':v&255,'hl':0xa000},flags=(64,64*(v==0)))
    test('5068','Three decision bits clear, returned Z preserving A and HL',expect={'a':0x34,'hl':0xa000},flags=(64,64))
    test('50E6','A=0 with ($8439)=$7FFF stored HL at $8437 and returned carry with HL=$7FFF',
         regs={'af':0},ram={0x8439:word(0x7fff)},memory={0x8437:word(0xa000)},expect={'hl':0x7fff,'a':127},flags=(1,1))
    test('4AFB','Zero parser cursor and end bound, returned Z preserving BC and HL',
         expect={'bc':0x1234,'hl':0xa000},flags=(64,64))
    test('4D0E','Zero-length field consumed only its length byte and returned Z',
         ram={0xa000:b'\0Q'},expect={'hl':0xa001,'b':0},flags=(64,64))
    for k,tag,code in [('5077',14,0x8f),('507A',14,0x8f),('4F8A',0,0x9f)]:
        test(k,'Length 15 reached packet error $9F' if k=='4F8A' else 'Tag $0E rejected through error handler $8F',
             ram={0x8478:bytes([tag]),0xa1f7:bytes([tag]),0x8676:word(15),
                  0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')},
             error=True,expect={'a':code},memory={0x86dd:bytes([code])})
    for k in ['4DE0','4DE3']:
        test(k,'CLEAR scan on selection 1 reached the A=4 exit with loaded coordinates HL=$0401',
             regs=dict(af=0x111),ram={**base,0x843f:b'\x0f'},display=b'',irq=True,expect=dict(a=4,hl=0x401),memory={0x8162:b'\1'})
