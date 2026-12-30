"""Entering page-zero helpers as native OS callers do."""
import json
from pathlib import Path

def stack83(test,op,real,word):
    for a in [0,0x45]:
        test('44DD','HL=$A234. Created ten-byte error frame with stack deltas, previous handler, page and handler address',
             native=0,home='closed',regs=dict(hl=0xa234,af=a<<8),until=(0x21,0x9d8d,0xfef6),
             ram={0x9822:word(0xa000)+word(0xa012)+word(0xb000)+word(0xb006),0x86de:word(0xfc00)},
             memory={0x86de:word(0xfef6),0xfef6:word(6)+word(18)+word(0xfc00),0xfefd:b'\1'+word(0xa234)})
        test('44E0','Discarded frame at $FEF6, restored previous handler pointer, returned saved handler word in AF',
             native=0xfef6-2,ram={0xfef4:word(0x9d98)+word(6)+word(18)+word(0xfc00)+word(0x100)+word(0xa234+a),0x86de:word(0xfef6)},
             memory={0x86de:word(0xfc00)},expect=dict(af=0xa234+a))
    for k in ['44F2','44F8']:
        for n in (123,4567):
            test(k,'Inline pointer to DivHLBy10 ($01AD) '+('with page 3, restored caller page via $2B9E' if k=='44F2' else 'on page 1, tail transfer')+
                 '. Used quotient and remainder to verify execution',
                 native=0xfefc,ram={0xfefc:word(0xa120)+word(0x9d98),0xa120:word(0x01ad)+bytes([3 if k=='44F2' else 1])},
                 regs=dict(hl=n),expect=dict(hl=n//10,a=n%10))
    test('44F5','Consumed saved page word and return PC, preserved AF and HL',native=0xfefc,
         ram={0xfefc:word(0x2301)+word(0x9d98)},expect=dict(hl=0xa000,af=0x3411))
    for k,entries in json.loads(Path('.cache/indirect.json').read_text()).items():
        for row in entries:
            bank,pc=map(lambda x:int(x,16),row['target'].split(':'))
            test(k,'Checked 21 table transfers including HL and '+('A from $9661' if k=='50DA' else 'DE byte index'),
                 until=(bank,pc,0xfefa),regs=dict(af=row['a']<<8),ram={0x9661:b'Z'},
                 expect=dict(hl=pc,a=90) if k=='50DA' else dict(hl=pc,de=row['a']))
