from corpus import cache
folder=cache/'apptrace'
def traces(digest,m):
    return read_trace(folder/f'{digest}-{m}')

def read_trace(path):
    records={}
    source=None
    for line in path.read_text().splitlines():
        t,*v=line.split()
        if t=='S':source=v
        if t=='E':
            n,k,site,dest,step,jump=v[:6]
            assert source[:2]==[k,site]
            records[n]=[k,site,dest,int(step),int(jump),source[3:],v[6:],None]
        if t=='R':
            assert records[v[0]][7] is None
            records[v[0]][7]=v[1:]
    return list(records.values())
