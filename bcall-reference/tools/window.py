"""World coordinates, pixel coordinates, viewport bounds and presets."""
def window(test,op,real,word):
    def pack(*v):return b''.join(map(real,v))
    win=pack(-20,74,2,-10,52,3)
    user=pack(-13,14,3,-5,17,4)
    prev=pack(-40,50,5,-30,40,6)
    base={0x8f50:win,0x8da3:bytes([64,96,95,94]),0x9152:pack(1,1,1,1),
          0x8e6a:pack(-20,0),0x8e7e:user,0x9198:prev}
    def t(id,note,patch=None,**kwargs):
        test(id,note,home='closed',ram={**base,**(patch or {})},**kwargs)
    for x in [-21,-20,10,74,75]:
        for y in [-11,-10,9,52,53]:
            code=8*(x<-20)+4*(x>74)+2*(y<-10)+(y>52)
            for id in ['47EC','47EF']:
                stack=id=='47EC'
                patch=({0x9824:word(0xb012),0xb000:pack(x,y)} if stack else
                       {0xa100:real(x),0xa000:real(y)})
                t(id,('FPS−18 and FPS−9' if stack else '(DE) and (HL)')+
                    ' against [−20,74] × [−10,52], A bits 3..0 = left, right, below, above. Edges included',patch,
                    expect=dict(a=code,de=0xb000 if stack else 0xa100,hl=0xb009 if stack else 0xa000))
            if not code:
                t('47F8','Unit scale, (DE)=X and (HL)=Y → B=X+20 and C=Y+11',
                  {0xa100:real(x),0xa000:real(y)},expect={'bc':(x+20)*256+y+11})
                t('47FB','Unit scale, B and C → OP1=B−20 and OP4=C−11',
                  regs={'bc':(x+20)*256+y+11},memory={op(1):real(x),op(4):real(y)})
    for x in [-20,7,74]:
        t('4804','(DE) → A=X+20 for unit scale and origin −20',{0xa100:real(x)},expect={'a':x+20})
        t('47FE','A → (HL) and OP1, X=A−20 for unit scale. DE advances past result',
          regs={'af':(x+20)<<8},memory={0xa000:real(x),op(1):real(x)},expect={'de':0xa009})
    for y in [-10,7,52]:
        t('4801','(DE) → A=Y+11 for unit scale and Ymin=−10, first row is 1',{0xa100:real(y)},expect={'a':y+11})
    for v in [-30,-10,0,15,52,75]:
        for k,a,z in [('481F',0x8d18,max(1,min(v+11,63))),('4822',0x8d19,max(0,min(v+20,94)))]:
            t(k,'OP1 → '+('curGY clamped to 1..63' if k=='481F' else 'curGX clamped to 0..94')+
              ' and A, unit scale',{op(1):real(v),a:b'\xff'},memory={a:bytes([z])},expect={'a':z})
    t('4834','Midpoints of [−20,74] and [−10,52] → OP5=27 and OP1=21',memory={op(5):real(27),op(1):real(21)})
    for d in [1,2,4]:
        for id,a,b,n in [('483A',0x8f6b,0x915b,62),('483D',0x8f50,0x9152,94)]:
            t(id,f'Range divided by {n} → delta, reciprocal → short scale',
              {a:pack(1,1+n*d),b:real(3),b+18:real(3)},memory={b:real(d),b+18:1./d})
    t('4855','Recall six user window values including both scales and save previous window',memory={0x8f50:user,0x9198:win})
    t('4858','Save six current values to user window without overwriting prevData',memory={0x8e7e:win,0x9198:prev})
    t('4852','With bit 7 at $89F4 set, swap current and previous windows',{0x89f4:b'\x80'},memory={0x9198:win,0x8f50:prev})
    t('484C','Center on OP5=10, OP1=5. Unit spacing and scale marks every ten',
      {op(5):real(10),op(1):real(5)},memory={0x8f50:pack(-37,57,10,-26,36,10),0x9198:win})
    for id,note,patch,v in [('484F','Decimal grid with 0.1 spacing',{},[-4.7,4.7,1,-3.1,3.1,1]),
                            ('4861','Degree mode, quarter-turn X scale',{0x89f0:b'\x04'},[-352.5,352.5,90,-4,4,1]),
                            ('4867','Standard window',{},[-10,10,1,-10,10,1])]:
        t(id,note+' → '+str(v),patch,memory={0x8f50+i*9:float(x) for i,x in enumerate(v)})
    for n in [5,47]:
        t('4864','OP1=n → X bounds ±n, deltaX=2n/94',{op(1):real(n)},memory={0x8f50:pack(-n,n),0x9152:n/47})
    for k,x,y in [('4BE8',0,57),('4BEB',48,57),('4BEE',0,51)]:
        t(k,f'Full screen, eight rows → penCol={x}, penRow={y}',{0x97a6:b'\x08',0x86d7:b'XX'},memory={0x86d7:bytes([x,y])})
    for n in [-1,1]:
        t('489A','Ceiling of ±2.5 → −2 and 3 respectively',{op(1):bytes([128 if n<0 else 0,128,0x25])+bytes(6)},
          memory={op(1):real(-2 if n<0 else 3)})
