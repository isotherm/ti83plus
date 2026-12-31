"""Predicates on dispatch, returned registers and the named RAM windows in apptrace.c."""
import struct
from appchecks import check as hook_check

def verify(k,site,jump,x,y):
    a=int(x[0][:2],16)
    if jump:
        key={'4024':a==0,'4C1B':a in (4,5),'4C3C':x[17].startswith('52414E47455200')}
        assert not y and key[k]
        return {'4024':'Graph3 sent A = 0 by B_JUMP.','4C1B':'The logger passed kDown or kEnter in A by B_JUMP.','4C3C':'The CBL app passed HL pointing at RANGER followed by zero and transferred by B_JUMP.'}[k]
    if not y:
        assert k=='4C21'
        return
    af,bc,de,hl=[int(v,16) for v in y[:4]]
    A=af>>8
    H=int(x[3],16)
    prev=struct.unpack('<4H',bytes.fromhex(x[20]))
    top,cur,tail,end=struct.unpack('<4H',bytes.fromhex(y[20]))
    ram=bytes.fromhex(x[-1])
    if k in ('5083','4FEA','504D'):
        ok,note=hook_check(k,None,x,y)
        assert ok
        return note
    if '4681'<=k<='4717':
        before,after=x[-3],y[-3]
        assert len(before)==len(after)==40 and before[:4]==after[:4]
        op=1 if (de if k<'46F9' else hl)==0x8481 else 2
        assert (de if k<'46F9' else hl)==(0x8481 if op==1 else 0x848c)
        assert bc%9==0
        slot=bc//9
        assert int(before[:4],16)-bc==(hl if k<'46F9' else de)
        if k<'46F9':
            assert before[4:22]==(y[7][:18] if op==1 else after[22:])
            direction=f'ES{slot} to OP{op}'
        else:
            assert after[4:22]==x[7][:18]
            direction=f'OP1 to ES{slot}'
        return f'{direction}. All nine bytes matched, ($9302) stayed fixed and BC returned {bc} decimal.'
    if k in ('4318','431E','4324','466F'):
        tag={'4318':13,'431E':2,'4324':4,'466F':1}[k]
        assert y[7][:2]==f'{tag:02X}' and bytes.fromhex(y[7][6:10])==struct.pack('<H',de)
        assert int.from_bytes(bytes.fromhex(y[18][:4]),'little')==bc==H
        return 'HL supplied '+('the two dimension bytes' if k=='431E' else 'the count')+f'. BC echoed HL. OP1 held type ${tag:02X} and DE at OP1+3. DE pointed to the two header bytes.'
    if k in ('4E07','4E25','4E28','4E31','4E34'):
        active,chosen,count,key,record=bytes.fromhex(x[-4])
        current,nextcell,total,_,header=bytes.fromhex(y[-4])
        result={
            '4E31':(a==1 and header==A==23,'A = 1 read the cell count 23 into A and $812B.'),
            '4E34':(a==23 and int(x[1][:2],16)==23 and total==23 and current==0,'A = B = 23. The OS stored 23 at $8170 and cleared the selection at $8162.'),
            '4E07':(a==active==current,'The blink call took the active cell number in A.'),
            '4E25':(a==key and A==40 and (key,active,nextcell) in [(1,1,2),(4,2,10)] and active==current,'Right and Down returned $28 and staged cells 2 and 10 at $816C. The active cell stayed unchanged.'),
            '4E28':(current==chosen and current!=active,'The pending cell at $816C became the active cell at $8162.')}[k]
        assert result[0]
        return result[1]
    checks={
     '4030':(a==0x43 and hl==0x101,'Science Tools passed context $43 in A and resumed with HL = $0101.'),
     '4033':(a==0x49,'Graph3 supplied context $49 in A. Control returned to the app.'),
     '429D':(A==(int(x[7][2:4],16)-int(x[2][2:],16))%256 and x[7]==y[7],'A returned the biased exponent byte of OP1 minus E. OP1 stayed intact.'),
     '42A0':(a==A and x[1:4]==y[1:4],'The no-break path preserved A, BC, DE and HL.'),
     '4522':(de==hl,'Graph3 received identical DE and HL after drawing. No pixel comparison.'),
     '452B':(de==6 and hl==0xfffa,'Graph3 received DE = 6 and HL = −6 after window setup.'),
     '4555':(x[0]==y[0],'Erasing the window preserved AF.'),
     '461B':(hl==0x8481 and de>=0x8000,'After the matrix store HL pointed just past OP1 and DE was in RAM.'),
     '4630':(de==0x8481,'DE ended just past the nine-byte OP1.'),
     '4633':(de==0x8481,'DE ended just past the nine-byte OP1.'),
     '463C':(de==0x848c,'DE ended just past the nine-byte OP2.'),
     '4642':(hl==0x8481 and de>=0x8000,'After the list store HL pointed just past OP1 and DE was in RAM.'),
     '466C':(hl==int.from_bytes(bytes.fromhex(y[18][:4]),'little'),'The dimensions in HL matched the matrix header at DE.'),
     '4816':(a==0x51,'Graph3 supplied A = $51 for coordinate display.'),
     '489A':(x[7][:18]==y[7][:18] and x[7][2:6] in ('8050','8060'),'OP1 held the integer 5 or 6 before and after rounding.'),
     '4906':(x[20]==y[20] and tail==end,'Moving right at the end left all four buffer pointers unchanged.'),
     '4909':(cur==prev[1]+1 and bc==a,'The edit cursor advanced one byte. BC returned the input digit token.'),
     '490F':(cur==prev[1]+1,'Replacing the token advanced the cursor by one byte.'),
     '4912':(tail==prev[2]+1 and cur==prev[1],'Delete advanced the far side of the gap by one byte.'),
     '4936':(top==cur and tail==end,'The gap spanned the empty field.'),
     '4939':(hl==de==top==cur,'HL and DE pointed at editTop with the cursor at the start.'),
     '493F':(cur==prev[1]-1 and tail==prev[2]-1,'Both sides of the edit gap moved one byte left.'),
     '4942':(cur==prev[1]+1 and tail==prev[2]+1,'Both sides of the edit gap moved one byte right.'),
     '4945':(cur==max(top,prev[1]-16) and cur-prev[1]==tail-prev[2] and hl==cur,'Up moved the gap back 16 positions or stopped at editTop. HL returned the new cursor.'),
     '496F':(hl==H-1 and de==int(y[17][:2],16),'HL moved back one byte and DE returned the token there.'),
     '4993':(de==0x8483 and hl==0x848e+bc,'The token output ended at OP3 + BC.'),
     '49A5':(hl==top,'Graph3 received HL pointing at editTop.'),
     '49C3':(de==top,'DE pointed at editTop on return to Graph3.'),
     '49C9':(a==A==0x49 and bc==127,'Catalog Help supplied A = $49 and C = 1. A survived and BC became $007F.'),
     '49CC':(hl==0x502,'Graph3 received HL = $0502 after clearing.'),
     '4C21':(a==int(site[:2],16) and de==0x859b and hl==0x8033,'A supplied the app page. Completed dialogs returned DE = $859B and HL = $8033. Some dialogs were still active at the cutoff.'),
     '4C45':(A==int(site[:2],16) and x[1:4]==y[1:4],'A returned the executing page of Chinese Help ($14 or $28), one below the app header. BC, DE and HL survived.'),
     '4C5D':(A==a and a in (4,5) and not af&64,'The logger tested key codes 4 and 5. A survived with Z clear.'),
     '4CA2':(x[-2][:6]==y[-2][6:12] and not int(y[-2][-2:],16)&2,'EasyData restored the callback address and page from $8195–97 to $9870 and $843E. Bit 1 at $8A1A was clear.'),
     '4E67':(a==32 and bc==32,'The gauge passed row 32 in A. BC returned 32.'),
     '4F3C':(x[:6]==y[:6],'Axe retained all six recorded register pairs. Flash state was not sampled.'),
     '4F9F':(A==ram[0]&251 and hl==0x92c6 and bool(af&64)==(A==ram[1]) and bool(af&1)==(A<ram[1]),'In the translated plot editor, A = ($92C5) with bit 2 cleared. Z and carry matched comparison with ($92C6).'),
     '4FA2':(hl==0x92c9 and A==ram[2]&15 and bool(af&64)==(A==2),'The first plot returned the low nibble of ($92C9) in A. Z tracked type 2.'),
     '5053':(a in (0,1) and A==bc>>8 and de==8 and bool(af&64)==bool(a),'Chinese Help tested menu indices 0 and 1. A matched B, DE was 8 and Z was set only for index 1.'),
     '505F':(A==1 and bc==0x3107 and de==0xf2,'Chinese Help resumed with A = 1, BC = $3107 and DE = $00F2.'),
     '5065':(H==0 and bc==4 and de==0x43,'Chinese Help passed HL = 0 and received BC = 4 and DE = $0043.'),
     '5050':(A==0,'Chinese Help resumed with A = 0.'),
     '5077':(a==0xb0 and int(y[7][:2],16)==int(x[7][:2],16)^128 and y[7][2:18]==x[7][2:18],'PlySmlt2 passed opcode $B0. The sign bit of OP1 flipped and the other eight bytes stayed intact.'),
     '528D':(x[15]=='01' and y[15]=='00' and x[27]==y[27],'Nspire8x cleared the USB hook flag at $8A2A and retained the hook table.'),
     '8051':(a==25 and H==0x7fe8 and A==255,'zStart read $FF from $19:7FE8 on 1.16.')}
    ok,note=checks[k]
    assert ok,(k,site,x[:4],y[:4])
    return note
