from corpus import packages,cache
from pathlib import Path
import subprocess
emu=Path('.cache/tilem-2.0/emu')
subprocess.run(['cc','-O3','-I',emu,'ti84plus/appblocks.c',emu/'libtilemcore.a','-lm','-Wl,--wrap=time','-o',cache/'appblocks'],check=True)
apps=packages()
for i in range(1,9):
    title='SmartPad_v21.8xk' if i==1 else 'easydata.8xk'
    pages,= [p for p,n in apps.values() if n[0]==title]
    img=bytearray((cache/'model4.bin').read_bytes())
    for n,page in pages.items():
        a=(41-n)*16384
        img[a:a+16384]=page
    with (cache/f'block{i}').open('wb') as f:
        p=subprocess.run([cache/'appblocks',str(i)],input=img,stdout=f,timeout=15)
    p.check_returncode()
