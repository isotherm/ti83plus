"""Booted RAM and VAT lifecycle tests, scoped to the exact reset sequence."""
import subprocess
from pathlib import Path


def variables(test,op,word,real):
    for k in ('476E','48D3'):
        test(k,'Booted home editor. Released the gap, cleared editOpen and lowered tempMem and FPS to $9DF5',
             home=True,memory={0x9820:word(0x9df5)*3,0x89f1:b'\0'})
    def closed(k,note,**kwargs):
        test(k,'After closing home editor. '+note,home='closed',**kwargs)
    fixed=[('430F',0,b'Q',9),('430C',12,b'Q',18),('4321',2,b'\x5c\1',56),
           ('4327',4,b'\xaa\1',5),('432A',3,b'^\x12',2),('4330',3,b'^\x12',5),
           ('4333',7,b'\x60\1',758),('4336',8,b'\x61\1',5)]
    for k,t,name,size in fixed:
        vat=bytes([t,0,0,0xb7,0x9d,0])+name.ljust(3,b'\0')
        data={0xfd35:vat[::-1],0x9820:word(0x9df5+size)*3,0x9826:word(0xfce8)}
        if t not in (0,12):
            data[0x9db7]=word(0x203 if t==2 else size-2)
        closed(k,f'Created type ${t:02X} with {size} data bytes and 9 VAT bytes. Checked descriptor and stack bases',
               regs={'hl':0x203 if t==2 else 3},ram={op(1):(bytes([t])+name).ljust(11,b'\0')},
               expect={'de':0x9db7,'hl':0xfd3d},memory=data)
    for k,t in [('4315',1),('431B',13),('4339',5),('4E6A',21),('4E6D',6)]:
        name=b']ABC' if t in (1,13) else b'ABC'
        n=3*(9 if t==1 else 18 if t==13 else 1)+2
        label=name+b'\0' if t in (1,13) else name
        vat=bytes([t,0,0,0xb7,0x9d,0,len(label)])+label
        closed(k,f'Type ${t:02X}, length 3. Allocated {n} data bytes and {len(vat)} VAT bytes, verified name and size word',
               regs={'hl':3},ram={op(1):(bytes([t])+name).ljust(11,b'\0')},
               expect={'de':0x9db7,'hl':0xfcf1},memory={0xfcf2-len(vat):vat[::-1],0x9db7:word(3),0x9820:word(0x9df5+n)*3})
    for k,n,size in [('4312',3,29),('4318',3,56),('431E',0x203,56),('4324',3,5),('432D',3,5)]:
        closed(k,f'Temporary object with header ${n:04X} at $9DF5 advanced FP base and FPS by {size}, tempMem stayed put',
               regs={'hl':n},memory={0x9df5:word(n),0x9820:word(0x9df5)+word(0x9df5+size)*2},expect={'de':0x9df5})
    # Build follow-on fixtures by executing the producer, carrying forward RAM
    # below the top of the VAT, excluding the synthetic call instruction.
    raw=Path('.cache/closed.ram').read_bytes()
    initial=raw[16384:]+raw[:16384]
    def after(k,value,dimension=3,de=0xa100):
        fields=[0x180000+int(k,16),0x3411,0x1234,de,dimension,0,0x89f0,len(value)]
        fields.extend(v for i,x in enumerate(value) for v in (op(1)+i,x))
        out=subprocess.run(['.cache/trace','.cache/ti83plus.rom'],input=' '.join(f'{v:x}' for v in fields),
                           text=True,capture_output=True,check=True)
        data=bytes.fromhex(out.stdout.splitlines()[-1].split()[-1])
        assert len(data)==32768
        return {32768+i:bytes([x]) for i,x in enumerate(data[:0x7e67])
                if x!=initial[i] and not 0x1d8a<=i<=0x1d8c and not 0x478<=i<0x483}
    q=b'\0Q'+bytes(9)
    abc=b'\5ABC'+bytes(7)
    first=after('430F',q)
    for k in ('42F4','42F1'):
        closed(k,'No Q in initial VAT, carry set',ram={op(1):q},flags=(1,1))
        closed(k,'Found Q after CreateReal. HL points to VAT type, DE to data, carry clear',
               ram={**first,op(1):q},expect={'hl':0xfd3d,'de':0x9db7},flags=(1,0))
    closed('42D6','After CreateReal read the leading word $1234 at Q into HL. DE still points to data',
           ram={**first,op(1):q,0x9db7:word(0x1234)},expect={'hl':0x1234,'de':0x9db7})
    closed('42EE','Found program ABC after CreateProg, HL points to type byte, DE to size word',
           ram={**after('4339',abc),op(1):abc},expect={'hl':0xfcf1,'de':0x9db7},flags=(1,0))
    for k in ('4351','4354','4FC6','4FC9'):
        closed(k,'With B=0 deleted RAM real Q using its VAT and data pointers. Verified restored memory boundaries and VAT bytes',
               regs={'hl':0xfd3d,'de':0x9db7,'af':0,'bc':0},ram={**first,op(1):q},
               memory={0x9820:initial[0x1820:0x1832],0xfcf2:initial[0x7cf2:0x7e67]})
    for k in ('42F7','42FA','4357'):
        delete=k=='4357'
        data={0x9db7:b'ABCDEFGH'}
        closed(k,('Removed' if delete else 'Inserted')+' three bytes at $9DB7, checked shifted data and allocation pointers',
               regs={'hl':0x9db7 if delete else 3,'de':3 if delete else 0x9db7},ram=data,
               memory={0x9db7 if delete else 0x9dba:b'DEFGH' if delete else b'ABCDEFGH',
                       0x9820:word({'42F7':0x9df8,'42FA':0x9df5,'4357':0x9df2}[k])*3})
    for k,name,addr,read in [('4ABF','Ans',0x9daa,'4AD7'),('4ACB','n',0x9da1,'4ADD'),
        ('4AD1','X',0x9db7,'4AE0'),('4AC8','Y',0x9db7,'4ADA'),('4ACE','T',0x9db7,None),
        ('4AC5','R',0x9db7,None),('4AC2','[',0x9db7,None)]:
        for x in (7,23):
            data={addr:real(x)}
            if addr==0x9db7:data[0xfd37]=name.encode()
            closed(k,f'Stored OP1={x} at ${addr:04X} for '+('θ' if name=='[' else name),
                   ram={op(1):real(x)},memory=data)
            if read:
                stored=after(k,real(x))
                closed(read,f'Recalled {name}={x} into OP1 after ${k} and overwriting OP1',
                       ram={**stored,op(1):real(1)},memory={op(1):real(x)})
                if name=='X':
                    closed('4AE3',f'OP1 names X → OP1={x} after StoX',ram={**stored,op(1):b'\0X'+bytes(9)},memory={op(1):real(x)})
    test('4B52','OP1 becomes Ans name with token $72 and zero-filled tail',
         ram={op(1):b'X'*11},memory={op(1):b'\0r'+bytes(9)})
    test('4351','B=1 takes error $AF before any VAT dereference',regs={'bc':256},error=True,
         ram={0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')},
         expect={'a':0xaf},memory={0x86dd:b'\xaf'})
    # New fixtures overlay the producer image by address. Resolve overlapping
    # ranges explicitly so a single changed byte cannot shadow a later patch.
    def replace(before,patch):
        return {a+i:bytes([b]) for group in (before,patch) for a,data in group.items() for i,b in enumerate(data)}
    def component(n):return bytes([12])+real(n)[1:]
    def values(xs):return b''.join(map(real,xs))
    named={}
    for tag,k in [(1,'4315'),(13,'431B')]:
        name=(bytes([tag])+b']ABC').ljust(11,b'\0')
        elem=real if tag==1 else lambda x:component(x)+component(0)
        def seq(xs):return word(len(xs))+b''.join(map(elem,xs))
        data=replace(after(k,name),{op(1):name,0x9db7:seq([1,2,3])})
        named[tag]=data
        for add in (0,1):
            closed('4A2C',f'Type {tag}, inserted two {add}s after index one with carry={add}. Checked all five elements',
                   ram=data,regs={'af':tag*256+add,'de':0x9db7,'hl':2,'bc':1},
                   memory={0x9db7:seq([1,add,add,2,3]),0x84e1:word(0x9db7)},expect={'hl':5,'de':0x9db7})
        closed('4A29',f'Type {tag}, appended zero to a three-element list. Checked the complete fourth element',
               ram=data,regs={'af':tag*256,'de':0x9db7},memory={0x9db7:seq([1,2,3,0])},expect={'hl':4,'de':0x9db7})
        closed('4A2F',f'Type {tag}, deleted two entries starting at one. Former third element now first',
               ram=data,regs={'af':tag*256,'de':0x9db7,'hl':2,'bc':1},memory={0x9db7:seq([3])},expect={'hl':0x9db7,'de':1})
    closed('4A23','Reduced a complex list to its real components. Removed 27 bytes, VAT tag became 1',
           ram=named[13],memory={0x9db7:word(3)+values([1,2,3]),0xfcf1:b'\1',0x9820:word(0x9e12)*3})
    lname=b'\1]ABC'+bytes(4)
    closed('4A56','FPST names list ABC. Expanded three reals to complex values with zero imaginary parts. Updated VAT and stack',
           ram=replace(named[1],{0x9e12:lname,0x9824:word(0x9e1b)}),regs={'de':0x9db7},
           memory={0x9db7:word(3)+b"".join(component(x)+component(0) for x in (1,2,3)),0xfcf1:b'\r',0x9824:word(0x9e36)},expect={'de':0x9db7})
    closed('4A38','Cleared VAT graph-reference bit 6 on real list ABC, retaining type',
           ram=replace(named[1],{0xfcf1:b'A'}),memory={0xfcf1:b'\1',0x9db7:word(3)+values([1,2,3])})
    for k in ['4A3B','4A50']:
        closed(k,'Removed a three-element temporary list with DE=0. Restored tempMem, FP and operator stack bounds and counters',
               regs={'de':0},ram=after('4312',bytes(11)),memory={0x9820:initial[0x1820:0x1832]})
    closed('4A4D','With temporary counter zero, selected name beginning $24 00 00 and incremented pTempCnt',
           ram={op(1):bytes(11)},regs={'hl':3,'af':256},memory={op(1):b'\0$\0\0',0x982a:word(1)})
    for k in ['4B67','4B40']:
        closed(k,'Found existing real Q, returned VAT and storage pointers with carry clear',
               ram=replace(first,{op(1):q}),expect={'hl':0xfd3d,'de':0x9db7},flags=(1,0))
    closed('4AD4','Stored stacked 9 to existing Q, returned 9 in OP1 and popped FPS',
           ram=replace(first,{op(1):q,0x9dfe:real(9),0x9824:word(0x9e07)}),
           memory={0x9db7:real(9),op(1):real(9),0x9824:word(0x9dfe)})
    for data,addr,prev in [(named[1],0xfcf1,0xfce5),(first,0xfd3d,0xfd34)]:
        closed('4A53',f'From type at ${addr:04X}, skipped {addr-prev} bytes to next VAT position',
               ram=data,regs={'hl':addr},expect={'hl':prev})
    # Make a 2×3 matrix
    # using the same creator with an explicit dimension word.
    mat=b'\2\\\1'+bytes(8)
    created=after('4321',mat,0x203)
    matrix=replace(created,{op(1):mat,0x9db7:word(0x203)+values(range(1,7))})
    closed('4A26','Shrank a 2×3 matrix to 2×2. Removed final column of each row and released 18 bytes',
           regs={'hl':0x202},ram=matrix,memory={0x9db7:word(0x202)+values([1,2,4,5]),0x9820:word(0x9e1b)*3})
    for k,input_,sp,head,result in [('4AE9',matrix,0x9e2d,0x203,[1,2,3,4,9,6]),('4AEC',named[1],0x9e12,3,[1,9,3])]:
        closed(k,'BC=DE=2, popped 9 into '+('matrix row 2 column 2' if k=='4AE9' else 'list element 2')+' and returned it in OP1',
               ram=replace(input_,{sp:real(9),0x9824:word(sp+9)}),regs={'bc':2,'de':2},
               memory={0x9db7:word(head)+values(result),op(1):real(9),0x9824:word(sp)})
    for n in [1,3]:
        closed('4B0D','Requested X1T, created empty Y1T partner at $9DB7, restored original name and HL',
               regs={'hl':n},ram={op(1):b'\3^ '+bytes(8)},expect={'hl':n},
               memory={0xfd35:bytes.fromhex('030000b79d005e2100')[::-1],0x9db7:word(0),op(1):b'\3^ '})
    # Allocate ninety data bytes with a real VAT entry, then replace the
    # length by a count and supply nine ten-byte link records.
    payload=b''.join(bytes([0,0,0xfc,i*16])+bytes(6) for i in range(1,10))
    closed('4F1E','Nine 10-byte records with exponent $FC00 → nine-byte reals 1 through 9. Released nine bytes at the end',
           ram=replace(after('4315',lname,10),{op(1):lname,0x9db7:word(9)+payload}),
           memory={0x9db7:word(9)+values(range(1,10)),0x9820:word(0x9e48)*3})
    for n in [0,1,1234,9999]:
        test('4AEF','Converted nonnegative integral OP1 through 9999 to binary DE',ram={op(1):real(n)},expect={'de':n})
    for a,b,count in [(b'ABC',b'ABC',3),(b'ABC',b'ADC',2),(b'ABC',b'ABD',2),(b'ABC',b'ABB',0)]:
        test('4A4A','Compared from high addresses with SBC. C counts zero differences after borrow. ABC vs ABB gave C=0 despite two equal positions',
             ram={0xa000:a,0xa100:b},regs={'hl':0xa002,'de':0xa102,'bc':0x300},
             expect={'bc':count,'de':0xa0ff,'hl':0x9fff},flags=(1,int(a>b)))
    for k,delta,ptr in [('435A',-3,-3),('435D',-3,0),('4360',3,3)]:
        closed(k,'BC=3, DE=$9DB7. Allocation boundaries moved by '+str(delta)+', pointer at $84D3 by '+str(ptr)+'. Data stayed in place',
               regs=dict(bc=3,de=0x9db7),ram=replace(first,{0x84d3:word(0x9dc0),0x9db7:b'ABCDEFGH'}),
               memory={0x9820:word(0x9dfe+delta)*3,0x84d3:word(0x9dc0+ptr),0x9db7:b'ABCDEFGH'})
    for k in ['433C','433F']:
        for t in [0,12]:
            closed(k,'Q real → '+('complex, grew nine bytes' if t else 'real, same size')+
                   '. Preserved VAT high bits'+(', DE supplies requested size' if k=='433F' else ''),
                   regs=dict(de=9 if not t else 18),ram=replace(first,{op(1):bytes([t]),op(4):b'\0',0x981c:word(0xfd3d),
                   0x84dd:word(0x9db7)*2,0xfd3d:b'\x80'}),memory={0xfd3d:bytes([128+t]),0x9820:word(0x9dfe+(9 if t else 0))*3})
    for k in ['4303','4306']:
        closed(k,'Program ABC, A or stacked length 3 and BC=5. Created ten-byte VAT record and five data bytes',
               regs=dict(af=0x300,bc=5),ram={op(1):abc,0xfefc:word(0x300)+word(0x9d8d)},native=0xfefc if k=='4306' else None,
               memory={0xfce8:bytes.fromhex('43424103009db7000005'),0x9820:word(0x9dfa)*3,0x9826:word(0xfce7)})
    closed('4309','Fixed name Q and BC=9, created nine-byte VAT record and allocated nine bytes',
           regs=dict(bc=9),ram={op(1):q},memory={0xfd35:bytes.fromhex('000051009db7000000'),0x9820:word(0x9dfe)*3})
    closed('4753','Allocated a 20-byte equation named @ for numeric editing, checked size and VAT entry',
           memory={0x9db7:word(20),0xfd35:bytes.fromhex('000040009db7000003'),0x9820:word(0x9e0b)*3})
    closed('4771','Released the @ edit equation and restored the VAT and all three allocation boundaries',
           ram=after('4753',bytes(11)),memory={0x9820:initial[0x1820:0x1832],0xfcf2:initial[0x7cf2:0x7e67]})
    closed('4750','Created @ and opened a gap from $9DB9 to $FCAB, saved its VAT pointer in editSym',
           memory={0x9706:word(0xfd3d),0x96f4:word(0x9db9)*2+word(0xfcab)*2,0x9db7:word(20)})
    for tag in [0,1]:
        test('4366','With BC=3, moved pointers below DE up three bytes, left pointers at or above DE alone',
             regs=dict(de=0xa000,bc=3),ram={0x982e:word(0x9ff0+tag)+word(0xa000+tag),0x9706:word(0x9900)},
             memory={0x982e:word(0x9ff3+tag)+word(0xa000+tag),0x9706:word(0x9903)})
    import math,statistics
    for xs in [[1,2,3],[4,1,3],[-2,5,0]]:
        data=replace(named[1],{0x9db9:values(xs)})
        stats=[3,statistics.mean(xs),sum(xs),sum(x*x for x in xs),statistics.stdev(xs),statistics.pstdev(xs)]
        expected={0x8a3a+i*9:float(x) for i,x in enumerate(stats)}
        expected.update({0x9db7:word(3)+values(xs)})
        closed('4BA3','A=1, real list ABC. Verified n, mean, sum, sum of squares, both standard deviations, extrema, median and quartiles',
               regs=dict(af=256),ram=data,memory={**expected,0x8a70:real(min(xs))+real(max(xs)),0x8ad3:values([statistics.median(xs),min(xs),max(xs)])})
        closed('50D4','A=2, same list in OP1 and on FPS. Verified both sets of moments and sum of products',
               regs=dict(af=512,bc=0),ram=replace(data,{0x9e12:lname,0x9824:word(0x9e1b)}),
               memory={**expected,**{0x8a94+i*9:float(x) for i,x in enumerate(stats[1:]+[stats[3]])}})
    for x in [1,2,3,4,5,10,100]:
        test('4BA0','Positive integer OP1 → log base 10 of Γ(x), checked against log10((x−1)!) through x=100',
             ram={op(1):real(x)},memory={op(1):math.log10(math.factorial(x-1))})
    for t,n in [(1,3),(2,0x203)]:
        data=named[1] if t==1 else matrix
        closed('466C','Resolved OP1 VAT name, stored DE at $84D3 and size word at $84AF, returned HL=size',
               ram=data,expect=dict(hl=n,de=0x9db7),memory={0x84d3:word(0x9db7),0x84af:word(n)})
        closed('4669','OP1 and OP3 reference same object. Set both source pointers and dimensions, returned Z',
               ram=replace(data,{op(3):lname if t==1 else mat}),memory={0x84d3:word(0x9db7)*2,0x84af:word(n),0x84b3:word(n)},flags=(64,64))
    for b,n in [(0,29),(64,56)]:
        closed('466F',f'HL=3, bit 6 of $89FF={b>>6}. Created temporary list, reserved {n} bytes, saved DE at $84D7',
               regs=dict(hl=3),ram={0x89ff:bytes([b])},memory={0x84d7:word(0x9df5),0x9df5:word(3),0x9822:word(0x9df5+n)*2})
    for z,label in [(0,b'Error'),(64,b'Factor')]:
        closed('4BAF','Z selects Factor, NZ selects Error. Checked text shadow from column 1',
               regs=dict(af=z),memory={0x8509:label})
    closed('4BAC','A=1, B=0 and initial statistics mode, wrote y=a+bx to first line of text shadow',
           regs=dict(af=256,bc=0),ram=named[1],memory={0x8508:b'y=a+bx'})
    for xs in [[4,1,3],[-2,5,0]]:
        low,mid,high=sorted(xs)
        permutation=[xs.index(x)+1 for x in sorted(xs)]
        closed('4BA9','Unweighted three-element list via ($84D3). Checked sorted permutation and five order statistics on FPS',
               ram=replace(named[1],{0x84d3:word(0x9db7),0x84db:word(0),0x9db9:values(xs)}),
               memory={0x9dd4:word(6)+b''.join(map(word,permutation)),0x9e23:values([low,high,mid,low,high]),0x9824:word(0x9e50)})
    for k in ['4873','4876','4879','4BD6']:
        extra=0 if k=='4876' else 18
        closed(k,'No Y equations, left Y1 name in OP1, returned HL=0 and Z'+(', FPS unchanged' if not extra else ', reserved two FP slots'),
               regs=dict(af=256,bc=0),memory={op(1):b'\3^\x10',0x9824:word(0x9df5+extra)},expect=dict(hl=0),flags=(64,64))
    for k in ['487C','487F','48A0']:
        for n in [1,2,3]:
            step={'487C':0,'487F':-2,'48A0':-1}[k]
            closed(k,'Function mode, mask at ($980C) all ones, A=1…3. OP1 equation suffix '+{'487C':'$10+A','487F':'$0E+A','48A0':'$0F+A'}[k],
                   regs=dict(af=n<<8),ram={0x980c:word(0xa000),0xa000:b'\xff\xff'},memory={op(1):bytes([3,94,16+n+step])})
    for n in (3,7):
        closed('4819','Allocated temporary equation, stored length HL and cleared first two payload bytes, checked boundaries',
               regs=dict(hl=n),ram={0x9df7:b'XX'},memory={0x9df5:word(n)+bytes(2),0x9822:word(0x9df7+n)*2})
    for k in ['4BF4','4BF7']:
        closed(k,'Formatted '+('Ans=8' if k=='4BF4' else 'OP1=7')+' into OP3. Set $8A0D bit 6',
               regs=dict(af=256),ram={0x9daa:real(8),op(1):real(7)},
               memory={op(3):b'8\0' if k=='4BF4' else b'7\0',0x8a0d:b'@'})
    for x,y in [(2,3),(4,2)]:
        closed('4BB2','HL packs one-based column H and row L. Drew 7 at that cell and restored cursor',
               regs=dict(hl=x*256+y,af=256),ram={op(1):real(7)},memory={0x8508+16*(y-1)+x-1:b'7',0x844b:bytes(2)})
    for k in ['4BC7','4BBB']:
        closed(k,'Cleared text shadow and left $89FC=$20'+(', staged equation suffix $0F' if k=='4BBB' else ''),
               regs=dict(af=256),memory={0x8508:b' '*128,0x89fc:b' ',**({op(1):b'\3^\x0f'} if k=='4BBB' else {})})
    for i in [1,2,3]:
        data={0x8e2d:real(7),0x8e3f:real(8),0x8e51:real(9),0x89ff:b'\0'}
        closed('4BC4','Sequence flags zero, C=1…3 selects real from $8E2D, $8E3F or $8E51. B reports selected slot',
               regs=dict(bc=i),ram=data,memory={op(1):real(i+6)},expect=dict(b=i))
        closed('4BC1','Sequence flags '+str(i*4)+', bit 3 selects $8E3F over $8E2D',
               ram={**data,0x89ff:bytes([4*i])},memory={op(1):real(8 if i&2 else 7)})
    w=values([-7,10,1,-5,6,1])
    closed('4891','Set bit 6 in type bytes of all six window reals, keeping signs and magnitudes',
           ram={0x8f50:w},memory={0x8f50:bytes(v|64 if j%9==0 else v for j,v in enumerate(w))})
    # In this snapshot Y1 already exists as a zero-length equation, with
    # its header at $9DBF. Grow it in place so no duplicate name is created.
    y1=b'\3^\x10'+bytes(8)
    assert initial[0x7d6b:0x7d74]==bytes.fromhex('00105e009dbf000003')
    for raw,result in [(b'2p3',5),(b'2p3\x824',14)]:
        n=len(raw)
        end=0x9dc0+n
        fp=0x9df5+n
        regs=dict(af=256,hl=0xfd73,de=0x9dbf,bc=256)
        data=replace(after('42F7',bytes(11),n,0x9dc1),{0x9dbf:word(n)+raw,op(1):y1,0x9305:b'Q',0x8d1b:b'\1'})
        for k in ['4A95','4A98','4A9B','4A9E','4B01','4B04']:
            closed(k,'Evaluated Y1 token streams 2+3 and 2+3×4 → 5 and 14 in OP1. Checked parse bounds, cursor, FPS and OPS'+
                   (', cleared $9305' if k=='4A9B' else ', retained $9305'),ram=data,regs=regs,
                   memory={op(1):real(result),0x965b:word(0x9dc1)+word(end+2)+word(end),0x9824:word(fp)+word(0xfcf1)*2,
                           0x9305:b'\0' if k=='4A9B' else b'Q'})
        closed('4AA1','Scanned Y1 to one beyond the last token. Restored both stacks and cleared saved name',
               regs=regs,ram=data,memory={0x9652:bytes(9)+word(0x9dc1)+word(end+1)+word(end),0x9824:word(fp)+word(0xfcf1)*2})
        closed('4AA4','Restored Y1 parser bounds. Popped offset 1 from OPS and added it to first token address',
               regs=regs,ram=replace(data,{0x9828:word(0xfcef),0xfcf0:word(1)}),
               memory={0x9652:y1[:9]+word(0x9dc1)+word(0x9dc2)+word(end),0x9828:word(0xfcf1)})
        closed('4B07','Used program # at $9DB3 despite OP1 naming Y1. Evaluated 2+3 and 2+3×4 and cleared $9305',
               regs=regs,ram=replace(after('42F7',bytes(11),n,0x9db5),{0x9db3:word(n)+raw,op(1):y1,0x9305:b'Q'}),
               memory={op(1):real(result),0x965b:word(0x9db5)+word(0x9db6+n)+word(0x9db4+n),0x9305:b'\0'})
        for c in [0,1]:
            closed('4B8B','HL=Y1 VAT entry, carry selects bit 5, clear carry deselects',
                   regs={**regs,'af':256+c},ram=replace(data,{0xfd73:bytes([3+32*(1-c)])}),memory={0xfd73:bytes([3+32*c])})
        closed('4AF8','E odd. Copied all Y1 tokens into a temporary type-4 string with two-byte size, returned temporary name in OP1',
               regs=regs,ram=replace(data,{0x965b:word(0x9dc1)+word(0x9dc0)+word(end)}),
               memory={op(1):b'\4$',fp:word(n)+raw,0x9822:word(fp+n+2)*2,0x965d:word(end+1)})
    raw=b'2p3+5' # $2B is the comma token
    data=replace(data,{0x9dbf:word(5)+raw,0x9652:y1[:9]+word(0x9dc1)+word(0x9dc0)+word(0x9dc5)})
    for k in ['4B1F','4B22','4B25','4B28','4B6A']:
        patch={0x965d:word(0x9dc3)} if k in ('4B28','4B6A') else {}
        closed(k,'Y1 token stream 2+3,5. Stored first argument as a temporary equation with source name, offset zero and three tokens',
               regs=dict(af=256,hl=3 if k=='4B6A' else 0x9dc0,bc=0x9dc3 if k=='4B28' else 0x9dc4,de=0x9dc1),
               ram=replace(data,patch),memory={0x9dfa:word(10)+b'\3\3^\x10\0'+word(0)+b'2p3',op(1):b'\3$',0x965d:word(0x9dc3)})
    closed('49D2','Y1 length 5. DE=first token, HL=exclusive end',ram=data,expect=dict(de=0x9dc1,hl=0x9dc6))
    closed('49DB','Five single-byte tokens between HL and DE. Returned DE=5, HL=end',
           regs=dict(hl=0x9dc1,de=0x9dc6),ram=data,expect=dict(de=5,hl=0x9dc6))
    for k in ['4924','4966','4969']:
        opened=k=='4924'
        closed(k,'Y1 opened for editing, '+('retained five tokens above gap' if opened else 'empty buffer at $9DC1'),
               ram=data,regs=dict(af=256,hl=0xfd73,de=0x9dbf,bc=256),
               memory={0x96f4:word(0x9dc1)*2+word(0xfcb9 if opened else 0xfcbe)+word(0xfcbe),
                       0x89f1:b'\4',**({0xfcb9:raw} if opened else {})})
    closed('49AB','Recalled five Y1 tokens to the left side of the edit buffer',
           ram=data,memory={0x9db7:raw,0x96f6:word(0x9dbc)})
    for k in ['4AF2','4AF5']:
        closed(k,'Named list ABC without attached formula. Returned Z, A=0 and HL=$FCE6 at the zero byte',
               ram=named[1],regs=dict(hl=0xfcf1,de=0x9db7),flags=(64,64),expect=dict(a=0,hl=0xfce6))
    closed('4297','Set VAT bit 7 on a temporary list named $24 00 00',
           ram=replace(after('4312',bytes(11)),{op(1):b'\1$'+bytes(9)}),memory={0xfcf1:b'\x81'})
    closed('4A1D','Cleared selection bit 7 on real list ABC and Y1, leaving types intact',
           ram=replace(named[1],{0xfcf1:b'\x81',0xfd73:b'\x83'}),memory={0xfcf1:b'\1',0xfd73:b'\3'})
    closed('4A20','Invalidated 53 statistic values by setting only their type bytes to $0E, filled $8D2A–8D8E with $FF',
           ram={0x8a3a:real(7)*53,0x8d2a:bytes(101)},memory={0x8a3a:(b'\x0e'+real(7)[1:])*53,0x8d2a:b'\xff'*101})
    for k in ['4F0F','4F12']:
        closed(k,'With OP1 naming ABC, '+('retained list name and returned HL at its VAT entry' if k=='4F0F' else 'selected L6 and returned its VAT address'),
               ram=named[1],regs=dict(af=256,bc=3,de=0x9db7,hl=0xfcf1),expect=dict(hl=0xfcf1 if k=='4F0F' else 0xfd0b),
               memory={op(1):b'\1]ABC' if k=='4F0F' else b'\1]\5\0'})
    closed('4A3E','Saved named list ABC, incremented $9814 and shifted working boundaries up nine bytes',
           ram=named[1],memory={0x9814:b'\1',0x9820:word(0x9e1b)*3,0x9db7:word(3)+values([1,2,3])})
    closed('4A41','Counter zero. No saved copy to restore, returned carry with ABC intact',
           ram=named[1],flags=(1,1),memory={0x9814:b'\0',0x9db7:word(3)+values([1,2,3])})
    payload=b'\xbb\x6c1234?AF'
    program=replace(after('4339',abc,len(payload)),{op(1):abc,0x9db9:payload})
    closed('4E70','Type 5, name ABC, HL=3. Created three-byte program with length prefix',
           regs=dict(af=0x500,hl=3),ram={op(1):abc},expect=dict(hl=0xfcf1,de=0x9db7),memory={0x9db7:word(3),0xfcf1:b'\5'})
    closed('4E7F','Found program ABC, verified $BB6C prefix, HL points past it, BC excludes both prefix bytes',
           ram=program,expect=dict(hl=0x9dbb,bc=7,de=0xfcf1),flags=(64,64))
    closed('4E76','Counted three hexadecimal pairs in 1234, newline token, AF. DE=3, BC exhausted',
           ram=program,expect=dict(de=3,hl=0x9dc2,bc=0))
    closed('4E79','Converted the hex pairs in 1234, newline token, AF to three bytes. Checked both destination guards',
           regs=dict(de=0xa100),ram=replace(program,{0xa0ff:b'X'*5}),memory={0xa0ff:b'X\x12\x34\xafX'},expect=dict(de=0xa103,hl=0x9dc2))
    closed('4E82','Parsed token $5F followed by ABC into OP1 program name. Returned separator $3F',
           ram={0x965b:word(0xa000)+word(0x9fff)+word(0xa004),0xa000:b'_ABC?'},expect=dict(a=63),memory={op(1):b'\5ABC\0'})
    closed('4A32','DE points to length-prefixed program. Recorded its start and end and opened space to $FCAA',
           ram=program,regs=dict(de=0x9db7),memory={0x84d3:word(0x9db7)+word(0x9dc2)+word(0xfcaa),0x9db9:payload})
    closed('4A35','Closed the same program layout and preserved the nine program bytes',
           ram=replace(program,{0x84d3:word(0x9db7)+word(0x9dc2)+word(0xfcaa)+word(62),0x9820:word(0xfce8)*3}),
           memory={0x9820:word(0x9e00)*3,0x9db7:word(9)+payload})
    raw=b'_ABC+_XYZ?'
    closed('4E73','Compiled ABC containing 1234, newline and AF into protected program XYZ. Checked source, VAT and all output bytes',
           regs=dict(af=0x5f00,hl=0xfcf1,de=0x9db7),
           ram=replace(program,{0x965b:word(0xa000)+word(0x9fff)+word(0xa009),0xa000:raw}),
           memory={0x9db7:word(9)+payload+word(5)+b'\xbb\x6d\x12\x34\xaf',0xfce7:b'\6',0xfcde:b'ZYX\3'})
    code=bytes.fromhex('bb6d 3e2a 320081 c9')
    closed('4E7C','Ran ABC with LD A,42 / LD ($8100),A / RET. Checked marker, original bytes and released program allocation',
           regs=dict(af=0x5f00,hl=0xfcf1,de=0x9db7),
           ram=replace(after('4339',abc,len(code)),{op(1):abc,0x9db9:code,0x8100:b'\0'}),
           memory={0x8100:b'*',0x9db7:word(len(code))+code,0x89ec:word(0),0x9824:word(0x9dff)})
    for k in ['47AD','47B3','47B6']:
        for n in (1,2,3):
            j=max(1,min(3,n+{'47AD':0,'47B3':1,'47B6':-1}[k]))
            p={0x918e:word(0x9db7)*3,0x8e65:word(n),0x8d1f:word(n),0x92c9:b'\0ABC\0\0ABC\0\0\0',0x92d9:b'\1'}
            closed(k,'Plot 1, X and Y both list ABC=[1,2,3]. '+{'47AD':'Initialized trace at selected index','47B3':'Moved right, clamped at 3','47B6':'Moved left, clamped at 1'}[k]+'. Checked both indices and pixel coordinates',
                   regs=dict(af=256,bc=0xfce5,de=3,hl=0),ram=replace(named[1],p),
                   memory={0x8e65:word(j),0x8d1f:word(j),0x8d18:bytes([(0,35,38,41)[j],(0,5,9,14)[j]]),0x9824:word(0x9e24)})
    for xs in [[1,2,3],[2,4,6],[4,1,3]]:
        p=replace(named[1],{0x84d3:word(0x9db7)+word(0),0x84af:word(3),0x84db:word(0),0x9db9:values(xs)})
        for k,af,func in [('4666',0x45,statistics.mean),('4BA6',256,statistics.variance)]:
            closed(k,'Real list ABC, three unweighted values. OP1 returned '+('arithmetic mean' if k=='4666' else "sample variance")+', FPS restored',
                   regs=dict(af=af,bc=0xfce5,de=3,hl=0),ram=p,memory={op(1):float(func(xs)),0x9824:word(0x9e12)})
    ack=bytes.fromhex('73560000')
    receive=(bytes.fromhex('73090000')+ack,ack+bytes.fromhex('73150900')+real(7)+word(sum(real(7))),0x4481)
    for k in ['4F06','4F0C','4F09']:
        p={op(1):q,0x8672:b'\x15',0x867d:word(9)+q}
        if k=='4F09':
            p=replace(first,{**p,0x9db7:real(3),0x9824:word(0x9e07),0x9dfe:q[:9],op(3):word(9)})
        closed(k,'Real Q. '+('Replaced 3 with 7' if k=='4F09' else 'Created Q with value 7')+
               ' via GrayLink. Verified CTS, ACK, received sum, VAT and all nine data bytes',
               regs=dict(af=256,bc=0x103,hl=0xa000,de=0x9db7),display=b'',ram=p,peer=receive,
               memory={0x9db7:real(7),0xfd35:bytes.fromhex('000051009db7000000'),0x8678:word(sum(real(7)))},expect=dict(a=21))
