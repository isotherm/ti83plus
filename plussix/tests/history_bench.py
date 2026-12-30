"""Measure the first 99 records separately from steady-state reuse."""
from emu import prepare,run,home,third
prepare('PlusSix',measure=True)
for label,seq in [('third',third),('power','28 2d 9 ')]:
    s,events,_=run('history-cost-'+label,home+seq+'9 '*119,'series')
    samples=[list(map(int,e[1:])) for e in events if e[0]=='sample'][-120:]
    assert len(samples)==120 and s[-1].stacks[0]==s[-1].stacks[1]
    start=[0,0,0]
    for lo,hi in [(1,1),(2,99),(100,120)]:
        finish=samples[hi-1]
        print(label,lo,hi,(finish[0]-start[0])//(hi-lo+1),'clocks',
              finish[1]-start[1],'resizes',finish[2],'payload')
        start=finish
