from corpus import packages,cache
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import subprocess,sys
folder=cache/'apptrace'
folder.mkdir(exist_ok=True)
emu=Path('.cache/tilem-2.0/emu')
subprocess.run(['cc','-O3','-I',emu,'ti84plus/apptrace.c',emu/'libtilemcore.a','-lm','-Wl,--wrap=time','-o',folder/'rec'],check=True)
apps=packages()

base={3:Path('.cache/ti83plus.rom').read_bytes(),4:(cache/'model4.bin').read_bytes()}
def test(case):
    digest,m,classic=case
    pages,names=apps[digest]
    tag=f'{digest}-{m}'+('-classic' if classic else '')
    img=bytearray(base[m])
    for n,data in pages.items():
        a=16384*((21 if m==3 else 41)-n)
        assert img[a:a+16384]==b'\xff'*16384
        img[a:a+16384]=data
    path=folder/tag
    if 'resume' in sys.argv and path.exists() and not digest.startswith('1fe74462'):return
    keys='9 0 9 1 9 f 36 37 22 a 1a 9'.split()
    if names[0]=='ctlghelp.8xk':keys='9 0 36 21 0 a 0 9 0 f 36 21 a 0 9 2 1a 9 0'.split()
    env=os.environ.copy()
    env.pop('APP_CLASSIC',None)
    if classic:env['APP_CLASSIC']='1'
    try:
        p=subprocess.run([folder/'rec',str(m),str(len(pages)),*keys],input=img,env=env,capture_output=True,timeout=45)
    except subprocess.TimeoutExpired:
        raise RuntimeError('timeout '+tag)
    p.check_returncode()
    if digest.startswith('1fe74462') and m==4:
        (folder/(tag+'.check')).write_bytes(p.stderr)
    path.write_bytes(p.stdout)
    print(m,digest[:8],names[0].split('!')[-1][-32:],len(p.stdout),p.stdout.count(b'\nE '),flush=True)
cases=[(k,m,False) for k,(p,n) in apps.items() for m in [4,3] if m==4 or p[0][8:10]==b'\1\4']
cases.extend((k,4,True) for k in apps if k.startswith('1fe74462'))
with ThreadPoolExecutor(4) as pool:list(pool.map(test,cases))
