"""SDK-derived hypotheses checked against independent values and byte layouts."""
import math
from pathlib import Path

def sdkcases(test,op,real,word):
    err={0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')}
    for k in ('4AB3','4AB6','42D9','42DC'):
        for a in [2,3,4,5,9,10,17]:
            p=0x8a3a+(a-2)*9
            store=k=='42D9'
            ram={0x89f9:b'@',p-1:b'X'+real(37)+b'Y',op(1):real(6)}
            if k.startswith('4A'):
                test(k,'Stat token A → HL=$8A3A+9·(A−2), tested seven tokens with statistics enabled',
                     regs={'af':a<<8},ram=ram,expect={'hl':p})
            else:
                test(k,('Stored OP1 into' if store else 'Recalled OP1 from')+' statVars+9·(A−2). Both guards preserved',
                     regs={'af':a<<8},ram=ram,memory={op(1):real(6 if store else 37),p-1:b'X'+real(6 if store else 37)+b'Y'})
    test('4AB3','With $89F9 bit 6 clear even token 2 raises $8D',regs={'af':512},ram=err,error=True,expect={'a':141})
    for a,p,name in [(2,0x8f62,'Xscl'),(3,0x8f7d,'Yscl'),(10,0x8f50,'Xmin'),(11,0x8f59,'Xmax'),
                     (12,0x8f6b,'Ymin'),(13,0x8f74,'Ymax'),(14,0x8fa1,'Tmin'),(15,0x8faa,'Tmax')]:
        for k in ('4AB9','4ABC','4AE6'):
            regs={'af':a<<8}
            if k=='4AB9':
                test(k,f'A=${a:02X} ({name}) → HL=${p:04X}',regs=regs,expect={'hl':p})
            else:
                store=k=='4ABC'
                test(k,f'A=${a:02X} ({name}) '+('stores OP1' if store else 'recalls to OP1')+f' at ${p:04X}',
                     regs=regs,ram={p:real(5),op(1):real(8)},memory={p if store else op(1):real(8 if store else 5)})
    for a,res in [(112,6),(113,2),(130,8),(131,2),(240,16)]:
        test('4663',f'A=${a:02X}, stacked 4 and OP1=2 → {res}, popped one real',regs={'af':a<<8},
             ram={0xa1f7:real(4),op(1):real(2)},memory={op(1):float(res),0x9824:word(0xa1f7)})
    for a,res in [(194,math.sin(4)),(196,math.cos(4)),(188,2),(176,-4)]:
        test('4672',f'A=${a:02X}, OP1=4 → {res:.12g} with radians selected',
             regs={'af':a<<8},ram={op(1):real(4)},memory={op(1):float(res)})
    for k,a,args,res in [('4675',0xe9,[1,0,1],math.exp(-0.5)/math.sqrt(2*math.pi)),
                         ('467B',0xde,[-1,1,0,1],math.erf(1/math.sqrt(2)))]:
        test(k,f'A=${a:02X}, normal distribution arguments {args} → {res:.10g} (relative tolerance {2e-8 if k=="467B" else 2e-11:g}). Earlier arguments removed from FPS',
             regs={'af':a<<8},ram={0xa200:b''.join(map(real,args[:-1])),op(1):real(args[-1]),0x9824:word(0xa200+9*(len(args)-1))},
             memory={op(1):((res,2e-8) if k=='467B' else res),0x9824:word(0xa200)})
    test('467E','Unsupported operation $00 rejected with $8A before consuming arguments',regs={'af':0},ram=err,error=True,expect={'a':0x8a})
    def c(n):return bytes([12])+real(n)[1:]
    for z in [2+0j,1j,1+1j]:
        for k,result in [('4EAC',z**0.5),('4EB2',2**z)]:
            test(k,f'Stacked 2+0i, operand {z} → {result:.10g}. Popped both components',
                 ram={0xa1ee:c(2)+c(0),op(1):c(int(z.real)),op(2):c(int(z.imag))},
                 memory={op(1):result.real,op(2):result.imag,0x9824:word(0xa1ee)})
    for v,num,den in [('007f50000000000000',1,2),('807f12500000000000',-1,8)]:
        test('4657',f'Converted {num/den} to OP1={num} and OP2={den}, carry clear',
             ram={op(1):bytes.fromhex(v)},memory={op(1):real(num),op(2):real(den)},flags=(1,0))
    test('4657','Integer 123 returned carry with OP1 unchanged',ram={op(1):real(123)},memory={op(1):real(123)},flags=(1,1))
    for n in [0,1,2,7,12345]:
        seeds=(40014*n,n) if n else (12345,67890)
        test('4B7C','Zero initializes 12345 and 67890. For 1, 2, 7, 12345 the seeds are 40014·n and n, OP1 preserved',
             ram={op(1):real(n)},memory={0x9640:real(seeds[0])+real(seeds[1]),op(1):real(n)})
        if not n:continue
        x,y=40014*n%2147483563,40692*n%2147483399
        test('4B79','Equal seeds 1, 2, 7, 12345. Checked both state updates and normalized difference',
             ram={0x9640:real(n)*2},memory={0x9640:real(x)+real(y),op(1):((x-y)%2147483562)/2147483562})
    for k in ['4990','4993','4999','50AA']:
        for f,s in [(0,b'123'),(1,b'1.23\x1b2'),(3,b'123\x1b0')]:
            sign=b'\xb0' if k=='4993' else b'\x1a'
            if k in ('4990','4993'):s=b'123'
            test(k,f'−123 width 10, format and override ${f:02X} → OP3 {(sign+s).hex().upper()} then NUL, BC={len(s)+1}',
                 regs={'af':0xa00},ram={op(1):real(-123),0x97b0:b'\xff',0x89fa:bytes([f,f])},
                 memory={op(3):sign+s+b'\0'},expect={'bc':len(s)+1})
    test('4996','Rectangular −123+4i → seven display bytes at fmtString followed by NUL, HL points to result',
         regs={'af':0xa00},ram={op(1):bytes([140])+real(-123)[1:],op(2):c(4),0x97b0:b'\xff',0x89fb:b'@'},
         memory={0x97b1:b'\x1a123+4\xd7\0'},expect={'hl':0x97b1,'bc':7})
    test('49FC','Full screen attributes at $8DA2, height 64, width 96, width minus one and two',
         ram={0x8da2:b'XXXXXX'},memory={0x8da2:bytes([0,64,96,95,94,88])})
    for glyph,raw in [('1','0400040c04040e00'),('A','0400040a0e0a0a00'),('i','0200020002020200'),(' ','0100000000000000')]:
        record=bytes.fromhex(raw)
        reg={'hl':ord(glyph)*8,'af':0x3a00}
        test('4783',f'HL=8 × ${ord(glyph):02X}, copied eight font bytes to $8462 and returned its address',
             regs=reg,memory={0x8462:record},expect={'hl':0x8462})
        test('4786',f'HL=8 × ${ord(glyph):02X}, width {record[0]} returned in B. A stayed $3A despite SDK',
             regs=reg,expect={'a':0x3a,'b':record[0],'hl':0x4e74+reg['hl']})
    for n in [0,392,65535]:
        test('4507','Unsigned HL → five columns, space padded, tested zero, 392 and 65535',
             regs={'hl':n},ram={0x89fd:b'\2',0x97a6:b'\x08'},memory={0x8508:f'{n:5d}'.encode(),0x844b:b'\0\5'})
    test('45B5','With shadow enabled, right aligned Done in columns 12–15',
         ram={0x89fd:b'\2',0x97a6:b'\x08'},memory={0x8514:b'Done'})
    for key,s in [(0x8e,b'0'),(0x8f,b'1'),(0xb7,b'sin('),(0x80,b'+')]:
        test('45CA',f'DE=${key:02X} → key, length, {s.decode()} at $9D76, HL points to length',
             regs={'de':key},memory={0x9d76:bytes([key,len(s)])+s},expect={'hl':0x9d77})
    test('50DD','Nine system bytes 01 00 00 00 73 00 00 00 00, HL on final byte, guard retained',
         ram={0xa000:b'X'*10},memory={0xa000:bytes.fromhex('01000000730000000058')},expect={'hl':0xa008})
