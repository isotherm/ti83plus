"""One uninterrupted keypad script for the release recording."""
from advanced import cases,sequence
from home_demo import labels

labels.update({'11':'(−)','37':'MODE','31':'GRAPH','35':'Y=','c':'×','19':'.'})
chapters=['Matrices and systems','Complex arithmetic','Polynomial algebra',
          'Calculus','Differential equations','Polar graphing']
examples=[
    (1,'Invert a matrix','brackets','Enter the matrix one row at a time.'),
    (1,'Solve three equations','system','Enter each row with its right side.'),
    (2,'Divide complex numbers','rectangular','Divide 1 + 2i by 3 + 4i.'),
    (3,'Factor a quartic','quartic','Look for quadratic factors.'),
    (3,'Solve a cubic','cubic','Find every root of X³ − X.'),
    (4,'Integrate sin²(X)','trig','Use the double angle identity.'),
    (4,'Complete the square','shifted','The denominator is (X + 1)² + 4.'),
    (5,'Harmonic motion','oscillator','Y″ = −4Y with Y(0) = 1 and Y′(0) = 0.'),
]
rows=[]
notes=[]
for stage,title,name,hint in examples:
    row=next(r for r in cases if r[0]==name)
    rows.append((stage,title,sequence(row).removesuffix(' 0'),row[3].encode()))
    notes.append((hint,))
rows.append((6,'Plot a rose','37 1 1 1 3 3 9 36 37 f 2f 3 3 3 22 1c 26 1a 28 15 15 9 0 31',None))
notes.append(('Choose Pol in MODE. Plot r = 8 sin(2θ).',))
