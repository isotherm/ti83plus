"""Independent arithmetic, storage, operand stack and display fixtures."""
from pathlib import Path

def add_cases(test, op, word, real):
    raw=Path('.cache/ti83plus.rom').read_bytes()
    for id,n in [('4162',9),('416B',7)]:
        data=bytes(range(1,n+2))
        test(id,f'Copied {n} bytes from HL to DE, checked the following guard and both pointers',
             ram={0xa000:data},memory={0xa100:data[:n]+bytes(1)},expect={'hl':0xa000+n,'de':0xa100+n})
    test('4183','Copied nine OP1 bytes to DE without copying the tenth',
         ram={op(1):b'0123456789'},memory={0xa100:b'012345678\0'})
    test('417D','Loaded adjacent nine-byte values at HL into OP1 and OP2',
         ram={0xa000:real(5)+real(6)},memory={op(1):real(5),op(2):real(6)})
    test('4192','A=$45 → OP2=4.5, packed digits in A',regs={'af':0x4500},
         memory={op(2):bytes.fromhex('008045')+bytes(6)})
    test('41C2','Stored real zero in ten bytes at HL',ram={0xa000:b'Z'*11},
         memory={0xa000:real(0)+b'\0Z'})
    for id,n in [('41D1',3),('41D1',256),('4C30',6),('4C33',8)]:
        test(id,f'Filled {n} bytes at HL with '+('$34' if id=='4C33' else 'zero'),
             regs={'bc':(n%256)<<8 if id=='41D1' else n},ram={0xa000:b'Z'*(n+1)},
             memory={0xa000:(b'4' if id=='4C33' else b'\0')*n+b'Z'})
    for id,n in [('4222',5),('43D5',9)]:
        a,b=b'abcdefghijk',b'1234567890!'
        test(id,f'Exchanged {n} bytes at HL and DE, advancing both',
             regs={'bc':0x500},ram={0xa000:a,0xa100:b},
             memory={0xa000:b[:n]+a[n:],0xa100:a[:n]+b[n:]},expect={'hl':0xa000+n,'de':0xa100+n})
    for id,n,left,insert in [('41DA',9,0,0),('41DD',9,0,7),('41E0',8,0,0),
                             ('41E3',7,0,7),('41E6',8,1,0),('41E9',7,1,7)]:
        seq='123456789012345678'[:2*n]
        out=(seq[1:]+str(insert)) if left else str(insert)+seq[:-1]
        test(id,f'Shifted {n} bytes one nibble '+('left' if left else 'right')+
             f', inserted {insert}, advanced HL '+('backward' if left else 'forward'),
             regs={'af':0x700,'hl':0xa000+(n-1 if left else 0)},
             ram={0xa000:bytes.fromhex(seq)},memory={0xa000:bytes.fromhex(out)},
             expect={'hl':0x9fff if left else 0xa000+n,'a':int(seq[0] if left else seq[-1])})
    for id,n,subtract in [('41FB',8,False),('41FE',7,False),('4201',8,True),('4204',7,True)]:
        def bcd(v):
            return bytes.fromhex(f'{v%10**(2*n):0{2*n}d}')
        for x,y in [(9999,1),(1,2),(10**(n*2)-1,9)]:
            carry=int(n==7)
            result=x+(-1 if subtract else 1)*(y+carry)
            test(id, f'Packed decimal {n*2}-digit '+('subtraction' if subtract else 'addition')+
                 (' with incoming carry' if carry else '')+', checked wrap, carry and pointers',
                 regs={'hl':0xa000+n-1,'de':0xa100+n-1,'af':carry},
                 ram={0xa000:bcd(y),0xa100:bcd(x)},memory={0xa100:bcd(result),0xa000:bcd(y)},
                 expect={'de':0xa0ff,'hl':0x9fff},flags=(1,int(not 0<=result<10**(2*n))))
    for id in ('41F2','41F5','41F8'):
        test(id,'Propagated packed decimal carry from $99 to preceding byte',
             regs={'bc':0x300,'af':1 if id=='41F8' else 0x100,'hl':0xa001},
             ram={0xa000:bytes.fromhex('1299')},memory={0xa000:bytes.fromhex('1300')})
    for id,ptr in [('427C',91),('427F',82),('4288',88),('428B',89),('428E',84),('4291',65)]:
        test(id,f'OP1 holds a real variable name with character ${ptr:02X}',regs={'af':65<<8},
             ram={op(1):bytes([255])*9},memory={op(1):bytes([0,ptr,0])})
    for id,tag in [('4282','036201'),('4285','006221')]:
        test(id,'Constructed OP1 prefix '+tag, memory={op(1):bytes.fromhex(tag)})
    for id,mask,values in [('42BE',255,(1,13)),('42C4',31,(3,11)),('42A3',255,raw[0x17aa:0x17b4])]:
        for x in sorted({0,1,2,3,11,13,35,43,255,*values}):
            test(id,'Tested A'+(' masked to five bits' if mask==31 else '')+
                 ' for membership in '+', '.join(f'${v:02X}' for v in values)+' using Z',
                 regs={'af':x*256},flags=(64,64*((x&mask) in values)))
    for id in ('4225','4255'):
        for x in (0,128):
            test(id, 'Z tracks '+('zero OP1 and OP2 leading digits' if id=='4225' else 'a clear OP2 sign bit'),
                 ram={op(2)+(2 if id=='4225' else 0):bytes([x])},flags=(64,64*(x==0)))
    test('42A9','A=3 skipped two length-prefixed entries at $8DA9',regs={'af':0x300},
         ram={0x8da9:b'\x02\0xy\x01\0z'},expect={'hl':0x8db0})
    for id in ('42C1','42FD','448C'):
        test(id,'Accepted HL=999 with space between FPS and OPS',
             regs={'hl':999},flags=(1,int(id=='42C1')))
    for fps,ops in [(0xa200,0xb000),(0xa200,0xa1ff),(0xa200,0xa200)]:
        test('42E5','HL = max(0, OPS − FPS + 1) for separated, adjacent and equal pointers',
             ram={0x9824:word(fps),0x9828:word(ops)},expect={'hl':max(0,ops-fps+1)})
    for id,n in [('4396',-18),('4399',-9),('439C',-3),('439F',-27),('43A2',-3),('43A5',27),('43A8',3)]:
        test(id,f'With count 3 where applicable, FPS changed by {n:+} bytes',
             regs={'hl':3,'de':3,'bc':3},memory={0x9824:word(0xa200+n)})
    for id,src,dst,n in [('4393',0xa1f7,0xa100,-9),('43BD',0xa000,0xa200,9),
                         ('436F',0xa1ee,op(1),-18),('4372',0xa1ee,0xa100,-18),('4375',0xa000,0xa100,0)]:
        memory={dst:real(7),0x9824:word(0xa200+n)}
        if n in (-18,0):
            memory[dst+11]=real(8)
        test(id,f'${src:04X} → ${dst:04X}'+(' with 11-byte destination stride' if n in (-18,0) else '')+
             f', FPS change {n:+}',ram={src:real(7)+real(8)},memory=memory)
    for id,depth in [('440B',3),('4426',0),('4435',1),('443E',2),
                     ('444D',0),('445F',1),('446E',2),('447A',3)]:
        src,dst=0xa200-9*(1+depth),0xa100
        if id>='444D':src,dst=dst,src
        test(id,f'${src:04X} → ${dst:04X}, nine bytes at FPS=$A200, DE=$A100',
             ram={src:real(9)},memory={dst:real(9),0x9824:word(0xa200)})
    test('4405','Copied slots FPS−36 and FPS−27 to OP1 and OP2',
         ram={0xa1dc:real(6)+real(7)},memory={op(1):real(6),op(2):real(7)})
    for id,src,dst in [('4429',0x9ff7,0xa100),('4450',0xa100,0x9ff7)]:
        test(id,f'${src:04X} → ${dst:04X} with HL=$A000, DE=$A100 and C=9',
             regs={'bc':9},ram={src:real(3)},memory={dst:real(3)})
    for id in ('44E3','44E6'):
        before=b'old' if id=='44E6' else b''
        test(id,'Copied through NUL, HL and DE stopped on the terminators',
             ram={0xa000:b'abc\0',0xa100:b'old\0xxZ'},memory={0xa100:before+b'abc\0'},
             expect={'hl':0xa003,'de':0xa103+len(before)})
    for i in (0,1,7,8,15,255):
        test('44E9','Indexed the bitset at HL by A. HL identifies the byte, A holds the one-bit mask, Z reports absence',
             regs={'af':i<<8},ram={0xa000:b'\xaa'*32},expect={'a':1<<(i%8),'hl':0xa000+i//8},flags=(64,64*(i%2==0)))
    test('454C','Filled all 128 textShadow bytes with spaces',memory={0x8508:b' '*128})
    test('4558','Cursor moved to winTop=3, column 0',ram={0x97a5:b'\3',0x844b:b'\7\6'},memory={0x844b:b'\3\0'})
    test('455B','Row 3, column 5 → HL=textShadow+53',ram={0x844b:b'\3\5'},expect={'hl':0x8508+53})
    test('4576','Saved cursor, window top, alpha byte and isolated insert bit at $8588',
         ram={0x844b:b'\3\5',0x97a5:b'\2',0x8a02:b'\7',0x89f5:b'\xff'},
         memory={0x8588:b'\3\5\2\7\x10'})
    for id in ('450D','4510','4513'):
        test(id,'Zero length consumed only the prefix',ram={0xa000:b'\0Z'},expect={'hl':0xa001})
    for id in ('4504','4510','452E','4531','453A'):
        target={'4504':(2,4),'4510':(2,6),'452E':(3,0),'4531':(3,3),'453A':(1,3)}[id]
        test(id,f'Cursor (2,3) → {target} in a full-height window',
             ram={0x844b:b'\2\3',0x97a6:b'\x08',0xa000:b'\3abc'},memory={0x844b:bytes(target)})
