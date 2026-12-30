"""Related internal entries, including aliases that conflict with source labels."""
from pathlib import Path

def internal(test,op,real,word):
    err={0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')}
    test('42A0','Break bit $89F9.4 set → error $86',error=True,ram={**err,0x89f9:b'\x10'},expect={'a':134})
    test('42A0','Break bit clear returns Z',flags=(64,64))
    for n in [1,3,100]:
        test('4300','Closed editor, fixed-name variable. Added nine VAT bytes to requested size in HL, BC=original request',
             home='closed',regs={'hl':n,'af':256},ram={op(1):b'\0Q'+bytes(9)},expect={'bc':n,'de':n+9,'hl':0x5ef4-n})
    test('434B','At $9DB7 shifted data left three bytes up to FPS, without adjusting allocation pointers',
         home='closed',regs={'hl':0x9db7,'de':3},ram={0x9db7:b'ABCDEFGH'},memory={0x9db7:b'DEFGH',0x9824:word(0x9df5)})
    for length in [3,5,36]:
        test('434E','Reads length six bytes below HL then indexes backward by that length. Marker $24 returns zero',
             ram={0x9ffa:bytes([length]),0x9ffa-length:b'Q'},expect={'a':0 if length==36 else 81})
    for a in [1,2,3]:
        for k,first in [('44EF',128),('44EC',16)]:
            test(k,('A' if k=='44EF' else 'curGX2 in function mode')+' selects equation name in OP1, suffix '+
                 ('128' if k=='44EF' else '16')+' + index − 1',regs={'af':a<<8},
                 ram={0x89f2:b'\x10',0x8d1b:bytes([a]),op(1):b'XXXXX'},
                 memory={op(1):bytes([3,94,first+a-1,0])+b'X'})
    for bg in [False,True]:
        test('44FE','Read a byte from LCD through two reads of port $11, A tracks black or blank screen',
             display=b'',black=bg,expect={'a':255 if bg else 0})
    test('457C','Restored saved cursor, top, height and shift state. Masked bit 4 before merging saved monitor bits',
         ram={0x8588:bytes([3,6,1,7,0x19]),0x89f5:b'\2'},memory={0x844b:b'\3\6',0x97a5:b'\1\x08',0x8a02:b'\7',0x89f5:b'\x0b'})
    for d,key in [(49,143),(53,147),(194,183)]:
        test('458E','Converted DE token to key code by reading byte before the counted display string',
             regs={'de':d},expect={'a':key})
    for start in [0,14]:
        n=min(4,16-start)
        test('45AF','Copied up to A bytes HL→DE. Stopped when $865E reached 16 and set Z at limit',
             regs={'af':0x400},ram={0xa000:b'ABCD',0x865e:bytes([start])},
             memory={0xa100:b'ABCD'[:n]+b'\0',0x865e:bytes([start+n])},flags=(64,64*(start==14)))
    test('45B2','Named list ABC in OP1 → ABC=? followed by zero at $865F',
         ram={op(1):b'\1]ABC'+bytes(6)},memory={0x865f:b'ABC=?\0'})
    for app in [0x40,0x45,0x4b,0x57]:
        for active in (0,1):
            valid=active and app!=64
            test('45D6','Carry clear for contexts $45, $4B and $57 with $89F9.0 set. Carry set when disabled or in context $40',
                 ram={0x859a:bytes([app]),0x89f9:bytes([active])},flags=(1,int(not valid)))
        test('4A68','With main vector $5ADE, Z for matching contexts $45, $4B and $57, NZ for $40',
             ram={0x858d:word(0x5ade),0x859a:bytes([app])},regs={'af':app<<8},flags=(64,64*(app!=64)))
    test('4600','With $89F9.0 clear, returned carry before changing menu state',ram={0x8a05:b'\2'},memory={0x8a05:b'\2'},flags=(1,1))
    for k in ['45D9','45DC']:
        test(k,'A=1 L=0, existing MenuCurrent=$4B. Installed menu 1, selected row 1 and column 5',
             display=b'',regs={'af':0x100,'bc':0x102},ram={0x85de:b'K',0x859a:b'@',0x97a6:b'\x08'},
             memory={0x85de:b'\1',0x844b:b'\1\5'})
    for key in [1,2]:
        test('45E2','In context $50, keys 1 and 2 cleared MenuCurrent and $8A05 bit 1. A retained the key',
             display=b'',regs={'af':key<<8},ram={0x85de:b'K',0x8a05:b'\2',0x859a:b'P',0x97a6:b'\x08'},
             memory={0x85de:b'\0',0x8a05:b'\0'},expect={'a':key})
    for k,t in [('45FD',b'ABCDE'),('45F4',b']\2ABC')]:
        text=t if k=='45FD' else b'L\x83'
        test(k,'Rendered '+('five bytes from HL' if k=='45FD' else 'list token $5D02 as L and subscript 3')+' in textShadow',
             display=b'',ram={0x97a6:b'\x08',0x89fd:b'\2',0xa000:t+b'\0'},memory={0x8508:text,0x844c:bytes([len(text)])})
    for tags,n in [((14,0),0),((0,14),1),((12,12),2)]:
        test('4660','A=B=number of slots before first type $0E among (HL) and (HL+27), capped at two',
             ram={0xa000:bytes(tags[:1]),0xa01b:bytes(tags[1:])},expect={'a':n,'b':n})
    def gap(i,j):return word(0xa000)+word(0xa000+i)+word(0xa000+j)+word(0xa010)
    p={0x96f4:gap(2,14),0xa000:b'12............34',0x844b:b'\2\4',0x89f5:b'\x14',0x89fd:b'\2',0x97a6:b'\x08'}
    for k in ('4756','4759'):
        test(k,'Key 1 moved 3 across the gap and advanced one column'+(', restored original AF' if k=='4756' else ', returned column in A'),
             display=b'',regs={'af':0x101,'hl':0xa002,'de':53},ram=p,
             memory={0x96f4:gap(3,15),0xa000:b'123',0x844c:b'\5'},expect={'af':0x101} if k=='4756' else {'a':5})
    for k,i,j,col,mem in [('475C',2,14,3,{0x852b:b'34'}),('475F',2,15,4,{0x852c:b'4'}),
                          ('4765',3,14,5,{0xa000:b'12k',0x852a:b'12<34'}),('4768',3,14,5,{0xa000:b'125',0x852a:b'12534'})]:
        test(k,'With 12│34 and DE=$35, '+{'475C':'moved cursor left, redrew 34 without moving gap',
            '475F':'advanced tail past 3 and redrew 4','4765':'mapped key 1 to token $6B, inserted < and redrew','4768':'inserted 5 and redrew 12534'}[k],
            display=b'',regs={'af':0x101,'bc':0x102,'hl':0xa002,'de':53},ram=p,
            memory={0x96f4:gap(i,j),0x844c:bytes([col]),**mem})
    for k in ['4CD2','4CF0','4D02']:
        test(k,'Empty 16-byte edit gap. Cursor at origin, no LCD output, gap retained and carry '+('clear' if k=='4D02' else 'set'),
             ram={0x96f4:gap(0,16)},display=bytes(768),memory={0x96f4:gap(0,16)},flags=(1,int(k!='4D02')))
    test('4A7A','Selected nine-byte nameBuff as empty edit gap and set $8A01.0',
         ram=p,display=b'',memory={0x96f4:word(0x84c7)*2+word(0x84d0)*2,0x8a01:b'\1'})
    test('4774','Read fixed name from descending VAT bytes, masked type bits and copied two name bytes to OP1',
         ram={0x9ff9:b'BA'+bytes(5)+b'@'},memory={op(1):b'\0AB'})
    test('4777','From editSym, copied reverse VAT length and three name bytes to OP1+1',
         ram={0x9706:word(0xa000),0x9ff7:b'CBA\3'},memory={op(1):b'\0\3ABC'})
    rom=Path('.cache/ti83plus.rom').read_bytes()
    vectors=rom[0xd814:0xd821]
    test('4789','Installed 12 bytes of numeric context vectors from 03:5814, bank 3 and associated text flags',
         memory={0x858d:vectors[:12]+b'\3',0x89fd:vectors[12:]})
    for k in ('47BC','47BF'):
        test(k,'With curGStyle=0 returned A=0 and Z before examining plot descriptors',regs={'af':256},expect={'a':0},flags=(64,64))
    for i in (0,1,256):
        a=0xa100+i*2
        test('47C5','Wrote HL at ($84D9)+2·BC. Checked indexes 0, 1, 256 and guards',
             regs={'bc':i,'hl':0x1234},ram={0x84d9:word(0xa100),a-1:b'XXXX'},memory={a-1:b'X4\x12X'})
        test('47C8','Read little-endian word at ($84D9)+2·BC to HL. Checked indexes 0, 1, 256',
             regs={'bc':i},ram={0x84d9:word(0xa100),a:word(0x4321)},expect={'hl':0x4321})
    test('482E','Reset graph and display bits, cleared curGStyle',
         ram={0x89f3:b'\x0e',0x8a01:b'\4',0x8d17:b'Q'},memory={0x89f3:b'\0',0x8a01:b'\0',0x8d17:b'\0'})
    for x in (0,94,95):
        for y in (5,6,63,64):
            test('488B','Full screen carry for B below 95 and C from 6 through 63 inclusive',
                 regs={'bc':x*256+y},ram={0x8da3:bytes([64,96,95])},flags=(1,int(x<95 and 6<=y<64)))
    for on in (0,1):
        test('4894','Copied OP1 to ($9192) only when $89F7 bit 0 set',
             ram={op(1):real(9),0x9192:word(0xa000),0x89f7:bytes([on])},memory={0xa000:real(9) if on else bytes(9)})
    for s,w in [(b'\2',b']\2'),(b'1',b'1'),(b'ABCDE',b'ABCDE')]:
        test('48FD','At HL, 2 expands to $5D02, $31 stays one byte and ABCDE copies five bytes to nameBuff',
             ram={0xa000:s},memory={0x84c7:w},expect={'hl':0x84c7})
    test('4975','Canceled active indicator by clearing bit 1 of $8A05',ram={0x8a05:b'\2'},memory={0x8a05:b'\0'},display=b'')
    for a in [0,7,16]:
        test('4978','Last LCD command in A = ($8447 + $18) OR $C0',ram={0x8447:bytes([a])},expect={'a':192|(a+24)},display=b'')
    for k,bit,addr,offset in [('4984',16,0x97a8,-1),('4987',4,0x97aa,-1),('498A',8,0x97aa,1),('498D',32,0x97a8,1)]:
        test(k,f'Enabled via $89FE mask ${bit:02X}. Adjusted word at ${addr:04X} by {offset:+d} and reset start column before redraw',
             ram={0x89fe:bytes([bit]),addr:word(3),0x97a7:b'X'},memory={addr:word(3+offset),0x97a7:b'\0'},until=(6,0x531b,0xfefa))
        test(k,'Disabled, returned Z without changing offset',ram={addr:word(3)},memory={addr:word(3)},flags=(64,64))
    test('499F','Full screen L=3 and A=7, stored signed offset −4 at $97AA',regs={'hl':0x1203,'af':0x700},memory={0x97aa:word(65532)})
    test('49A2','Cleared scroll state bits at $89F9.7 and $89F1.3 with no matrix allocation',
         ram={0x89f9:b'\x80',0x89f1:b'\x08'},memory={0x89f9:b'\0',0x89f1:b'\0'})
    test('49FF','Loaded 12,52,48,47,46 into $8DA2…$8DA6, next byte retained',
         ram={0x8da2:b'XXXXXX'},memory={0x8da2:bytes([12,52,48,47,46,88])})
    test('4BB5','Width 96, three cursor pairs set to X=47 Y=32',ram={0x8da4:b'`'},memory={0x8d18:b' /'*3})
    test('4BDC','Index 2 selected style 3, copied it to $9775 and initialized four state bytes to one',
         ram={0x8d1b:b'\2',0x9777:b'\3'},memory={0x9775:b'\3',0x9668:b'\1'*4})
    test('4C9C','Timer interrupt resumed HALT after EI, preserved AF',irq=True,regs={'af':0x5a41},expect={'af':0x5a41})
    test('4C90','Selected command context $40, cleared $89FC bit 6 before switching',
         ram={0x89fc:b'@'},expect={'a':64},memory={0x89fc:b'\0'},until=(0,0x63b,0xfefa))
    test('4FD5','Cleared current history index and cursor column before Y= mode check',
         ram={0x844c:b'Q',0x8e2a:b'X'},memory={0x844c:b'\0',0x8e2a:b'\0'},until=(6,0x6afa,0xfefa))
