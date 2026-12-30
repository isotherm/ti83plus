"""Text and token paths shared by applications, monitor and editor."""
def ui83(test,op,real,word):
    def gap(i,j):return word(0xa000)+word(0xa000+i)+word(0xa000+j)+word(0xa010)
    base={0x96f4:gap(2,14),0xa000:b'12............34',0x844b:b'\2\4',0x97a6:b'\x08',0x89f5:b'\2',
          0x89fc:b'@\x23',op(1):real(7),0xa100:word(3)+b'567',0x85e3:b'\x12\x34'}
    def ui(k,note,ram=None,regs=None,**kw):
        test(k,note,display=b'',ram={**base,**(ram or {})},regs=dict(dict(af=0x500,bc=3,de=53,hl=0xa100),**(regs or {})),**kw)
    for a in [1,9,34]:
        ui('4744','Consumed both $8445 and scan-code latch, returned latch in A',ram={0x8445:b'"',0x843f:bytes([a])},
           memory={0x8445:b'\0',0x843f:b'\0'},expect=dict(a=a))
    for split in [0,8]:
        ui('4747','String at HL displayed at row '+str(split//2)+', text window begins one row below',
           ram={0x8a04:bytes([split//8]),0xa100:b'12\0'},memory={0x844b:bytes([split//2,2]),0x97a5:bytes([1+split//2])})
    ui('474D','Carry clear, moved gap to beginning, drew 1234 at row 2 column 4 and restored cursor',
       memory={0x96f4:gap(0,12),0xa00c:b'1234',0x852c:b'1234',0x844b:b'\2\4'})
    ui('4762','Reset gap, cleared row 2 and moved cursor to column zero',
       memory={0x96f4:gap(0,16),0x8528:b' '*16,0x844b:b'\2\0'})
    ui('476B','A=5, C=3. Temporary cursor row restored, saved $97A7 restored and B=5',
       ram={0x97a7:b'\2'},memory={0x844b:b'\2\4',0x97a7:b'\2'},expect=dict(b=5))
    ui('477A','Saved cursor, window top, shift and masked flag bit 4 at $8588',
       ram={0x97a5:b'\1',0x8a02:b'\7',0x89f5:b'\x12'},memory={0x8588:b'\2\4\1\7\x10'})
    ui('477D','Restored saved cursor, window top, shift and bottom bound',
       ram={0x8588:b'\3\6\1\7\x10'},memory={0x844b:b'\3\6',0x97a5:b'\1\x08',0x8a02:b'\7'})
    ui('494B','Moved gap to the beginning of 12│34, reported distance two in BC and restored screen cursor',
       memory={0x96f4:gap(0,12),0xa00c:b'1234',0x844b:b'\2\4'},expect=dict(bc=2))
    ui('494E','Inserted newline token $3F after 12, moved to next line and left 34 on right',
       memory={0xa000:b'12?',0xa00e:b'34',0x844b:b'\3\1',0x96f4:gap(3,15)})
    ui('497E','OP1=7, formatted OP3 as digit and terminator, advanced to row 3 column 4',
       memory={op(3):b'7\0',0x844b:b'\3\4'})
    for n in [7,23]:
        s=str(n).encode()
        ui('49A5','Replaced edit buffer with decimal tokens for OP1 and updated queue end',
           ram={op(1):real(n)},memory={0xa000:s,0x96f4:gap(len(s),16),0x86d9:word(0xa000+len(s))})
    ui('49A8','Zero endpoints, wrote five tokens for {0,0} and set queue end',
       memory={0xa000:bytes.fromhex('08302b3009'),0x96f4:gap(5,16),0x86d9:word(0xa005)})
    for k in ['49AE','49B1','4D3B','49B4']:
        append=k=='49B4'
        ui(k,'Type 5, three tokens 567 from '+('DE' if k=='49AE' else 'HL')+
           (' appended at cursor without committing it' if append else ' replaced the gap contents'),
           regs=dict(de=0xa100 if k=='49AE' else 0xa003),
           memory={0xa000:b'12567' if append else b'567',0x86d9:word(0xa005 if append else 0xa003),
                   0x96f4:gap(2,14) if append else gap(3,16)})
    ui('49D5','From DE to HL exclusive, rendered 567, returned carry and restored $89FD',
       regs=dict(de=0xa102,hl=0xa105),memory={0x852c:b'567',0x89fd:b'#'},flags=(1,1))
    ui('49E1','Copied 14 bytes from previous context to current, restored $89FD from next byte',
       ram={0x859b:bytes(range(15))},memory={0x858d:bytes(range(14)),0x89fd:b'\x0e'})
    ui('49E7','Saved screen flags in reversed order at $85E3, then cleared bits 5 and 1 of $89FD',
       memory={0x85e3:b'#@',0x89fd:b'\1'})
    for k in ['49EA','49ED']:
        ui(k,'Restored $89FC and $89FD in reverse order from $85E3, restored AF',
           memory={0x89fc:b'4\x12'},expect=dict(af=0x500))
    for digit in [1,5,9]:
        ui('4A0B','DE digit tokens 1, 5 and 9 → A=$8E+digit',regs=dict(de=48+digit),expect=dict(a=142+digit))
        ui('48F7','First byte at HL selects built-in list L1 through L3, checked both shadow characters',
           ram={0xa100:bytes([digit%3])},memory={0x852c:bytes([76,129+digit%3])})
    ui('49C0','Custom name from HL staged as five bytes and NUL at $84C7. IX preserved',
       ram={0xa100:b'ABCDEZ'},regs=dict(ix=0xa300),memory={0x84c7:b'ABCDE\0'},expect=dict(ix=0xa300))
    ui('4A8F','BC=3, HL one byte before 567. Consumed all three tokens and stopped at last byte',
       regs=dict(hl=0xa101,bc=3),expect=dict(hl=0xa104,bc=0))
