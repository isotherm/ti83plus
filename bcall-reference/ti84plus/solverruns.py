"""Reproduce the PlySmlt2 flag study from the parent reference directory."""
from routes import cache,routes,packages,db
from pathlib import Path
import os,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
app='0e760c774fc5'
out=cache/'solver'
keys={k:routes[k] for k in 'poly simul cubic quartic quintic complex tenth real roots linear unity unity4 unity6 triple zero odd even imaginary imag3 imag4 imag5'.split()}
for d in range(2,11):
    for mode,opt in [('default',''),('alternate','1 3 9 ' if d<=3 else '1 2 9 '),('polar','1 3 3 9 ' if d<=3 else '1 3 9 ')]:
        keys[mode+str(d)]='9 9 '+'3 '*(d-2)+'9 '+opt+'31 22 9 1a 9 '+'21 9 '*(d-2)+'12 9 31 '+'0 '*6
for name,opt in [('dec','1 2 9'),('sci','1 1 3 9'),('eng','1 1 3 3 9'),('fixed','1 1 1 3 9'),('radian','1 1 1 1 2 9')]:
    keys[name]='9 9 3 9 1 '+opt+' 31 22 9 1a 9 12 9 23 9 31 0 0 0 0'
keys['twice']='9 9 3 9 31 22 9 1a 9 12 9 23 9 31 0 0 0 33 31 0 0 0 0'
# Signed coefficients, repeated roots, conjugate roots and sparse polynomials.
def number(x):return ('11 ' if x<0 else '')+('21','22','1a','12','23','1b','13','24','1c','14')[abs(x)]
polys=[(1,2,1),(1,-2,1),(1,0,-1),(1,1,1),(1,1,-1),(1,-3,2),(1,0,4),(1,2,5),(1,0,-4),
       (1,-6,5),(1,0,0,-1),(1,-3,3,-1),(1,0,-3,2),(1,0,-1,1),(1,1,1,1),(1,0,1,1),
       (1,0,0,0,-1),(1,0,-5,0,4),(1,0,2,0,1),(1,4,6,4,1),(1,1,1,1,1),(1,0,0,-1,1)]
for i,poly in enumerate(polys):
    keys[f'p{i}']='9 9 '+'3 '*(len(poly)-3)+'9 31 '+''.join(number(n)+' 9 ' for n in poly)+'31 0 0 0 0'
controls='cubic quartic quintic real complex tenth unity4 zero'.split()
def cases():
    for m in ('3','4'):
        yield m,'cubic',25
        for label in keys:yield m,label,0
        for i in range(len(polys)):
            for mode in (1,9):yield m,f'p{i}',mode
        for label in controls:
            for mode in (1,8,9):yield m,label,mode
def run(case):
    m,label,mode=case
    tag=f'{m}-{label}-{mode}'
    env=dict(os.environ,FLAGS_LOG=str(out/(tag+'.flags')),APP_MAP=str(out/(tag+'.map')),CONTROL=str(mode))
    env.pop('APP_CLASSIC',None)
    env.pop('LONG_SOLVE',None)
    if not mode and m=='3' and (label=='tenth' or label.startswith(('alternate','polar','default')) and label.endswith(('9','10'))):env['LONG_SOLVE']='1'
    res=subprocess.run([out/('control' if mode else 'natural'),m,'2',*keys[label].split()],input=images[m],capture_output=True,env=env,timeout=100,check=True)
    (out/tag).write_bytes(res.stdout)
    assert res.stdout.startswith(b'L ')
    print(tag,flush=True)
if __name__=='__main__':
    out.mkdir(exist_ok=True)
    emu=Path('.cache/tilem-2.0/emu')
    for name,extra in [('natural',[]),('control',['-DSOLVER_CONTROL'])]:
        subprocess.run(['cc','-O3','-DAPP_SOLVER',*extra,'-I',emu,'ti84plus/apptrace.c',emu/'libtilemcore.a','-lm','-Wl,--wrap=time','-o',out/name],check=True)
    pages=packages()[db['apps'][app]['sha256']][0]
    images={}
    for m,top,rom in [('3',21,Path('.cache/ti83plus.rom')),('4',41,cache/'model4.bin')]:
        image=bytearray(rom.read_bytes())
        for p,b in pages.items():
            i=(top-p)*16384
            assert image[i:i+16384]==b'\xff'*16384
            image[i:i+16384]=b
        images[m]=image
    selected=[c for c in cases() if not sys.argv[1:] or c[1] in sys.argv[1:] or f'{c[0]}-{c[1]}-{c[2]}' in sys.argv[1:]]
    assert selected
    with ThreadPoolExecutor(4) as pool:list(pool.map(run,selected))
