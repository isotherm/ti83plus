"""Monitor and dialog fixtures including stack-changing transfers."""
from pathlib import Path

def monitor(test,op,word,real):
    rom=Path('.cache/ti83plus.rom').read_bytes()
    for i in [0,1,2,7,15]:
        p=0x8038+9*i
        data=real(10+i)
        regs={'af':i<<8}
        test('4C0F','A → HL=$8038+9A, DE=$8038. Indices 0, 1, 2, 7 and 15',
             regs=regs,expect={'hl':p,'de':0x8038})
        test('4C09','Copied nine bytes from dialog slot A to OP1 and zeroed both guard bytes',
             regs=regs,ram={p:data,op(1):b'X'*11},memory={op(1):data+bytes(2)})
        test('4C0C','Copied nine bytes from OP1 to dialog slot A, preserving neighbors',
             regs=regs,ram={op(1):data+b'XX',p-1:b'Z'*11},memory={p-1:b'Z'+data+b'Z'})
        test('4C2D','Copied slot B to slot C=10 through OP1. Verified source, destination and clearing of OP1 guards',
             regs={'bc':256*i+10},ram={p:data,op(1):b'X'*11},memory={p:data,0x8038+90:data,op(1):data+bytes(2)})
    test('4C06','Saved HL,A at $8003 and 14 context bytes at $8025, cleared callback enable',
         regs={'af':0x1300},ram={0x858d:bytes(range(14)),0x8a1d:b'@'},
         memory={0x8003:word(0xa000)+b'\x13',0x8025:bytes(range(14)),0x8a1d:b'\0'})
    test('4C1E','Type 3 at HL returns immediately with Z and A=3',ram={0xa000:b'\3'},expect={'a':3},flags=(64,64))
    test('4C1B','With type 3 via ($8036), key 1 reached the carry exit with A preserved',
         regs={'af':256},ram={0x8036:word(0xa000),0xa000:b'\3'},expect={'a':1},flags=(1,1))
    for bit in [0,64]:
        test('4C24','Callback bit 6 at $8A1D controls invocation of 00:1140, copying OP3 to OP4',
             ram={0x8a1d:bytes([bit]),0x8022:word(0x1140)+b'\0',op(3):b'123456789ab'},
             memory={op(4):b'123456789ab' if bit else bytes(11)})
    init={0x8006:b'Y',0x8033:b'Z',0x844b:b'XY'}
    for k,v,mode in [('4C03',0,128),('4D3E',7,128),('4C21',90,160)]:
        mem={0x8006:b'\0',0x8033:bytes([v]),0x844b:bytes(2),0x8a1d:bytes([mode])}
        if mode==160:mem[0x801f]=word(0xa000)+b'\7'
        test(k,'Dialog setup before rendering, '+('saved HL and A as override and retained index' if mode==160 else
             'cleared override and '+('stored A as index' if v else 'reset index to zero'))+', cleared row, column and item count',
             ram=init,regs={'af':0x700},memory=mem,until=(27,0x51d0,0xfef8))
    for k in ['4C99','4C54']:
        masks=bytes.fromhex('010204')
        data={0x8a24:b'\xff'*3+masks,0x8a18:b'XXXX',0x89f5:b'X'}
        mem={0x8a24:bytes.fromhex('fefdfb000000'),0x8a18:bytes(4),0x89f5:b'\0'}
        if k=='4C54':mem.update({0x858d:rom[0x6f13a:0x6f146],0x97a6:b'\x08'})
        test(k,'Applied $8A27–29 as clear masks to $8A24–26 and reset masks, menu and app flags'+
             ('. Restored twelve monitor bytes from 1B:713A' if k=='4C54' else ''),ram=data,memory=mem)
    for i,code in enumerate([34,26,18,35,27,19,36,28,20],1):
        test('4C96','After timer wake, consumed digit scan code from $843F. A=scan code, BC=digit−1 for digits 1–9',
             irq=True,ram={0x843f:bytes([code])},memory={0x843f:b'\0'},expect={'a':code,'bc':i-1},flags=(64,64))
    for k,pos in [('4D47',b'\x1f\x30'),('4D4A',b'AB'),('4D4D',b'AB'),('4D65',bytes(2)),('4D8F',bytes(2))]:
        for key in [9,1]:
            result=pos if key==9 else bytes([pos[0]+1,pos[1]])
            test(k,('ENTER scan $09 → $0C, saved position' if key==9 else 'Scan $01 increments first coordinate, A=$0A')+
                 '. Starting $986D=41 42, masks and center initially zero',
                 irq=True,display=b'',ram={0x843f:bytes([key]),0x986d:b'AB'},expect={'a':12 if key==9 else 10},
                 memory={0x843f:b'\0',0x8122:result})
    # Each vector points at its own RAM callback, writing a distinct marker.
    data={0x858d:b''.join(word(0xa000+16*j) for j in range(6))+b'\1',0x85dc:b'\x05'}
    for j in range(6):
        # LD (nn),A / LD A,B / LD (nn),A / LD A,j+1 / LD (nn),A / RET
        data[0xa000+16*j]=bytes.fromhex('32 03 a1 78 32 04 a1 3e')+bytes([j+1])+b'\x32'+word(0xa110+j)+b'\xc9'
    for k,n in [('4045',0),('4C6C',3),('4042',4),('403F',5),('4036',1)]:
        mem={0xa110:bytes([0,2,3,0,0,0]) if n==1 else bytes(j+1 if j==n else 0 for j in range(6))}
        if n==5:mem[0xa104]=b'\5'
        test(k,'RAM marker callback confirmed '+('both vectors $858F then $8591' if n==1 else
             f'vector ${0x858d+2*n:04X}')+(', B=menuActive' if n==5 else ''),ram=data,memory=mem)
    for k in ['4030','4033']:
        test(k,'Reenter context $50, B=$27. '+('Cleared kbdKey' if k=='4030' else 'Retained kbdKey'),
             regs={'af':0x5000},ram={0x859a:b'P',0x8444:b'X'},memory={0x8444:b'\0' if k=='4030' else b'X'},expect={'b':39})
    for key,code in [(0x28,0xda),(0x29,0x7f),(0x30,0x30)]:
        test('4024',f'Key ${key:02X} delivered to current main callback as ${code:02X}',regs={'af':key<<8},
             ram=data,until=(0,0x546,0xfef8),memory={0xa103:bytes([code]),0xa110:b'\1'})
    for k in ['4027','402A','4C8A','4C9F','5002','5005']:
        context=0x44 if k.startswith('5') else 0x40
        b=0xda if k in ('402A','5005') else 0x44 if k=='5002' else 0
        test(k,f'Changed stack to ($85BC), cleared $89FC bit 6. Context A=${context:02X} and B=${b:02X} for input $DA',
             regs={'af':0xda00},ram={0x85bc:word(0xf900),0x89fc:b'@'},expect={'a':context,'b':b},
             memory={0x89fc:b'\0'},until=(0,0x63b,0xf8fe))
    for k in ['401B','401E']:
        test(k,'Cleared kbdKey, keyExtend and $89F8 bit 7 before requesting key input',
             ram={0x8444:b'XYZ',0x89f8:b'\x80'},memory={0x8444:b'\0',0x8446:b'\0',0x89f8:b'\0'},
             until=(0,0x40f,0xfefa),display=b'')
    test('4021','Stored forced key $28 and cleared override bits before key handling',
         ram={0x8a06:b'\x80',0x8a0d:b'\2'},regs={'af':0x2800},memory={0x8444:b'(',0x8a06:b'\0',0x8a0d:b'\0'},
         until=(0,0x439,0xfefa))
    for k in ['402D','4048']:
        test(k,'With context $52 active, transferred to monitor '+('with stack from $85BC' if k=='402D' else 'after installing an error frame'),
             ram={0x85bc:word(0xf900),0x859a:b'R',0x8444:b'X'},memory={0x8444:b'\0' if k=='402D' else b'X'},
             until=(0,0x3cf,0xf900 if k=='402D' else 0xfef0))
    test('404E','Initialization zeroed RAM through $BFFF including caller stub and loaded $0109 at $9B73',
         ram={0x8000:b'X',0x9b73:b'XX',0xbfff:b'X'},memory={0x8000:bytes(0x1b73)+word(0x109)+bytes(0x248b)},
         until=(0,0x9e0,0xfff7))
    test('5008','With $8A14 bit 2 set and $89F8 bit 2 clear, reset status bits before power HALT',
         ram={0x8a14:b'\4',0x8a23:b'0',0x8a02:b'\x08',0x89f9:b'\x08'},memory={0x8a23:b'\0',0x8a02:b'\0',0x89f9:b'\0'},
         until=(0,0x8e9,0xfefa))
    for k,bit in [('4E5E',0),('4E61',2)]:
        test(k,f'Entered monitor with context $50, $89F9 bit 1={bit//2}, $8A19 bit 0 set and kbdKey cleared',
             ram={0x859a:b'P',0x89f9:bytes([bit^2]),0x8444:b'X'},memory={0x89f9:bytes([bit]),0x8a19:b'\1',0x8444:b'\0'},
             until=(0,0x3cf,0xfef6))
