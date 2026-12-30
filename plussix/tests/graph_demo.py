"""Animate only captured TilEm frames, with external instructions."""
from pathlib import Path
import os
import sys
from PIL import Image, ImageDraw, ImageFont

trace='--trace' in sys.argv
calc='--calc' in sys.argv
root=Path(os.getenv('PLUS_GRAPH_DIR','build/graph'))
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
        draw.text((26,17),'PlusSix   /   '+('CALC + CAS' if calc else 'TRACE' if trace else 'Graph tools'),font=font(23,True),fill='#d6eddf')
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
if calc:
    scene('calc-chain','Enter X² in Y₁ and press GRAPH.',[(0,600),(2,1100),(5,1450)])
    scene('calc-chain','Open 2nd TRACE for CALC, then press → for CAS.',[(7,1650),(8,2200)])
    scene('calc-chain','Choose 5 and confirm Y₁ to link its derivative.',[(9,1550),(10,2200)])
    scene('calc-chain','ENTER plots Y₂ = 2X alongside the original curve.',[(13,2300)])
    scene('calc-chain','Choose 6 to link an integral. Select Y₂ as its source.',[(15,750),(16,1450),(17,950),(18,2400)])
    scene('calc-chain','The primitive of 2X is X². Here Y₃ coincides with Y₁.',[(21,1100),(22,2200)])
    scene('calc-chain','Edit only Y₁. Change X² to 3X², then press GRAPH.',[(23,500),(24,450),(25,450),(26,1500),(29,2300)])
    scene('calc-chain','TI now has Y₂ = 6X and Y₃ = 3X².',[(31,2950)])
    scene('calc-zero','Exact zero finds both roots of X² − 2.',[(4,900),(7,1100),(10,1000),(11,1200),(12,2500)])
    scene('calc-intersect','Intersect X² with X + 2. Confirm each curve.',[(6,1400),(9,1700),(13,1150),(14,1350)])
    scene('calc-intersect','The curves meet at (2, 4) and (−1, 1).',[(15,2650),(16,1650)])
    scene('calc-turn','Extrema locates the minimum of X² − X exactly.',[(4,900),(7,1200),(11,1300),(12,2600)])
    scene('calc-measure','Distance between X = 0 and X = 2 on the parabola.',[(9,1200),(10,750),(12,800),(13,700),(14,2300)])
    dest=Path('docs/images/calc55.gif')
elif trace:
    scene('trace-exact','Enter X² in Y₁. Press GRAPH, then TRACE.',[(0,650),(1,450),(2,900),(5,1200),(7,1450)])
    scene('trace-exact','Type 2 and press ENTER to set X exactly.',[(8,1150),(9,1800)])
    scene('trace-exact','Press TRACE again. Choose 1 for the tangent.',[(10,2000)])
    scene('trace-exact','PlusSix saves Y₂ = 4X − 4. Press GRAPH to see both curves.',[(12,2200),(15,2700)])
    scene('trace-step','On X², press → to move one TRACE step.',[(7,1200),(8,1900)])
    scene('trace-step','Press TRACE again, then 2 for the slope at this point.',[(9,1800),(11,2500)])
    scene('trace-half','For a point between pixels, enter .5 and press ENTER.',[(7,700),(8,550),(9,850),(10,1800)])
    scene('trace-half','TRACE, then 1 saves the tangent at X = 0.5.',[(11,1450),(13,2050),(16,2200)])
    scene('trace-second','With two curves, press ↓ in TRACE to select Y₂ = 3X.',[(5,1200),(8,1100),(10,1200),(11,1900)])
    scene('trace-second','TRACE, then 2 gives the slope of the selected curve.',[(12,1500),(14,2300)])
    dest=Path('docs/images/trace.gif')
else:
    scene('row','Type directly in Y₁. Press ↓ to move to Y₂.',[(0,750),(1,400),(2,1000),(3,750)])
    scene('row','Enter 3X in Y₂. Press Y= again for tools.',[(4,450),(5,1500),(6,1850)])
    scene('row','Choose 2. The derivative of 3X is 3.',[(8,2200)])
    scene('switch','Use ← or → to change the equation before choosing a tool.',[(5,950),(6,1100),(7,1250),(8,850),(9,1450)])
    scene('switch','Choose 2 on Y₁. The derivative of X² is 2X.',[(13,2200)])
    scene('roots','Enter X² − 2. Press Y= again, then 3 for zeros.',[(0,500),(2,500),(4,1000),(5,1400),(7,2400)])
    scene('overlay','Enter X² in Y₁ and press GRAPH.',[(0,650),(1,350),(2,950),(5,1400)])
    scene('overlay','Press GRAPH again. Choose 5 for a tangent to Y₁.',[(6,1700),(7,1250)])
    scene('overlay','Finish with 2) and ENTER. Y₂ now holds the tangent.',[(8,500),(9,950),(10,2300)])
    scene('overlay','GRAPH draws Y₁ and Y₂ together.',[(13,2400)])
    scene('overlay','Choose 6 to calculate the exact slope at X = 2.',[(14,1350),(15,900),(16,450),(17,750),(19,2100)])
    scene('live','Enter AX². Choose Adjust A and set A to 1.',[(1,400),(2,420),(4,900),(5,1200),(6,1000),(8,1300)])
    scene('live','Choose Plot deriv. Both equations keep A.',[(10,950),(12,1400),(14,1800),(17,1800)])
    scene('live','Press GRAPH again, 7, then + to increase A.',[(18,950),(19,1150),(21,1400)])
    scene('live','With A = 2, GRAPH redraws 2X² and 4X.',[(24,2300)])
    scene('live','Decrease A to 1 to restore the original curves.',[(26,750),(28,1200),(31,2300)])
    dest=Path('docs/images/graph5-entry.gif')
frames[0].save(dest,save_all=True,append_images=frames[1:],duration=delays,loop=0,disposal=2)
with Image.open(dest) as gif:
    print(dest,gif.n_frames,gif.size)
    gif.seek(10)
    gif.convert('RGB').save(root/'preview.png')
