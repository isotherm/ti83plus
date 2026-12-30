"""Run from plussix with PYTHONPATH=tests. All generated files stay in build."""
from pathlib import Path
from hashlib import sha256
import subprocess
import argparse
import emu
from check import check

PAGE = 16384
out = Path('build/mp')


def records(rows):
    for line in rows:
        r=bytes.fromhex(line[1:].split()[0].decode())
        assert line.startswith(b':') and not sum(r)%256 and len(r)==5+r[0]
        if r[3]==1:
            return
        yield r[3],int.from_bytes(r[1:3],'big'),r[4:-1]
    raise ValueError('Missing end record')

def image(old=False):
    pages=64
    rom=bytearray(b'\xff'*(pages*PAGE))
    if old:
        update=Path('build/243.8xu').read_bytes()
        assert sha256(update).hexdigest()=='ba91572e15e4eddacc27ca24244370b42f1f4caaf29151099006810934a067d2'
    else:
        update=subprocess.check_output(['7z','e','-so','../../TI-83_TI-84Plus_Family_1.5.iso',
                                        'software/TI84_253MP.8XU'])
        assert sha256(update).hexdigest()=='6f73c1168512d1720f202428e0505657306451a77e594c67e5d37e31c575e8a0'
    rows=iter(update[78:].splitlines())
    header=b''.join(d for _,_,d in records(rows))
    for kind,addr,data in records(rows):
        if kind==2:
            page=int.from_bytes(data,'big')
            assert page in (*range(8),*range(20,30))
            if page>=20:
                page+=pages-32
        else:
            assert kind==0
            start=page*PAGE+addr%PAGE
            rom[start:start+len(data)]=data
    trailer=b''.join(d for _,_,d in records(rows))
    # Same installed-state metadata layout as tests/os_image.py.
    rom[0x56]=emu.base[0x56]
    table=(pages-6)*PAGE
    rom[table:table+256]=header.ljust(256,b'\0')
    rom[table+256:table+321]=trailer[2:67]
    name,digest='bf84pbe.hex','3de07feb5a2a415679cb3976787270a5cb82d0ee9cc97669e24d29f024ab0b85'
    boot=Path('build',name).read_bytes()
    assert sha256(boot).hexdigest()==digest
    for kind,addr,data in records(iter(boot.splitlines())):
        if kind==0:
            assert 0x4000<=addr<addr+len(data)<=0x8000
            start=len(rom)-2*PAGE+addr
            rom[start:start+len(data)]=data
    return rom

def session(name,keys,classic=False,app=False):
    folder=out/name
    folder.mkdir(exist_ok=True)
    rom=image()
    hook=0
    if app:
        # The model 4 fixture has six free pages ending at physical page 41.
        dest=slice(36*PAGE,42*PAGE)
        assert rom[dest]==b'\xff'*(6*PAGE)
        rom[dest]=emu.rom[16*PAGE:22*PAGE]
        hook=emu.sym['hook']+1
        # Diagnostic only. Redirect selected app routines to the existing pass return.
        for label in {'keys':['editorKey'],'keyall':['onKey'],'submit':['onKey','onSubmit'],
                      'pass':['hook'],'native':['onKey'],'result':[]}.get(name,[]):
            pos=40*PAGE+emu.sym[label]+(label=='hook')
            rom[pos:pos+3]=b'\xc3'+emu.sym['pass'].to_bytes(2,'little')
        if name in ('native','result'):
            pos=40*PAGE+emu.sym['hook']+25
            assert rom[pos:pos+4]==bytes.fromhex('fdcb1446')
            rom[pos:pos+3]=b'\xc3'+emu.sym['pass'].to_bytes(2,'little')
    setup='29 0 29 f 37 4 4 4 4 4 4 '+('3 ' if classic else '')+'9 1 36 37 f '
    if app:
        setup+='27 1 9 9 f '
    raw=subprocess.check_output(['../trace',format(hook,'x'),*(setup+keys).split()],
                                input=rom,cwd=folder,timeout=45)
    (folder/'log').write_bytes(raw)
    for line in raw.decode().splitlines():
        if not line[0].isdigit(): continue
        i,k,gap,tokens,flags,lcd=line.split()
        (folder/(i+'.pbm')).write_bytes(b'P4\n96 64\n'+bytes.fromhex(lcd))

def compile_trace():
    out.mkdir(parents=True,exist_ok=True)
    subprocess.run(['cc','-O2','-I'+str(emu.emu),'research/mathprint/trace.c',
                    emu.emu/'libtilemcore.a','-lm','-o',out/'trace'],check=True)


def prepare_app():
    # Historical probes patch fixed PCs. Keep their input separate from
    # the release, while accepting a dedicated 1148b57 checkout too.
    name='mp/1148b57/PlusSix' if (out/'1148b57').is_dir() else 'PlusSix'
    for ext,digest in [('8xk','db1a4ed45477cff38427e5d328c3f81b9c03c9fc6e5d3efaec0022df2446b18f'),
                       ('sym','987ff69dfc2d0107642cc5c11da837ae3042b88b95a115bbfa247eeff6e67901')]:
        assert sha256(Path('build',name+'.'+ext).read_bytes()).hexdigest()==digest, ext
    emu.prepare(name)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stock-only',action='store_true')
    args=parser.parse_args()
    compile_trace()
    for classic in (False,True):
        session('cl' if classic else 'mp','1a -e -12 -3 -9 f 30 35 -9 -22 -1 -12 -9',classic)

    session('wide','30 35 9 22 1a -12 -1 -23 -9')
    session('nested','30 35 9 1a e 12 3 -1 36 2d 14 -15 -9')
    session('edit','30 35 9 22 1 12 -4 -1 -2 -38 -12 -9')
    comparison='1a e 12 3 9 f 30 35 9 22 1 12 9 f 22 d 12 9 f 30 35 9 1a e 12 3 1 36 2d 14 15 9'
    session('stock',comparison)
    if args.stock_only:
        check(image(),emu.cache,out,False)
        raise SystemExit
    prepare_app()
    for name in ('app','keys','keyall','submit','pass','native','result'):
        session(name,comparison,app=True)
    check(image(),emu.cache,out,True)
