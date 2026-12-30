"""Graph and solver paths on an asymmetric unit-scale window."""
from pathlib import Path

def plot83(test,op,real,word):
    def pack(*v):return b''.join(map(real,v))
    win=pack(-20,74,2,-10,52,3)
    base={0x8f50:win,0x8da1:bytes([0,0,64,96,95,94]),0x9152:pack(1,1,1,1),0x8e6a:pack(-20,0),
          0x8e7e:pack(-13,14,3,-5,17,4),0x9198:pack(-40,50,5,-30,40,6),0x9824:word(0xb024),
          0xb000:pack(1,2,3,4),op(1):real(3),op(2):real(2),0x9661:b'\1',0x8d17:b'\0',
          0x84d3:word(0xa000)+word(0),0xa000:word(3)+pack(1,2,3),0x9196:word(0xa100),0xa100:real(2)}
    def t(k,note,p=None,regs=None,**kw):
        test(k,note,home='closed',display=b'',regs={**dict(af=256,bc=0xb000,hl=0xa000,de=3),**(regs or {})},
             ram={**base,**(p or {})},**kw)
    def points(pairs):
        buf=bytearray(768)
        for x,y in pairs:buf[y*12+x//8]|=128>>(x%8)
        return bytes(buf)
    axes=[(20,y) for y in range(63)]+[(21,y) for y in range(1,63,3)]
    axes+=[(x,52) for x in range(95)]+[(x,51) for x in range(0,96,2)]
    t('4BE5','Graph buffer. Axes at x=20 and row 52, tick intervals 2 and 3. Checked all pixels including unused edges',
      memory={0x9340:points(axes),0x8e69:b'\x14'})
    for k,pixels in [('4BDF',[(23,50),(21,51),(22,51),(20,52)]),('4897',[(23,48),(22,49)])]:
        t(k,'Graphing enabled, OP1=3 and OP2=2. Checked complete graph buffer, lit pixels (x,row) '+str(pixels),
          {0x89f7:b'\1'},memory={0x9340:points(pixels),0x9824:word(0xb024)})
    t('4BE2','BC points to 1,2,3. Replaced value at indirect address ($9196) with 1, carry clear',
      memory={0xa100:real(1)},flags=(1,0))
    t('4A92','OP1=3 and FPS over 1,2,3,4. Appended 3 without changing the original four reals',
      memory={0x9824:word(0xb02d),0xb000:pack(1,2,3,4,3)})
    t('4B88','Count 1, B=$B0. Selected Y₃ descriptor in OP1, stack height unchanged',
      memory={op(1):b'\3^\x12',0x9824:word(0xb024)})
    t('47A4','With all stat plots off, copied window into previous window, preserved live limits and FPS',
      memory={0x9198:win,0x8f50:win,0x9824:word(0xb024),0x8e63:b'\3'})
    t('47A7','Popped two reals and produced coordinates 15,23 at $8D18 for the unit window fixture',
      memory={0x9824:word(0xb012),0x8d18:b'\x0f\x17'})
    t('47AA','Advanced plot counter to 1 and selected first record $92D9. No graph pixels for disabled plot',
      expect=dict(hl=0x92d9),memory={0x8e63:b'\1',0x9340:bytes(768)})
    for k in ('47B0','4810','489D'):
        t(k,'Coordinate display ended at pen (89,57) with $8A0D bit 6 set'+('. Trace code became 7' if k=='4810' else ''),
          memory={0x86d7:b'Y9',0x8a0d:b'@',**({0x8d17:b'\7'} if k=='4810' else {})})
    t('480D','With DE=3 and A=1, updated $8D19 to 20, pen (20,63)',memory={0x86d7:b'\x14?',0x8d19:b'\x14'},expect=dict(a=20))
    for k,f in [('4882',24),('4885',16),('4813',18)]:
        t(k,f'Trace code zero. From $89F2=$1A, $89F3=5 left $89F2=${f:02X} and graph buffer blank',
          {0x89f2:b'\x1a',0x89f3:b'\5'},memory={0x89f2:bytes([f]),0x9340:bytes(768)})
    for k in ['480A','482B']:
        t(k,'Set bit 2 of $89F2 and left HL just past graph buffer'+('. Restored context at $8595' if k=='482B' else ''),
          memory={0x89f2:b'\x14',**({0x8595:word(0x260b)} if k=='482B' else {})},expect=dict(hl=0x9640))
    t('4831','Reset active and user X and Y windows to [−10,10] step 1. Preserved main register pairs',
      memory={a:pack(-10,10,1)*2 for a in (0x8f50,0x8e7e)},expect=dict(af=256,bc=0xb000,hl=0xa000,de=3))
    t('485E','Already square scale. Preserved all six window parameters and both unit increments',
      memory={0x8f50:win,0x9152:pack(1,1)})
    t('4BF1','Tangent equation display set $89F5 bit 1, pen (53,57) and $8A0D bit 6',
      memory={0x89f5:b'\2',0x86d7:b'59',0x8a0d:b'@'})
    t('4A80','Wrote a space at the final column of row zero, wrapping to row one',
      {0x8517:b'X'},memory={0x8517:b' ',0x844b:b'\1\0'})
    t('4981','Form flag and decrement flag set. Decremented $97AA from 5 to 4 and advanced one row',
      {0x89f1:b'\x08',0x89fe:b'\x04',0x97aa:word(5)},memory={0x97aa:word(4),0x844b:b'\1\0'})
    t('48CD','Restored matrix scroll and cell words on return, pen reached (95,10)',
      memory={0x86d7:b'_\x0a',0x970a:word(0),0x96fc:word(0)})
    t('48F1','Small-font space advanced one column, unchanged pen row',memory={0x86d7:b'5\x0f'})
    rom=Path('.cache/ti83plus.rom').read_bytes()
    for i in range(15):
        off=0x69d29+i*2
        pc=int.from_bytes(rom[off:off+2],'little')
        t('4B9A',f'E=${34+i:02X} indexed 1A:5D29, preserved AF, jumped to handler with FPS restored',
          regs=dict(de=34+i),expect=dict(hl=pc,af=256),memory={0x9824:word(0xb024)},until=(26,pc,0xfefa))
    for k in ['4B94','4B97','4A83']:
        test(k,'Reentry guard set in $89F7, raised error $90 and unwound through installed handler',
             ram={0x89f7:b'\6',0x86dd:bytes.fromhex('3300fc'),0xfc00:bytes.fromhex('06000900aaaaff01999d')},
             error=True,expect=dict(a=0x90),memory={0x86dd:b'\x90'})
    for n in (7,24):
        test('4E64','Right aligned result in row 0, waited for ENTER and restored $8477 to $F0',
             home='closed',display=b'',irq=True,key=9,ram={op(1):real(n)},
             expect=dict(a=240),memory={0x8508:str(n).rjust(16).encode(),0x8445:b'\0',0x8477:b'\xf0'})
    for k in ('47D4','47D7','4C66'):
        graph=k=='47D7'
        # Exact spans measured for the ROM rasterizer, including asymmetric edge ties.
        spans=([range(28,32),(28,32),(27,33),(27,33),(27,33),(27,28,32,33),range(28,32)] if graph else
               [range(19,23),(17,18,22,23),(17,23),(17,23),(17,23),(18,22),range(19,23)])
        pixels=points([(x,y) for y,row in enumerate(spans,40 if graph else 49) for x in row])
        t(k,('Two graph points (30,20) and (30,23), radius 3. Restored window and stack' if graph else
              'Stack arguments 0,0,3. Circle centered at pixel (20,52), consumed three reals')+'. Checked all 768 graph bytes',
          {0x8a2c:b'\x10',0x89f3:b'\0',0x89f2:b'\x10',0x8d18:bytes([23,30,20,30]),0x89f9:b'\0',0x89fc:b'@',
           0x9824:word(0xb01b),0xb000:pack(0,0,3),0x9661:b'\3'},dict(bc=256,de=0xa100),extended=True,
          memory={0x9340:pixels,0x8f50:win,0x9824:word(0xb01b if graph else 0xb000)})
    for k in ['47D4','48BE','48C7','48CA','488E']:
        t(k,'ON interrupt flag set before drawing. Returned with stack height unchanged and blank graph buffer',
          {0x89f3:b'\0',0x89f2:b'\x10',0x89f9:b'\x10',0x89fc:b'@',0x9824:word(0xb01b),0xb000:pack(0,0,6),0x9661:b'\3'},
          dict(bc=512,de=0xa100),memory={0x9824:word(0xb01b),0x9340:bytes(768),0x89f2:bytes([16 if k=='488E' else 20])})
