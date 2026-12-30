"""Check both halves of a GrayLink exchange without replacing OS code."""
def link83(test,word):
    ack=bytes.fromhex('73560000')
    header=bytes.fromhex('73150300')
    def t(k,note,tx=b'',rx=b'',pc=0,patch=None,regs=None,**kw):
        test(k,note,ram={0x8674:header,0x8678:word(0x5e0),0x84db:word(0xa000),**(patch or {})},
             regs=dict(dict(af=0x7300,bc=0x12a5,de=3,hl=0xa000),**(regs or {})),
             display=b'',peer=(tx,rx,pc),**kw)
    for b in [0,1,0x5a,0x81,0xa5,0xff]:
        raw=bytes([b])
        t('4EE5','Sent A as one byte over GrayLink, including $00 and $FF',raw,regs={'af':b<<8})
        t('4EE8','Sent C as one byte over GrayLink, including $00 and $FF',raw,regs={'bc':0x1200+b})
        t('4EDF','Sent C and added it to the 16-bit sum at $8678, including wraparound',raw,
          regs={'bc':0x1200+b},patch={0x8678:word(65520)},memory={0x8678:word((65520+b)%65536)})
        for k,pc in [('4F03',0x4481),('4EFA',0x43b3),('4EFD',0x43b3),('4F00',0x43c7)]:
            t(k,'Received byte into A and C, B=0'+('. Initial A=1 for odd bytes or 2 for even bytes supplies first line sample' if k=='4F00' else ''),
              rx=raw,pc=pc,regs={'af':(1 if b&1 else 2)<<8 if k=='4F00' else 0x7300},expect={'a':b,'bc':b})
    for flags,model in [(0,0x73),(2,0x95),(4,0x82),(8,0x83),(16,3)]:
        t('4EF1',f'$8A0B=${flags:02X} → sent ${model:02X} 56 00 00, restored header',bytes([model])+ack[1:],
          patch={0x8a0b:bytes([flags])},memory={0x8674:header+word(0x5e0)})
    for frame in [ack,b'\x73\x15\x03\x01']:
        t('4EE2','Sent header bytes at $8674 in order and cleared sum',frame,
          patch={0x8674:frame},memory={0x8678:word(0)})
        for k in ['4EF4','4EF7','4F18','4F1B']:
            first=k=='4EF7'
            cursor=k in ['4F18','4F1B']
            t(k,('Device ID in A plus three wire bytes' if first else 'Four wire bytes')+
              ' → header at $8674'+(', A=command' if cursor else ''),rx=frame[int(first):],
              pc=0x43b3 if cursor else 0x4481,patch={0x8674:b'XXXX'},memory={0x8674:frame},
              expect={'a':frame[1]} if cursor else {})
    t('4ED9','Received 73 56 00 00, A=$56, B=$73, HL=0. Restored original header',
      rx=ack,pc=0x4481,expect={'a':86,'b':115,'hl':0},memory={0x8674:header+word(0x5e0)})
    t('4EDC','H=$A0 supplied command, retained length 3. Received ACK and returned its command',
      bytes.fromhex('73a00300'),ack,0x4481,expect={'a':86})
    t('4F24','Sent 83 68 with current length 3, received a $73 ACK and returned Z',
      bytes.fromhex('83680300'),ack,0x43b3,expect={'a':115},flags=(64,64))
    t('4F24','Skipped handshake with $8A0B bit 3 set, no transmitted bytes',patch={0x8a0b:b'\x08'},flags=(64,0))
    def packet(cmd,payload):
        return bytes([115,cmd])+word(len(payload))+payload+word(sum(payload)%65536)
    for data in [b'123',b'\xff\x01\x80',b'\0\x55\xaa']:
        for k in ['4ED0','4ED3','4ED6','4F3F','50A1']:
            cmd=0x13 if k in ['4ED3','4F3F'] else 0x15
            t(k,f'Sent command ${cmd:02X}, length 3, three RAM bytes and little-endian sum, then consumed ACK. Page byte zero',
              packet(cmd,data),ack,0x4481,patch={0xa000:data},regs={'af':0x1300,'bc':3},
              memory={0x8678:word(sum(data))},expect={'a':86})
        t('5092','Received payload at pointer in $84DB, verified checksum and sent ACK. Checked both guards',
          ack,packet(21,data)[4:],0x4481,patch={0x9fff:b'XXXXX'},memory={0x9fff:b'X'+data+b'X',0x8678:word(sum(data))})
        t('4EEB','Read three payload bytes and their sum after a preloaded header. Stored at $867D and sent ACK',
          ack,packet(21,data)[4:],0x4481,memory={0x867d:data,0x8678:word(sum(data))})
        t('4EEE','BC=3, DE=$A000. Received full DATA frame, wrote payload and sent ACK',
          ack,packet(21,data),0x4481,regs={'bc':3,'de':0xa000},patch={0xa000:b'XXXX'},
          memory={0xa000:data+b'X',0x8678:word(sum(data))})
    for reason in [1,2]:
        for k,count in [('4A0E',1),('4ECA',3)]:
            t(k,f'Sent command $36 with reason from A and length {count}'+(' from DE' if count==3 else ' despite DE=3'),
              packet(54,bytes([reason])+bytes(count-1)),ack,0x4481,regs={'af':reason<<8},expect={'a':86})
        t('4F48','Sent 73 87 with A in low length byte and preserved AF',bytes([115,135,reason,0]),
          regs={'af':reason<<8},expect={'af':reason<<8})
    t('4EC7','A=$13, DE=3 and empty name. Sent 13-byte header payload beginning 03 00 and received ACK',
      packet(19,word(3)+bytes(11)),ack,0x4481,regs={'af':0x1300},expect={'a':86})
    from pathlib import Path
    rom=Path('.cache/ti83plus.rom').read_bytes()
    req=packet(6,bytes.fromhex('00012300008000401a00'))
    control=ack+bytes.fromhex('73090000')+ack
    for k,data,end in [('4F33',rom[0x68000:0x68100],0x4100),('4F42',b'\2\r'+rom[0x68100:0x681fe],0x41fe),
                       ('4F39',rom[0x68000:0x68100],0x4100)]:
        test(k,('First header exchange only' if k=='4F39' else 'Complete 256-byte transfer')+
             '. Verified request, ACK, data and checksum against page $1A'+(' with prefix 02 0D' if k=='4F42' else ''),
             irq=True,display=b'',peer=(req+ack+packet(21,data),control,0x4481,0x43b3),
             memory={0x8000:data},expect=dict(hl=end),until=(28,0x6aa2,0xfefa) if k=='4F39' else None)
    page=3
    data=rom[page*16384:page*16384+256]
    test('4F36','Page 3, checked first request, ACK, first 256 bytes and payload sum before advancing to next block',
         irq=True,display=b'',regs=dict(af=page<<8),until=(28,0x6a8c,0xfef6),
         peer=(packet(6,bytes.fromhex('00012300000000400300'))+ack+packet(21,data),control,0x4481,0x4481),
         memory={0x8000:data})
    for black in [False,True]:
        frame=packet(21,bytes([255*black])*768)
        test('4ECD','Sent ACK and 768 LCD bytes with sum, checked blank and black screens',
             display=b'',black=black,peer=(ack+frame,ack,0x4481),expect=dict(a=86))
        test('4A17','Peer $03 accepted screenshot. Checked request, ACK, 768 LCD bytes and sum on blank and black screens',
             display=b'',black=black,irq=True,peer=(packet(6,bytes.fromhex('000312'))+ack+frame,
             bytes.fromhex('035600000309000003560000'),0x4481,0x4481),expect=dict(a=5))
    q=b'\0Q'+bytes(9)
    for k,device in [('4A11',3),('4C75',130),('4C78',3)]:
        frame=bytes([device])+packet(162,word(9)+q[:9])[1:]
        test(k,f'Requested real Q with device ID ${device:02X}, command $A2 and eleven-byte payload. Verified checksum and peer ACK',
             regs=dict(af=256,bc=0x103,hl=0xa000,de=0x9db7),display=b'',home='closed',
             ram={0x8478:q,0x8672:b'\x15',0x867d:word(9)+q},peer=(frame,ack,0x4481),expect=dict(a=86),
             until=(28,0x4f33,0xfeee if k=='4A11' else 0xfee8))
        value=bytes.fromhex('008070000000000000')
        incoming=ack+packet(6,word(9)+q)+ack+packet(21,value)
        reply=bytes([device])
        outgoing=frame+reply+ack[1:]+reply+bytes.fromhex('090d00')+reply+ack[1:]
        test(k,f'Requested Q with device ID ${device:02X}. Received the real 7 and checked all nine data bytes, the Symbol Table entry and both directions of the exchange',
             regs=dict(af=256,bc=0x103,hl=0xa000,de=0x9db7),display=b'',home='closed',irq=True,
             ram={0x8478:q,0x8672:bytes([21]),0x867d:word(9)+q},peer=(outgoing,incoming,0x4481,0x4481,23,25),
             memory={0x9db7:value,0xfd35:bytes.fromhex('000051009db7000000')},expect=dict(a=5))
    for k,device in [('4A14',130),('4F15',115)]:
        test(k,f'Q absent. Sent device ID ${device:02X}, command $36 with reason 1, consumed ACK',
             regs=dict(af=256,bc=0x103,hl=0xa000,de=0x9db7),display=b'',home='closed',
             ram={0x8478:q,0x8672:b'\x15',0x867d:word(9)+q},
             peer=(bytes([device])+packet(54,b'\1')[1:],ack,0x4481),expect=dict(a=5 if k=='4A14' else 86))
    test('4F21','Directory transfer began with two-byte free-memory value $5EFD and checksum, then consumed ACK',
         regs=dict(af=256,bc=0x103,hl=0xa000,de=0x9db7),display=b'',home='closed',
         ram={0x8478:q,0x8672:b'\x15',0x867d:word(9)+q},peer=(packet(21,word(0x5efd)),ack,0x4481),
         expect=dict(a=86),until=(28,0x6466,0xfef0))
    directory=packet(21,word(0x5efd))+b''.join(packet(6,bytes([2,0,1,93,index])+bytes(8)) for index in range(6))
    test('4F21','Sent free RAM, all six empty list headers L1 through L6 and the end command. Received eight acknowledgments and entered the monitor reset path',
         regs=dict(af=256,bc=0x103,hl=0xa000,de=0x9db7),display=b'',home='closed',
         ram={0x8478:q,0x8672:bytes([21]),0x867d:word(9)+q},peer=(directory+bytes.fromhex('73920d00'),ack*8,(0x4481,)),
         expect=dict(hl=0),until=(0,0x05f7,0xfefa))
    for data in (b'ABC',bytes(range(14))):
        t('4F8A','Length below 15, received data at $867C, accumulated checksum and acknowledged',
          ack,packet(21,data)[4:],0x4481,patch={0x8674:header[:2]+word(len(data))},
          memory={0x867c:data,0x8678:word(sum(data))})
