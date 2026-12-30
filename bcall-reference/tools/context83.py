"""Tests that depend on a caller stack, menu context or missing OS symbol."""
import subprocess

def context83(test,op,real,word):
    regs=dict(af=256,bc=0x103,hl=0x203,de=0x40a,ix=0x97a5)
    init={op(1):real(7),0x8177:bytes([2,3,90,48,90])}
    pairs=[(a+i,v) for a,s in init.items() for i,v in enumerate(s)]
    fields=[0x1a4ca5,*regs.values(),0x89f0,len(pairs),*(v for pair in pairs for v in pair)]
    out=subprocess.run(['.cache/trace','.cache/ti83plus.rom'],input=' '.join(f'{v:x}' for v in fields)+'\n',
                       text=True,capture_output=True,check=True)
    m=bytes.fromhex(out.stdout.splitlines()[-1].split()[7])
    assert len(m)==32768 and m[0x1870:0x1872]==word(0x5a7b)
    edit={0x8000:m[:0x1d8a],0x9d8d:m[0x1d8d:0x7eb0]}
    cell={0x8156:b'\1'+word(0xa000),0xa000:b'\1\1abc\0'+bytes(range(43)),0x812b:b'\1',
          0x8160:word(0x200)+b'\1'+word(0xa100),0x8171:b'\1',0xa100:b'\x80\x37'}
    for k in ['4E2B','4CC6']:
        test(k,'After $4CA5 with one cell. Refreshed selection 1, $81A0 and $81A8 both 1, small edit bit set',
             home='closed',regs=regs,display=b'',ram={**edit,**cell,0x81a0:b'X',0x81a8:b'X'},
             memory={0x8162:b'\1',0x81a0:b'\1',0x81a8:b'\1',0x8a1a:b'\2'},expect=dict(hl=0x81af))
    test('4CEA','After $4CA5, reset line index, established 20-byte span and set both editor status bytes to 4',
         regs=regs,display=b'',home='closed',ram=edit,memory={0x8198:b'\0',0x81a0:b'\4',0x81a8:b'\4',0x96f4:word(0x9db9)*3+word(0x9dcd)})
    test('45B8','HL=DE. Empty output returned Z without advancing either pointer',
         regs=dict(hl=0xa000,de=0xa000),expect=dict(hl=0xa000,de=0xa000),flags=(64,64))
    test('4CA8','Consumed three words into $818B–8190. Saved resulting SP before entering monitor',
         home='closed',native=0xfef8,ram={0xfef8:word(0x1122)+word(0x3344)+word(0x5566)+word(0x9d8d)},
         until=(27,0x5808,0xfefe),memory={0x818b:bytes.fromhex('221144336655'),0x9d88:word(0xfefe)})
    def t(k,note,p=None,reg=None,**kw):
        test(k,note,home='closed',display=b'',regs={**dict(af=256,bc=0x102,hl=0xa000,de=3),**(reg or {})},
             ram={0x9824:word(0xb024),0xb000:b''.join(map(real,[1,2,3,4])),op(1):real(3),op(2):real(2),**(p or {})},**kw)
    t('4BFD','Cleared $89F3 bit 3, dropped 18 bytes from FPS and popped saved word into $982A',
      {0xfefc:word(0x1234)+word(0x9d8d),0x89f3:b'\x09'},native=0xfefc,
      memory={0x89f3:b'\1',0x9824:word(0xb012),0x982a:word(0x1234)})
    t('48F4','With table mode bit set and active plot 1, returned NZ without consuming FPS or changing plot number',
      {0x8a04:b'\2',0x8e63:b'\1'},memory={0x8e63:b'\1',0x9824:word(0xb024)},flags=(64,0))
    t('4F2D','Staged device ID $73, size $E8 and type $25 before calling 1C:4047. No peer transfer asserted',
      until=(28,0x6709,0xfef4),memory={0x8674:b's',0x867d:b'\xe8\0%'})
    for n in [1,2]:
        p={0x85de:bytes([n]),0x859a:b'P',0x97a6:b'\x08',0x8a05:b'\2',0x844b:b'\1\3',0x984a:b'\1',
           0x85e0:b'\1',0x86dd:bytes([0x80+n]),0x85da:word(0xa000),0xa000:bytes(4),0x8a19:b'\x10',0x89fd:b'\2'}
        reg=dict(af=n<<8,bc=n*256+2)
        t('49DE','Rendered ERR and decoded $81 as OVERFLOW, $82 as DIVIDE BY 0. Restored cursor',p,reg,
          memory={0x8508:b'ERR:'+([b'OVERFLOW',b'DIVIDE BY 0'][n-1]),0x844b:b'\1\3'})
        t('5050','Redrew CATALOG at top, restored pointer $A000 and placed cursor at start of row one',p,reg,
          memory={0x8508:b'CATALOG',0x85da:word(0xa000),0x844b:b'\1\0'})
        t('505F','Cursor on top row, selection 1. Returned same HL as $5062 for menus 1 and 2, restored cursor',
          p,reg,expect=dict(hl=0x68b2 if n==1 else 0x68c0),memory={0x844b:b'\1\3'})
        t('507D','Menu selector B became A, cleared appTextSave and set bit 5 of $8A06. Cursor column 5 or 10',
          p,reg,expect=dict(a=n),memory={0x89fd:b'\0',0x8a06:b'%',0x844b:bytes([1,n*5])})
        t('5080','Variable display restored row 1 with column 15. Set $8A06 bit 5 and cleared appTextSave',
          p,reg,memory={0x844b:b'\1\x0f',0x8a06:b'%',0x89fd:b'\0'})
        t('503E','Four reals 1 through 4 consumed from FPS. AF BC DE HL preserved',
          {**p,0x8f50:b''.join(map(real,[-20,74,2,-10,52,3])),0x9152:real(1)*4,0x8da3:bytes([64,96,95,94])},reg,
          expect={**reg,'de':3,'hl':0xa000},memory={0x9824:word(0xb000)})
    def error(k,note,code,p=None,mem=None):
        t(k,note+f'. Handler received ${code:02X}, restored FPS',
          {0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d'),**(p or {})},
          error=True,expect=dict(a=code),memory={0x86dd:bytes([code]),0x9824:word(0x9dfe),**(mem or {})})
    error('4678','No saved variable to restore. Reissued existing error',0x33,{0x9814:b'\0'})
    for k in ['47CE','47D1']:
        error(k,'Rejected OP1 with name byte other than $61',0x89)
    error('497B','Reentry blocked by bit 3 of $89F7',0x90,{0x89f7:b'\x08'})
    for k in ['4B8E','4B91','4A86','48BB','4BFA','4FFF','48D6']:
        name={'4FFF':b'\0[','48D6':b'\3@','4BFA':b'\0Y'}.get(k,b'\0X')
        error(k,'Missing symbol '+{b'\0[':'theta',b'\3@':'edit equation @',b'\0Y':'Y',b'\0X':'X'}[name]+' staged in OP1',0x8d,mem={op(1):name})
    for k in ('4FD8','50B9','4FFC'):
        for name in [b'\0Q',b'\3^\x10']:
            code=0x8d if name==b'\0Q' else 0x89 if k=='4FFC' else 0xb2
            error(k,'Absent real Q' if name==b'\0Q' else 'Empty equation Y₁',code,{op(1):name.ljust(11,b'\0')})
    test('4780','With a one-cell editor already open, refreshed current field, HL and DE point to the far edge of the gap',
         home='closed',display=b'',regs=dict(af=0x44,bc=0x103,de=0x40a,hl=0x81cc,ix=0x97a5),
         ram={**edit,**cell},expect=dict(hl=0xfcab,de=0xfcab),memory={0x96fa:word(0xfcab)})
    for n in [1,2]:
        t('5098','Destination page marker $7E. Read first byte of source page into $9867 then returned with AF and HL restored',
          reg=dict(af=n<<8,bc=0x7e00),expect=dict(af=n<<8,hl=0xa000,bc=0x7e00),memory={0x9867:bytes([28 if n==1 else 14])})
    for k,pc,sp in [('4FDB',0x6603,0xfef8),('4FDE',0x66a6,0xfefa)]:
        archive=k=='4FDB'
        t(k,'Staged VAT pointer and size word before '+('archive allocation' if archive else 'reading archived length')+'. No Flash change tested',
          {op(1):b'\0Q'+bytes(9),0x8672:b'\x15'},dict(hl=0xfd3d,de=0x9db7,bc=0x103),
          until=(7,pc,sp),memory={0x83f1:word(0xfd3d),0x83f5:word(9),
          **({0x83f3:word(0x9db7),0x83f7:word(2)} if archive else {0x83ee:b'\1'+word(0x9db7)})})
    t('4F30','Page 1 lacks requested $8080 field. NZ at early RET with saved AF still on stack',
      until=(28,0x6967,0xfef8),expect=dict(de=0x8080,hl=0x44b5),memory={0x83a3:b'\0\xff\0\0'},flags=(64,0))
    t('4C3C','Created protected program ABC with one token $3F. Checked VAT name and type, length and data before launch',
      {0x9824:word(0x9df5),op(1):b'\0Q'+bytes(9),0xa000:b'ABC\0'+word(1)+b'?'},dict(af=0x600,bc=0x103,de=0x9db7),until=(0,0x19c9,0xfefa),
      memory={0x9db7:b'\1\0?',0xfce8:bytes.fromhex('43424103009db7000006')})
    t('50C5','New group selection setup, mode 5, index $FF, command 9, cleared saved parser name',
      {op(1):b'\0Q'+bytes(9)},until=(25,0x7300,0xfefa),memory={0x85d0:b'\5\xff',0x85d9:b'\x09',0x9652:b'\0'})
    def graph(k,note,p=None,handler=None,**kw):
        test(k,note,display=b'',home='closed',regs=dict(af=256,hl=0xa000,de=0xa100),
             ram={op(1):real(1),0x89f4:b'\x10',0x8d17:b'\0',0x8d18:b'\x15\x14',0x89f9:b'\0',
                  0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d'),**(p or {})},
             error=handler is not None,**({'expect':dict(a=handler)} if handler is not None else {}),**kw)
    graph('4837','Zoom out from default limits. (DE)=4 and (HL)=2 scaled X to ±40 and Y to ±20. Both steps remained one',
          {0xa000:real(2),0xa100:real(4)},memory={0x8f50:b''.join(map(real,[-40,40,1,-20,20,1])),0x9824:word(0x9df5)})
    for k in ['485B','488E']:
        graph(k,'Recomputed graph cursor pairs to (32,47), FPS advanced nine bytes and $89F3 was cleared',
          memory={0x8d18:b' /'*3,0x9824:word(0x9dfe),0x89f3:b'\0'})
    graph('4BB8','Key 1. Advanced graph text position from 21,20 to 21,24 and saved new coordinates at $8D1C',
          memory={0x8d18:b'\x15\x18',0x8d1c:b'\x15\x18',0x86d7:b'\x18\x2a'})
    graph('4BBE','Restored saved word to $982A and copied current graph position to $8D1C',
          {0xfefc:word(0x1234)+word(0x9d8d)},native=0xfefc,memory={0x982a:word(0x1234),0x8d18:b' \x14',0x8d1c:b' \x14'})
    graph('48BE','Set drawing flags, staged input pointer and allocated four FP slots',
          memory={0x89f3:b'(',0x9196:word(0x9dc0),0x9824:word(0x9e19)})
    graph('48C1','Reached drawing setup but no expression supplied. Unwound with undefined symbol error',
          handler=0x8d,memory={0x86dd:b'\x8d',0x89f3:b'('})
    graph('4C51','No installed app TEST, unwound with $28', {op(1):b'\x14TEST'+bytes(6)},handler=40,memory={0x86dd:b'('})
    graph('48C4','First shade parameter 9 exceeds accepted range. Domain error before drawing',
          {0x9824:word(0xb01b),0xb000:real(0)*2+real(9)},handler=0x84,memory={0x86dd:b'\x84'})
    graph('4741','Real 9 on FPS and no active equation context. Error $8F after popping 9 into OP1',
          {0x9824:word(0xb01b),0xb000:real(0)*2+real(9)},handler=0x8f,memory={op(1):real(9),0x86dd:b'\x8f'})
    name=b'\xffa\1'+bytes(8)
    gdb={op(1):name,op(4):name}
    window=b''.join(map(real,[-10,10,1,-10,10,1]))
    test('47CE','OP1 and OP4 specify new GDB1. Stored 108-byte database including the active window. Checked VAT name and type',
         home='closed',display=b'',ram=gdb,memory={0x9db7:word(108)+bytes.fromhex('0010008000')+window,
         0xfd35:bytes.fromhex('000161009db7000008'),0x9824:word(0x9e63)})
    pairs=[(a+i,v) for a,s in gdb.items() for i,v in enumerate(s)]
    fields=[0x1a47ce,256,0,0xa100,0xa000,0,0x89f0,len(pairs),*(v for pair in pairs for v in pair)]
    out=subprocess.run(['.cache/trace','.cache/ti83plus.rom'],input=' '.join(f'{v:x}' for v in fields)+'\n',
                       text=True,capture_output=True,check=True)
    m=bytes.fromhex(out.stdout.splitlines()[-1].split()[7])
    assert len(m)==32768 and m[0x1db7:0x1db9]==word(108)
    test('47D1','Recalled GDB1 via $84DD after changing active and user Xmin to −20. Restored active Xmin to −10, user Xmin stayed −20',
         home='closed',display=b'',ram={0x8000:m[:0x1d8a],0x9d8d:m[0x1d8d:0x7e80],0x84dd:word(0x9db7),
         op(1):b'\x08a\1'+bytes(8),0x8f50:real(-20),0x8e7e:real(-20)},memory={0x8f50:window,0x8e7e:real(-20),0x9824:word(0x9e63)})
