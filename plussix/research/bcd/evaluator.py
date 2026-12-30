"""Time the linked general evaluator before and after the combined changes."""
from pathlib import Path
from subprocess import check_output
import sys
sys.path.insert(0,'tests')
from linked import tokens

def time_bank(path,cases):
    pc=(path/'core.inc').read_text().splitlines()[0].split()[-1]
    data=b''.join(bytes([len(e),0])+e.translate(tokens).encode('latin1') for e in cases)
    rows=check_output(['build/kernels',path/'core.bin',pc],input=data).splitlines()
    assert len(rows)==len(cases)
    return [r.split() for r in rows]

def compare(control):
    cases=['9/7','355/113','832040/514229','2^99','123456789^2','(2/3)^10',
           '(17/23)^12','(2/3)^~9','(~3/4)^3','123456789012345*98765432109876',
           '1234567890'*5+'*9','1234567890'*5+'*'+'9876543210'*5]
    before=time_bank(control,cases)
    after=time_bank(Path('build'),cases)
    for e,(old,a),(new,b) in zip(cases,before,after):
        assert a==b,e
        print(e,int(old),int(new))
