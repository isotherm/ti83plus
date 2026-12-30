"""Additional paths recovered from direct calls, fall-throughs and RAM references."""
def related(test,op,real,word):
    for n in (1,2,5):
        test('4015','No key, decremented debounce timer $8443. Z set only on expiry, which reloads timer to one',
             ram={0x8443:bytes([n])},memory={0x8443:bytes([max(1,n-1)])},flags=(64,64 if n==1 else 0),expect=dict(a=0))
    test('44FB','Debugger image. Page scan returned $15 in B and $9868, preserved AF, C, DE, HL',
         ram={0x9868:b'\xff'},expect=dict(af=0x3411,bc=0x1534,de=0xa100,hl=0xa000),memory={0x9868:b'\x15'})
    for n,col,addr in [(1,13,0x68b1),(2,12,0x68bf)]:
        p={0x85de:bytes([n]),0x859a:b'P',0x97a6:b'\x08',0x8a05:b'\2'}
        regs=dict(af=n<<8,bc=0x102)
        for k in ['5062','5065']:
            row=int(k=='5062')
            test(k,f'Menu {n}, cursor row {row} column {col}, HL=${addr+row:04X}',display=b'',ram=p,regs=regs,
                 memory={0x844b:bytes([row,col]),0x984a:bytes([row])},expect=dict(hl=addr+row))
        for k in ['45CD','45DF']:
            test(k,f'Menu {n} key {n}, cleared $8A05 bit 1, set menu selection byte to '+('1' if n==1 else '$FF'),
                 ram=p,regs=regs,display=b'',memory={0x8a05:b'\0',0x85de:bytes([n,1 if n==1 else 255]),0x844b:bytes([1,13 if n==1 else 10])})
        for k in ['45D0','45E5']:
            test(k,'Keys 1 and 2 preserve A and current menu, '+('set' if k=='45E5' else 'clear')+' carry',
                 ram=p,regs=regs,display=b'',memory={0x85de:bytes([n])},expect=dict(a=n),flags=(1,int(k=='45E5')))
        test('45F1','Context $50 returned A=$50 and Z, menu and flags untouched at $85DE and $8A05',
             ram=p,regs=regs,display=b'',memory={0x85de:bytes([n]),0x8a05:b'\2'},expect=dict(a=80),flags=(64,64))
    test('49B7','Converted formatted punctuation in OP3 to tokens in place. Digits and data after NUL untouched',
         ram={op(3):b'1.\x1b \x1a+-\xd7\0.'},memory={op(3):bytes.fromhex('313a3b29b070712c002e')},expect=dict(hl=op(3)+8))
    for k in ['4BCA','4BCD']:
        for i,j in [(10,300),(300,10)]:
            for e in [119,120,121,130]:
                p={0x8f50 if k=='4BCA' else 0xa000:real(i)+real(j),0x9153:bytes([e])}
                fail=e<=120
                if fail:p.update({0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')})
                test(k,'Bounds 10 and 300 in both orders. '+('Error $92 at delta exponent 119 or 120' if fail else
                     'Returned carry at delta exponent 121 or 130, OP1 and OP2 contain endpoints'),
                     regs=dict(af=e<<8 if k=='4BCD' else 0),ram=p,error=fail,expect=dict(a=146) if fail else None,
                     flags=None if fail else (1,1),memory=None if fail else {op(1):real(i),op(2):real(j)})
    for flag in [0,2]:
        marker=bytearray(768)
        if flag:marker[5:756:12]=bytes([1])*63
        test('486D','With $8A04 bit 1 '+('set drew x=47 for y=0…62' if flag else 'clear and bit 3 clear, LCD remained blank'),
             ram={0x8a04:bytes([flag])},display=bytes(marker),expect=dict(de=0xa100))
        label=bytearray(768)
        start=84+6*flag
        label[start:start+48:12]=bytes([80,80,32,64])
        test('481C','Enabled labels, vertical axis glyph begins on line '+str(start//12),
             ram={0x8a04:bytes([flag]),0x89f4:b'@'},display=bytes(label))
    for byte in (0x58,0x69):
        test('48A3','Copied all 768 graph bytes to LCD and cleared $89F2 bit 1',
             ram={0x97a6:b"\x08",0x9340:bytes([byte])*768,0x89f2:b'\2'},display=bytes([byte])*768,memory={0x89f2:b'\4'})
    test('4E1F','Saved three BCALL return words and rebuilt the frame below ($9D88), preserving the dispatcher trampoline',
         ram={0x9d88:word(0xff00)},memory={0x818b:word(0x2b9e)+word(0xa001)+word(0x9d98)})
    for k in ['4CC9','4CF6']:
        for de in [0xa100,0xa200]:
            test(k,'Empty edit buffer, staged DE at $81B1 and initialized $819D from pen column',
                 display=b'',regs=dict(de=de,bc=0x102,af=256),ram={0x86d7:b'AB'},
                 memory={0x81b1:word(de),0x819d:b'A\xff\xff\1'},expect=dict(hl=0x81af))
    test('4D3B','With an empty buffer, restored $89FC bit 0 and returned carry before the cursor update',
         display=b'',regs=dict(af=256,bc=0x102),ram={0x86d9:word(0xa340)},flags=(1,1),
         memory={0x89fc:b'\0',0x96f6:word(0),0x84dd:word(0xa000)})
    for k,start,step,count,height,shift in [('4A59',17,6,6,5,-6),('4A5C',11,6,6,5,6),
            ('4A5F',0,8,7,7,8),('4A62',8,8,1,7,3),('4D26',8,8,2,7,8),('4D29',8,8,2,7,8)]:
        lcd=[bytes([i])*12 for i in range(64)]
        app=k.startswith('4D')
        source=lcd[:]
        for i in range(count):
            y=start+i*step
            lcd[y:y+height]=source[y+shift:y+shift+height]
        regs=dict(af=0x8800 if app else 256,bc=0x208 if app else 0x103,hl=0x700,de=0x880a,ix=0x97a5)
        test(k,f'Row-coded LCD. Copied {count} bands of {height} pixel rows at y={start}+{step}i, source y{shift:+}. All other bytes preserved',
             display=b''.join(lcd),stripes=True,ram={0x97a5:b'\0\x08',op(1):bytes.fromhex('202bffff')},regs=regs)
    for k in ['4CA5','4CDB','4D32','4D38','4D2F','4D35']:
        entry=0x5a7b if k in ('4CA5','4D32','4D2F') else 0x6295
        mode=18 if k in ('4D32','4D38') else 10 if k in ('4D2F','4D35') else 2
        for n in (7,8):
            test(k,f'Saved editor callback 1B:{entry:04X}. Mode ${mode:02X}, opened 20-byte equation'+
                 (' with formatted OP1 digit after the gap' if mode==18 else ' with empty gap contents'),
                 home='closed',regs=dict(af=256,bc=0x103,hl=0x203,de=0x40a,ix=0x97a5),
                 ram={op(1):real(n),0x8177:bytes([2,3,90,48,90])},
                 memory={0x843e:b'\x1b',0x9870:word(entry),0x8a1a:bytes([mode]),0x9db7:word(20),
                         0x96f4:word(0x9db9)*2+word(0xfcab-(mode==18))+word(0xfcab),
                         **({0xfcaa:bytes([48+n])} if mode==18 else {})})
    test('4CA2','Recovered saved page and editor callback from $8195–97, cleared small edit bit',
         home='closed',ram={0x8195:word(0x5342)+b'\3',0x8a1a:b'\2'},memory={0x9870:word(0x5342),0x843e:b'\3',0x8a1a:b'\0'})
    for n in [1,2]:
        regs=dict(af=n<<8,bc=0x103,hl=0x203,de=0x40a,ix=0x97a5)
        test('4D1D','Restored caller registers. $81B7=2 shifts nine bytes from $81B9 one byte higher, 1 skips the shift',
             home='closed',regs=regs,ram={0x81b7:bytes([n]),0x81b9:b'abcdefghij'},expect=regs,
             memory={0x81b9:b'aabcdefghi' if n==2 else b'abcdefghij',0x89f5:b'\4'})
    test('453D','Scrolled text shadow down one line and cleared first row. Restored registers',
         home='closed',ram={0x8508:b''.join(bytes([65+y])*16 for y in range(8))},regs=dict(ix=0x97a5),
         memory={0x8508:b' '*16+b''.join(bytes([65+y])*16 for y in range(7))},expect=dict(af=0x3411,hl=0xa000,ix=0x97a5))
    test('4FC0','Window field descriptor at ($9700) begins with zero. Displayed 1 at text shadow origin',
         home='closed',regs=dict(af=256,bc=0x103,hl=0x203),ram={0x9700:word(0xa000),0xa000:bytes(9)},memory={0x8508:b'1 '})
