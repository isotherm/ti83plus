"""TilEm 83+ Home probe. Use PYTHONPATH=tests and run from plussix."""
import os
from pathlib import Path
import subprocess
import sys
from PIL import Image
sys.path.insert(0,'research/mathprint')
import run
import emu

run.prepare_app()
version=os.getenv('PLUS_OS','116')
subprocess.run([os.getenv('PASMO','pasmo'),'research/hooks/entry.asm',
                'build/entry.bin','build/entry.sym'],check=True)
symbols={k:int(v[:-1],16) for k,_,v in
         (line.split() for line in Path('build/entry.sym').read_text().splitlines())}
data=Path('build/entry.bin').read_bytes()
start=emu.sym['hook']+1
assert start==0x41f4 and start+len(data)<=0x4400
print(version,len(data),'bytes')
pos=0x50000+start
emu.rom[pos:pos+len(data)]=data
# Disable app-specific breakpoints at PCs now occupied by the diagnostic.
disabled='MATH_ENTRY GENERAL EVALUATED RENDER DONE FINISH_ACTION CHECK PROBE_END MEM_RESULT SIZE_CHOSEN'
subprocess.run(['cc','-O2','-I'+str(emu.emu),f'-DHOOK={start-1}',f'-DSTART={emu.sym["start"]}',
                f'-DENTRY_RETURN={symbols["returnPC"]}',*['-D'+k+'=0' for k in disabled.split()],
                'tests/runner.c',emu.emu/'libtilemcore.a','-lm','-o','build/runner'],check=True)

def session(name,seq,answers):
    screens,events,_=emu.run(version+name,emu.home+seq,'trace')
    screens=screens[-len(seq.split()):]
    assert [int(s.key,16) for s in screens]==[int(k,16) for k in seq.split()]
    got=[i[-1][4:] for i in events if i[0]=='event' and i[2]=='00']
    assert got==answers,got
    cursors=[int(i[1]) for i in events if i[0]=='cursor'][-len(screens):]
    assert cursors[-1]==0
    times=[int(i[1]) for i in events if i[0]=='elapsed']
    if name=='mode':
        assert cursors[10:13]==[1,1,0]
    if name=='entry':
        assert cursors==[1]*22+[0]*3+[1,1,0]
    print(name,got,'callback clocks',times)
    return screens,events

base='d 1a e 12 1 36 2d 14 a 22 '
third='008023333333333333'
again='008036666666666667'
s,events=session('entry',base+'0 0 0 2f f 4 38 9 1a 1 2 0 9 36 9 4 12 9',[third,again])
assert s[9].lcd==s[10].lcd==s[11].lcd==s[12].lcd==s[14].lcd
assert s[13].lcd!=s[14].lcd
assert s[16].lcd==s[17].lcd and s[15].lcd==s[26].lcd
assert s[18].lcd==s[25].lcd and s[18].lcd==s[21].lcd
assert any(e[0]=='edit' and e[2].startswith('03') and e[-1].startswith('32f03283bc39117031')
           for e in events)
session('cancel','d 1a f 1a a 12 9',['008050000000000000'])
session('pass','22 d 12 9',['007f33333333333333'])
sheet=Image.new('1',(96*4,64*2))
for i,j in enumerate([9,13,16,18,22,24,26,27]):
    sheet.paste(Image.frombytes('1',(96,64),s[j].lcd),(i%4*96,i//4*64))
sheet.convert('L').point(lambda v:255-v).resize((1152,384),0).save('build/entry'+version+'.png')
# Negative control. NZ delegates cursor drawing instead of suppressing it.
offset=0x50000+symbols['blink']+5
assert emu.rom[offset]==0x40
emu.rom[offset]=0x41
control,_=session('cursor',base+'0 0 0 9',[again])
assert any(a.lcd!=b.lcd for a,b in zip(control[:13],s[:13]))
emu.rom[offset]=0x40
session('mode',base+'37 36 37 f 1a a 12 9',['008050000000000000'])
session('ans',base+'9 36 11 c 12 9',[again,'008111000000000000'])
# Omit only the cxRedisp installation in a separate, cold boot.
gate=emu.rom.index(bytes.fromhex('ef6b50'),0x54000,pos)
emu.rom[gate:gate+3]=bytes(3)
bare,_=session('redisplay',base+'2f f 4 9',[again])
assert bare[9].lcd!=bare[11].lcd and bare[12].lcd==s[15].lcd
