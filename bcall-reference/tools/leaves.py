"""Short ROM bodies and callers with independent state/flag checks."""
from pathlib import Path


def leaves(test,word):
    rom=Path('.cache/ti83plus.rom').read_bytes()
    for v in (0x00,0x7e,0x80,0x81,0xff):
        test('424F','Converted the biased exponent at HL to |byte − $80|. Carry iff above $80',
             ram={0xa000:bytes([v])},memory={0xa000:bytes([abs(v-128)])},flags=(1,int(v>128)))
        test('425B','A received the old OP2 tag, bit 7 cleared in place',
             ram={0x8483:bytes([v])},memory={0x8483:bytes([v&127])},expect={'a':v})
    for v in (0,1,7,15,16,31,255):
        test('45AC','Row command in A = ($80 + 8·A) modulo 256, including overflow',
             regs={'af':v<<8},expect={'a':(128+8*v)&255})
    test('45EE','Restored appFlags and curFlags from $85E3 and $85E4, respectively',
         ram={0x85e3:b'AB'},memory={0x89fc:b'BA'})
    seq=bytes(range(54))
    test('4825','54 bytes from Xmin to prevData, set bit 7 of IY+4 and preserved adjacent bytes',
         ram={0x8f50:seq,0x9197:b'X'+bytes(54)+b'Y',0x89f4:b'\x41'},
         memory={0x9197:b'X'+seq+b'Y',0x89f4:b'\xc1'},expect={'hl':0x8f86,'de':0x91ce,'bc':0})
    for v in (0,255):
        test('4828','IY+3 bit 2 set, bits 6 and 7 cleared, other bits preserved',
             ram={0x89f3:bytes([v])},memory={0x89f3:bytes([(v&63)|4])})
    test('48E2','Cleared 13 bytes at $929F and preserved guards',ram={0x929e:b'X'*15},
         memory={0x929e:b'X'+bytes(13)+b'X'},expect={'hl':0x92ac,'b':0})
    a=(0x92b3,0x92bc,0x91d9)
    test('48E5','Set bit 6 at $92B3, $92BC and $91D9',ram={x:b'\x81' for x in a},memory={x:b'\xc1' for x in a})
    for t in (0xa000,0xa001,0xa002):
        test('4933','HL=editBtm, DE=editTail. Z when equal, carry when tail exceeds bottom',
             ram={0x96f8:word(t)+word(0xa001)},expect={'de':t,'hl':0xa001},flags=(65,64*(t==0xa001)+(t>0xa001)))
        test('4A65','HL ← cxMain − $5ADE, Z on exact handler match',
             ram={0x858d:word(t-0xa001+0x5ade)},expect={'hl':(t-0xa001)&65535},flags=(64,64*(t==0xa001)))
        test('4B76','Read byte at ($965D) through inclusive bound ($965F), else A=0 and carry',
             ram={0x965d:word(t)+word(0xa001),t:b'Q'},expect={'a':81 if t<=0xa001 else 0},
             flags=(1,int(t>0xa001)))
    test('4936','editCursor ← editTop and editTail ← editBtm, original limits preserved',
         ram={0x96f4:word(0xa000)+word(0xa002)+word(0xa100)+word(0xa120)},
         memory={0x96f4:word(0xa000)*2+word(0xa120)*2})
    test('49E4','cxErrorEP ← $260B',memory={0x8595:word(0x260b)})
    for v in (0,1,8,9):
        test('49F0','Z clear only for grfSplit set without grfSplitOverride, all four combinations',
             ram={0x8a04:bytes([v])},flags=(64,64*(v!=1)))
        test('42AF','winTop = 4 only for unoverridden split, otherwise 0. AF restored',
             ram={0x8a04:bytes([v]),0x97a5:b'X'},memory={0x97a5:bytes([4*(v==1)])},expect={'af':0x3411})
    test('4AAA','Cleared IY+6 and +7, reset bits 3 at +26 and 0 at +31, copied fmtFlags to fmtOverride',
         ram={0x89f6:b'XX',0x8a0a:b'\xff',0x8a0f:b'\xff',0x89fa:b'Q'},
         memory={0x89f6:bytes(2),0x8a0a:b'\xf7',0x8a0f:b'\xfe',0x89fb:b'Q'})
    for a in range(256):
        test('4B3A','Exhaustive A=$00…$FF. Z set exactly for $00, $3E and $3F. A preserved',
             regs={'af':a<<8},expect={'a':a},flags=(64,64*(a in (0,62,63))))
    test('4B64','Incremented ($9828) before reading A from the new address',
         ram={0xb000:b'XY'},memory={0x9828:word(0xb001)},expect={'hl':0xb001,'a':89})
    start=0x19*16384+0x114
    test('4B7F','Copied 18 seed bytes from 19:4114 into seed1 at $9640',
         ram={0x963f:b'X'*20},memory={0x963f:b'X'+rom[start:start+18]+b'X'})
    test('4B82','Restored OPS and FPS from bases and errSP from $85BC',
         ram={0x85bc:word(0xa567),0x9822:word(0xa000)+word(0xa144)+word(0xb000)+word(0xb111)},
         memory={0x9824:word(0xa000),0x9828:word(0xb000),0x86de:word(0xa567)})
    for v in (0x7f,0xff):
        test('4C69','Reset text bit 4 and shift bit 6. Shift bit 4 cleared only with bit 7 clear',
             ram={0x89f5:b'\xff',0x8a02:bytes([v])},memory={0x89f5:b'\xef',0x8a02:bytes([v&(191 if v&128 else 175)])})
    test('4C81','Queued A at kbdKey and set bit 2 at IY+40',ram={0x8a18:b'\x80'},
         memory={0x8444:b'4',0x8a18:b'\x84'})
    test('4D7A','Stored HL and A at $815D and $815F, set bit 1 of IY+43',
         ram={0x8a1b:b'\x80'},memory={0x815d:word(0xa000)+b'4',0x8a1b:b'\x82'})
    test('80C3','Read big-endian word at 1F:6001 into DE, HL ends at $6002',
         expect={'de':int.from_bytes(rom[0x7e001:0x7e003],'big'),'hl':0x6002})
    test('45E8','Saved appFlags, curFlags, curGStyle and IY+3 in that order, guards intact',
         ram={0x89fc:b'BA',0x8d17:b'C',0x89f3:b'D',0x85e2:b'X'*6},memory={0x85e2:b'XABCDX'},expect={'a':68})
    for id in ('4CC0','4CE4'):
        test(id,'Rebuilt a BCALL return frame with a saved stack top of $FF00, restored bank 1 and returned with A=0',
             ram={0x9d88:word(0xff00),0x818b:word(0x2b9e)+word(1)+word(0x9d98)},expect={'a':0,'hl':0x2b9e})
    for n in (0,59,60,61,62,63,64,255):
        delta=min((63-n)%256,3)
        test('4DB0','HL += min(3, ($3F − [$986D]) modulo 256), A holds increment and DE preserved',
             ram={0x986d:bytes([n])},expect={'hl':0xa000+delta,'a':delta,'de':0xa100})
    for mode in (0,32,64,96):
        value=255 if mode==32 else 1 if mode==64 else 0
        for id in ('4DBF','4DA4','4DCE'):
            result={0x8100:bytes([value if id!='4DCE' else 0])}
            if id!='4DBF':
                result.update({0x986d:b'AB',0x8a1c:bytes(2)})
            test(id,('Applied −1 for bit 5 and +1 for bit 6 of IY+44 to $8100, including wrap' if id!='4DCE'
                     else 'Left $8100 alone')+('. With bit 4 of IY+45 set, copied ($8122) to ($986D) and cleared both flags bytes' if id!='4DBF' else ''),
                 ram={0x8a1c:bytes([mode,16]),0x8122:b'AB'},memory=result)
    test('4DEF','With bit 1 at IY+43 clear, returned Z without updating the stub',
         ram={0x815a:b'abc'},memory={0x815a:b'abc'},flags=(64,64))
    test('4DEF','With override enabled and 01:6376 installed, invoked row conversion on A=3 and returned $98',
         regs={'af':0x300},ram={0x8a1b:b'\x02',0x815d:word(0x6376)+b'\x01'},
         memory={0x815a:bytes.fromhex('cd712b766301')},expect={'a':0x98})
    record=b'X'+word(5)+bytes(range(40))
    strings=b'foo\0more\0'
    header={0x8156:b'\x01'+word(0xa000),0xa000:b'\x07\x02'+strings+record+b'___',0x812a:b'Z'+bytes(43)}
    test('4E31','A=1 read the first table header byte into $812B',regs={'af':0x100},ram=header,memory={0x812b:b'\x07'})
    for i,n in [(1,0),(2,4)]:
        test('4E40',f'A={i} skipped {i-1} zero-terminated strings, then copied a fixed 43-byte window',
             regs={'af':i<<8},ram=header,memory={0x812a:b'Z'+(strings+record)[n:n+43]})
    test('4E46','A=1 skipped two strings by header count, copied 43 bytes and relocated word at $812C by ($8160)',
         regs={'af':0x100},ram={**header,0x8160:word(0x3456)},memory={0x812b:b'X'+word(0x345b)+record[3:]},flags=(64,0))
    for i in (2,3,255):
        test('5053','A at or above the count at $85E2 returns NC with HL pointing at the count',
             regs={'af':i<<8},ram={0x85e2:b'\x02'},expect={'a':i,'hl':0x85e2},flags=(1,0))
