"""Matrix and list addressing, temporary operands, and shared numeric tails."""
from pathlib import Path


def collections83(test,op,real,word):
    matrix=word(0x0203)+b''.join(real(x) for x in range(1,7))
    for b,c in [(1,1),(1,3),(2,2),(2,3)]:
        n=3*(b-1)+c
        addr=0xa002+9*(n-1)
        for k,col in [('4606',1),('4609',c)]:
            test(k,'2×3 matrix, HL=DE+2+9·(3·(B−1)+'+('0' if col==1 and k=='4606' else 'C−1')+'), checked both rows',
                 regs={'de':0xa000,'bc':256*b+c},ram={0xa000:matrix},expect={'hl':addr-9*(c-col),'de':0xa002})
        for k,ptr in [('460C',0x84d7),('460F',0x84d3),('4612',0x84d3),('4615',0)]:
            idx=256*b+c
            data={0xa000:matrix,0x84af:word(idx)}
            if ptr:data[ptr]=word(0xa000)
            test(k,f'Matrix at '+(f'(${ptr:04X})' if ptr else 'DE')+', row and column from '+
                 ('($84AF)' if k=='460F' else 'BC')+' → OP1. Checked four positions',
                 ram=data,regs={'bc':0 if k=='460F' else idx,'de':0xa100 if ptr else 0xa000},memory={op(1):real(n)})
        for k,ptr in [('4618',0x84d3),('461B',0x84d7),('461E',0)]:
            data={0xa000:matrix,op(1):real(19)}
            if ptr:data[ptr]=word(0xa000)
            i=addr-0xa000
            test(k,'OP1 → matrix at '+(f'(${ptr:04X})' if ptr else 'DE')+', row B, column C. Checked untouched cells',
                 ram=data,regs={'bc':256*b+c,'de':0xa100 if ptr else 0xa000},
                 memory={0xa000:matrix[:i]+real(19)+matrix[i+9:]})
    for k,bc in [('4606',1),('4609',1),('4609',256)]:
        test(k,f'BC=${bc:04X}, zero index → error $78',regs={'bc':bc},error=True,
             ram={0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')},expect={'a':120})
    values=[3,-2,6]
    seq=word(3)+b''.join(real(x) for x in values)
    def component(n):return bytes([12|(128 if n<0 else 0)])+real(n)[1:]
    for i,x in enumerate(values,1):
        for complex_ in (False,True):
            data=word(3)+b''.join(component(v)+component(1) for v in values) if complex_ else seq
            size=18 if complex_ else 9
            test('462D',f'One-based list index in HL, DE+2+{size}·(index−1) returned in HL',
                 regs={'de':0xa000,'hl':i},ram={0xa000:data},expect={'hl':0xa002+size*(i-1)})
        for k,ptr,target in [('4630',0x84d3,1),('4633',0x84d3,1),('4636',0,1),
                             ('4639',0x84d3,2),('463C',0x84d3,2),('463F',0x84d5,1)]:
            data={0xa000:seq,0x84af:word(i)}
            if ptr:data[ptr]=word(0xa000)
            saved=k in ('4630','4639')
            test(k,'List at '+(f'(${ptr:04X})' if ptr else 'DE')+' indexed from '+('($84AF)' if saved else 'HL')+
                 f' → OP{target}. Checked three signed values',
                 regs={'hl':0 if saved else i,'de':0xa100 if ptr else 0xa000},ram=data,memory={op(target):real(x)})
        for k in ('4642','4645'):
            j=2+9*(i-1)
            test(k,'OP1 → element HL of list at '+('($84D7)' if k=='4642' else 'DE')+', other elements intact',
                 regs={'hl':i,'de':0xa100 if k=='4642' else 0xa000},ram={0x84d7:word(0xa000),0xa000:seq,op(1):real(19)},
                 memory={0xa000:seq[:j]+real(19)+seq[j+9:]})
    common={0xa000:seq,0x84d3:word(0xa000),0x84d7:word(0xa100),0x84af:word(3)+word(1)}
    for a,i in [(0,2),(1,3)]:
        test('4648',f'A={a}, range 1…3 in [3,−2,6] → index {i} in HL',regs={'af':a<<8,'bc':3,'hl':1},
             ram=common,expect={'hl':i})
        test('464E' if a else '464B',f'[3,−2,6] → OP1={values[i-1]}, index {i} at $84B3',
             ram=common,memory={op(1):real(values[i-1]),0x84b3:word(i)})
    test('4651','Summed elements 3 through 1 of [3,−2,6] to OP1=7, exhausted index at $84AF',
         ram=common,memory={op(1):real(7),0x84af:word(0)})
    test('4654','Cumulative sums of [3,−2,6] → [3,1,7] in separate destination, source intact',
         ram=common,memory={0xa000:seq,0xa102:real(3)+real(1)+real(7)})
    test('43D2','Exchanged OP1/2 with two adjacent nine-byte FPS entries, preserved guard bytes and FPS',
         ram={op(1):real(1)+b'XX',op(2):real(2)+b'YY',0xa1ee:real(3)+real(4)},
         memory={op(1):real(3)+b'XX',op(2):real(4)+b'YY',0xa1ee:real(1)+real(2),0x9824:word(0xa200)})
    for k in ('41EC','41EF'):
        for n in (0,1,2,3,6,8):
            x=1234567890123456
            result=(x+10**n//2)//10**n
            test(k,f'A={n}, shifted decimal digits right with rounding from '+('OP1+2' if k=='41EC' else 'DE')+' into OP3+2',
                 regs={'af':n<<8},ram={op(1)+2 if k=='41EC' else 0xa100:bytes.fromhex(str(x))},
                 memory={op(3)+2:bytes.fromhex(f'{result:016d}')})
    for k in ('4039','403C'):
        test(k,'IY+37 bit 5 set, early NZ before context callback, HL preserved',
             ram={0x8a15:b'\x20'},expect={'hl':0xa000},flags=(64,0))
    test('404B','Copied 12 vector bytes from HL to cxMain, following byte to appFlags and current bank to $8599',
         ram={0xa000:bytes(range(13))},memory={0x858d:bytes(range(12))+b'\1',0x89fd:b'\x0c'},expect={'hl':0xa00c})
    rom=Path('.cache/ti83plus.rom').read_bytes()
    vec=rom[0x6f147:0x6f154]
    test('4C36','Installed 1B:7147 vectors with cxErrorEP replaced by $260B and page $1B',
         memory={0x858d:vec[:8]+word(0x260b)+vec[10:12]+b'\x1b',0x89fd:vec[12:]})
    for k in ('4051','42B2','42B5'):
        test(k,'Idle LCD, returned with AF preserved',expect={'af':0x3411})
    test('426D','Incremented exponent at HL from $7F to $80, NZ',ram={0xa000:b'\x7f'},memory={0xa000:b'\x80'},flags=(64,0))
    for t in (0,5,6,21,22,23):
        test('42B8',f'OP1 type ${t:02X}, name Q → Z={int(t!=0)}',
             ram={op(1):bytes([t,81])},flags=(64,64*(t!=0)))
    for n in (1,2):
        test('42A6','History index 1 selects $8DA9. Wraps to zero at limit, otherwise increments',
             ram={0x8e29:bytes([n,1])},expect={'hl':0x8da9},memory={0x8e2a:bytes([0 if n==1 else 2])})
    def square(xs):return word(0x202)+b''.join(map(real,xs))
    left=square([2,4,1,4])
    right=square([1,2,1,2])
    p={0x84af:word(0x202),0x84b7:word(0x202),0x84d3:word(0xa400)+word(0xa500)+word(0xa600),
       0xa400:left,0xa500:right,0xa600:square([0]*4)}
    for af,mode,out in [(0,'subtract',[1,2,0,2]),(64,'add',[3,6,2,6]),(1,'divide',[2,2,1,2]),(65,'divide',[2,2,1,2])]:
        test('4621',f'C={af&1} Z={af>>6} → {mode} two 2×2 matrices elementwise. Both inputs preserved, result at ($84D7)',
             regs=dict(af=af),ram=p,expect=dict(af=af),memory={0xa400:left,0xa500:right,0xa600:square(out)})
    for a,out,desc in [(0,[-2,-4,-1,-4],'negated'),(7,[0]*4,'zeroed'),(10,[4,16,1,16],'squared')]:
        test('4624',f'A={a}, positive integers in matrix at ($84D3) → {desc} elements at ($84D7)',
             regs=dict(af=a<<8),ram=p,memory={0xa400:left,0xa600:square(out)})
    for k in ['4627','462A']:
        for c in [0,1]:
            test(k,f'Carry {c}, [[2,4],[1,4]] reduced in place to [[1,{2*c}],[0,1]]. Restored AF',
                 ram=p,regs=dict(af=c),memory={0xa400:square([1,2*c,0,1])},expect=dict(af=c))
    data=word(3)+real(2)+real(4)+real(1)
    for order in [(3,2,1),(1,2,3),(2,1,3)]:
        source=b''.join(map(word,order))
        p={0x84d3:word(0xa100),0x84d9:word(0xa000),0xa000:source,0xa100:data}
        test('47CB','DE=0 through HL=2. Sorted index words by corresponding real values [2,4,1], leaving the list intact',
             regs=dict(de=0,hl=2),ram=p,memory={0xa000:word(3)+word(1)+word(2),0xa100:data})
        for i,x in enumerate(order):
            test('42E2','Read a one-based list index at ($84D9)+2·BC, then loaded that element of ($84D3) into OP1',
                 regs=dict(bc=i),ram=p,memory={op(1):real([2,4,1][x-1]),0xa000:source,0xa100:data})
