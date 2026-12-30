"""Independent numerical oracles for real and complex operands."""
import math as m
import cmath as c


def numbers(test,op,real,word):
    def bcd(x,tag=0):
        if not x:
            return bytes([tag,128])+bytes(7)
        digits,e=f'{abs(x):.13e}'.split('e')
        return bytes([tag | (128 if x<0 else 0),128+int(e)])+bytes.fromhex(digits.replace('.',''))

    def check(id,x,y,vals,tag=0):
        ram={op(1):bcd(x,tag),op(2):bcd(y,tag),op(3):real(3)}
        inputs=f'OP1={x}, OP2={y}' if not tag else f'OP1+ i·OP2 = {complex(x,y)}, OP3=3'
        desc=', '.join(f'OP{i} ≈ {v:.12g}' for i,v in enumerate(vals,1))
        test(id,f'{inputs} → {desc}',ram=ram,memory={op(i):float(v) for i,v in enumerate(vals,1)})

    for x,y in [(0.5,2),(-0.25,-3)]:
        for id,func in {
            '4054':min,'4057':max,'405A':lambda x,y:abs(x)+abs(y),'4063':lambda x,y:y-x,
        }.items():
            check(id,x,y,[func(x,y)])
        for id,func in {
            '4075':m.radians,'4078':m.degrees,'40C0':m.cos,'40C3':m.tan,
            '40C9':m.tanh,'40CC':m.cosh,'40CF':m.sinh,'40D2':m.acos,'40D5':m.atan,
            '40DB':m.asin,'40DE':m.acos,'40E1':m.atan,'40E4':m.asin,'40EA':m.atanh,
            '40ED':m.asinh,'40B4':m.exp,'40B7':lambda x:10**x,'4096':lambda x:1/x,
            '407B':lambda x:x**3,'4081':lambda x:x**2,
        }.items():
            check(id,x,y,[func(x)])
        for id in ('40BA','40BD'):
            check(id,x,y,[m.sin(x),m.cos(x)])
        check('40C6',x,y,[m.sinh(x),m.cosh(x)])
        check('408A',x,y,[-x,-y])
        check('40F6',x,y,[m.hypot(x,y),m.atan2(y,x)])
        check('4102',x,y,[m.atan2(y,x)])
    for x,y in [(2,1),(3,-2)]:
        check('40F0',x,y,[m.acosh(x)])
        check('40F3',x,y,[x*m.cos(y),x*m.sin(y)])
    for z in [1+2j,-1.25+0.5j]:
        x,y=z.real,z.imag
        for id,f in {
            '4E8B':lambda z:z*z,'4E91':lambda z:1/z,'4E9D':c.sqrt,'4EA0':c.log,
            '4EA3':c.log10,'4EA6':lambda z:10**z,'4EA9':c.exp,'4EB5':complex.conjugate,
            '4EB8':lambda z:z*3,'4EBB':lambda z:z/3,
            '4EBE':lambda z:complex(int(z.real),int(z.imag)),
            '4EC1':lambda z:z-complex(int(z.real),int(z.imag)),
            '4EC4':lambda z:complex(m.floor(z.real),m.floor(z.imag)),
        }.items():
            out=f(z)
            check(id,x,y,[out.real,out.imag],12)
        check('4E97',x,y,[abs(z)],12)
        check('4E9A',x,y,[x*x+y*y],12)

    for id,f in [('4E85',complex.__sub__),('4E88',complex.__add__),('4E8E',complex.__mul__),('4E94',complex.__truediv__)]:
        for a,b in [(3+4j,1+2j),(-2+3j,2-1j)]:
            z=f(a,b)
            test(id,f'FPS1/FPST={a}, OP1/2={b} → {z:.10g}, popped 18 bytes',
                 ram={0xa1ee:bcd(a.real,12)+bcd(a.imag,12),op(1):bcd(b.real,12),op(2):bcd(b.imag,12)},
                 memory={op(1):z.real,op(2):z.imag,0x9824:b'\xee\xa1'})
    test('4105','Set both components to typed complex zeros',
         ram={op(1):real(2),op(2):real(-1)},memory={op(i):bcd(0,12) for i in (1,2)})
    for id,v,w in [('40BD',30,0.5),('40C0',60,0.5),('40C3',45,1.0),
                   ('40DE',0.5,60.),('40E1',1,45.),('40E4',0.5,30.),('40BA',1,m.sin(1))]:
        test(id,f'With trigDeg set, OP1={v} → {w:.12g}',ram={0x89f0:b'\x04',op(1):bcd(v)},memory={op(1):w})
    for x,y in [(1,2),(2,1),(2,2),(-3,2)]:
        for id,u,v in [('4108',y,x),('410B',x,y),('410E',abs(x),abs(y)),('4111',x,y)]:
            args={op(i):real(t) for i,t in enumerate([x,y,x,y],1)}
            args[0xa000]=real(y)
            operands={'4108':'OP4 vs OP3','410B':'OP1 vs [HL]','410E':'|OP1| vs |OP2|','4111':'OP1 vs OP2'}
            if id=='410B': args[op(2)]=real(8)
            test(id,operands[id]+', carry for less, Z for equal across four signed cases',
                 ram=args,flags=(65,(u<v)+64*(u==v)))
    for x in (0,1,2,-3,1.5):
        for id,rule in [('422E',x>0 and int(x)==x),('4231',x>=0 and int(x)==x),('4234',int(x)==x),
                        ('4237',int(x)%2==0),('423A',x==1)]:
            test(id,f'OP1={x}, HL=OP1+1, A=$10 → Z={int(rule)}',regs={'hl':op(1)+1,'af':0x1000},
                 ram={op(1):bcd(x)},flags=(64,64*rule))
    for id,x in [('42C7',-1),('42CA',2),('42CD',1.5),('42D0',0),('42D3',0),('4099',2),('4096',0)]:
        code=0x82 if id in ('4099','4096') else 0x84
        obj=bcd(x,12 if id=='42CA' else 0)
        test(id,f'OP1={x}'+(' (complex tag)' if id=='42CA' else '')+
             (', OP2=0' if id=='4099' else '')+f' → handler with A=errNo=${code:02X}',
             ram={op(1):obj,op(2):bcd(0),0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')},
             error=True,expect={'a':code},memory={0x86dd:bytes([code,0xaa,0xaa])})
    for k in ('40D8','40E7'):
        for y,x in [(1,2),(1,-2),(-1,2),(-1,-2),(1,0)]:
            a=m.atan2(y,x)
            if k=='40E7': a=m.degrees(a)
            test(k,f'D=0, trigDeg=1, OP1={y}, OP2={x} → OP1 ≈ {a:.12g}',
                 regs={'de':0},ram={op(1):bcd(y),op(2):bcd(x),0x89f0:b'\x04'},memory={op(1):a})
        for d,out in [(0,m.atan(.5)),(4,m.pi-m.atan(.5)),(8,m.atan(.5)-m.pi),(16,m.atan(2)),(128,m.atanh(.5))]:
            test(k,f'OP1=1, OP2=2 in radians with D=${d:02X} → OP1 ≈ {out:.12g}',
                 regs={'de':d<<8},ram={op(1):bcd(1),op(2):bcd(2)},memory={op(1):out})
    for x in (-1.2356,1.2356):
        for k,v in [('405D',m.floor(x)),('4060',int(x)),('4093',x-int(x)),('40A5',int(x)),
                    ('40A8',round(x,2)),('40A2',round(x,2))]:
            test(k,f'OP1={x}, D=2, fixed decimals=2 → OP1={v:.6g}',
                 regs={'de':0x0200},ram={op(1):bcd(x),0x97b0:b'\x02'},memory={op(1):float(v)})
        test('4090','Toggled the sign bit of nonzero OP2 for both signs',ram={op(2):bcd(x)},memory={op(2):bcd(-x)})
    for x in (2,3):
        for k,func in [('409C',m.sqrt),('40AB',m.log),('40AE',m.log10),('4B85',m.factorial)]:
            check(k,x,2,[func(x)])
        check('47A1',x,3,[x**3])
        check('479E',x,3,[3**(1/x)])
    for x in (-50,-10,0,10,50):
        test('4252',f'Exponent bias difference {x} → binary magnitude in OP1+1, packed BCD in A',
             ram={op(1)+1:bytes([128+x])},expect={'a':int(str(abs(x)),16)},memory={op(1)+1:bytes([abs(x)])})
    for x in (1,-3):
        for k in ('4270','4279'):
            test(k,'Real OP1 preserved on the normal path for both signs',ram={op(1):real(x)},memory={op(1):real(x)})
    test('4270','A nonzero mantissa with exponent $1C underflows to real zero',
         ram={op(1):bytes.fromhex('001c10000000000000')},memory={op(1):real(0)})
    test('409F','Rounded 1.23456789156 to ten significant digits',
         ram={op(1):bcd(1.23456789156)},memory={op(1):1.234567892})
    test('40B1','Normalized a leading zero nibble by shifting digits and reducing exponent',
         ram={op(1):bytes.fromhex('008101234500000000')},memory={op(1):1.2345})
    for k in ['42C7','42CA','42CD','42D0','42D3']:
        for n in [1,2,99]:
            test(k,'Positive integers 1, 2, 99 accepted with OP1 preserved and '+('NZ' if k in ['42D0','42D3'] else 'Z'),
                 ram={op(1):real(n)},memory={op(1):real(n)},flags=(64,0 if k in ['42D0','42D3'] else 64))
    for a,func,label in [(192,m.log10,'log₁₀'),(193,lambda x:10**x,'10 to power'),(194,m.sin,'sine in radians')]:
        for n in [2,3]:
            test('5077',f'A=${a:02X} selected {label}, real OP1 inputs 2 and 3',regs=dict(af=a<<8),
                 ram={op(1):real(n)},memory={op(1):float(func(n))})
    for n,x in [(1,3),(2,4),(4,10),(12,6)]:
        for a,y in [(211,100*n*m.expm1(m.log1p(x/100)/n)),(212,100*m.expm1(n*m.log1p(x/(100*n))))]:
            label='effective → nominal' if a==211 else 'nominal → effective'
            test('507A',f'A=${a:02X} converts {label} annual percent. OP1=period count, rate popped from FPS. Checked 1, 2, 4 and 12 periods',
                 regs=dict(af=a<<8),home='closed',ram={op(1):real(n),0x9824:word(0xa209),0xa200:real(x)},
                 memory={op(1):y,0x9824:word(0xa200)})
