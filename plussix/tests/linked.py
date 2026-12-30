"""Replay token streams through the linked-bank runner built by check_kernels."""
import subprocess

tokens=str.maketrans('+-*/^~(),.@', ''.join(map(chr,[112,113,130,131,240,176,16,17,43,58,188])))

def check_bank(bank,pc,cases,*,timing=False):
    data=bytearray()
    for expr,mode,want in cases:
        data.extend((len(expr),mode))
        data.extend(expr if isinstance(expr,bytes) else expr.translate(tokens).encode('latin1'))
    rows=subprocess.check_output(['build/kernels',bank+'.bin',str(pc)],input=data).splitlines()
    assert len(rows)==len(cases)
    for (expr,mode,want),row in zip(cases,rows):
        clocks,_,answer=row.partition(b' ')
        assert bytes.fromhex(answer.decode())==want,(expr,mode,answer,want)
        if timing: print(expr,mode,int(clocks),'clocks')
    print(bank,len(rows),'linked evaluator cases passed')
