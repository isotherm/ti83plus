"""Emit two byte planes of Q(t) = floor(t²/4) in packed BCD."""
from pathlib import Path

words=[int(str(t*t//4),16) for t in range(199)]
for name,shift in [('low',0),('high',8)]:
    data=[(q>>shift)&255 for q in words]
    Path('build/'+name+'.inc').write_text(''.join(
        '        .db '+','.join(map(str,data[i:i+12]))+'\n'
        for i in range(0,len(data),12)))
