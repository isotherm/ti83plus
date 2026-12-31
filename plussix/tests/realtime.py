"""Record one continuous Home session at the emulated 6 MHz clock."""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw
import emu
from home_demo import groups, chapters, notes, labels, font, paragraph

advanced='--advanced' in sys.argv
if advanced:
    from advanced_demo import rows,notes,chapters
else:
    rows=sum(groups,[])
labels.update({'1':'↓','f':'CLEAR'})
states=[]
checks=[]
def hold(i,key,count,down=False):
    states.extend([(i,key,down)]*count)

for i,(_,title,keys,expected) in enumerate(rows):
    for key in keys.split():
        if key=='0':
            hold(i,prev,55)
            continue
        if key=='9': hold(i,prev,18)
        hold(i,key,4,True)
        hold(i,key,91 if key=='9' else 21 if key in ('2f','3','4','36') else 10)
        prev=key
    if expected: checks.append((len(states)-1,title,expected))
    if title=='Solve for X':
        for key in '4 4 1 f'.split():
            hold(i,key,4,True)
            hold(i,key,31)
hold(i,prev,355 if advanced else 50)

emu.load_package('PlusSix')
data=subprocess.check_output(['build/realtime'],input=emu.rom+bytes(
    int(k,16) if down else 0 for i,k,down in states))
assert len(data)==896*len(states),len(data)
def lcd(n):
    return data[n*896:n*896+768]
# The last column pulses during solve. Compare it with the settled
# screen, and check that browsing and CLEAR restore the same math.
end=checks[4 if advanced else 6][0]
def indicator(n):
    return bytes(b&1 for b in lcd(n)[11:96:12])
assert any(indicator(n)!=indicator(end) for n in range(end-94,end))
if advanced:
    from advanced import configure, g
    configure('p')
    reference=g.run('demo-native-rose','37 1 1 1 3 3 9 36 37 f 35 1c 26 1a 28 15 31 0 0 0',None)[0][-1]
    assert lcd(len(states)-1)==reference and all(lcd(n)==reference for n in range(len(states)-50,len(states)))
else:
    assert lcd(end)[:672]!=lcd(end+30)[:672]
    assert lcd(end)[:672]==lcd(end+140)[:672]
for n,title,expected in checks:
    text=data[n*896+768:n*896+896].replace(b' ',b'').rstrip(b'\xe0')
    print(n,title,text[-32:])
    assert text.endswith(expected.replace(b'@',b'\x10(')),title

def pixels(raw):
    return Image.frombytes('1',(96,64),raw).convert('L').point(
        [0]+[1]*255).convert('P')

def panel(i,key,down):
    stage,title,_,_=rows[i]
    mint,white,quiet='#82e1c2','#f1f7f2','#afc9c9'
    base=Image.new('RGB',(768,466),'#10272e')
    d=ImageDraw.Draw(base)
    d.text((25,19),'PlusSix',font=font(30,'Heavy'),fill=white,anchor='lt')
    d.text((140,27),'TI-83 Plus   /   TilEm   /   6 MHz   /   1×',font=font(17,'Bold'),fill=quiet,anchor='lt')
    d.text((742,26),chapters[stage-1],font=font(19,'Bold'),fill=mint,anchor='rt')
    d.rounded_rectangle((20,68,515,403),radius=11,fill='#06191e')
    d.text((540,87),f'EXAMPLE   {i+1:02} / {len(rows)}',font=font(15,'Heavy'),fill=mint,anchor='lt')
    paragraph(d,(540,122),title,font(23,'Heavy'),white)
    hint=notes[i][0]
    if i==len(rows)-1 and advanced and key=='28': key_label='θ'
    else: key_label=labels[key]
    if not advanced and i==6 and key in ('4','1','f'): hint='Browse the previous entries.'
    paragraph(d,(540,197),hint,font(19),quiet)
    d.text((540,304),'KEY DOWN' if down else 'LAST KEY',font=font(14,'Heavy'),fill=quiet,anchor='lt')
    d.rounded_rectangle((540,329,674,384),radius=9,fill=mint if down else '#35555e')
    d.text((607,355),key_label,font=font(23,'Heavy'),anchor='mm',fill='#10272e' if down else white)
    for j in range(len(rows)):
        stride=715//len(rows)
        x=26+j*stride
        d.rounded_rectangle((x,432,x+stride-6,437),radius=2,fill=mint if j<=i else '#325057')
    return base

palette=Image.new('P',(1,1))
palette.putpalette([209,224,182,28,41,32]+panel(0,'22',True).quantize(254).getpalette()[:762])
frames,delays=[],[]
last=None
for n,state in enumerate(states):
    if state!=last:
        base=panel(*state).quantize(palette=palette,dither=Image.Dither.NONE)
    elif lcd(n)==lcd(n-1):
        delays[-1]+=20
        continue
    frame=base.copy()
    frame.paste(pixels(lcd(n)).resize((480,320),Image.Resampling.NEAREST),(28,76))
    frames.append(frame)
    delays.append(20)
    last=state

dest=Path('docs/images')/('advanced6.gif' if advanced else 'home58.gif')
frames[0].save(dest,save_all=True,append_images=frames[1:],duration=delays,loop=0,disposal=1,optimize=False)
with Image.open(dest) as gif:
    n=0
    for j in range(gif.n_frames):
        gif.seek(j)
        actual=gif.convert('RGB').crop((28,76,508,396)).resize((96,64),Image.Resampling.NEAREST)
        assert gif.info['duration']%20==0
        for _ in range(gif.info['duration']//20):
            expected=pixels(lcd(n))
            expected.putpalette(palette.getpalette())
            assert actual.tobytes()==expected.convert('RGB').tobytes(),n
            n+=1
    assert n==len(states)
    print(dest,gif.n_frames,n,'samples',n/50,'seconds')
