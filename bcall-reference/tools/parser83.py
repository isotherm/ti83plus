"""Parser lookahead, delimiters, operator/number stacks and error exits."""
def parser83(test,op,real,word):
    handler={0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')}
    def fail(k,note,code,patch=None,**kw):
        test(k,note+f' → error ${code:02X}',ram={**handler,**(patch or {})},error=True,
             expect={'a':code},memory={0x86dd:bytes([code])},**kw)
    for k,code in [('4D41',0xab),('4D44',0xac)]:
        fail(k,'Unwinds to saved handler and stores errNo',code)
    for a in range(256):
        low=a&15
        regs={'af':a<<8}
        if low<5 or 11<=low<=13 or a==255:
            test('4B0A','All 256 inputs. Returns A mod 16 for low nibbles 0–4 and 11–13. $FF preserved',
                 regs=regs,expect={'a':a if a==255 else low})
        else:
            fail('4B0A','Low nibbles 5–10, 14 and 15 except $FF',0x89,regs=regs)
    def stream(data):
        return {0x965b:word(0xa000)+word(0x9fff)+word(0x9fff+len(data)),0xa000:data}
    for a in [0,0x2b,0x3e,0x3f,0x41,0x5d]:
        end=a in (0,62,63)
        p=stream(bytes([a,65]))
        for k in ('4B2B','4B37','4B70','4B73'):
            step=k in ('4B70','4B73')
            test(k,('Advanced' if step else 'Peeked without moving')+' at $965D. BC points to byte and A holds token'+
                 (', Z iff $00, $3E or $3F' if k=='4B37' else ''),ram=p,expect={'a':a,'bc':0xa000},
                 flags=(64,64*end) if k=='4B37' else None,memory={0x965d:word(0x9fff+step)})
        for k in ('4B13','4B16','4B19','4B1C','4AAD'):
            comma=k in ('4B19','4B1C')
            source='Next byte' if k in ('4B13','4B19','4AAD') else 'A'
            regs={'af':a<<8}
            if (end if k=='4AAD' else a==43 if comma else not end):
                test(k,source+(' is comma' if comma else ' is terminator' if end else ' is not a terminator'),
                     regs=regs,ram=p,expect={'a':a},memory={0x965d:word(0xa000 if k in ('4B13','4B19') else 0x9fff)})
            else:
                fail(k,source+(' is terminator' if end else ' is not a terminator' if k=='4AAD' else ' is neither comma nor terminator'),
                     0x8a if end else 0x88,p,regs=regs)
    for k in ['4B70','4B73','4B2B']:
        test(k,'Past inclusive end at $965F, A=0 and carry set even with nonzero byte',
             ram={**stream(b''),0xa000:b'X'},expect={'a':0},flags=(1,1))
    for n in [0x5a67,0x5a5f,0x5a66,0x1234]:
        test('4B3D','Z for parser continuations BC=$5A67 and $5A5F, NZ for $5A66 and $1234',
             regs={'bc':n},flags=(64,64*(n in (0x5a67,0x5a5f))))
        test('4B5B','Pushed BC little-endian to OPS−1..OPS. Decremented OPS by two',
             regs={'bc':n},memory={0xafff:word(n),0x9828:word(0xaffe)},expect={'hl':0xaffe})
        test('4B5E','Popped little-endian BC from OPS+1, incremented OPS by two',
             ram={0xb001:word(n)},expect={'bc':n,'hl':0xb002},memory={0x9828:word(0xb002)})
        test('4B61','Wrote A to OPS then decremented OPS',regs={'af':n},memory={0xb000:bytes([n>>8]),0x9828:word(0xafff)})
        test('4B10','For D other than $11, pushed OP1 onto FPS and D onto OPS. Cleared $89F7 bit 0',
             regs={'de':n},ram={op(1):real(37),0x89f7:b'\1'},memory={0xa200:real(37),0x9824:word(0xa209),
             0x9828:word(0xafff),0xb000:bytes([n>>8]),0x89f7:b'\0'})
    test('4AA7','Saved nine bytes of parser state on FPS and cursor offset 5 on OPS',
         ram={0x9652:b'ABCDEFGHI'+word(0xa000)+word(0xa005)},memory={0x9824:word(0xa209),0xa200:b'ABCDEFGHI',
         0x9828:word(0xaffe),0xafff:word(5)})
    for a in [65,88,90]:
        for k in ['4B2E','4B31','4B34']:
            test(k,('Fetched name from stream' if k=='4B2E' else 'Took name from A')+
                 ', built real variable descriptor in OP1 and peeked following token',
                 regs={'af':a<<8},ram={**stream(bytes([a,63])),op(1):real(7)},
                 memory={op(1):bytes([0,a])+bytes(7),0x965d:word(0xa000 if k=='4B2E' else 0x9fff)},
                 expect={'a':63 if k=='4B2E' else a})
    for k in ['4B49','4B4C','4B4F']:
        for sep in [43,17,62]:
            stop={43:k=='4B4F',17:k!='4B4C',62:k!='4B4C'}[sep]
            test(k,f'A ${sep:02X} B $3F. Returned BC at '+('separator' if stop else '$3F')+', preserved cursor',
                 ram=stream(bytes([65,sep,66,63])),expect={'bc':0xa001 if stop else 0xa003},memory={0x965d:word(0x9fff)})
    for sep in [62,63]:
        test('4B6D',f'Found ${sep:02X} after three bytes. HL=3 and cursor on last preceding byte',
             ram=stream(bytes([65,43,66,sep])),expect={'hl':3,'a':sep},memory={0x965d:word(0xa002)})
    for k,limit in [('4B43',99),('4B46',17)]:
        for n in [1,limit,limit+1]:
            regs={'hl':17}
            if n>limit:fail(k,f'OP1 above {limit}',0x8c,{op(1):real(n)},regs=regs)
            else:test(k,f'OP1 → DE, HL={limit}−DE'+(' for caller limit 17' if limit==17 else ' for fixed limit 99'),
                      ram={op(1):real(n)},regs=regs,expect={'de':n,'hl':limit-n})
    for n in [1,7,-7]:
        test('4B55','Stored OP1 at (HL), Z indicates old value equaled new value',
             ram={op(1):real(7),0xa000:real(n)},memory={0xa000:real(7)},flags=(64,64*(n==7)))
    for k in ('4B67','4B40'):
        data={op(1):b'\0Q'+bytes(9)}
        if k=='4B67':fail(k,'Undefined real Q',0x8d,data,home='closed')
        else:test(k,'Undefined real Q returns carry without erasing the name',home='closed',ram=data,memory=data,flags=(1,1))
    for n in [0,2,3,5,6,12,21,22,23]:
        test('4363','(HL) type, Z for $05, $06, $15, $16 and $17. NZ for real, matrix, equation and complex',
             ram={0xa000:bytes([n])},flags=(64,64*(n in (5,6,21,22,23))))
    for src,dst in [('00800123400000000000','007f1234000000000000'),('00800001230000000000','007d1230000000000000'),
                    ('00809999999999999950','00811000000000000000'),('80801234567891234549','80801234567891234500')]:
        test('4087','Left-normalized OP1 by BCD digits. Guard $49 truncates, $50 rounds through all nines and raises exponent',
             ram={op(1):bytes.fromhex(src)},memory={op(1):bytes.fromhex(dst)})
    for n in [0,1,2,3]:
        test('4C00','Set $89F3 bit 0. Also set $8A07 bit 1 and $8A03 bit 6 only if $89F3 bit 1 was clear',
             ram={0x89f3:bytes([n])},memory={0x89f3:bytes([n|1]),0x8a03:bytes([0 if n&2 else 64]),0x8a07:bytes([0 if n&2 else 2])})
    test('4F45','With $89F2 bit 2 clear, enabled scrolling at $89FD bit 2 without changing graph style',
         ram={0x8d17:b'Q'},memory={0x8d17:b'Q',0x89fd:b'\4'})
    test('4F2A','Zeroed environment, helper returned NZ with A=$FF. OP1 type overwritten with $FF, no link bytes',
         ram={op(1):real(7)},peer=(b'',b'',0),expect={'a':255},flags=(64,0),memory={op(1):b'\xff'+real(7)[1:]})
    test('4D68','Empty masks, cleared temporary bits 2 and 3 at $8A1C and $8A1D, returned to first mask',
         ram={0x8a1c:b'\4\x08'},memory={0x8a1c:b'\0\0'},expect={'hl':0x8102})
