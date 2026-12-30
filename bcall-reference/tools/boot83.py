"""Boot ROM interface checks. Flash writes and erases stop before the operation."""
from pathlib import Path
import hashlib

def boot83(test,word):
    rom=Path('.cache/ti83plus.rom').read_bytes()
    def t(k,note,p=None,r=None,**kw):
        test(k,note,display=b'',regs={**dict(af=256,bc=3,de=0xa100,hl=0xa000),**(r or {})},ram=p,**kw)
    iv=bytes.fromhex('0123456789abcdeffedcba9876543210')
    t('808D','Initialized MD5 chaining state and zeroed eight-byte bit count, preserved BC DE HL',
      {0x8269:b'X'*8,0x8292:b'X'*16},expect=dict(bc=3,de=0xa100,hl=0xa000),memory={0x8269:bytes(8),0x8292:iv})
    for msg in [b'',b'abc',b'calculator']:
        p={0x8292:iv,0xa000:msg}
        length=(8*len(msg)).to_bytes(8,'little')
        t('8090',f'Buffered {len(msg)} bytes from HL, advanced pointer and recorded little-endian bit length',p,dict(bc=len(msg)),
          expect=dict(bc=0,hl=0xa000+len(msg)),memory={0x8269:length,0x83a5:msg,0x8292:iv})
        t('8018',f'Finalized {len(msg)}-byte message. All digest bytes agree with hashlib',
          {0x8292:iv,0x8269:length,0x83a5:msg},memory={0x8291:b'\x10'+hashlib.md5(msg,usedforsecurity=False).digest()})
    for left,right,z in [(b'ab',b'ab',64),(b'ab',b'ac',0),(b'b',b'bb',0)]:
        t('801E','Compared length-prefixed values at DE and HL. Equal length and contents required for Z',
          {0xa100:bytes([len(left)])+left,0xa000:bytes([len(right)])+right},flags=(64,z))
    for k in ['801B','80C0','80A2']:
        for n in [2,3]:
            exponent=2 if k=='80A2' else 17
            t(k,f'One-byte arithmetic fixture. Base {n}, modulus 11 and exponent {exponent}. Checked length and value in OP1',
              {0xa000:bytes([1,n]),0x8182:bytes([1,n]),0x8000:b'\1\x0b'},memory={0x8478:bytes([1,pow(n,exponent,11)])})
    t('80A5','Staged length-prefixed digest with an extra leading byte 1 and set $8182 operand to 2',
      {0x8291:b'\x10'+bytes(range(16))},until=(31,0x6aab,0xfefa),
      memory={0x83a5:b'\x11\1'+bytes(range(16)),0x8182:b'\1\2'})
    for k,addr in [('809F',0x542f),('80CC',0x5470)]:
        start=0x78000+addr
        t(k,f'Copied length and all 64 public key bytes from 1F:{addr:04X} into $8000 on this image',
          memory={0x8000:rom[start:start+65]},expect=dict(hl=0xa000))
    for b,z in [(bytes([2,1,4]),64),(bytes(3),0)]:
        t('80A8','Compared $838E against 1F:47BB. Z for 02 01 04, NZ for zeros, main pointer pairs restored',
          {0x838e:b},flags=(64,z),expect=dict(bc=3,de=0xa100,hl=0xa000))
    t('8063','Empty RAM header lacks initial tag $80. Returned with carry, HL=$8000',expect=dict(hl=0x8000),flags=(1,1))
    for page,hl in [(0,0x42bf),(1,0x44b5)]:
        t('8096',f'Page {page} lookup returned NZ, HL=${hl:04X}, BC and DE preserved',r=dict(af=page<<8),
          expect=dict(hl=hl,bc=3,de=0xa100),flags=(64,0))
    for a in (0x1e,0x3e):
        for k in ['8084','80C6','80C9']:
            t(k,'Page reduced to five bits. Page $1E returned Z without entering the Flash operation',
              r=dict(af=a*256),flags=(64,64),expect=dict(a=30,bc=3,de=0xa100))
    t('8060','H=$A0 took the no-erase return and preserved caller AF and HL',expect=dict(af=256,hl=0xa000))
    t('80CF','A=1 below lower limit. Subtraction returned $F9 with carry',expect=dict(a=249),flags=(1,1))
    for k in ['8021','8024','802A','8087']:
        single=k in ['8021','802A']
        expected=dict(ix=0x4b7b if k=='8024' else 0x4bf2,bc=1 if single else 0x2a03,
                      hl=0x8478 if single else 0xa000,de=0xa000 if k=='802A' else 0xa100)
        t(k,'Checked IX worker selection, source and destination registers before common Flash helper. No operation executed',
          {0x8478:b'X'},dict(bc=0x2a03),until=(31,0x480c,0xfef6),expect=expected,
          memory={0x8478:bytes([42 if k=='8021' else 0 if single else 88])})
    for k,pc in [('8093',0x518e),('8099',0x5176)]:
        t(k,'Read $FF at the status location in this emulator. Stopped before status processing',
          until=(31,pc,0xfef4),expect=dict(a=255,hl=0x5fe0))
    t('804E','First field query in the shared predicate used DE=$0A00 and HL=$6000',
      until=(31,0x484f,0xfef0),expect=dict(de=0xa00,hl=0x6000))
    t('8081','First read returned $FF at HL=$4000 in this emulator. Stopped before comparison',
      until=(31,0x5d0d,0xfefa),expect=dict(a=255,hl=0x4000))
    t('80AE','Initialized digest state and bit count before looking up field $0A20',
      {0x8269:b'X'*8},until=(31,0x5327,0xfeee),expect=dict(de=0xa20),memory={0x8269:bytes(8),0x8292:iv})
    t('80D2','Reached final prompt with row 7 and string pointer 1F:5EEC after low battery messages',
      until=(31,0x555c,0xfefa),expect=dict(de=7,hl=0x5eec))
    t('8072','Passed battery check, ran receive prompt setup and restored HL before reading the transfer header',
      until=(31,0x5b73,0xfefa),expect=dict(hl=0xa000,ix=0x8251))
    for b in (0,1,165,255):
        t('807B','Received one GrayLink byte into A and C, preserved HL',peer=(b'',bytes([b]),0x5a0b),
          expect=dict(a=b,bc=b,hl=0xa000))
