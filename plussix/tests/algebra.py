"""Native keypad, token records, numeric projections and LCD regression."""
from emu import prepare,run,home,launch,Path
prepare('PlusSix')

def check(name,keys,want,*,native=False,picture=False):
    s,e,_=run('alg-'+name,home+keys+' 0','history-idle')
    last=s[-1]
    assert last.enabled!=native and last.active and last.sp=='ffe5',(name,last.sp)
    assert last.stacks[0]==last.stacks[1]
    text=last.text.replace(b' ',b'').rstrip(b'\xe0')
    assert text.endswith(want.replace(b'@',b'\x10(')),(name,text,want)
    if picture:
        Path('build/'+name+'.pbm').write_bytes(b'P4\n96 64\n'+last.lcd)
    return [bytes.fromhex(row[1]) for row in e if row[0]=='history']

a='30 2f '
store='2a '+a+'9 '
poly='28 2d a 22 '
r2='36 2d 1a 15 '
r3='36 2d 12 15 '
r8='36 2d 1c 15 '
read=launch+'23 9 f '+a+'9'
check('letters',a+'a '+a+'9',b'2A')
check('product','1d '+a+'a 28 15 2d 9',b'A^2+2AX+X^2')
check('nested','36 2d 12 a 1a '+r2+'15 9',b'1+@2)',picture=True)
check('decimal','19 1b 28 a 28 d 12 9',b'5X/6')
check('sum',r8+'a 36 2d 22 1c 15 9',b'5@2)',picture=True)
check('square','1d '+r2+'a '+r3+'15 2d 9',b'5+2@6)')
check('inverse','22 d 1d 22 a '+r2+'15 9',b'-1+@2)')
check('rational','36 2d 1a d 12 15 9',b'@6)/3')
check('ans',r8+'9 36 11 a '+r2+'9',b'3@2)')
check('fraction','28 d 1a a 28 d 12 9',b'5X/6')
check('surd-expand','1d 28 a '+r2+'15 2d 9',b'X^2+2X@2)+2',picture=True)
check('factor','2f 3 1a 28 2d b 1a 15 9',b'(X-@2))(X+@2))')
check('solve','2f 3 12 28 2d b 1a 15 9',b'X=@2),-@2)')
check('linear','2f 3 12 '+r2+'28 b 12 15 9',b'X=3@2)/2')
check('divide','2f 3 23 28 2d b 1a 25 28 b '+r2+'15 9',b'X+@2)R0')
check('substitute','2f 3 1b '+poly+'25 '+r2+'15 9',b'3')
check('replace','2f 3 1b '+a+'28 25 '+a+'25 '+r8+'15 9',b'2X@2)')
check('evaluate','2f 3 13 28 a '+r8+'15 9 2f 3 24 '+r2+'15 9',b'3@2)')
check('definition','2f 3 13 '+poly+'15 9 30 1e 1d '+r2+'15 9',b'3')
records=check('binding',poly+store+a+'a 22 9',b'X^2+2',picture=True)
assert records[-1][23:31]==bytes.fromhex('c1 00 05 58 f0 32 70 31')
check('relaunch',poly+store+launch+'23 9 '+home+'f '+a+'a 22 9',b'X^2+2')
check('two-letters',poly+store+r8+'2a 30 27 9 '+a+'a 30 27 2d 9',b'X^2+9')
check('rebind',poly+store+r8+store+a+'2d 9',b'8')
check('resize-function',poly+store+'2f 3 13 28 15 9 2f 3 13 '+poly+'15 9 '+a+'a 22 9',b'X^2+2')
check('assignment',r8+store+a+'2d 9',b'8')
check('native',r8+store+read,b'A2.828427125',native=True)
check('ans-store','1b 9 '+poly+'9 36 11 '+store+read,b'A1',native=True)
check('indexed',poly+'9 1a 9 36 11 1d 1a 15 '+store+a+'9',b'X^2+1')
check('overwrite',poly+store+'22 '+store+a+'a 22 9',b'A+12')
check('basic',poly+store+'1f 3 3 9 2f 9 14 '+store[:-2]+'36 37 1f 9 9 f '+a+'a 22 9',b'A+110')
records=check('pinned',poly+store+'1a 9 '+'9 '*100+a+'a 22 9',b'X^2+2')
assert records[-1][4]==99
print('Native symbolic assignments, exact radicals and algebra passed')
