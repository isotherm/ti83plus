"""Transport actual linked-bank results into a 2.53MP Home hook in TilEm."""
import os
import subprocess
from hashlib import sha256
from pathlib import Path
from linked import tokens
from run import PAGE, emu, out, session, prepare_app, compile_trace

here = Path(__file__).parent
cases = {
    'expand': ('(X+1)^2', b'X^2+2X+1'),
    'surd': ('(X+@2))^2', b'X^2+2X\x10(2)+2'),
    'ratio': ('X/2+X/3', b'5X/6'),
    'rationalize': ('1/@2)', b'\x10(2)/2'),
    'difference': ('(X+2)(X-2)', b'X^2-4'),
    'twofrac': ('(X^2+1)/3', b'X^2/3+1/3'),
    'wide5': ('(X+1)^5', b'X^5+5X^4+10X^3+10X^2+5X+1'),
}


def evaluate():
    # Page 3 of the six-page signed package. Use the existing register-ABI
    # runner in a separate process so the actual bank computes each answer.
    bank = emu.rom[18*PAGE:19*PAGE]
    subprocess.run(['cc','-O2','-I'+str(emu.emu),'tests/kernels.c',
                    emu.emu/'libtilemcore.a','-lm','-o',out/'kernels'],check=True)
    data = bytearray()
    for expr, _ in cases.values():
        stream = expr.translate(tokens).encode('latin1')
        data.extend([len(stream),0])
        data.extend(stream)
    with (out/'surds.bin').open('wb') as f:
        f.write(bank)
    output = subprocess.check_output([out/'kernels',out/'surds.bin','16384'],
                                     input=data,timeout=10)
    answers = {}
    for name, line in zip(cases,output.splitlines(),strict=True):
        value = bytes.fromhex(line.split(b' ',1)[1].decode())
        assert value == cases[name][1], (name,value)
        answers[name] = value
    return answers


def encode(value):
    # Deliberately bounded to the tested PlusSix output grammar.
    value = value.replace(b'\x10(',b'@')
    if not value or any(c not in b'X0123456789+-^@)/' for c in value):
        raise ValueError(value)
    data = value.translate(bytes.maketrans(b'+-^@)/',bytes.fromhex('70 71 f0 bc 11 f6')))
    if len(data)+data.count(b'\xf6') >= 30:
        raise ValueError('outside probe buffer')
    return data


def probe(name, data, keys, done=False):
    asm = (here/'feed.asm').read_text()
    if done:
        asm = asm.replace('res 5,(iy+0)','nop')
    asm = asm.replace('source: db 0','source: db '+','.join(map(str,data+b'\0')))
    (out/'feed.asm').write_text(asm)
    subprocess.run([os.environ.get('PASMO','pasmo'),'--bin',out/'feed.asm',out/'feed.bin'],
                   check=True)
    code = (out/'feed.bin').read_bytes()
    assert emu.sym['hook']+1 == 0x41f4 and len(code)<256
    start = 0x50000+0x41f4
    saved = emu.rom[start:start+len(code)]
    try:
        emu.rom[start:start+len(code)] = code
        session(name,keys,app=True)
    finally:
        emu.rom[start:start+len(code)] = saved
    return [line.split() for line in (out/name/'log').read_text().splitlines()]


# PBM hashes from visual inspection, ordered object kinds on the painted
# portion, and the OP1 result of recalling and evaluating with X=2.
expected = {
    'expand':      ('8b95f8e0530fcef7','2a','008090000000000000'),
    'surd':        ('193158a05544c26f','2a27','008111656854249492'),
    'ratio':       ('bf594db5427d420f','20','188016666666666667'),
    'rationalize': ('492319e1c0f1d2dc','2027','007f70710678118655'),
    'difference':  ('5a6ec87f212a7313','2a','008000000000000000'),
    'twofrac':     ('3e28a3df6caf61c7','202a20','188016666666666667'),
    'wide5':       ('48c57752a57d5b96','2a2a2a','008224300000000000'),
    'nested':      ('4c7b0e9497b9c484','202a27',None),
    'slash':       ('05a5a4a100043825','',None),
    'done':        ('6ae434c389d63376','2a',None),
}


def verify(name, data, log):
    digest, kinds, answer = expected[name]
    assert sha256((out/name/'23.pbm').read_bytes()).hexdigest()[:16] == digest, name
    assert ''.join(r[3][4:6] for r in log if r[:2]==['object','22']) == kinds
    events = [r[4] for r in log if r[0]=='event' and r[2]=='00']
    assert events == ['008080000000000000','008090000000000000'], events
    calls = [r for r in log if r[:3]==['result','22','6f36']]
    assert [r[3][:2] for r in calls] == (['18','15'] if name=='done' else ['18'])
    assert calls[0][5]=='848e' and int(calls[0][4],16)==len(data)
    assert bytes.fromhex(calls[0][7]).startswith(data+b'\0')
    normalized = data.replace(b'\xf6',b'\xef\x2e')
    layouts = [r for r in log if r[:3]==['result','22','7164']]
    assert len(layouts)==2
    for r in layouts:
        assert r[5]=='86f5'
        assert bytes.fromhex(r[8])[5:].startswith(len(normalized).to_bytes(2,'little')+normalized)
    if answer:
        # Assign X=2, trigger on 8, select the result with Up, recall and evaluate.
        hist = probe(name+'-recall',data,'1a 2a 28 9 f 1c 9 0 4 -9 0 9 0')
        assert [r[4] for r in hist if r[0]=='event' and r[2]=='00']==[
            '008020000000000000','008080000000000000',answer]
        assert any(r[:2]==['object','30'] for r in hist)
        assert not any(r[:3]==['event','30','00'] for r in hist)
    print(name, normalized.hex(), 'recall '+answer if answer else 'control')


if __name__=='__main__':
    compile_trace()
    prepare_app()
    answers = evaluate()
    samples = {name: encode(v) for name,v in answers.items()}
    samples.update(nested=bytes.fromhex('1058f032703111f6bc3211'), slash=b'X/3',
                   done=samples['expand'])
    for name,data in samples.items():
        log = probe(name,data,'1c -9 0 36 11 a 22 9 0',name=='done')
        verify(name,data,log)
