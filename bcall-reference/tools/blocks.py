"""Independent first-block checks against TilEm for every code entry."""
from relations import entries, instructions, DATA, address, CACHE
from pathlib import Path
from collections import Counter
import subprocess
import json
import re

stops=set('JR JP RET RST CALL DJNZ HALT'.split())
def block(k):
    at=entries[k]['target']
    result={}
    while at not in result:
        size,asm=instructions[at]
        result[at]=(size,asm)
        if asm.split()[0] in stops: return result
        at=address(int(at[:2],16),int(at[3:],16)+size)
    raise AssertionError(k)

blocks={k:block(k) for k in entries if k not in DATA}
log=CACHE/'blocks.log'
def run():
    payload=''.join(f'{k} {next(reversed(b))[3:]}\n' for k,b in blocks.items())
    subprocess.run([CACHE/'trace',CACHE/'ti83plus.rom','--blocks',log],input=payload,text=True,check=True)

def state(row):
    site,*values=row.lstrip('=').split()
    regs=dict(zip(('AF','BC','DE','HL','IX','IY','SP','I','IFF','IM'),(int(x,16) for x in values[:10])))
    regs['PC']=int(site[3:],16)
    events={c:{int(x[1:5],16):int(x[6:],16) for x in values[10:] if x.startswith(c)} for c in 'RW'}
    return site,regs,events


def verify_step(site,regs,events,post,size,asm):
    op,*rest=asm.split()
    args=rest[0].split(',') if rest else []
    r=regs.copy()
    reads=events['R']
    writes={}
    flagmask=0xff
    def get(x):
        if x.startswith('0x'):return int(x,16)
        if x.startswith('('):return reads[ptr(x)]
        if x in r:return r[x]
        for p in ('AF','BC','DE','HL'):
            if x in p:return (r[p]>>8 if x==p[0] else r[p]&255)
        raise ValueError(x)
    def ptr(x):
        a=x[1:-1]
        if '+' in a or '-' in a:return (get(a[:2])+int(a[2:],16))&65535
        return get(a)
    def read16(a):return reads[a]+256*reads[(a+1)&65535]
    def write(a,v,n=1):
        for i in range(n):
            dest=(a+i)&65535
            if dest>=0x8000:writes[dest]=(v>>(8*i))&255
    def put(x,v):
        if x.startswith('('): write(ptr(x),v)
        elif x in r:r[x]=v&65535
        else:
            for pair in ('AF','BC','DE','HL'):
                if x==pair[0]: r[pair]=((v&255)<<8)|(r[pair]&255);return
                if x==pair[1]: r[pair]=(r[pair]&65280)|(v&255);return
            raise ValueError(x)
    def flags(v,c=None,wide=False):
        nonlocal flagmask
        flagmask=0xc1
        n=65536 if wide else 256
        put('F',int(get('F')&1 if c is None else c) | (64 if v%n==0 else 0) | (128 if v%n>=n//2 else 0))
    def push(v):
        put('SP',get('SP')-2)
        write(r['SP'],v,2)
    def pop():
        v=read16(r['SP'])
        put('SP',r['SP']+2)
        return v
    f=get('F')
    carry=f&1
    pc=r['PC']
    r['PC']+=size
    branch=None
    if op in stops:
        if op=='DJNZ':
            put('B',get('B')-1)
            take=get('B')!=0
        elif len(args)==2 or op=='RET' and args:
            take=bool({'C':carry,'NC':not carry,'Z':f&64,'NZ':not f&64,'M':f&128,'P':not f&128}[args[0]])
        else:take=True
        if take:
            if op in ('CALL','RST'):push(r['PC'])
            if op=='RET':r['PC']=pop()
            elif op=='HALT':r['PC']=pc
            else:r['PC']=get('HL') if args[-1]=='(HL)' else get(args[-1])
        branch=take
    elif op=='LD':
        d,s=args
        v=read16(ptr(s)) if s.startswith('(') and d in r else get(s)
        if d.startswith('(') and s in r:write(ptr(d),v,2)
        else:put(d,v)
        if s=='I':flags(v)
    elif op=='PUSH':push(get(args[0]))
    elif op=='POP':put(args[0],pop())
    elif op=='EX':
        if args[0]=='DE':r['DE'],r['HL']=r['HL'],r['DE']
        else:
            v=pop();push(r['HL']);r['HL']=v
    elif op in ('INC','DEC'):
        d=args[0]
        v=get(d)+(1 if op=='INC' else -1)
        put(d,v)
        if d not in r:flags(v)
    elif op in ('BIT','SET','RES'):
        b,x=args
        mask=1<<get(b)
        if op=='BIT':flags(get(x)&mask)
        else:put(x,get(x)|mask if op=='SET' else get(x)&~mask)
    elif op in ('ADD','ADC','SUB','SBC','CP'):
        d=args[0] if len(args)==2 else 'A'
        v=get(args[-1])+(carry if op in ('ADC','SBC') else 0)
        v=get(d)+(-v if op in ('SUB','SBC','CP') else v)
        wide=d in r
        if op!='CP':put(d,v)
        c=not 0<=v<(65536 if wide else 256)
        if wide and op=='ADD':
            flagmask=0xc1
            put('F',f&192|int(c))
        else:flags(v,c,wide)
    elif op in ('AND','OR','XOR'):
        x=get(args[0]);a=get('A')
        v={'AND':a&x,'OR':a|x,'XOR':a^x}[op]
        put('A',v);flags(v,0)
    elif op in ('LDI','LDIR','CPIR'):
        v=reads[r['HL']]
        put('HL',r['HL']+1);put('BC',r['BC']-1)
        flagmask=0xc1
        if op=='CPIR':flags(get('A')-v)
        else:
            write(r['DE'],v);put('DE',r['DE']+1)
        if op!='LDI' and r['BC'] and (op!='CPIR' or get('A')!=v):r['PC']=pc
    elif op in ('RRD','RLD'):
        a,v=get('A'),get('(HL)')
        lo,w=(v&15,((a&15)<<4)|(v>>4)) if op=='RRD' else (v>>4,(v<<4)|(a&15))
        put('A',a&240|lo);put('(HL)',w);flags(get('A'))
    elif op in ('RLA','RRA','RRCA','RL','RR','SRL','SLA','SRA'):
        x=args[0] if args else 'A'
        a=get(x)
        if op in ('RLA','RL','SLA'):v,c=a*2+(0 if op=='SLA' else carry),a>>7
        else:
            c=a&1
            v=(a>>1)|({'RRCA':c<<7,'SRL':0,'SRA':a&128}.get(op,carry<<7))
        put(x,v)
        if args:flags(v,c)
        else:flagmask=0xc1;put('F',f&192|c)
    elif op=='DAA':
        a=get('A')
        adjust=(6 if f&16 or a%16>9 else 0)+(96 if carry or a>153 else 0)
        put('A',a+(-adjust if f&2 else adjust))
        flags(get('A'),bool(carry or a>153))
    elif op=='CPL':put('A',~get('A'));flagmask=0xc1
    elif op in ('SCF','CCF'):put('F',f&192|(1 if op=='SCF' else 1-carry));flagmask=0xc1
    elif op in ('DI','EI'):r['IFF']=int(op=='EI')
    elif op=='IM':r['IM']=int(args[0])
    elif op=='IN':put('A',post['AF']>>8)  # Peripheral input is external.
    elif op not in ('OUT','NOP'):raise ValueError(asm)
    assert writes==events['W'],(site,asm,writes,events['W'])
    for k,v in r.items():
        mask=(0xff00|flagmask) if k=='AF' else 65535
        assert not (v^post[k])&mask,(site,asm,k,hex(v),hex(post[k]),regs)
    return branch


def audit():
    results={k:[] for k in blocks}
    for group in log.read_text().split('@')[1:]:
        header,*lines=group.splitlines()
        k,seed=header.split()
        assert int(seed)==len(results[k])
        stream=list(map(state,lines))
        assert stream[0][0]==entries[k]['target']
        b=blocks[k]
        for (site,r,events),(to,post,_) in zip(stream,stream[1:]):
            size,asm=b[site]
            taken=verify_step(site,r,events,post,size,asm)
        assert taken is not None or len(stream)==1025,(k,site,asm)
        results[k].append(dict(steps=len(stream)-1,site=site,asm=asm,taken=taken,next=to))
    assert all(len(samples)==2 for samples in results.values())
    (CACHE/'blocks.json').write_text(json.dumps(results,indent=1)+'\n')
    print('Entry instructions checked',sum(v['steps'] for pair in results.values() for v in pair))
    print('Endings',Counter(v['taken'] for pair in results.values() for v in pair))


if __name__=='__main__':
    run()
    audit()
