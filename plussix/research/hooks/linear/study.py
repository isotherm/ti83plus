"""Run under plussix with PYTHONPATH=tests. See README for isolated inputs."""
from pathlib import Path
from types import SimpleNamespace
from os import getenv
import sys,subprocess
from hashlib import sha256
sys.path.insert(0,'research/mathprint')
import run
from PIL import Image
out=Path('build/linear')
build=out/'src/plussix/build'
app=(build/'PlusSix.8xk').read_bytes()
sym=(build/'PlusSix.sym').read_bytes()
assert sha256(app).hexdigest()=='f3f4cdbf7010a7bee1d8a3e2f87ab41baf2ed9924919f1ab300cbba12b029f77'
assert sha256(sym).hexdigest()=='083e0d11567892620cf2ac8a818af590c7f3804f329bf7b624d0125b80b0d215'
S={k:int(v[:-1],16) for k,_,v in (l.split() for l in sym.decode().splitlines())}
page=run.PAGE
base=40*page
def image(old):
    rom=run.image(old)
    assert rom[36*page:42*page]==b'\xff'*(6*page)
    for kind,addr,data in run.records(iter(app[78:].splitlines())):
        if kind==2:
            bank=int.from_bytes(data,'big')
            assert bank<6
        else:
            assert kind==0 and 0x4000<=addr<0x8000
            p=base-bank*page+addr
            rom[p:p+len(data)]=data
    return rom
boot='29 0 29 f '
classic='37 4 4 4 4 4 4 3 9 1 36 37 f '
mp='37 4 4 4 4 4 4 2 9 1 36 37 f '
# The native profile disables just the scan-time pin call in addition to
# passing Home events. The scan descriptor and other hooks remain installed.
profiles={
    'home-pass':'',
    'native':'p',
    'submit-only':'pt',
    'clear-only':'ktdc',
    'private':'ptdc',
    'writer':'ptdcws',
    'pending':'ptdcwsr',
    'record':'ptdcwsrj',
    'classic':'ptdcwsri',
    'linear':'ptdri',
    'linear-stale':'ptdr',
}
def patch(rom,name):
    variant=profiles[name]
    if 'p' in variant:
        call=base-2*page+0x74b6
        assert rom[call:call+3]==bytes.fromhex('cdeb78')
        rom[call:call+3]=bytes(3)
    opts={k:int(v in variant) for k,v in dict(KEYS='k',SUBMIT='t',DISPLAY='d',
          CLEAR='c',INVALIDATE='i',PENDING='r',SWITCH='s').items()}
    opts['RECORD']=int('j' in variant or 'i' in variant)
    prefix=''.join(f'{k} equ {v}\n' for k,v in {**opts,**{k:S[k] for k in ('pass','onKey','onSubmit','recordNative')}}.items())
    (out/'gate.asm').write_text(prefix+Path('research/hooks/linear/gate.asm').read_text())
    subprocess.run([build/'usr/bin/pasmo',out/'gate.asm',out/'gate.bin',out/'gate.sym'],check=True)
    if 'w' in variant:
        address={k:int(v[:-1],16) for k,_,v in (l.split() for l in (out/'gate.sym').read_text().splitlines())}['write']
        pos=base+S['drawResult']
        rom[pos:pos+3]=b'\xc3'+address.to_bytes(2,'little')
    data=(out/'gate.bin').read_bytes()
    p=base+0x7a80
    assert rom[p:p+len(data)]==b'\xff'*len(data)
    rom[p:p+len(data)]=data
    rom[base+0x41f4:base+0x41f7]=bytes.fromhex('c3807a')

def session(os,variant,keys,case):
    old=os=='243'
    rom=run.image(old) if variant=='stock' else image(old)
    assert not old or "w" not in profiles.get(variant,"")
    if variant not in ("stock","app"): patch(rom,variant)
    setup=boot+(classic if os=='cl' else '')+('' if variant=='stock' else '27 1 9 9 f ')
    name='-'.join([os,case,variant])
    folder=out/name
    folder.mkdir(exist_ok=True)
    log=subprocess.check_output(['../trace',format(S['hook']+1,'x'),*setup.split(),*keys.split()],input=rom,cwd=folder,timeout=60)
    (folder/'log').write_bytes(log)
    lines=[r.split() for r in log.decode().splitlines()]
    rows=[r for r in lines if r[0].isdigit()][len(setup.split()):]
    sheet=Image.new('L',(98*6,66*((len(rows)+5)//6)),195)
    for i,r in enumerate(rows):
        lcd=Image.frombytes('1',(96,64),bytes.fromhex(r[-1]))
        sheet.paste(lcd.convert('L').point(lambda v:255-v),(i%6*98+1,i//6*66+1))
    sheet.save(folder/'sheet.png')
    assert len(rows)==len(keys.split())
    offset=len(setup.split())
    def step(r):
        return int(r[1])-offset
    events={step(r):r[4] for r in lines if r[0]=='event' and r[2]=='00'}
    writes=[(step(r),r[3][:2],r[7]) for r in lines if r[0]=='result' and r[2]=='6f36']
    if variant not in ('stock','app'):
        assert any(r[0]=='event' and r[2]=='03' for r in lines)
    return SimpleNamespace(lcd=[r[-1] for r in rows],gap=[r[3].split('|')[1:] for r in rows],
        modes=[int(r[4][136:138],16)&32 for r in rows],events=events,writes=writes,
        name=name)

def equal(a,b):
    diff=[i for i,(x,y) in enumerate(zip(a.lcd,b.lcd)) if x!=y]
    assert len(a.lcd)==len(b.lcd) and not diff,(a.name,b.name,diff)
    print(a.name,len(a.lcd),'stock LCD matches')

def montage(name,panels):
    image=Image.new('L',(98*len(panels[0]),66*len(panels)),196)
    for y,row in enumerate(panels):
        for x,(trial,i) in enumerate(row):
            lcd=Image.frombytes('1',(96,64),bytes.fromhex(trial.lcd[i]))
            image.paste(lcd.convert('L').point(lambda v:255-v),(98*x+1,66*y+1))
    image.resize((image.width*3,image.height*3),0).save(out/(name+'.png'))

expr='1d 28 a 22 15 2d 9 '
expanded='58f0327032587031'
ans='36 11 a 22 9 '
normal='1a a 12 9 4 9 f 22 d 12 9 4 9 f 36 9 9 f '
repeat='22 9 '*5+'f 36 9 9 f '
power='1a e 12 3 9 '
switch='1a a 12 9 '+mp+power+'4 9 f '+classic+'1a a 12 9 4 9 f'

def compare83(signed,keys,idle=False):
    # The same signed application under the archived 83 Plus runner.
    script="import emu; emu.prepare('PlusSix'); emu.run('ref',emu.home+'f '+%r)"%keys
    subprocess.run([sys.executable,'-c',script],cwd=build.parent,check=True)
    lcd=[r.split()[-1] for r in (build/'ref.log').read_text().splitlines() if r.startswith('screen')]
    ref=lcd[-len(signed.lcd):]
    if idle:
        # Different sample intervals can invert the 5x7 cursor at (0,56).
        diff=bytes(x^y for x,y in zip(bytes.fromhex(signed.lcd[-1]),bytes.fromhex(ref[-1])))
        assert diff in (bytes(768),bytes(672)+(bytes([248])+bytes(11))*7+bytes(12))
        ref[-1]=signed.lcd[-1]
    assert signed.lcd==ref

def ordinary(os,profile):
    stock=session(os,'stock',normal,'ordinary')
    app=session(os,'app',normal,'ordinary')
    assert app.gap[5]==['327033',''] and app.gap[15]==['318333','']
    assert stock.gap[5]==(['35',''] if os=='cl' else ['',''])
    for v in ['native','submit-only',profile]:
        result=session(os,v,normal,'ordinary')
        equal(result,stock)
        assert result.gap==stock.gap
    control=session(os,'home-pass',repeat,'repeat')
    ref=session(os,'stock',repeat,'repeat')
    assert control.lcd[0]!=ref.lcd[0] and control.lcd[10]!=ref.lcd[10]
    equal(session(os,'native',repeat,'repeat'),ref)
    equal(session(os,profile,repeat,'repeat'),ref)
    signed=session(os,'app',repeat,'repeat')
    if os=='243':
        compare83(signed,repeat)
        compare83(app,normal)
        mixed='22 d 12 9 1a a 12 9 28 2d 9 f 36 9 f 2f f 0'
        compare83(session(os,'app',mixed,'mixed'),mixed,True)
    else:
        assert any(t=='15' for _,t,_ in app.writes)
        clear=session(os,'clear-only',normal,'ordinary')
        assert not clear.writes and clear.gap[5]==['327033','']
        writer=session(os,'writer',normal,'ordinary')
        assert writer.gap[12]==['318333','']
        assert writer.lcd[:10]==stock.lcd[:10]
        montage('boundary',[[(r,i) for i in [3,4,5,10]] for r in [app,clear,writer,result]])
        montage('pin',[[(r,i) for i in [0,1,10,12]] for r in [control,ref]])

def formal(os,profile):
    keys=expr+'4 9 f 36 9 f 1a a 12 9 '+ans
    fixed=session(os,profile,keys,'formal')
    if os=='243':
        compare83(session(os,'app',keys,'formal'),keys)
    assert fixed.gap[11]==['10587031110d','']
    assert fixed.events[21].startswith('008060')
    bad=session(os,'pending' if os=='cl' else 'linear-stale',keys,'formal')
    assert not bad.events[21].startswith('008060')
    if os=='cl':
        assert bad.writes[-1][2].startswith(expanded[:-2]+'32')
        assert fixed.gap[8]==[expanded,'']
        assert fixed.writes[0][:2]==(6,'18') and fixed.writes[0][2].startswith(expanded)
        private=session(os,'private',keys,'formal')
        assert private.gap[8]==['',''] and not private.writes
        submit=session(os,'submit-only',keys,'formal')
        assert submit.writes[0][:2]==(6,'15')
        stress=session(os,profile,expr*5+'4 9 9 4 9','scroll')
        assert stress.gap[36]==stress.gap[39]==[expanded,'']
        assert len(stress.writes)==6 and all(t=='18' for _,t,_ in stress.writes)
        chain=session(os,profile,expr+ans+'4 9','chain')
        assert chain.gap[-1]==[expanded[:-2]+'32','']
        montage('formal',[[(r,i) for i in [6,7,8,21]] for r in [private,bad,fixed]])
    else:
        assert fixed.gap[8]==['',''] and not fixed.writes

def switches():
    stock=session('cl','stock',switch,'switch')
    signed=session('cl','app',switch,'switch')
    assert signed.gap[18]==['32f0',''] and signed.gap[23]==['32f033','']
    safe=session('cl','classic',switch,'switch')
    equal(safe,stock)
    assert [safe.modes[i] for i in [3,18,41]]==[0,32,0]
    assert safe.gap[18]==['','ef1e'] and safe.gap[23]==['38',''] and safe.gap[43]==['35','']
    keys=expr+mp+power+classic+ans
    bad=session('cl','record',keys,'cross')
    fixed=session('cl','classic',keys,'cross')
    assert bad.writes[-1][2].startswith(expanded[:-2]+'32')
    assert fixed.events[42].startswith('008090')
    frac=session('cl','classic',expr+mp+'30 35 9 22 1 12 9 '+classic+ans,'fraction')
    assert frac.events[26]=='187f33333333333333'
    assert frac.events[44]=='188013333333333333' and frac.writes[-1][2].startswith('34f633')
    cross=session('cl','classic',mp+power+classic+expr+mp+'4 9','reopen')
    outer=cross.gap[-1][0]
    assert outer.startswith('58ef2a') and outer.endswith('ef2d7032587031')
    montage('switch',[[(r,i) for i in [18,21,23,43]] for r in [signed,safe]])

if __name__=='__main__':
    assert not getenv('PLUS_OS'), 'Use the default 83 Plus reference'
    run.out=out
    run.compile_trace()
    for os,profile in [('243','linear'),('cl','classic')]:
        ordinary(os,profile)
        formal(os,profile)
    switches()
    print('Verified linear boundaries, negative controls, recall and live transitions.')
