from pathlib import Path
import subprocess, sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from run import image, PAGE, out, records, compile_trace

def load():
    app=(out/'P6MP.8xk').read_bytes()
    assert app[:8]==b'**TIFL**' and app[16:21]==b'\x04P6MP'
    rom=image()
    assert rom[40*PAGE:42*PAGE]==b'\xff'*(2*PAGE)
    page=-1
    for kind,addr,data in records(iter(app[78:].splitlines())):
        if kind==2:
            page+=1
            assert page<=1 and int.from_bytes(data,'big')==page
            pos=PAGE
        else:
            assert kind==0 and addr==pos and addr+len(data)<=2*PAGE
            start=(40-page)*PAGE+addr
            rom[start:start+len(data)]=data
            pos+=len(data)
    assert page==1
    sym={k:int(a[:-1],16) for k,_,a in (r.split() for r in (out/'P6MP.sym').read_text().splitlines())}
    assert rom[40*PAGE+sym['hook']]==0x83
    return rom,sym

def session(name,keys,control=None):
    rom,sym=load()
    if control:
        # Negative controls only. Disable one instruction sequence in the
        # disposable image before boot, leaving the signed package intact.
        addr=40*PAGE+sym[control]
        if control=='resume':
            assert rom[addr:addr+3]==bytes.fromhex('fe0328')
        else:
            assert control=='clearDone' and rom[addr:addr+4]==bytes.fromhex('fdcb00ae')
        rom[addr:addr+4]=bytes(4)
    folder=out/('live-'+name)
    folder.mkdir(exist_ok=True)
    setup='29 0 29 f 37 4 4 4 4 4 4 9 1 36 37 f 27 1 9 9 f '
    log=subprocess.check_output(['../trace',f"{sym['hook']+1:x},{sym['leave']:x}",*(setup+keys).split()],
                                input=rom,cwd=folder,timeout=60)
    (folder/'log').write_bytes(log)
    for line in log.decode().splitlines():
        if not line[0].isdigit(): continue
        i,k,gap,tokens,flags,lcd=line.split()
        (folder/(i+'.pbm')).write_bytes(b'P4\n96 64\n'+bytes.fromhex(lcd))
    return [r.split() for r in log.decode().splitlines()]

# Raw TilEm scan codes. No input, answer or app bytes are patched after boot.
# Each expectation specifies the selector 53C8 type and pre-conversion bytes.
def check(name, keys, expected, errors=()):
    log=session(name,keys)
    results=[r for r in log if r[0]=='result' and r[2]=='6f36']
    actual=[r[3][:2]+':'+r[7][:2*int(r[4],16)] for r in results]
    assert actual==expected.split(),(name,actual)
    calls={r[1]:r for r in log if r[0]=='algebra'}
    frames={(r[1],r[2]):r[3:] for r in log if r[0]=='frame'}
    released=[r[2:] for r in log if r[0]=='released']
    assert released==[frames[r[1],'00'][1:] for r in results if r[3][:2]=='02'], (name,released)
    for r in results:
        if r[3][:2]!='02':
            continue
        step=r[1]
        assert step in calls and r[5]=='9891', (name,step)
        assert frames[step,'02']==frames[step,'00'], (name,frames)
        assert int(calls[step][2],16)==int.from_bytes(bytes.fromhex(frames[step,'02'][2]),'little')+774
        data=bytes.fromhex(r[7])[:int(r[4],16)]
        # Large results may span more than one keypad sampling interval.
        layouts=[]
        for row in log[log.index(r)+1:]:
            if row[0]!='result': continue
            if row[2] in ('7137','6f36'): break
            if row[2]=='7164': layouts.append(row)
        assert len(layouts)==2, (name,step)
        for row in layouts:
            assert bytes.fromhex(row[8])[5:].startswith(len(data).to_bytes(2,'little')+data)
    for step in errors:
        assert (str(step),'02') in frames and (str(step),'00') not in frames
    print(name, *actual)
    return log

def lcd(name,step,prefix):
    from hashlib import sha256
    data=(out/('live-'+name)/f'{step}.pbm').read_bytes()
    assert sha256(data).hexdigest().startswith(prefix),(name,step)

def dim(n,key):
    return n+' 2a 36 20 3 12 36 '+key+' 15 9 f '

if __name__=='__main__':
    compile_trace()
    start=check('start','1d 28 a 22 15 2d -9 0 36 11 b 22 -9 0',
                '02:58f0327032587031 02:58f032703258')
    inputs=[r for r in start if r[0]=='algebra']
    assert inputs[0][3].startswith('07001058703111f032')
    assert inputs[1][3].startswith('0300727131') and inputs[1][4].startswith('0858f0327032587031')
    lcd('start',28,'981fde413a5cf09c')
    lcd('start',34,'12d6f287e6d08da6')
    check('surd','1d 28 a 36 2d 1a 3 15 2d 9 0 36 11 b 28 2d 9 0',
          '02:58f032703258bc32117032 02:3258bc32117032')
    lcd('surd',38,'0fbf2dab307716c0')
    check('groups','30 35 9 28 a 22 1 1a a 22 9 0 c 12 9 0','02:58ef2e337031ef2e33 02:587031')
    lcd('groups',36,'e5f9181951f7ff99')
    check('fraction','30 35 9 28 1 1a 3 a 30 35 9 28 1 12 9 0 36 11 c 13 9 0',
          '02:3558ef2e36 02:3558')
    check('exact','22 d 1a a 22 d 12 9 0 36 11 d 1a 9 0','02:35ef2e36 02:35ef2e3132')
    check('chain','28 a 22 9 0 36 11 2d 9 0 36 11 b 36 11 9 0 a 1a 9 0',
          '02:587031 02:58f0327032587031 02:30 02:32')
    check('precedence','28 a 22 9 0 c 1a 9 0 36 11 2d 9 0','02:587031 02:32587032 02:3458f0327038587034')
    check('assigned','1a 2a 28 9 0 1d 28 a 22 15 2d 9 0 36 11 b 28 2d 9 0',
          '00:32 00:39 00:35')
    check('recall','1d 28 a 22 15 2d 9 0 4 9 0 b 28 2d 9 0','02:58f0327032587031 02:32587031')
    check('numeric','28 a 22 9 0 1a a 12 9 0 36 11 c 1a 9 0','02:587031 00:35 00:3130')
    disable=' 27 1 9 9 f 36 11 a 22 9 0'
    check('sync','36 2d 1c 15 9 0 36 11 2d 9 0'+disable,'02:32bc3211 02:38 00:39')
    check('signed','28 b 1a 9 0 36 11 b 28 9 0'+disable,'02:587132 02:b032 00:1a31')
    check('retain','24 9 0 28 a 22 9 0'+disable,'00:37 02:587031 00:38')
    check('classic','28 9 0 37 4 4 4 4 4 4 3 9 1 36 37 f 1d 28 a 22 15 2d 9 0','02:58 00:31')
    check('wide','1d 28 a 22 15 e 1b 9 0','02:58f035703558f03470313058f03370313058f0327035587031')
    lcd('wide',29,'0ba68584f422cb21')
    six='58f036703658f03570313558f03470323058f03370313558f0327036587031'
    recalled=check('six','1d 28 a 22 15 e 13 9 0 4 9 0 b 28 e 13 9 0',
                   '02:'+six+' 02:'+six[8:])
    assert [r[3] for r in recalled if r[0]=='algebra'][1].startswith('2300'+six+'7158')
    terms=['58f036','333058f035','33373558f034','3235303058f033','3933373558f032',
           '313837353058','3135363235','bc3211']
    denominator='1a 14 14 1c 14 '
    large='1d 28 a 1b 15 e 13 3 d '+denominator+'a 36 2d 1a 15 3 d '+denominator
    answer='02:'+'70'.join(t+'ef2e3239393839' for t in terms)
    longrun=check('long',large+'9 0 0 0 4 9 0 0 9 0 0 0 36 11 b 36 11 9 0 0',
                  answer+' '+answer+' 02:30')
    lines=[r[3] for r in longrun if r[0]=='algebra']
    assert lines[1].startswith('85001058f03611ef2e') and lines[2].startswith('0300727172')
    lcd('six',32,'c4473dddb9f23584')
    lcd('long',50,'5adb71ec96e5a83e')
    lcd('long',54,'d89d1475474fb213')
    lcd('long',66,'730129a9c3df0214')
    check('overflow',large+'9 0 0 0 36 11 a 36 2d 12 15 3 d '+denominator+
          '9 0 0 22 f 36 11 9 0 0',answer+' '+answer,[65])
    lcd('overflow',67,'c1a550bbfe1f4b75')
    check('unsupported','1b 9 0 28 9 0 26 36 11 15 9 0 22 f 36 11 a 22 9 0',
          '00:35 02:58 02:587031',[31])
    check('division','1b 9 0 28 9 0 36 11 d 36 11 9 0 22 f 36 11 a 22 9 0',
          '00:35 02:58 02:587031',[32])
    for name,step in [('unsupported',32),('division',33)]:
        lcd(name,step,'c1a550bbfe1f4b75')
    pressure=dim('14 14 14','22')+dim('14 14 14','1a')+dim('12 21 21','12')
    check('pressure',pressure+'28 a 22 9 0 22 f 1a a 12 9 0','00:393939 00:393939 00:333030 00:35',[63])
    lcd('pressure',64,'0fae7d10eb6d53d2')
