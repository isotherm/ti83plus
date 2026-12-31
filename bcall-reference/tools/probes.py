"""Small reproducible observations. Fail on a mismatch, even for undocumented entries."""
import contracts
import re
import subprocess
from collections import defaultdict
from pathlib import Path

CACHE = Path('.cache')


def real(n):
    digits = str(abs(n))
    return bytes([128 if n < 0 else 0, 127 + len(digits)]) + bytes.fromhex(digits.ljust(14, '0'))


def op(i):
    return 0x8478 + (int(i)-1)*11


def word(n):
    return n.to_bytes(2, 'little')


def verify(sources, *, inputs_only=False):
    cases = []
    notes = defaultdict(list)
    exits = defaultdict(lambda: dict(returned=0,handler=0,transfer=0))

    def test(id, note, *, regs=None, ram=None, expect=None, memory=None, flags=None, display=None, black=False, error=False, home=False, peer=None, until=None, irq=False, native=None, stripes=False, key=None, extended=False, archive=None):
        assert memory or expect or flags or display or peer
        initial = dict(af=0x3411, bc=0x1234, de=0xa100, hl=0xa000, ix=0, iy=0x89f0)
        initial.update(regs or {})
        patches = dict(ram or {}) if home else {0x9822: bytes.fromhex('00a000a200b000b0'), **(ram or {})}
        pairs = [(a+i, b) for a, data in patches.items() for i,b in enumerate(data)]
        options=int(error)+2*(display is not None)+4*black+8*bool(home)+16*(home=="closed")+32*bool(peer)+64*bool(until)+128*irq+256*(native is not None)+512*stripes+1024*(bool(peer) and len(peer)>=4)+2048*bool(key)+4096*extended
        options+={None:0,'store':8192,'recall':16384}[archive]
        fields = [int(id,16)+(options<<16), *initial.values(), len(pairs), *(v for p in pairs for v in p)]
        wire=None
        if peer:
            tx,rx,pc,*final=peer
            if final:
                threshold=final[1]<<16 | final[2] if len(final)==3 else len(tx)
                fields.extend([threshold,final[0]])
            fields.extend([0xffff if isinstance(pc,tuple) else 0,pc[0] if isinstance(pc,tuple) else pc,len(rx),*rx])
            wire=f'{len(rx)}/0/{tx.hex()}'
        if until:
            assert not error
            page,pc,sp=until
            fields.extend(until)
            note+=f' (checked on reaching `{page:02X}:{pc:04X}`'+(f', SP=${sp:04X}' if sp else '')+')'
        if key:
            assert irq
            fields.append(key)
            note+=f' (TilEm key ${key:02X} held from first HALT)'
        if native is not None:
            fields.append(native)
            note=('Native JP with prepared stack. ' if native else 'Native CALL. ')+note
        exits[id]['transfer' if until else 'handler' if error else 'returned']+=1
        cases.append((' '.join(f'{v:x}' for v in fields), id, note, expect, memory, flags, display, wire, contracts.fixture(locals())))

    for id, row in sources.items():
        name = row.get('ti', [''])[0].lstrip('_')
        match = re.fullmatch(r'OP(\d)(To|Ex)OP(\d)', name)
        if match:
            i, kind, j = match.groups()
            x, y = bytes(range(1,12)), bytes(range(11,22))
            exchange = kind == 'Ex'
            test(id, f'OP{i} {"↔" if exchange else "→"} OP{j}, 11 bytes',
                 ram={op(i):x,op(j):y}, memory={op(i):y if exchange else x,op(j):x})
        match = re.fullmatch(r'OP(\d)Set(\d+)', name)
        if match:
            i,n = match.groups()
            test(id, f'OP{i} ← real {n}', ram={op(i):b'\xff'*9}, memory={op(i):real(int(n))})
        match = re.fullmatch(r'ZeroOP(\d)',name)
        if match:
            a = op(match[1])
            test(id, f'OP{match[1]} ← 11 zero bytes', ram={a:b'X'*12}, memory={a:bytes(11)+b'X'})
        match = re.fullmatch(r'Mov(\d+)B',name)
        if match or id == '4159':
            n = int(match[1]) if match else 11
            data = bytes(range(1,n+2))
            test(id, f'[HL] → [DE], {n} bytes', ram={0xa000:data}, memory={0xa100:data[:-1]+b'\0'})
        match = re.fullmatch(r'Cpy(O\dTo|To\d)FPS(T|\d+)',name)
        if match:
            direction, depth = match.groups()
            i = re.search(r'\d',direction)[0]
            a = 0xa200 - 9*(1+int(depth.replace('T','0')))
            src,dst = (op(i),a) if direction.startswith('O') else (a,op(i))
            data = bytes(range(1,10))
            test(id, f'${src:04X} → ${dst:04X}, 9 bytes at FPS=$A200',
                 ram={src:data}, memory={dst:data,0x9824:word(0xa200)})
        match = re.fullmatch(r'(Push|Pop)(RealO|OP)(\d)',name)
        if match:
            kind,_,i = match.groups()
            push = kind == 'Push'
            src,dst = (op(i),0xa200) if push else (0xa1f7,op(i))
            test(id, f'{kind} real 7 {"from" if push else "into"} OP{i}, FPS {"+" if push else "−"}9',
                 ram={src:real(7)},memory={dst:real(7),0x9824:word(0xa209 if push else 0xa1f7)})

    for id,src,label in [('43CC',op(1),'OP1/OP2'),('43C6',op(3),'OP3/OP4'),('43CF',0xa000,'HL → $A000')]:
        test(id, f'{label}, 11-byte stride → FPS (2 then 3), FPS +18',
             ram={src:real(2)+b'XY'+real(3)},memory={0xa200:real(2)+real(3),0x9824:word(0xa212)})
    for id, n in [('41CE',11),('41B0',8)]:
        test(id, f'Zeroed {n} bytes at HL',ram={0xa000:b'Z'*(n+1)},memory={0xa000:bytes(n)+b'Z'})
    for id, n in [('417A',1),('4180',2)]:
        test(id,f'[HL] → OP{n}, 9 bytes',ram={0xa000:real(123)},memory={op(n):real(123)})
    for id, x,y,z,sign in [
        ('4072',2,3,5,'+'),('406F',2,3,-1,'−'),('4084',2,3,6,'×'),('4099',6,3,2,'÷'),
        ('4081',4,0,16,'²'),('4069',2,0,3,'+1'),('406C',2,0,1,'−1'),
        ('4066',4,0,8,'×2'),('407E',4,0,2,'÷2'),('408D',7,0,-7,'negate'),
        ('425E',-7,0,7,'absolute value'),('4261',700,0,7,'÷100'),('4264',70,0,7,'÷10'),
        ('4267',70,0,7,'÷10'),('426A',7,0,70,'×10')]:
        test(id, f'OP1={x} {sign} ' + (f'OP2={y} ' if y else '') + f'→ OP1={z}',
             ram={op(1):real(x),op(2):real(y)},memory={op(1):real(z)})
    for id,i in [('478C',1),('478F',2)]:
        test(id, f'A=52 → OP{i}=52', memory={op(i):real(52)})
    test('4792','HL=40960 → OP2=40960',memory={op(2):real(40960)})
    test('4009','HL → $34 $12 → HL=$1234',ram={0xa000:b'\x34\x12'},expect={'hl':0x1234})
    test('4018','A ← ($843F) = $5A, then ($843F) ← 0',ram={0x843f:b'Z'},expect={'a':90},memory={0x843f:b'\0'})
    test('4C3F','HL → Hello,0 → BC=5, HL preserved',ram={0xa000:b'Hello\0'},expect={'bc':5,'hl':0xa000})
    test('4C6F','A=$01, B=$10 (OS 1.16)',expect={'a':1,'b':16})
    test('80B7','A=1, B=0 (boot 1.00)',expect={'a':1,'b':0})
    test('4BD0','Cleared 768 bytes at $9340',ram={0x9340:b'X'*769},memory={0x9340:bytes(768)+b'X'})
    for id,n in [('400F',10),('4012',7),('8048',7),('804B',257)]:
        for x in [0,1234,65535]:
            q,r = divmod(x,n)
            boot = id.startswith('8')
            test(id, f'HL ÷ {n} → '+('DE quotient, HL remainder' if boot else 'HL quotient, A remainder'),
                 regs={'hl':x,'af':0x700,'de':n},expect={'de':q,'hl':r} if boot else {'hl':q,'a':r})
    for id,note,regs,result in [
        ('40F9','HL=101 → HL=909',{'hl':101},909),('4276','H=7, L=11 → HL=77',{'hl':0x70b},77),
        ('8042','A=7, E=11 → HL=77',{'af':0x700,'de':0xab0b},77),
        ('8045','A=7, DE=1000 → HL=7000',{'af':0x700,'de':1000},7000),
        ('4492','HL=101 → HL=92',{'hl':101},92),('509E','HL=101 → HL=96',{'hl':101},96)]:
        test(id,note,regs=regs,expect={'hl':result})
    for x in range(256):
        for id,note,y in [('41D4','A ← A >> 4',x>>4),('41D7','A ← (A << 4) mod 256',x*16%256),
                          ('80BD','A ← 0',0)]:
            test(id,note+' for all 256 A values',regs={'af':x*256+(x%2)},expect={'a':y})
    for id in ['400C']:
        for x,y in [(9,9),(9,10),(10,9)]:
            test(id,'HL compared with DE, C for less and Z for equal (9/10)',regs={'hl':x,'de':y},
                 expect={'hl':x,'de':y},flags=(0x41,64*(x==y)+(x<y)))

    # Compare both directions of hook state changes, including unnamed slots.
    for put, clear, base, offset, bit in [
        ('4F60','4F69',0x9b7c,0x34,7), ('4F63','4F6C',0x9b80,0x34,1),
        ('4F66','4F6F',0x9b84,0x34,5), ('4F7B','4F7E',0x9b88,0x34,0),
        ('4F84','4F87',0x9b78,0x33,4), ('4F8D','4F90',0x9bc4,0x34,6),
        ('4F93','4F96',0x9bcc,0x35,1), ('4F99','4F9C',0x9bc8,0x35,0),
        ('4FAB','4FAE',0x9b8c,0x34,4), ('4FB1','4FB4',0x9b90,0x35,2),
        ('4FB7','4FBA',0x9b94,0x35,3), ('4FCF','4FD2',0x9b98,0x35,4),
        ('4FE4','4FE7',0x9b9c,0x35,5), ('4FEA','4FED',0x9ba0,0x35,6),
        ('4FF3','4FF6',0x9ba8,0x36,0), ('5026','5029',0x9bac,0x36,1),
        ('502C','502F',0x9bb0,0x36,2), ('5032','5035',0x9ba4,0x35,7),
        ('5044','5047',0x9bb4,0x36,3), ('504A','504D',0x9bb8,0x36,4),
        ('506B','506E',0x9bbc,0x36,5), ('5083','5086',0x9bc0,0x36,6),
        ('50CE','50D1',0x9bd0,0x36,7), ('4C15','4C18',0x801f,0x2d,5),
        ('4C27','4C2A',0x8022,0x2d,6)]:
        flag = 0x89f0 + offset
        desc = f'bit {bit} at IY+${offset:02X}'
        test(put,f'Stored HL then A at ${base:04X}, set {desc}',
             regs={'hl':0x4567,'af':0x1200},memory={base:bytes.fromhex('674512'),flag:bytes([1<<bit])})
        test(clear,f'Cleared {desc} (paired with ${put})',
             ram={flag:b'\xff'},memory={flag:bytes([255 ^ (1<<bit)])})
    for id, addr, value in [('4C84',0x89f8,0xfb),('4C87',0x89f8,4),
                            ('4C7E',0x8a18,2),('4C8D',0x8a24,4),('4C93',0x8449,0x74),
                            ('45D3',0x85de,0x45)]:
        start = 255 if id=='4C84' else 0
        test(id,f'(${addr:04X}) changed from ${start:02X} to ${value:02X}',
             ram={addr:bytes([start])},memory={addr:bytes([value])})
    test('5074','Cleared 768 bytes at HL',ram={0xa000:b'X'*769},memory={0xa000:bytes(768)+b'X'})
    test('5089','IX=$A000, BC=5 → A=($A005), IX preserved',regs={'ix':0xa000,'bc':5},
         ram={0xa005:b'Q'},expect={'a':81,'ix':0xa000})
    test('4CE1','A=52, E=9 → A=61',regs={'de':9},expect={'a':61})
    test('80BA','A=0 on this model',expect={'a':0})
    test('4B58','A ← (DE) = $71',ram={0xa100:b'q'},expect={'a':113})
    test('4294','($9302) ← FPS = $A200',memory={0x9302:word(0xa200)})
    test('448F','HL ← FPS − 9 = $A1F7',expect={'hl':0xa1f7})
    test('429A','OP1 exponent $83 − OP2 exponent $81 → A=2',
         ram={0x8479:b'\x83',0x8484:b'\x81'},expect={'a':2})
    test('429D','OP1 exponent $83 − E=3 → A=$80',regs={'de':3},ram={0x8479:b'\x83'},expect={'a':128})
    for id,addr,mask,want in [('40FC',0x8478,31,12),('40FF',0x8478,31,0),('42DF',0x8483,31,0),
                              ('4228',0x847a,255,0),('422B',0x8485,255,0),('4258',0x8478,128,0),
                              ('4273',0x8479,255,128),('42BB',0x8479,255,93),('4FA8',0x8a04,2,0)]:
        for x in [0,1,2,12,93,128,255]:
            test(id,f'Z reflects ((${addr:04X}) AND ${mask:02X}) = ${want:02X} on 7 inputs',
                 ram={addr:bytes([x])},flags=(64,64 if x&mask==want else 0))

    for divisor in range(1,256):
        # At dividend 256, every divisor above 128 loses the ninth bit.
        q,r = divmod(256,divisor) if divisor<=128 else (0,0)
        test('4012','HL=256, A=1…128 correct. A=129…255 gave HL=0, A=0',
             regs={'hl':256,'af':divisor<<8},expect={'hl':q,'a':r,'bc':0x1234})
    test('4012','HL=$1234, A=0 → HL=$FFFF, A=$34',regs={'hl':0x1234,'af':0},
         expect={'hl':65535,'a':52})
    for text in [b'',b'Hello']:
        test('450A','Empty and five-character strings advanced HL past NUL, C flag set',
             ram={0x97a6:bytes([8]),0xa000:text+bytes(1)},expect={'hl':0xa001+len(text),'bc':0x1234,'a':52},
             flags=(1,1),memory={0x844c:bytes([len(text)])})
    for id in ('4972','500B'):
        test(id,'Queued scan $09 → key $05 in A, scan byte cleared',
             ram={0x843f:bytes([9]),0x97a6:bytes([8])},expect={'a':5},memory={0x843f:bytes(1)})
    test('450A','At row 7, col 15 and winBtm=8, Hello stopped after H with carry clear',
         ram={0x97a6:bytes([8]),0x844b:bytes([7,15]),0xa000:b'Hello\0'},
         expect={'hl':0xa001},flags=(1,0))
    test('4C45','A=1 with caller bank 1',expect={'a':1})
    # Error exits pivot SP to errSP. Place a synthetic handler at $9D99,
    # distinct from the normal continuation at $9D98.
    codes = [0x81,0x82,0x83,0x84,0x85,0x87,0x88,0x89,0x8a,0x8b,0x8c,
             0x8d,0x8e,0x8f,0x86,0x15,0x98,0x99,0x9a,0x9c,0x1b,0x9f]
    errors = {f'{0x4495+3*i:04X}':v for i,v in enumerate(codes)}
    errors.update({'4000':0x33, '44D7':0x34})
    for id,value in errors.items():
        test(id,f'Unwound to handler, A and errNo = ${value:02X}, OPS and FPS restored',error=True,
             ram={0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')},
             expect={'a':value},memory={0x86dd:bytes([value,0xaa,0xaa]),0x9828:word(0xb006),0x9824:word(0xa009)})
    from families import add_cases
    add_cases(test, sources, op, word, real)
    from operands import add_cases as operand_cases
    operand_cases(test, op, word, real)
    from numeric import numbers
    numbers(test,op,real,word)
    from leaves import leaves
    leaves(test,word)
    from paging import paging
    paging(test,word)
    from editing import editing
    editing(test,word)
    from graphics import graphics
    graphics(test)
    from cells import cells
    cells(test,word,real)
    from variables import variables
    variables(test,op,word,real)
    from collections83 import collections83
    collections83(test,op,real,word)
    from window import window
    window(test,op,real,word)
    from text83 import text83
    text83(test,word)
    from link83 import link83
    link83(test,word)
    from parser83 import parser83
    parser83(test,op,real,word)
    from monitor import monitor
    monitor(test,op,word,real)
    from sdkcases import sdkcases
    sdkcases(test,op,real,word)
    from internal import internal
    internal(test,op,real,word)
    from bootfields import bootfields
    bootfields(test,op,real,word)
    from stack83 import stack83
    stack83(test,op,real,word)
    from related import related
    related(test,op,real,word)
    from ui83 import ui83
    ui83(test,op,real,word)
    from from_session import from_session
    from_session(test,word)
    from archive83 import archive83
    archive83(test,op,real,word)
    from frames import frames
    frames(test,op,real,word)
    from plot83 import plot83
    plot83(test,op,real,word)
    from context83 import context83
    context83(test,op,real,word)
    from boot83 import boot83
    boot83(test,word)
    from calculus import calculus
    calculus(test,op,real,word)
    from calculus import archive_roundtrip
    archive_roundtrip(test,op,real,word)
    from frames import continuations
    continuations(test,op,real,word)
    if inputs_only:
        return cases
    run = subprocess.run([CACHE/'trace',CACHE/'ti83plus.rom',CACHE/'execution.log'], text=True, check=True,
                         input=''.join(c[0]+'\n' for c in cases), stdout=subprocess.PIPE)
    lines = run.stdout.splitlines()
    routes = dict(line.split() for line in lines[:1507])
    for (_,id,note,expect,memory,flags,display,wire,record),line in zip(cases,lines[1507:],strict=True):
        fields=line.split()
        if wire is not None:
            got=fields.pop()
            assert got==wire,(id,note,got,wire)
        if display is not None:
            lcd=bytes.fromhex(fields.pop())
            assert len(lcd)==768
            if display!=b'':
                assert lcd==display,(id,[(i,x,y) for i,(x,y) in enumerate(zip(lcd,display)) if x!=y][:10])
        key,*regs,ram = fields
        assert id == key
        result = dict(zip(('af','bc','de','hl','ix','iy'),(int(v,16) for v in regs),strict=True))
        record['after']=dict(zip(contracts.PAIRS,regs,strict=True))
        result.update(a=result['af']>>8,b=result['bc']>>8)
        data = bytes.fromhex(ram)
        for reg,value in (expect or {}).items():
            assert result[reg] == value,(id,reg,result[reg],value)
        if flags:
            assert result['af'] & flags[0] == flags[1], (id,result,flags)
        for a,expected in (memory or {}).items():
            tolerance=2e-11
            if isinstance(expected,tuple):
                expected,tolerance=expected
            if isinstance(expected,float):
                import math
                raw=data[a-0x8000:a-0x8000+9]
                assert raw[0] in (0,128,12,140) and raw[2:].hex().isdecimal(),(id,raw)
                value=(-1 if raw[0]&128 else 1)*int(raw[2:].hex())*10.**(raw[1]-141)
                assert math.isclose(value,expected,rel_tol=tolerance,abs_tol=1e-12),(id,a,value,expected)
                continue
            got = data[a-0x8000:a-0x8000+len(expected)]
            assert got == expected,(id,note,hex(a),[(i,x,y) for i,(x,y) in enumerate(zip(got,expected)) if x!=y][:8])
        if note not in notes[id]:
            notes[id].append(note)
    print(len(cases),'behavior tests across',len(notes),'selectors')
    contracts.save(cases,routes)
    return routes,notes,exits
