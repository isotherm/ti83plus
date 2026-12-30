"""Pass a build subdirectory containing the older .8xk and .sym to compare."""
from emu import prepare,run,home
import sys
for name in sys.argv[1:]+['PlusSix']:
    prepare(name,measure=True)
    for title,seq in [('power','28 2d 9 '*6),('third','22 d 12 9 '*3),
                      ('integral','2f 3 3 1a 28 2d 25 28 15 9 '*4),
                      ('wrap','22 9 '*4+'22 '*16),('digit30','22 9 '*4+'22 '*30)]:
        _,e,_=run('bench-scroll-'+title,home+seq,'scroll')
        events=[x[2:] for x in e if x[0]=='scroll' and x[1]==('8f' if title in ('wrap','digit30') else '05')]
        print(name,title,events[-1],'stack',max([int(x[1]) for x in e if x[0]=='depth'],default=0))
