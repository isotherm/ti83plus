"""Display oracles in logical coordinates, independent of firmware byte loops."""
def graphics(test):
    blank=bytes(768)
    black=b'\xff'*768
    base={0x8da1:bytes([0,0,64,96,95,94]),0x97a6:b'\x08'}
    def bitmap(points,bg=False):
        buf=bytearray(black if bg else blank)
        for x,y in points:
            buf[12*y+x//8]^=128>>(x%8)
        return bytes(buf)
    def screen(k,note,regs,expected,extra=None,start=False,buffer=True):
        ram={**base,0x9340:black if start else blank,**(extra or {})}
        test(k,note,regs=regs,ram=ram,display=expected,black=start,
             memory={0x9340:expected} if buffer else {})
    for k,flag in [('4840',16),('4843',128),('4846',32),('4849',64)]:
        test(k,f'Graph mode nibble ← ${flag:02X}, redraw requested',ram={**base,0x89f2:bytes([32 if flag==16 else 16])},
             memory={0x89f2:bytes([flag]),0x89f3:b'\x01'})
    for x in (0,7,8,94,95,96):
        for y in (0,1,63,64):
            for k,inside in [('4C60',x<95 and 1<=y<64),('4D98',x<96 and y<64)]:
                test(k,'At width 96, carry outside '+('B=0…94, C=1…63' if k=='4C60' else 'B=0…95, C=0…63')+
                     '. Tested both edges and adjacent out-of-range coordinates',
                     regs={'bc':256*x+y},ram=base,flags=(1,int(not inside)),expect={'a':52,'hl':0xa000})
            if x<96 and y<64:
                test('4C63','HL = 12·(63−C) + floor(B/8), A = $80 shifted right by B mod 8. Checked both LCD commands',
                     regs={'bc':256*x+y},ram=base,expect={'a':128>>(x%8),'hl':12*(63-y)+x//8,'de':0xa100},
                     memory={0x844f:bytes([32+x//8]),0x8451:bytes([191-y])})
    for x,y in [(3,4),(95,0),(0,63)]:
        for d in [0,1,2]:
            start=d==0
            screen('47E3',f'D={d}, B={x}, C={y} with fullScrnDraw. Checked all LCD and graph bytes',
                   {'bc':x*256+y,'de':d<<8},bitmap([(x,63-y)],start),{0x8a1b:b'\x04'},start)
    for k in ('47DD','47E0','503B'):
        for a,b in [(3,10),(10,3)]:
            screen(k,'Horizontal line from (3,4) to (10,4) in both directions. Both endpoints included on LCD and in graph buffer',
                   {'hl':0x100,'bc':a*256+4,'de':b*256+4},bitmap((x,59) for x in range(3,11)))
    for k in ('4D5C','4D5F','4D62','4D7D','4D86','4D8C'):
        border=k in ('4D7D','4D86','4D8C')
        start=k in ('4D5C','4D86')
        for top,left,bottom,right in [(2,5,5,12),(12,17,17,20)]:
            expected=bitmap(((x,y) for y in range(top,bottom+1) for x in range(left,right+1)
                    if not border or x in (left,right) or y in (top,bottom)),start)
            screen(k,f'Rows {top}…{bottom}, columns {left}…{right} inclusive. Checked '+('perimeter' if border else 'area')+
                   ' and untouched pixels across LCD and graph buffer',
                   {'hl':top*256+left,'de':bottom*256+right},expected,start=start)
    for k in ('4540','4543','4546','4549'):
        test(k,'Cleared all 768 LCD bytes from black in full screen mode'+
             (', blanked 128 textShadow cells with appTextSave' if k in ('4546','4549') else ''),
             ram={**base,0x89fd:b'\x02',0x8508:b'X'*128},black=True,display=blank,
             memory={0x8508:b' '*128} if k in ('4546','4549') else {})
    for k in ('486A','4870','5071'):
        data=bytes((i*17+13)%256 for i in range(768))
        screen(k,'Compared all 768 LCD bytes to a nonuniform source at $9340, source preserved',
               {'hl':0x9340,'bc':0x4000},data,{0x9340:data})
    test('4C7B','Captured all 64 black LCD rows into HL buffer, preserving end guard',
         regs={'hl':0xa000},ram=base,display=black,black=True,memory={0xa000:black+b'\0'})
    for k,lines in [('4501',[112,136,136,248,136,136,136]),('455E',[0,64,160,224,160,160])]:
        data=bytearray(768)
        for y,bits in enumerate(lines): data[12*y]=bits
        test(k,'Rendered character A at origin. Checked glyph pixels and all surrounding LCD bytes',
             regs={'af':0x4100},ram=base,display=bytes(data))
    screen('5038','Direct no-hook point entry set pixel (3,4) in both LCD and graph buffer',
           {'bc':0x0304,'de':0x0100},bitmap([(3,59)]))
    from probes import real,word,op
    def pack(*v):return b''.join(map(real,v))
    graph={0x8a1b:b'\4',0x8d18:bytes([4,3,4,3]),0x8f50:pack(-20,74,2,-10,52,3),
           0x9152:real(1)*4,0x8e6a:pack(-20,0),0x9824:word(0xa224),0xa200:pack(-18,-7,-14,-7),
           op(1):real(-14),op(2):real(-7),op(3):real(-18),op(4):real(-7)}
    for k in ['4D95','4E67','48A6','48A9']:
        vertical=k in ('4D95','48A9')
        x=6 if k=='48A9' else 3
        points=[(x,y) for y in range(63)] if vertical else [(j,59) for j in range(95)]
        source={'4D95':'B=3','4E67':'curGY2=4','48A6':'OP1=−7','48A9':'OP1=−14'}[k]
        screen(k,source+' produced a complete '+('vertical line, y=1…63' if vertical else 'horizontal line, x=0…94')+
               ' on LCD and in plotSScreen',{'af':256,'bc':0x0304},bitmap(points),
               {**graph,op(1):real(-7 if k=='48A6' else -14)})
    for k in ['4795','4798','479B','48AC','48AF']:
        erase=k in ['4795','48AF']
        from_op=k=='4798'
        result=bitmap([(x,59) for x in range(2,7)],erase)
        test(k,('OP3/4 and OP1/2' if from_op else 'Four stacked reals')+' from (−18,−7) to (−14,−7) → '+
             ('erased' if erase else 'drew')+' x=2…6 at y=4. '+('Preserved FPS' if from_op else 'Popped 36 bytes'),
             regs={'af':256},ram={**base,**graph,0x9340:black if erase else blank},display=result,black=erase,
             memory={0x9340:result,0x9824:word(0xa224 if from_op else 0xa200)})
    for k in ['47F2','47F5','4DC8','48B2','4C39']:
        stack=k in ['47F5','48B2']
        direct=k=='4C39'
        loc='BC=$0604' if direct else ('Top pair of FPS reals' if stack else 'OP1 and OP2')+' (−14,−7)'
        img=bitmap([(6,59)])
        test(k,loc+' set (6,4) in graph RAM and on LCD. '+('Popped 18 bytes' if stack else 'Retained FPS'),
             regs={'af':256,'bc':0x604,'de':0},ram={**base,**graph},display=img,
             memory={0x9340:img,0x9824:word(0xa212 if stack else 0xa224)})
    for a in [0,1]:
        points=[(x,y) for x in range(2,5) for y in range(58,61) if (x==3 or y==59 if a else (x,y)!=(3,59))]
        screen('4888','A=0 hollow 3×3 square, A=1 plus centered on curGX=3 and curGY=4',
               {'af':a<<8},bitmap(points),graph)
    for b in [2,3,4,5]:
        screen('4D92','Style $9668=0, limit $966D=9. Odd B draws column B from C=4 through 8. Even B leaves both buffers blank',
               {'bc':b*256+4},bitmap([(b,63-y) for y in range(4,9)] if b%2 else []),{**graph,0x966d:b'\x09'})
    for v in [0,1]:
        img=bitmap([(7,6)] if v else [])
        test('48B5','Stacked row 6 and column 7. Returned pixel in A for both values, popped two reals',
             ram={**base,**graph,0xa212:pack(6,7),0x9340:img},display=blank,expect={'a':v},memory={0x9824:word(0xa212)})
    screen('48B8','B=1, stacked row 6 and column 7. Set LCD pixel (7,6) and matching graph bit',
           {'bc':0x100},bitmap([(7,6)]),{**graph,0xa212:pack(6,7)})
    screen('4BD3','Copied nonuniform 768-byte graph buffer to LCD',{},bytes(range(256))*3,{**graph,0x9340:bytes(range(256))*3})
    for x,y in [(0,1),(8,2),(16,63)]:
        expected=bytearray(blank)
        for i,v in enumerate([170,85]):
            if i+y<64:expected[12*(i+y)+x//8]=v
        screen('4D9B','HL points to height 2, width 8 bitmap AA 55. D=row and E=column. Checked clipping at row 63',
               {'de':y*256+x},bytes(expected),{**graph,0xa000:bytes([2,8,170,85])})
    screen('4D89','HL=(2,5) DE=(5,14) inclusive. Tiled 2×8 pattern AA 55 from $8660, clipped final repetition',
           {'hl':0x205,'de':0x50e},bitmap([(x,y) for y in range(2,6) for x in range(5,15) if (x+y)%2]),
           {0x8660:bytes([2,8,170,85])},buffer=False)
    test('4DC5','LCD commands $20 and $84. Four mask triplets FF A5 55 on blank background wrote A0 four times and saved four zeros',
         regs={'af':0x2000},ram={**base,0x8100:b'\x84',0xa000:bytes([255,165,85])*4,0xa100:b'XXXXX'},
         memory={0xa100:bytes(4)+b'X'},expect={'de':0xa104,'hl':0xa00c},display=bytes(53)+b'\xa0'*4+bytes(711))
    test('4C42','Width 4 small glyph at HL. Drew digit 1 at (16,8), advanced four pixels and retained HL',
         ram={**base,0x86d7:b'\x10\x08',0xa000:bytes([4,0,4,12,4,4,14])},
         memory={0x86d7:b'\x14\x08'},expect={'hl':0xa000},
         display=bitmap([(x,9+y) for y in range(5) for x in ([16,17,18] if y==4 else [16,17] if y==1 else [17])]))
    test('4807','Cleared trace bits $34 at $8A07 and $10 at $8A0E and zeroed curGStyle',
         ram={0x8a07:b'4',0x8a0e:b'\x10',0x8d17:b'X'},memory={0x8a07:b'\0',0x8a0e:b'\0',0x8d17:b'\0'})
    test('4C72','DE points to nine-byte real zero destination, both guards retained',
         ram={0xa0ff:b'X'*11},memory={0xa0ff:b'X'+real(0)+b'X'})
