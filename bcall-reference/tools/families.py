"""Behavior oracles derived from the common ROM tails, plus adjacent unknowns."""
from pathlib import Path
import re


def add_cases(test, sources, op, word, real):
    rom = Path('.cache/ti83plus.rom').read_bytes()
    for i in range(0x4681,0x4741,3):
        id=f'{i:04X}'
        label=sources['470D' if id=='470E' else id]['wilson'][0]
        match=re.fullmatch(r'_CPY(TO\d|O\dTO)ES(T|\d+)',label,re.I)
        direction, index=match.groups()
        number=int(re.search(r'\d',direction)[0])
        depth=int(index.replace('T','0'))
        load=direction.upper().startswith('TO')
        for top in (0xa200,0xa355):
            slot=top-9*(1+depth)
            src,dst=(slot,op(number)) if load else (op(number),slot)
            tag=f'OP{number}'
            pos=f'[($9302) − {9*(1+depth)}]'
            blob=bytes((k*7+number+depth+top)%256 for k in range(9))
            desc=(pos+' → '+tag if load else tag+' → '+pos)
            test(id,desc+', nine bytes. Checked two stack bases and adjacent guards',
                 ram={0x9302:word(top),src:blob,dst-1:b'X'+bytes(9)+b'Y'},
                 memory={0x9302:word(top),src:blob,dst-1:b'X'+blob+b'Y'},
                 expect={'hl':src+9,'de':dst+9})
    for id in ('5089','508C'):
        for ix,bc in [(0xa000,3),(0xa100,0xfffe)]:
            test(id,'A ← (IX + BC) for +3 and −2. IX and BC preserved',
                 regs={'ix':ix,'bc':bc},ram={(ix+bc)&65535:b'\x76'},expect={'ix':ix,'bc':bc,'a':118})
    for id,value in [('4C57',0),('4C5A',6)]:
        test(id,f'Set ($9652) to {value}, AF preserved',ram={0x9652:b'\xaa'},expect={'af':0x3411},
             memory={0x9652:bytes([value])})
    test('4CB7','Copied ($817B) into penCol, AF preserved',
         ram={0x817b:b'B'},memory={0x86d7:b'B'},expect={'af':0x3411})
    test('4D6B','Restored curRow/curCol and $8A02, merged saved text flags except bit 4',
         ram={0x8588:bytes([5,11,0,0x2a,0xb1]),0x89f5:b'\x02'},
         memory={0x844b:b'\x05\x0b',0x8a02:b'\x2a',0x89f5:b'\xa3'})
    test('4D0E','Zero count at HL → B=0, HL advanced once and Z set',
         expect={'b':0,'hl':0xa001},flags=(64,64))
    for x in (0,3,0x80,0xff):
        test('4D59','A masked to seven bits, DE=4×A and HL=12×A after masking',
             regs={'af':x<<8},expect={'a':x&127,'hl':12*(x&127),'de':4*(x&127)})
    for x,y in [(0x46,0x42),(0x46,0x44),(7,0)]:
        test('4F9F','Compared ($92C5) with bit 2 removed against ($92C6), checked C and Z',
             ram={0x92c5:bytes([x,y])},expect={'a':x&251,'hl':0x92c6},
             flags=(65,64*((x&251)==y)+((x&251)<y)))
    for n in [1,3,0]:
        size=n or 256
        a=bytes((i+193)%256 for i in range(size))
        b=bytes((i*3+17)%256 for i in range(size))
        left=bytes((x*2+y//128)%256 for x,y in zip(a,b))
        right=bytes(y*2%256 for y in b)
        test('4DA7','Shifted each (HL high, DE low) byte pair left once, B=0 ran 256 iterations',
             regs={'bc':n<<8},ram={0xa000:a,0xa100:b},
             memory={0xa000:left,0xa100:right},expect={'hl':0xa000+size,'de':0xa100+size,'b':0})
    for id,ptr in [('4A05',0x422c),('4A08',0x4102)]:
        for n in (0,1,0x68,0x69,0x71):
            byte=id=='4A08' and n<0x69
            a=0x4099+n if byte else ptr+2*(n-(0x69 if id=='4A08' else 0))
            start=7*16384+a-0x4000
            val=int.from_bytes(rom[start:start+(1 if byte else 2)],'big')
            for key in (id,'4A02'):
                prefix=0xfc if id=='4A05' else 0xfe
                test(key,('Extended key $%02X via keyExtend'%prefix if key=='4A02' else 'Direct index A')+
                     ' → DE from '+('page 07 table $422C' if id=='4A05' else 'page 07 tables $4099/$4102, split at $69'),
                     regs={'af':(prefix if key=='4A02' else n)<<8},ram={0x8446:bytes([n])},expect={'de':val})
    for id in ['4C5D','4603']:
        base=0x5750 if id=='4C5D' else 0x6889
        page=0x1b if id=='4C5D' else 0x19
        start=page*16384+base-0x4000
        table=rom[start:start+18]
        for a in [table[0],table[-1],next(x for x in range(256) if x not in table)]:
            test(id,f'Z reports A membership in the 18 bytes at {page:02X}:{base:04X}',
                 regs={'af':a<<8},expect={'hl':0xa000,'bc':0x1234} if id=='4C5D' else {},flags=(64,64*(a in table)))
    for n in range(7):
        for id,i in [('423D',1),('4240',2)]:
            a=0x15b0+n*9
            test(id,f'OP{i} receives type 0 and ten bytes from $15B0+9×A for A=0…6',
                 regs={'af':n*256},ram={op(i):b'X'*11},memory={op(i):b'\0'+rom[a:a+10]})
    for id in ('44DA','4CBD','50A7','8033','8036','8039','803C','803F'):
        for af in (0,65535):
            regs=dict(af=af,hl=0xa000,de=0xa100,bc=0x1234,ix=0x4567,iy=0x89f0)
            test(id,'RET with AF, BC, DE, HL, IX and IY preserved for two flag patterns',regs=regs,expect=regs)
    for id in ('4F5A','4F5D','4F81','5059','4003','4006','4F57','4F78','4FF0','4FF9','505C'):
        code=Path('.cache/flow',id+'.asm').read_text().splitlines()
        base=int(next(x.split(',')[1] for x in code if 'LD HL,0x9b' in x),16)
        flags={0x9b80:(0x34,1),0x9b84:(0x34,5),0x9b78:(0x33,4),0x9bc4:(0x34,6),
               0x9b9c:(0x35,5),0x9bcc:(0x35,1),0x9b7c:(0x34,7),0x9b88:(0x34,0),
               0x9ba0:(0x35,6),0x9ba8:(0x36,0),0x9bb4:(0x36,3)}
        offset,bit=flags[base]
        addr=0x89f0+offset
        test(id,f'Page $FF in descriptor ${base:04X} clears enable bit {bit} at IY+${offset:02X}',
             ram={base:bytes([0,64,255]),addr:b'\xff'},memory={addr:bytes([255^(1<<bit)])})
    for x,y,z in [(3,2,4),(4,1,4),(2,1,9),(2,2,4)]:
        test('4C12','Accepted OP2 ≤ OP1 ≤ OP3 and copied OP3 into OP2',
             ram={op(1):real(x),op(2):real(y),op(3):real(z)},memory={op(2):real(z)})
    for id in ('47E9','47E6'):
        test(id,'Bit 5 already set at the addressed slot → NZ, original byte preserved',
             regs={'hl':0xa000,'de':0xfe00},ram={0xa000:b'\x20'},memory={0xa000:b'\x20'},flags=(64,0))
    test('4F27','Repacked ten bytes at HL as nine at DE, discarding byte 2 and biasing byte 1',
         ram={0xa000:bytes(range(10))},memory={0xa100:bytes([0,129,3,4,5,6,7,8,9])},
         expect={'hl':0xa00a,'de':0xa109})
