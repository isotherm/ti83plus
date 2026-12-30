"""Exercise gap-buffer primitives with one- and two-byte TI tokens."""
def editing(test,word):
    def state(left,right):
        return {0x96f4:word(0xa000)+word(0xa000+len(left))+word(0xa010-len(right))+word(0xa010),
                0xa000:left+b'.'*(16-len(left)-len(right))+right}
    for left,right in [(b'',b''),(b'abc',b''),(b'',b'123'),(b'abc',b'123'),(b'12345678',b'ABCDEFGH')]:
        data=state(left,right)
        for k,cond,what in [('4930',not left,'cursor at top'),('492D',not left+right,'no text on either side'),
                            ('492A',len(left+right)==16,'gap length zero')]:
            test(k,f'Z iff {what}, including empty, full and split buffers',ram=data,flags=(64,64*cond))
        for k,at_end in [('4921',True),('4927',False)]:
            s=left+right
            new=state(s,b'') if at_end else state(b'',s)
            mem={0x96f4:new[0x96f4]}
            if s: mem[0xa000 if at_end else 0xa010-len(s)]=s
            test(k,'Moved the gap to the '+('end' if at_end else 'beginning')+', preserving all text and bounds',
                 ram=data,memory=mem)
    for t in [b'1',b'\x5d\x02',b'\xbb\x13']:
        value=int.from_bytes(t,'big')
        n=len(t)
        start=0xa010-n
        name=t.hex().upper()
        for k in ('4915','4918','491B','491E'):
            test(k,f'Peeked ${name} into DE, HL on last byte. C marks two-byte token, NZ',
                 regs={'hl':start,'de':0xa010},ram=state(b'',t),expect={'hl':0xa00f,'de':value},
                 memory={0x96f4:state(b'',t)[0x96f4]},flags=(65,n-1))
        for k in ('4903','4906'):
            before,after=(state(t,b''),state(b'',t)) if k=='4903' else (state(b'',t),state(t,b''))
            test(k,f'Moved ${name} across gap, updated both pointers and returned token in DE',
                 ram=before,expect={'de':value},memory={0x96f4:after[0x96f4],start if k=='4903' else 0xa000:t},flags=(64,0))
        test('4909',f'Inserted DE=${name} before gap',regs={'de':value},ram=state(b'',b''),
             memory={0xa000:t+b'.',0x96f6:word(0xa000+n)},flags=(64,0))
        test('4912',f'Deleted ${name} by advancing tail {n} byte(s)',ram=state(b'A',t+b'0'),
             memory={0x96f8:word(0xa00f),0xa00f:b'0'})
        test('490F',f'Replaced a one-byte token with ${name}',regs={'de':value},ram=state(b'',b'12'),
             memory={0x96f6:word(0xa000+n)+word(0xa00f),0xa000:t,0xa00f:b'2'})
    for k in ('4903','4906','4915'):
        test(k,'Empty buffer returns Z with bounds unchanged',ram=state(b'',b''),flags=(64,64),
             memory={0x96f4:state(b'',b'')[0x96f4]})
    for n in (0,1):
        p=0xa010-n
        test('490C','Queued A and advanced ($86D9) only when space remained, carry on full',
             ram={**state(b'',b''),0x86d9:word(p)},memory={0x86d9:word(0xa010),0xa00f:b'4' if n else b'.'},flags=(1,1-n))
    for n in range(1,9):
        name=b'ABCDEFGH'[:n]+bytes(1)
        for k,p in [('42E8',0xa000),('42EB',0x8479)]:
            test(k,'A reports length for ASCII names of 1…8 bytes, HL restored',
                 ram={p:name},expect={'a':n,'hl':0xa000})
        test('48FA','ASCII name at $84C7 → length capped at five in A and BC',
             ram={0x84c7:name},expect={'a':min(5,n),'bc':min(5,n)})
    for k in ('4369','436C'):
        for tag,count,size in [(1,4,38),(2,0x0302,56),(13,3,56),(5,13,15),(4,12,14),(21,17,19)]:
            test(k,f'Type ${tag:02X}, '+('BC' if k=='4369' else 'word at HL')+f'=${count:04X} → DE={size} bytes, HL preserved',
                 regs={'af':tag<<8,'bc':count},ram={0xa000:word(count)},expect={'de':size,'hl':0xa000})
    for tag,size in [(0,9),(12,18),(0x80,9),(0x4c,18)]:
        test('436C',f'Type ${tag:02X} → DE={size}, ignoring upper tag bits',regs={'af':tag<<8},expect={'de':size})
    for n in (-1,0,1):
        ptr=0xa100+n
        test('4342','All three parser pointers move down by BC only when ($965B) > DE',
             regs={'bc':3},ram={0x965b:word(ptr)+word(0xa120)+word(0xa140)},
             memory={0x965b:b''.join(word(x-(3 if n>0 else 0)) for x in (ptr,0xa120,0xa140))})
        pointers=[0x84d3,0x84d5,0x84d7,0x84d9,0x84db,0x84eb,0x84ed,0x980a,0x9832,0x980c,0x9313,
                  0x9302,0x84e1,0x9306,0x9311,0x9708,0x84dd,0x918e,0x9192,0x84e5,0x84e7,0x9196,0x84df]
        for k,skip in [('4345',0),('4348',5)]:
            test(k,f'Adjusted {len(pointers)-skip} pointers by −BC only above DE, tested below, equal and above',
                 regs={'bc':3},ram={p:word(ptr) for p in pointers},
                 memory={p:word(ptr-(3 if n>0 and i>=skip else 0)) for i,p in enumerate(pointers)})

    for k in ('4CC3','4CE7'):
        test(k,'Saved penCol/penRow in $819B–C. Reset bits 1 of IY+42 and 7 of IY+52',
             ram={0x86d7:b'\x16\x19',0x8a1a:b'\x02',0x8a24:b'\x80'},
             memory={0x819b:b'\x16\x19',0x8a1a:b'\0',0x8a24:b'\0'})
    for k,n in [('4CD8',0),('4CD8',1),('4CFC',0),('4CFF',6)]:
        data=state(b'123',b'456')
        data.update({0x86e0:word(n),0x86d7:b'\x16\x19'})
        test(k,'For 123|456 '+(f'and errOffset={n}, ' if k=='4CD8' else '')+f'moved gap to offset {n}, preserved byte sequence',
             ram=data,memory={0x96f6:word(0xa000+n)+word(0xa00a+n),**({0xa000:b'123456'[:n]} if n else {}),
                              **({0xa00a+n:b'123456'[n:]} if n<6 else {})})
    for v in (0,2,7):
        ctx={0x8177:b'\x07\x0a',0x8198:bytes([v]),0x81b7:b'\x08',0x86d7:b'\x16\x19'}
        for k in ('4D11','4D14'):
            test(k,'No auto-scroll, A=$D6. Incremented line index, penCol ← 7 from $8177, penRow += 6',
                 regs={'af':0xd600},ram=ctx,memory={0x8198:bytes([v+1]),0x86d7:b'\x07\x1f'},
                 expect={'af':0xd600,'bc':0x1234,'de':0xa100,'hl':0xa000})
        test('4D1A','No auto-scroll. Decremented line index including 0→255 and moved pen up six pixels',
             ram=ctx,memory={0x8198:bytes([(v-1)%256]),0x86d8:b'\x13'},expect={'af':0x3411,'de':0xa100,'hl':0xa000})
        test('4D23','Preserved pen position, current line, AF and HL across remaining-line processing',
             ram=ctx,memory={0x8198:bytes([v]),0x86d7:b'\x16\x19'},expect={'af':0x3411,'hl':0xa000})
    test('4D17','For one line, staged words at $81B5 and $81B3 into OP1, E=$80+[$8178], BC=6',
         ram={0x81b3:b'CDAB\x01',0x8178:b'\x0a'},memory={0x8478:b'ABCD'},expect={'de':0xa18a,'bc':6})
    test('4D50','Empty masks, set bit 1 and cleared bit 2 of IY+44, other tested bits unchanged',
         ram={0x8a1c:b'\x1c'},memory={0x8a1c:b'\x1a'})
    test('4DAD','With IY+44 bits 3 and 4 set, shifted seven saved bytes down one slot without refilling',
         ram={0x8a1c:b'\x18',0x811a:b'abcdefgh'},memory={0x811a:b'bcdefghh'})
    test('4D9E','Buffer mode. Merged source bits $A0 under mask $F0 with low bits of $35 in C, preserved HL',
         regs={'af':0xa500},ram={0xa000:b'\xf0',0x8a2c:b'\x01',0x8661:word(0xa100),0xa100:b'\x35'},
         expect={'hl':0xa000,'bc':0x12a5})
    test('50B6','Delay loop before battery check left HL=$8000, BC=0 and set IY+24 bit 5',
         expect={'hl':0x8000,'bc':0},memory={0x8a08:b'\x20'})
