from routes import cache,packages,db,routes
from pathlib import Path
import subprocess,os
folder=cache/'remote'
def run(a,m,keys,tag):
    img=bytearray(Path('.cache/ti83plus.rom').read_bytes() if m=='3' else (cache/'model4.bin').read_bytes())
    pages=apps[db['apps'][a]['sha256']][0]
    for p,page in pages.items():
        i=((21 if m=='3' else 41)-p)*16384
        assert img[i:i+16384]==b'\xff'*16384
        img[i:i+16384]=page
    env=dict(os.environ)
    env.pop('GEO_PEER',None)
    if tag.startswith('world'):env['GEO_PEER']=tag[5:]
    r=subprocess.run([folder/'rec',m,str(len(pages)),*keys.split()],input=img,env=env,capture_output=True,timeout=60,check=True)
    (folder/tag).write_bytes(r.stdout)
    print(tag,[v[:28] for v in r.stdout.decode().splitlines() if v.startswith(('B ','F '))])
if __name__=='__main__':
    folder.mkdir(exist_ok=True)
    emu=Path('.cache/tilem-2.0/emu')
    subprocess.run(['cc','-O3','-DAPP_REMOTE','-I',emu,'ti84plus/apptrace.c',emu/'libtilemcore.a','-lm','-Wl,--wrap=time','-o',folder/'rec'],check=True)
    apps=packages()
    for m in '34':
        for id in ('73','23'):
            run('0e760c774fc5',m,id+'0005 0 9',m+'-'+id)
        run('0e760c774fc5',m,'9 0 9',m+'-keypad')
    for tag in ('world1','world5','world9','offline'):
        run('efd47fed5f6c','4',routes['menu'],tag)
