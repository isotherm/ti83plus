"""Produce parser state with the OS, then invoke individual math entries."""
import math
from pathlib import Path
import subprocess
import tempfile

def state(m):
    # Leave the BCALL site and the new caller's stack to the harness.
    return {0x8000:m[:0x1d8a],0x9d8d:m[0x1d8d:0x7eb0]}

def stage(k,regs,patches,until=None,archive=False):
    names='af bc de hl ix iy'.split()
    pairs=[(a+i,b) for a,data in patches.items() for i,b in enumerate(data)]
    fields=[(26+64*bool(until)+8192*archive)<<16|int(k,16),
            *[regs.get(r,d) for r,d in zip(names,(256,0,0xa100,0xa000,0,0x89f0))],
            len(pairs),*(v for pair in pairs for v in pair)]
    rom=Path('.cache/ti83plus.rom')
    if until:
        offset=0x1b*16384+int(until,16)-0x4000
        lo,hi,page=rom.read_bytes()[offset:offset+3]
        fields.extend([page&31,hi*256+lo,0])
    with tempfile.TemporaryDirectory(dir='.cache') as d:
        out=subprocess.run(['.cache/trace',rom,Path(d)/'stage.log'],
            input=' '.join(f'{f:x}' for f in fields)+'\n',text=True,capture_output=True,check=True)
    row=out.stdout.splitlines()[-1].split()
    m=bytes.fromhex(row[7])
    assert len(m)==32768
    return dict(zip(names,[int(v,16) for v in row[1:7]])),m

def calculus(test,op,real,word):
    def capture(raw,k):
        _,m=stage('42F7',dict(hl=len(raw),de=0x9dc1),{})
        ram={**state(m),0x9dbf:word(len(raw))+raw,op(1):b'\3^\x10'+bytes(8),
             0x9305:b'Q',0x8d1b:b'\1'}
        return stage('4A95',dict(af=256,hl=0xfd73,de=0x9dbf,bc=256),ram,k)

    for k,raw,expression,result,fps in [
        ('467E',b'$X+X+0+2+1\x11','fnInt(X,X,0,2,1)',2.,0x9e25),
        ('4A83',b'$X+X+0+2\x11','fnInt(X,X,0,2)',2.,0x9e23),
        ('4A83',b'$X+X+0+4\x11','fnInt(X,X,0,4)',8.,0x9e23),
        ('4B97',b'"Xq2+X+3\x11','solve(X−2,X,3)',2.,0x9e25),
        ('4B97',b'"Xq1+X+3\x11','solve(X−1,X,3)',1.,0x9e25),
        ('4B94',b'"Xq2+X+3+\x080+4\x09\x11','solve(X−2,X,3,{0,4})',2.,0x9e3f),
        ('497B',b"'X\r+X+0+2\x11",'fMin(X²,X,0,2)',4.0346953136667e-6,0x9e25)]:
        reg,m=capture(raw,k)
        test(k,f'Replaying parser state for {expression} returns OP1 ≈ {result:g} and FPS = ${fps:04X}',
             regs=reg,ram=state(m),home='closed',display=b'',extended=True,
             memory={op(1):result,0x9824:word(fps)})

    def create(m,name):
        return stage('430F',dict(hl=9),{**state(m),op(1):b'\0'+name+bytes(9)})[1]
    x=create(capture(b'%X\r+X+3\x11','4675')[1],b'X')
    polar=create(create(capture(b'%[\r+[+3\x11','4675')[1],b'['),b'R')
    for t,r in [(1,2),(2,2),(3,5),(0,2),(1,7)]:
        if r!=7:
            test('4FFC',f'With X² on the floating-point stack, OP1 naming X and X={t}, returns {2*t} in OP1 and pops one slot',
                 home='closed',display=b'',regs=dict(af=256,bc=0),
                 ram={**state(x),0x9824:word(0x9e2c),op(1):b'\0X'+bytes(9),0x9db7:real(t)},
                 memory={op(1):float(2*t),0x9824:word(0x9e23)})
        test('4FFF',f'For θ² in radians, θ={t}, R={r}, checks dy/dθ in OP1 and dx/dθ in OP2 with unchanged FPS',
             home='closed',display=b'',regs=dict(af=256,bc=0),
             ram={**state(polar),0x9824:word(0x9e2c),op(1):b'\3$'+bytes(9),0x9db7:real(t)+real(r)},
             memory={op(1):2*t*math.sin(t)+r*math.cos(t),op(2):2*t*math.cos(t)-r*math.sin(t),0x9824:word(0x9e2c)})

    for raw,result in [(b'2p3',5.),(b'7',7.)]:
        reg,m=stage('4330',dict(hl=len(raw)),{op(1):b'\3@'+bytes(9)})
        test('48D6',f'Edit equation @ containing {"2+3" if result==5 else "7"} evaluates to {result:g} in OP1',
             home='closed',display=b'',ram={**state(m),reg['de']:word(len(raw))+raw},
             memory={op(1):result})

    # Insert Y1=X−2 before creating real X and Y. OS allocation relocates Y1.
    _,m=stage('42F7',dict(hl=3,de=0x9dc1),{})
    _,m=stage('430F',dict(hl=9),{**state(m),0x9dbf:word(3)+b'Xq2',op(1):b'\0X'+bytes(9)})
    _,m=stage('430F',dict(hl=9),{**state(m),0x9db7:real(3),op(1):b'\0Y'+bytes(9)})
    assert m[0x1824:0x1826]==word(0x9e0a)  # Reserve a scratch slot before graph arguments.
    y=b'\3^\x10'+bytes(6)
    def graph(k,note,stack,o,fps,checks):
        test(k,'Y₁=X−2, X=3, Y=2. '+note,home='closed',display=b'',extended=True,
             regs=dict(af=256,bc=0),ram={**state(m),0x9dc0:real(2),0x8d1b:b'\1',
             0x9e13:stack,0x9824:word(0x9e13+len(stack)),op(1):o},
             memory={0x9824:word(fps),**checks})
    for k,note,stack,o in [('4B8E','Y₁ and X names on FPS, default window',y+b'\0X'+bytes(7),real(1)),
                           ('4B91','Y₁ in OP1, bounds 0 and 4 on FPS',real(0)+real(4),y)]:
        graph(k,note+'. Returns root 2 in OP1 and OP2, removes both slots and restores X',
              stack,o,0x9e13,{op(1):2.,op(2):2.,0x9db7:real(3)})
    graph('4741','Y₁ on FPS, argument 4 in OP1. Returns 2, restores X and consumes the name',
          y,real(4),0x9e13,{op(1):2.,0x9db7:real(3)})
    for b,v in [(2,0.5),(4,-1.5)]:
        graph('4A86',f'Y₁ in OP1, 0 and {b} on FPS. OP1 agrees with the integral from {b} to X, one slot remains',
              real(0)+real(b),y,0x9e1c,{op(1):v,0x9e13:real(0)})
    graph('48BB','Y₁ on FPS and OP1=4. Line through (3,4) hits row 11 in column 73 and finishes at (10,11)',
          y,real(4),0x9e1b,{0x9db7:real(10)+real(11),0x9340+11*12+9:bytes([192])})
    for k,note,stack,o,end,row,fp in [
        ('48BB','Y₁ on FPS and OP1=1, draws the tangent through (3,1)',y,real(1),8,20,0x9e1c),
        ('4BFA','Equation index 1, draws the parallel tangent through stored (3,2)',b'',real(1),9,17,0x9e1c),
        ('48C1','Y₁ on FPS, plots X−2',y,real(1),8,20,0x9e1c),
        ('48C4','Coincident Y₁ boundaries, bounds −2 and 2, style and step 1',y+y+real(-2)+real(2)+real(1)*2,y,8,20,0x9e37)]:
        graph(k,note+f'. Graph column 73 has a point at row {row}. Final X=10 and Y={end}',
              stack,o,fp,{0x9db7:real(10)+real(end),0x9340+row*12+9:b'@'})

def archive_roundtrip(test,op,real,word):
    name=b'\0Q'+bytes(9)
    _,m=stage('430F',dict(hl=9),{op(1):name})
    src={**state(m),op(1):name,0x9db7:real(7),0x8a14:b'\0'}
    reg=dict(af=256,hl=0xfd3d,de=0x9db7,bc=3)
    _,stored=stage('4FD8',reg,src,archive=True)
    for k in ('4FD8','50B9','4FDB'):
        test(k,'Archived real Q=7 at 0C:4001. Checked the full 22-byte page prefix, VAT location and nine-byte RAM release',
             regs=reg,ram=src,home='closed',display=b'',archive='store',
             memory={0xfd37:bytes.fromhex('510c4001'),0x9822:word(0x9df5)*2,0x8a14:bytes([65 if k=='4FD8' else 64])})
    for k in ('4FD8','50B9','4FDE'):
        test(k,'Restored Q=7 from 0C:4001 to $9DB7. VAT page cleared, archived status byte changed from $FC to $F0',
             regs=dict(hl=0xfd3d,de=0x4001,bc=0xc03,af=0xc00),
             ram={**state(stored),op(1):name,0x8a14:b'\0'},home='closed',display=b'',archive='recall',
             memory={0xfd37:bytes.fromhex('51009db7'),0x9db7:real(7),0x9822:word(0x9dfe)*2,0x8a14:bytes([int(k=='4FD8')])})
