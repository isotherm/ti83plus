"""Exact LCD checks with independent digit bitmaps and split token buffers."""
from pathlib import Path

def text83(test,word):
    large={'1':[4,12,4,4,4,4,14],'2':[14,17,1,2,4,8,31],'3':[31,2,4,2,1,17,14],
           '4':[2,6,10,18,31,2,2],'5':[31,16,30,1,1,17,14]}
    small={'1':[2,6,2,2,7],'2':[6,1,2,4,7],'3':[6,1,2,1,6],'4':[4,5,7,1,1],'5':[7,4,6,1,6]}
    def draw(text,col,row,tiny=False):
        bits=bytearray(768)
        width=4 if tiny else 6
        for n,c in enumerate(text):
            for y,v in enumerate((small if tiny else large)[c]):
                for x in range(width-1):
                    if v&(1<<(width-2-x)):
                        i=col+width*n+x
                        bits[(row+y+int(tiny))*12+i//8]|=128>>(i%8)
        return bytes(bits)
    def gap(i):return word(0xa000)+word(0xa000+i)+word(0xa00c+i)+word(0xa010)
    base={0x96f4:gap(2),0xa000:b'12............34',0x86d7:bytes([16,8]),
          0x8177:bytes([2,3,90,48,90]),0x819b:bytes([7,13]),0x8da1:bytes([0,0,64,96,95,94]),
          0x97a6:b'\x08',0x844b:bytes([2,4]),0x86d9:word(0xa000),0xa020:b'12\0'}
    def check(k,note,lcd,mem,patch=None,regs=None,**kw):
        test(k,note,ram={**base,**(patch or {})},regs=dict(dict(hl=0xa020,bc=0x201,af=0x3100,de=53),**(regs or {})),
             display=lcd,memory=mem,**kw)
    for k,i in [('4939',0),('493C',4),('493F',1),('4942',3),('4945',0),('4948',4),('495A',0),('495D',4)]:
        lo,hi=sorted((2,i))
        s='1234'[lo:hi]
        check(k,f'One line, 12│34 → {"1234"[:i]}│{"1234"[i:]}. Redrew {s}, cursor column {i+2}',
              draw(s,6*(lo+2),16),{0x96f4:gap(i),0x844b:bytes([2,i+2]),0xa00c+i:s.encode()} if i<=2 else
              {0x96f4:gap(i),0x844b:bytes([2,i+2]),0xa000:b"1234"[:i]})
    for k,s,col,new in [('4951','1',3,4),('4954','12',2,4),('4957','34',4,4),('45A6','34',4,4),('45A9','34',4,4),
                       ('45A0','5',3,3),('459A','5',3,3),('4960','5',4,5),('45A3','5',4,5)]:
        check(k,f'12│34 at (2,4), DE=$35. Drew {s} at column {col}, ended at column {new}, gap preserved',
              draw(s,col*6,16),{0x844b:bytes([2,new]),0x96f4:gap(2)})
    for k,s in [('451C','1'),('451F','12'),('4522','12'),('4525','34')]:
        check(k,f'At window origin drew {s}, window column advanced by {len(s)}'+
              (', cursor followed' if k=='451C' else ', original cursor restored'),draw(s,0,0),
              {0x844b:bytes([0,1] if k=='451C' else [2,4]),0x97ae:word(len(s))})
    check('4528','Reset both window coordinates to zero in full screen',bytes(768),
          {0x97ac:bytes(4)},{0x97ac:b'ABCD'})
    check('452B','For cursor row 2 column 4, stored column 4, signed offsets −4 and −2 and zeroed window coordinates',
          bytes(768),{0x97a7:b'\4'+word(65532)+word(65534)+bytes(4)},{0x97ac:b'ABCD'})
    for k in ['4561','4564','4567','456A']:
        check(k,'Drew two small digits from HL, '+('consumed NUL' if k=='4561' else 'B=2 stopped before third digit')+
              ', pen advanced eight pixels',draw('12',16,8,True),{0x86d7:bytes([24,8])},
              {0xa020:b'12\0' if k=='4561' else b'1234\0'},expect={'hl':0xa023 if k=='4561' else 0xa022})
    for k,s,x,end in [('4D08','5',16,20),('4D0B','5',16,20),('4CD5','',16,16),('4CF9','5',12,12),
                     ('4D05','3',16,16),('4D20','3',16,20),('4CCC','34',16,16)]:
        mem={0x86d7:bytes([end,8]),0x96f4:gap(2)}
        if k=='4CD5':mem[0x81b0]=b'\4'
        if k=='4CF9':mem[0x819d]=bytes([12,16])
        if k=='4CCC':mem[0x819d]=bytes([24,20,16])
        detail=f'drew {s} at x={x}' if s else 'measured width 4 at $81B0 without drawing'
        check(k,f'12│34, DE=$35, pen (16,8), $8198=0. {detail}, final pen x={end}, gap unchanged',
              draw(s,x,8,True),mem)
    for k in ['4CAB','4CF3']:
        check(k,'12│34, A=$31. Prepared cursor over 3, width 4 at $81A0 and $81A8. No LCD changes',
              bytes(768),{0x844e:b'3',0x81a0:b'\4',0x81a8:b'\4',0x96f4:gap(2)})
    for k in ['4CBA','4CDE','4D2C']:
        buf=bytes((i*37+45)%256 for i in range(768))
        check(k,'Restored 768 LCD bytes from $9872 and pen from $819B'+(' with carry set' if k=='4D2C' else ''),
              buf,{0x86d7:bytes([7,13])},{0x9872:buf},{'af':0x3101})
    check('4D2C','Carry clear at row 8. Saved pen, cursor and blank LCD to RAM',bytes(768),
          {0x819b:bytes([16,8]),0x8588:bytes([2,4]),0x9872:bytes(768)},{0x9872:b'X'*768})
    rom=Path('.cache/ti83plus.rom').read_bytes()
    for token,s,a in [(0x31,b'1',0x467e),(0xc2,b'sin(',0x4993),(0x5d00,b'L\x81',0x4bf6),(0x70,b'+',0x4748)]:
        raw=token.to_bytes(2 if token>255 else 1,'big')
        record=bytes([len(s)])+s
        assert rom[a:a+len(record)]==record
        label=f'Token ${token:X} → {s.hex().upper()}'
        for k in ['4591','4597']:
            test(k,label+f', HL points to counted string at 01:{a:04X}'+(', A=length' if k=='4591' else ''),
                 regs={'de':token},expect={'hl':a,**({'a':len(s)} if k=='4591' else {})})
        test('4594',label+', from (HL) to NUL-terminated OP3, BC=length and HL preserved',
             ram={0xa000:raw,0x848e:b'X'*8},expect={'bc':len(s),'hl':0xa000},memory={0x848e:s+b'\0'})
        test('4CAE',label+', DE → counted string at $865F',regs={'de':token},expect={'hl':0x865f},memory={0x865f:record})
    for n in [1,2,4]:
        test('4CB4','Counted string of digits, A=B=4 × count, HL preserved',ram={0xa000:bytes([n])+b'1234'},
             expect={'a':4*n,'b':4*n,'hl':0xa000})
    white=bytes(768)
    black=b'\xff'*768
    def clear(lo,hi):
        return black[:lo*12]+white[:(hi-lo)*12]+black[hi*12:]
    for row in [0,2,6,7]:
        check('4CED','A=$80+8·row clears one 8-pixel text row on black LCD',
              clear(row*8,row*8+8),{},regs={'af':(128+row*8)<<8},black=True)
        for k in ['4552','4555']:
            end=(row+1)*8
            lcd=black[:96*row]+(b'\xff'*3+bytes(9))*8+(black[end*12:] if k=='4552' else white[end*12:])
            rc=bytes([row,4])
            check(k,'From column 4 cleared through '+('end of line' if k=='4552' else 'end of window')+
                  ', retaining cursor. Checked rows 0, 2, 6, 7',lcd,{0x844b:rc},{0x844b:rc},black=True)
    for k,memo,lcd,mem,patch in [
        ('4534','Scrolled up one text row, cleared bottom eight rows of pixels',clear(56,64),{0x844b:b'\2\4'},{}),
        ('4537','With B=2 and row 6, scrolled once and decremented cursor row',clear(56,64),{0x844b:b'\5\4'},{0x844b:b'\6\4'}),
        ('454F','Cleared full window and homed cursor',white,{0x844b:bytes(2)},{}),
        ('4BD9','Copied bottom seven pixel rows from cleared graph buffer, preserving row 56',clear(57,64),{},{}),
        ('4588','Saved eight rightmost LCD bytes at $846E, set flag 1',black,{0x846e:black[:8],0x8a02:b'\2'},{}),
        ('458B','Restored eight rightmost LCD bytes and cleared flag 1',(b'\xff'*11+b'\0')*8+black[96:],{0x8a02:b'\0'},{0x8a02:b'\2'}),
        ('45FA','Saved entire black LCD at $86EC',black,{0x86ec:black},{}),
        ('45F7','Restored all 768 LCD bytes from $86EC',bytes(range(256))*3,{},{0x86ec:bytes(range(256))*3}),
        ('4579','Redrew blank shadow and restored saved cursor',white,{0x844b:b'\6\4'},{0x8508:b' '*128,0x8588:b'\6\4'}),
        ('457F','Redrew saved row 6 from textShadow',clear(48,56),{0x844b:b'\6\4'},{0x8508:b' '*128,0x8588:b'\6\4'}),
        ('4582','Restored row 6 below menu, retaining cursor',clear(48,56),{0x844b:b'\6\4'},{0x8508:b' '*128,0x844b:b'\6\4'}),
        ('4585','Rendered sixteen spaces from $978F in row 6',clear(48,56),{0x844b:b'\6\4'},{0x978f:b' '*16,0x844b:b'\6\4'}),
        ('4570','Cleared rightmost column on top eight lines and reset run flag',(b'\xff'*11+b'\xfe')*8+black[96:],{0x8a02:b'\0'},{0x8a02:b'\1'})]:
        check(k,memo,lcd,mem,patch,black=True)
    check('456D','First indicator update left $14, $78 and set bit 0 of $8A02',b'',{0x8476:b'\x14\x78',0x8a02:b'\1'})
    check('4573','Copied 128 textShadow bytes and cursor into cmdShadow',white,
          {0x966e:bytes(range(128))+b'\2\4'},{0x8508:bytes(range(128))})
    for k,start,finish,ticks in [('45BB',0,0,33),('45BE',4,0,50),('45C1',4,4,50),('45C4',0,12,50),('45C7',4,12,50)]:
        check(k,f'Cursor flags ${start:02X} → ${finish:02X}, timer 34 → {ticks}',b'',
              {0x844a:bytes([ticks]),0x89fc:bytes([finish])},{0x844a:b'\x22',0x89fc:bytes([start])})
    for k in ['496F','459D']:
        check(k,'HL just after 12 → DE=$32, HL points to 2'+(' and drew 2 to the left' if k=='459D' else ''),
              draw('2',18,16) if k=='459D' else white,{0x96f4:gap(2)},regs={'hl':0xa002},expect={'hl':0xa001,'de':50})
    check('4CB1','A=$31 → small digit 1, width 4 and six rows at $8462',white,
          {0x8462:bytes([4,0,4,12,4,4,14])},expect={'hl':0x8462})
    for k in ['4516','4519']:
        lcd=bytearray(draw('34',6,0))
        lcd[72]=0xa8|(lcd[72]&3)
        check(k,'DE=53, displayed ellipsis followed by right half 34, cursor after ellipsis',
              bytes(lcd),{0x844b:b'\0\1',0x96f4:gap(2)},patch={0x844b:bytes(2)},regs=dict(af=256,de=53))
