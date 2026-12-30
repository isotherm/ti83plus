"""Validate the observations and produce a local, trace-indexed Z80 listing."""
from collections import Counter
from struct import iter_unpack, unpack
from tempfile import NamedTemporaryFile
import re
import shutil
import subprocess

# Physical page, first PC, exclusive limit. Stop before inline data and tables.
BLOCKS = """
38 7b78 7b88 Home callback decision and formatting flags
38 7b8c 7b9f Done decision, stop before inline selector
37 6f36 6f84 Home result writer and scratch save
37 6f86 6ff6 restore, classify and convert
37 6ff6 706e result buffer and measure, stop before inline selector
37 7070 70a0 width and height selection
37 70db 7107 append metadata and history
37 7164 716e RAM source descriptor and builder gate
37 7170 718d layout and dimensions
34 4dd7 4e0b build and release expression
34 506f 509e select RAM source and load stream bounds
06 7ca3 7caa cursor mode branch
34 43c4 4405 translated keys
34 4102 4152 down and field choice
34 4b7f 4bca field lookup and stride
34 4c14 4c19 little-endian word
34 795a 7973 active field test
34 79d3 79e2 end test
34 79f7 7a17 token fetch
34 7a6e 7a96 forward and reverse gap crossing
34 6aca 6acf gap flag
34 61c4 6215 coordinate accumulation and indirect dispatch
34 6306 632b fraction paint
34 639d 63cc radical paint
34 6468 647a child recursion and power paint
34 6695 669a halve difference
34 6760 67a6 save and restore around nested draw
34 6e83 6e9f fraction width and maximum
34 7166 7183 fraction height
34 7507 7532 horizontal child offset
34 772e 7746 vertical child offset
34 5ea2 5ec6 line wrapper and clipping
04 61ce 61e2 row clear
04 4245 429c pixel combination and LCD write
01 6381 6392 glyph row output
"""

def listing(rom, counts, cache, out):
    tool = shutil.which('z80dasm') or cache/'tools/usr/bin/z80dasm'
    with (out/'annotated.asm').open('w') as dst, NamedTemporaryFile() as tmp:
        print('; 2.53MP | physical bank:PC | pre-fetch visits in selected stock traces', file=dst)
        for line in BLOCKS.strip().splitlines():
            p, start, end, label = line.split(maxsplit=3)
            page, a, b = (int(v, 16) for v in (p, start, end))
            offset = page*16384 + a%16384
            tmp.seek(0)
            tmp.write(rom[offset:offset+b-a])
            tmp.truncate()
            tmp.flush()
            asm = subprocess.check_output([tool, '-a', '-g', str(a), tmp.name],
                                          stderr=subprocess.DEVNULL, text=True)
            print(f'\n; {p}:{start} {label}', file=dst)
            for op, addr in re.findall(r'^\s*([^;\n]+?)\s*;([0-9a-fA-F]{4})\b', asm, re.M):
                hits = counts[page, int(addr, 16)]
                print(f'    {op.strip():28} ; {p}:{addr.upper()} {hits:6}', file=dst)
    listing_text = (out/'annotated.asm').read_text().lower()
    assert 'defb' not in listing_text and '34:6306 ' in listing_text
    assert '04:4285 ' in listing_text and '34:43c4 ' in listing_text

def check(rom, cache, out, app):
    counts = Counter()
    for name in ('mp','cl','wide','nested','edit'):
        for path in sorted((out/name).glob('*.bin')):
            counts.update((r[0], r[1]) for r in iter_unpack('=8H',path.read_bytes()))
    listing(rom, counts, cache, out)

    def rows(case, page, pc, index=2):
        data = (out/(case+'.bin')).read_bytes()
        return [r[index] for r in iter_unpack('=8H',data) if r[:2] == (page,pc)]

    def log(name, kind):
        return [s.split() for s in (out/name/'log').read_text().splitlines()
                if s.split()[0] == kind]

    for case, key, dest in [('mp/19',1,0x4181),('edit/24',2,0x4293),
                            ('edit/22',3,0x407c),('mp/26',4,0x4102)]:
        assert [af>>8 for af in rows(case,52,0x43c4)] == [key]
        assert rows(case,52,dest)
    assert rows('mp/18',52,0x7a7d)
    assert rows('mp/18',6,0x7ee9) and rows('cl/19',6,0x7caa)
    assert not rows('cl/19',52,0x43c4)
    for name, step, mask in [('mp','18',4),('cl','19',0)]:
        assert bytes.fromhex(log(name,step)[0][4])[0x44] & 4 == mask
    for step, gap in [('17','|ef1e'),('18','33|'),('19','32ef2a0400ef2d|'),
                      ('25','31|'),('26','|ef1e'),('27','33|')]:
        assert log('mp', step)[0][3].split('|',1)[1] == gap

    for case, widths in [('mp/25',[10]),('mp/26',[7]),('mp/27',[10]),
                         ('wide/23',[13]),('mp/28',[5,5])]:
        assert rows(case,52,0x5eb6,5) == widths
        assert len(rows(case,4,0x4382)) == len(widths)
        assert len(rows(case,4,0x4285)) == sum(widths)
        clear = rows(case,4,0x61d6)
        assert len(clear)==744 and all(af>>8==0 for af in clear)
    for case, targets in [('mp/18',[0x6471]), ('mp/27',[0x6306]),
                          ('nested/27',[0x6306,0x6471,0x639d])]:
        assert rows(case,52,0x6210,5)[-len(targets):] == targets
        assert all(rows(case,52,a) for a in targets)

    # Last sample per record ID after the layout passes.
    for case, size in [('mp/27',(13,13)),('wide/23',(13,16)),('nested/27',(18,24))]:
        name, step = case.split('/')
        fields = {}
        for _,i,addr,links,header,payload in log(name,'node'):
            if i == step:
                ident,kind,parent,h,w,axis,x,y,used,length = unpack('<HB8H',bytes.fromhex(header))
                fields[ident] = (parent,h,w,x,y,payload)
        frac = next(bytes.fromhex(r[3]) for r in log(name,'object')
                    if r[1]==step and r[3][4:6]=='20')
        ident,kind,parent,arity,h,w,axis,x,y,extra = unpack('<HB8H',frac[:19])
        assert arity==2 and (h,w)==size
        assert fields[parent][-1].startswith('ef20'+frac[:2].hex()+'ef2d')
        children = sorted((r for r in fields.values() if r[0]==ident),key=lambda r:r[4])
        assert len(children)==2
        for _,ch,cw,cx,cy,_ in children:
            assert cx==(w-cw)//2
        assert h==sum(r[1] for r in children)+3 and w==max(r[2] for r in children)+4
        assert children[1][4]==children[0][1]+3
    for case, right in [('22','31|'),('23','|33'),('24','31|'),('25','|31'),('26','33|')]:
        assert log('edit',case)[0][3].split('|',1)[1] == right
    print('Verified key dispatch, gap, layout, paint targets and LCD writes.')
    if not app:
        return
    for name, expected in [('app','0011001'),('keys','1011011'),('keyall','1011011'),
                           ('submit','1011011'),('result','0111101'),('native','1111111'),
                           ('pass','1111111')]:
        actual = ''
        for step in (23,25,32,33,38,51,52):
            stock = (out/'stock'/f'{step-5}.pbm').read_bytes()
            actual += str(int((out/name/f'{step}.pbm').read_bytes()==stock))
        assert actual==expected, (name,actual)
        events = [r for r in log(name,'event') if r[2]=='00']
        assert [(r[1],r[4]) for r in events]==[
            ('25','008080000000000000'),('33','187f33333333333333'),
            ('38','007f33333333333333'),('52','188026666666666667')]
        if name=='native':
            submitted = [r for r in log(name,'event') if r[2]=='02']
            assert [r[1] for r in submitted]==['25','33','38','52']
            assert submitted[0][6].startswith('030032f033')
            assert submitted[1][6].startswith('6400')
            assert submitted[2][6].startswith('0300318333')
        print(f'{name:8} {actual}')
