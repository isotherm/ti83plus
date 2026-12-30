"""Animate only captured TilEm frames, with external instructions."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys

root=Path('build/graph')
fonts=Path('/usr/share/fonts/truetype/dejavu')
def font(n,bold=False):
    return ImageFont.truetype(str(fonts/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),n)
frames=[]
delays=[]
def scene(name,caption,steps):
    data=[(root/(m+'-'+name+'.lcd')).read_bytes() for m in ('p','4')]
    assert len(data[0])==len(data[1])
    for index,ms in steps:
        canvas=Image.new('RGB',(850,414),'#13292f')
        draw=ImageDraw.Draw(canvas)
        draw.text((26,17),'PlusSix   /   Graph tools',font=font(23,True),fill='#d6eddf')
        draw.text((824,22),'TilEm   •   OS 1.16  /  2.53MP',font=font(15),anchor='ra',fill='#95bcb3')
        for x,buf,model in zip((26,440),data,('TI-83 Plus','TI-84 Plus   ·   MathPrint')):
            draw.text((x,61),model,font=font(17,True),fill='#86dec9')
            bits=buf[index*768:index*768+768]
            assert len(bits)==768
            lcd=Image.frombytes('1',(96,64),bits).convert('L').point(lambda v:int(v>0)).convert('P')
            lcd.putpalette([211,224,187,25,38,35])
            canvas.paste(lcd.convert('RGB').resize((384,256),Image.Resampling.NEAREST),(x,91))
        draw.text((425,379),caption,font=font(20),fill='#ffffff',anchor='mm')
        frames.append(canvas)
        delays.append(ms)
scene('overlay','Enter X² in Y₁ and press GRAPH.',[(0,650),(1,350),(2,950),(5,1400)])
scene('overlay','Press GRAPH again. Choose 5, then Y₁.',[(6,1700),(7,850),(8,1200)])
scene('overlay','Finish tangent(X²,2) and press ENTER.',[(9,450),(10,800),(11,1600)])
scene('overlay','GRAPH draws Y₁ and its tangent, Y₂ = 4X − 4.',[(14,2400)])
scene('overlay','Choose 6 to calculate the exact slope at X = 2.',[(15,1350),(16,650),(17,800),(18,400),(19,600),(21,2100)])
scene('trig','MATH → GRAPH can plot a symbolic expression.',[(3,1200),(4,550),(8,1000),(9,950)])
scene('trig','Plot the derivative of sin(X) in the next free slot.',[(13,800),(14,500),(18,850),(19,1000),(21,1700)])
scene('trig','TI draws sin(X) and cos(X) together.',[(24,2400)])
if len(sys.argv)>1:
    scene('roots','For exact zeros, enter X² − 2 and press Y= again.',[(0,500),(2,500),(4,800),(5,1400)])
    scene('roots','Choose 3, then Y₁. The zeros are √2 and −√2.',[(6,950),(8,2300)])
    scene('live','Enter AX². Choose Adjust A and set A to 1.',[(1,400),(2,420),(4,900),(5,1200),(6,1000),(8,1300)])
    scene('live','Choose Plot deriv. Both equations keep A.',[(10,950),(12,1200),(15,1800),(18,1800)])
    scene('live','Press GRAPH again, 7, then + to increase A.',[(19,950),(20,1150),(22,1400)])
    scene('live','With A = 2, GRAPH redraws 2X² and 4X.',[(25,2300)])
    scene('live','Decrease A to 1 to restore the original curves.',[(27,750),(29,1200),(32,2300)])
dest=Path('docs/images')/('graph5.gif' if len(sys.argv)>1 else 'graph5-tools.gif')
frames[0].save(dest,save_all=True,append_images=frames[1:],duration=delays,loop=0,disposal=2)
with Image.open(dest) as gif:
    print(dest,gif.n_frames,gif.size)
    gif.seek(10)
    gif.convert('RGB').save(root/'preview.png')
