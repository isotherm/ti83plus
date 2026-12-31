"""Caller-level predicates. Match only the state that a particular test checks."""
from pathlib import Path
import re,struct

hooks={}
for enable,clear,ptr,offset,bit in re.findall(r"\('([0-9A-F]{4})','([0-9A-F]{4})',0x(9b..),0x(..),(\d)\)",Path('tools/probes.py').read_text()):
    for k in (enable,clear):
        hooks[k]=(int(ptr,16),int(offset,16)+0x89f0,int(bit),k==enable)
hooks['528A']=(0x9bd4,0x8a2a,0,True)
assert len(hooks)==47

def check(k,m,x,y):
    # State layout mirrors apptrace.c. Words at editTop are little-endian.
    if not y:return None
    af,bc,de,hl,ix,iy,sp=[int(v,16) for v in x[:7]]
    out,b,d,h=[int(v,16) for v in y[:4]]
    f,g=bytes.fromhex(x[19]),bytes.fromhex(y[19])
    top,cur,tail,end=struct.unpack('<4H',bytes.fromhex(y[20]))
    before=struct.unpack('<4H',bytes.fromhex(x[20]))
    if k in hooks:
        ptr,flag,bit,enable=hooks[k]
        saved=bytes.fromhex(y[27])[ptr-0x9b78:ptr-0x9b78+3]
        on=bool(bytes.fromhex(y[26])[flag-0x8a21] & (1<<bit))
        if enable:
            return (on and saved==struct.pack('<HB',hl,af>>8),f'A and HL became the page and address at ${ptr:04X}. Bit {bit} of ${flag:04X} was set.')
        return (not on and x[27]==y[27],f'Bit {bit} of ${flag:04X} was clear afterward. The saved hook table was unchanged.')
    if k=='4E70':
        return (b==hl==int.from_bytes(bytes.fromhex(y[18][:4]),'little') and d>=0x8000,'BC echoed the requested size in HL. DE pointed to that size stored as a little-endian word.')
    if k in ('4312','432D','4336'):
        return (int.from_bytes(bytes.fromhex(y[18][:4]),'little')==hl and d>=0x8000 and h>=0x8000,'DE addressed a two-byte length equal to incoming HL. HL returned a RAM address.')
    if k in ('45F7','45FA'):
        return (y[25][:3]=='000','All 768 LCD bytes matched saveSScreen on return.')
    if k in ('4921','495D','4948'):
        return (tail==end,'The edit gap ended at editBtm. This includes buffers already at the end.')
    if k in ('4927','4903'):
        return (cur==top,'The cursor was at editTop on return. These examples started there.')
    if k in ('4957','4CCF'):
        return (x[20]==y[20] and x[10]==y[10],'All four edit pointers and the small-font pen were unchanged.')
    if k in ('4588','458B'):
        return (x[1:4]==y[1:4],'BC, DE and HL were preserved. The site check does not compare the saved corner pixels.')
    checks={
        '4015':(out>>8==0 and g[3]==0,'No key was pending. A and kbdScanCode were zero on return.'),
        '4579':(y[8]=='0000','The saved screen returned with the cursor at row and column zero in these runs.'),
        '4789':(out>>8==3 and h==(0x5820 if m=='3' else 0x563e),'The numeric editor returned page 3 with HL = $5820 on 1.16 or $563E on 2.53MP.'),
        '483A':(y[7].startswith('008050000000000000'),'Both images left the TI floating-point value 5 in OP1 in this graph setup.'),
        '483D':(y[7].startswith('808094000000000000'),'Both images left the TI floating-point value −9.4 in OP1 in this graph setup.'),
        '4C03':(h==0x8033 and d==0x859b,'Completed dialogs left HL = $8033 and DE = $859B. Two entries did not resume at the app site.'),
        '4CD8':(cur==top==h==d,'For these empty fields HL and DE pointed to editTop on return.'),
        '4E7C':(d==0x9d95 and x[7]==y[7],'The app resumed with DE = $9D95 and the original eleven bytes at OP1.'),
        '500B':(out>>8 in (4,5,0x40),'The observed key in A was kDown, kEnter or kQuit.'),
        '5011':(out>>8==(21 if m=='3' else 41),'A matched the first app page on each model. This does not check every entry in the table.'),
        '5041':(k=='5041' and not int(y[26][4:6],16)&64 and d==0x8483,'Bit 6 at $8A23 was clear and DE pointed to OP2 on return.'),
        '5056':(b==0x09fe and out>>8==0xfe and not out&64,'With Catalog Help active, BC = $09FE, A = $FE and Z was clear. The bytes visible at the catalog pointer after return were different.'),

        '41D4':(out>>8==af>>12,'A returned the upper nibble of the original A, right justified.'),
        '42AF':(af==out and g[0]==0,'winTop was zero and AF was preserved.'),
        '42EB':(h==hl and out>>8==0 and x[17][:2]=='00','The empty name returned length zero in A and preserved HL.'),
        '4558':(int(y[8],16)==f[0] and x[:4]==y[:4],'curCol became zero and curRow matched winTop, including row 1. AF, BC, DE and HL were preserved.'),
        '454F':(int(y[8],16)==g[0],'The column was zero and the row matched winTop.'),
        '4573':((y[25][3:6]=='000' if m=='3' else y[25][3:6]=='080' and h==0x5d7e),'The 1.16 app copied all 128 text cells to cmdShadow. On 2.53MP the MathPrint path returned HL = $5D7E and all 128 cells still differed. See the display notes above.'),
        '4576':(y[3]==x[8],'HL returned curCol in H and curRow in L.'),
        '45F1':(out>>8==f[6],'A returned the current context byte.'),
        '4744':(out>>8==f[3] and not g[2] and not g[3],'A matched kbdScanCode and both input latches were clear on return.'),
        '4756':(af==out,'The editor preserved AF across common-key handling.'),
        '48F1':(int(y[10],16)==int(x[10],16)+1,'penCol advanced by one pixel and penRow was unchanged.'),
        '492A':(bool(out&64)==(tail==cur),'Z matched the test editCursor = editTail.'),
        '4930':(bool(out&64)==(cur==top),'Z matched the test editCursor = editTop.'),
        '494E':(cur==before[1]+1,'The insertion advanced editCursor by one byte.'),
        '4969':(cur==top and tail==end,'The buffer opened empty with the full edit area available.'),
        '4975':(not g[5]&2,'The active indicator bit in $8A05 was clear.'),
        '4978':(out>>8==(f[4]+0x18)|0xc0,'A matched the LCD command formed from the contrast byte.'),
        '49B7':(x[22].startswith('3200') and x[22]==y[22] and b==1,'The single digit 2 in OP3 remained unchanged and BC returned length 1.'),
        '49D5':(h==hl and f[7]==g[7],'The end pointer HL and the flag byte at $89FD were restored.'),
        '4A0B':(de==0xb2 and out>>8==0xfe and g[10]==9 and b==0x5f,'Token $B2 for abs( returned A = $FE (kExtendEcho) and keyExtend = $09. C held $5F.'),
        '4A53':(h==hl-10,'The next symbol was ten bytes below the incoming HL in these examples.'),
        '4B73':(b==int(y[23][:4],16)==int(x[23][:4],16)+1 and y[0][:2]==y[23][4:],'The cursor at $965D advanced by one. BC pointed at the new byte and A contained it.'),
        '4C06':(bytes.fromhex(y[21])==struct.pack('<HB',hl,af>>8),'The callback at $8003 contained HL followed by A.'),
        '4C42':(h==hl and int(y[10],16)==int(x[10],16)+int(x[17][:2],16),'The first glyph byte at HL gave the advance in pixels. HL and penRow were preserved.'),
        '4CA8':(out>>8 in (4,5,0x40),'The terminating key in A was kDown, kEnter or kQuit.'),
        '4CF3':(g[8]==g[9]==4,'Cursor widths at $81A0 and $81A8 were both four pixels.'),
        '4D2F':((y[0][:2],y[3])==(('1B','5A7B') if m=='3' else ('3B','6036')),'A and HL returned the editor callback at 1B:5A7B on 1.16 or 3B:6036 on 2.53MP.'),
        '5254':(af>>8==0x28 and hl==0x6ea7 and out>>8==0xfc and out&1,'EasyData supplied page $28 and HL = $6EA7. A returned $FC with carry set on the disconnected emulator.'),
        '530E':(out&64 and af>>8==out>>8 and bc==b,'SmartPad saw Z set with A and BC intact and took its exit path.'),
        '5395':(x[17].startswith('0100B2') and not out&1,'HL pointed to a one-byte expression, abs(. Carry was clear on return.'),
        '53F8':(x[20]==y[20],'The edit buffer boundaries and cursor survived the display restore.'),
        '53FB':(out>>8==0x46 and bc==b,'A returned $46. Catalog Help compares it with C immediately afterward.'),
    }
    return checks.get(k)
