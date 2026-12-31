"""Record PlusSix Home on the signed 83 Plus app in TilEm."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from emu import home, prepare, run

# Consecutive rows within a group share the calculator's real history.
groups = [
    [(1, 'Add two fractions', '22 d 12 a 22 d 13 9', b'1-2'),
     (2, 'Edit a previous entry', '4 9 2 23 9', b'7--12'),
     (2, 'Collect like terms', '28 d 1a a 28 d 12 9', b'5X/6')],
    [(3, 'Simplify radicals', '36 2d 1c 15 a 36 2d 22 1c 15 9', b'5@2)'),
     (3, 'Expand a square', '1d 28 a 36 2d 1a 15 15 2d 9', b'X^2+2X@2)+2')],
    [(3, 'Factor a polynomial', '2f 3 1a 28 2d b 14 15 9', b'(X+3)(X-3)')],
    [(3, 'Solve for X', '2f 3 12 28 2d b 14 15 9', b'X=3,-3')],
    [(4, 'Differentiate in X', '2f 3 3 22 28 e 12 a 1a 28 25 28 15 9', b'3X^2+2'),
     (4, 'Find an antiderivative', '2f 3 3 1a 28 2d 25 28 15 9', b'X^3/3+C')],
    [(4, 'Evaluate an integral', '2f 3 3 1a 28 2d 25 28 25 21 25 1a 15 9', b'8-3')],
    [(4, 'Expand sin(X) at zero', '2f 3 3 1b 26 28 15 25 28 25 1b 15 9', b'X-X^3/6+X^5/120')],
]

def sessions():
    prepare('PlusSix')
    for i,group in enumerate(groups):
        keys=' '.join(row[2] for row in group).split()
        screens=run('home-demo-'+str(i),home+' '.join(keys))[0][-len(keys):]
        for stage,title,seq,expected in group:
            steps=seq.split()
            chunk,screens=screens[:len(steps)],screens[len(steps):]
            last=chunk[-1]
            assert last.active and last.enabled and last.stacks[0]==last.stacks[1]
            text=last.text.replace(b' ',b'').rstrip(b'\xe0')
            assert text.endswith(expected.replace(b'@',b'\x10(')),(title,text)
            yield stage,title,list(zip(steps,chunk))

def lcd(s):
    return Image.frombytes('1',(96,64),s.lcd)

chapters=['Exact arithmetic','Entry and history','Symbolic algebra','Calculus']
notes=[
    ('Type the expression on one line.', 'The sum stays exact.'),
    ('Press ↑ and ENTER. Replace the 6 with 4.', 'The original stays in history.'),
    ('Use the X,T,θ,n key to enter X.', 'Use 6 as the common denominator.'),
    ('Press 2nd and x² to insert a square root.', 'Both roots reduce to multiples of √2.'),
    ('Square the whole expression.', 'The middle term keeps its radical.'),
    ('Choose factor( from MATH → ALG.', 'X² − 9 is a difference of squares.'),
    ('Solve X² − 9 = 0 with solve(.', 'The roots match the two factors.'),
    ('Select d( in the CALC tab.', 'Each term follows the power rule.'),
    ('Choose the integral and enter X²,X.', 'The result includes the constant C.'),
    ('Add lower and upper bounds of 0 and 2.', 'The area is an exact fraction.'),
    ('Choose taylor( and use degree 5.', 'The first three nonzero terms of the sine series.'),
]
labels=dict(zip('21 22 1a 12 23 1b 13 24 1c 14'.split(),'0123456789'))
labels.update(dict(zip('d a b 9 2 3 4 28 2d 1d 15 36 2f 25 e 26'.split(),
                       ['÷','+','−','ENTER','←','→','↑','X,T,θ,n','x²','(',')','2nd','MATH',',','^','SIN'])))
fonts=Path('/usr/share/fonts/truetype')
def font(size,weight='Regular'):
    return ImageFont.truetype(str(fonts/'lato'/('Lato-'+weight+'.ttf')),size)

def paragraph(draw,xy,text,face,color):
    x,y=xy
    line=''
    for word in text.split():
        candidate=(line+' '+word).strip()
        if draw.textlength(candidate,font=face)>194:
            draw.text((x,y),line,font=face,fill=color,anchor='lt')
            line=''
            y+=26
        line=(line+' '+word).strip()
    draw.text((x,y),line,font=face,fill=color,anchor='lt')
    return y

def animate():
    frames,delays=[],[]
    mint,white,quiet='#82e1c2','#f1f7f2','#afc9c9'
    for index,(stage,title,steps) in enumerate(sessions()):
        base=Image.new('RGB',(768,466),'#10272e')
        d=ImageDraw.Draw(base)
        d.text((25,19),'PlusSix',font=font(30,'Heavy'),fill=white,anchor='lt')
        d.text((140,27),'TI-83 Plus   /   TilEm',font=font(17,'Bold'),fill=quiet,anchor='lt')
        d.text((742,26),f'{stage:02}   /   {chapters[stage-1]}',font=font(19,'Bold'),fill=mint,anchor='rt')
        d.rounded_rectangle((20,68,515,403),radius=11,fill='#06191e')
        d.text((540,87),f'EXAMPLE   {index+1:02} / {len(notes)}',font=font(15,'Heavy'),fill=mint,anchor='lt')
        paragraph(d,(540,122),title,font(23,'Heavy'),white)
        for i in range(len(notes)):
            x=26+i*65
            d.rounded_rectangle((x,432,x+59,437),radius=2,fill=mint if i<index else '#325057')
        for j,(key,s) in enumerate(steps):
            result=j==len(steps)-1
            frame=base.copy()
            draw=ImageDraw.Draw(frame)
            screen=lcd(s).convert('L').point(lambda v:int(v>0)).convert('P')
            screen.putpalette([209,224,182,28,41,32])
            frame.paste(screen.convert('RGB').resize((480,320),Image.Resampling.NEAREST),(28,76))
            end=paragraph(draw,(540,197),notes[index][int(result)],font(19),white if result else quiet)
            assert end<276,(title,end)
            draw.text((540,304),'KEY PRESSED',font=font(14,'Heavy'),fill=quiet,anchor='lt')
            draw.rounded_rectangle((540,333,674,389),radius=9,fill='#07191e')
            draw.rounded_rectangle((540,329,674,384),radius=9,fill=mint if result else '#35555e')
            draw.text((607,355),labels[key],font=font(23,'Heavy'),anchor='mm',fill='#10272e' if result else white)
            x=26+index*65
            draw.rounded_rectangle((x,432,x+round(59*(j+1)/len(steps)),437),radius=2,fill=mint)
            frames.append(frame)
            pause=210 if not j else 150
            if key in ('2f','3','4','36','9','2'): pause=520
            if j and steps[j-1][0]=='3': pause=620
            if j==len(steps)-2: pause=750
            if result: pause=2900 if index==len(notes)-1 else 1960
            delays.append(pause)
    dest=Path('docs/images/home-1-4.gif')
    frames[0].save(dest,save_all=True,append_images=frames[1:],duration=delays,loop=0,disposal=1)
    with Image.open(dest) as gif:
        assert gif.n_frames==len(frames) and gif.info['loop']==0
        for i,frame in enumerate(frames):
            gif.seek(i)
            assert gif.convert('RGB').crop((28,76,508,396)).tobytes()==frame.crop((28,76,508,396)).tobytes()
        print(dest,gif.n_frames,sum(delays)/1000,'seconds')

if __name__=='__main__':
    animate()
