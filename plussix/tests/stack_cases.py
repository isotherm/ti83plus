"""Drive the signed Home hook with real keys and inspect the live ES frame."""
from decimal import Decimal, localcontext, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path
from random import Random

keys=dict(zip('0123456789+-*/~','21 22 1a 12 23 1b 13 24 1c 14 a b c d 11'.split()))
operators={'+':0x70,'-':0x71,'*':0x82,'/':0x83}

def cells(x,n):
    payload=bytearray()
    for i in range(n):
        tag=(128 if x<0 and not i else 0) | (32 if i+1<n else 0)
        limb=abs(x)//10**(14*i)%10**14
        payload.extend([tag,i])
        payload.extend(bytes.fromhex(f'{limb:014d}'))
    return payload

def native(value):
    with localcontext() as ctx:
        ctx.prec=14
        ctx.rounding=ROUND_HALF_UP
        y=Decimal(value.numerator)/Decimal(value.denominator)
        digits=''.join(map(str,y.as_tuple().digits)).ljust(14,'0')
        return bytes([1,128 if y<0 else 0,128+y.adjusted()])+bytes.fromhex(digits)

def expression(a,op,b):
    return str(a).replace('-','~')+op+str(b).replace('-','~')

def sequence(expr):
    return 'f '+' '.join(keys[c] for c in expr)+' 9 '

def corpus():
    yield from [(0,'/',3),(2,'+',3),(5,'-',5),(-12,'*',-34),(1,'/',3),
                (100,'/',15),(12,'/',-18),(-4,'-',-6),(-3,'+',-2),
                (10**14+1,'-',10**14),(10**28+3,'-',10**28),
                (123456789012345,'*',98765432109876),
                (10**20+1,'/',10**14+1),(10**28,'/',10**14)]
    for value in (999999999999994,999999999999995,100000000000005,100000000000000):
        yield value,'+',0
        yield -value,'/',10
    for n in [14,28,42,56,70,84,98]:
        yield 10**n-1,'+',1
        yield 10**n,'-',1
    rng=Random(150)
    for op in operators:
        for _ in range(24):
            digits=rng.choice([2,5,8,14,16,19])
            a,b=(rng.randrange(1,10**digits)*rng.choice((-1,1)) for _ in range(2))
            yield a,op,b

    # Shorter multiplier on either side, full-cell carry chains, and
    # equal-width Euclid steps through all three scratch positions.
    yield from [(int('8'*50),'*',10**50-1),(10**49+1,'*',10**49+1),
                (0,'*',10**15+3),(10**15+3,'*',0),
                (10**14-1,'*',10**14-1),(9,'*',10**28-1),
                (10**15+7,'/',10**15+7),(832040,'/',514229),
                (832040*37,'/',514229*37),(10**28-1,'/',10**14-1)]

def exercise(run,home,base):
    cases=list(corpus())
    for start in range(0,len(cases),8):
        batch=cases[start:start+8]
        name='limbs-'+str(start)
        exprs=[expression(*args) for args in batch]
        screens,_,_=run(name,home+''.join(map(sequence,exprs)))
        lines=Path('build/'+name+'.log').read_text().splitlines()
        frames=[l.split() for l in lines if l.startswith('cells ')]
        metrics=[l.split() for l in lines if l.startswith('math ')]
        answers=[s for s in screens[7:] if s.key=='09']
        assert len(frames)==len(metrics)==len(answers)==len(batch),(name,len(frames),len(metrics))
        for expr,(a,op,b),frame,stats,s in zip(exprs,batch,frames,metrics,answers):
            n=len(expr)//14+1
            expected=cells(a,n)+cells(b,n)+bytes([31,operators[op]])+bytes(7)
            assert int(frame[1])==n and bytes.fromhex(frame[2])==expected,expr
            size,cycles,adds,subs,shifts,reads,ok=map(int,stats[1:8])
            assert size==27+54*n and reads==1 and ok==1,(expr,stats)
            assert adds==subs==shifts==0,(expr,stats)
            result={'+':a+b,'-':a-b,'*':a*b,'/':Fraction(a,b) if op=='/' else None}[op]
            assert bytes.fromhex(stats[8])==native(result),(expr,result,stats)
            num,den=str(result.numerator),str(result.denominator)
            if den!='1' and max(len(num),len(den))<=15:
                rows=[num,'-'*max(len(num),len(den)),den]
            else:
                text=str(result)
                rows=[text[i:i+15] for i in range(0,len(text),15)]
            actual=[s.text[i:i+16].strip().decode('latin1') for i in range(0,128,16)]
            actual=[r for r in actual if r and r!=chr(0xe0)]
            assert actual[-len(rows):]==rows,(expr,actual,rows)
            assert s.stacks==base.stacks,expr
    print(len(cases),'signed-page ES arithmetic cases passed')

def benchmark(run,home):
    samples=['2+3','1/3','100/15','9'*28+'+1','1'+'0'*28+'-1',
             '123456789012345*98765432109876','100000000000000000001/100000000000001']
    seq=home+''.join(map(sequence,samples))
    data=[]
    for name,fixture in [('es',None),('general','general')]:
        run('bench-'+name,seq,fixture)
        lines=Path('build/bench-'+name+'.log').read_text().splitlines()
        data.append([l.split() for l in lines if l.startswith('math ')])
    assert len(data[0])==len(data[1])==len(samples)
    for expr,new,old in zip(samples,*data):
        assert new[6:8]==['1','1'] and old[6:8]==['0','1']
        assert new[8]==old[8] and old[1]=='1692'
        print('benchmark',expr,new[1],new[2],old[2],'SP',new[9],old[9])


def boundaries(run,home,third,fraction):
    # Rejected after evaluation, accepted at 128 bytes, rejected before
    # planning at 129 bytes. Then exercise normal evaluation in each session.
    for name,expr,expected in [
        ('too-wide','1'+'0'*53+'/1'+'0'*51+'1',[(459,0)]),
        ('max-input','0'*125+'1+2',[(567,1)]),
        ('over-input','0'*126+'1+2',[])]:
        screens,_,_=run(name,home+sequence(expr)+'f '+third,'nested')
        metrics=[l.split() for l in Path('build/'+name+'.log').read_text().splitlines()
                 if l.startswith('math ')]
        assert [(int(m[1]),int(m[7])) for m in metrics]==expected+[(81,1)]
        assert screens[-6].text.rstrip().rstrip(bytes([0xe0])).rstrip().endswith(
            b'10' if name=='too-wide' else b'3')
        fraction(screens[-1])
