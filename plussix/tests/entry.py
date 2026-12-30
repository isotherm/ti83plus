"""Enter real function tokens using the physical keypad, with no key rewriting."""
from emu import prepare,run,home,Path
prepare('PlusSix')
alg='2f 3 '
calc=alg+'3 '
integ=calc+'1a '
deriv=calc+'22 '
factor=alg+'1a '
def example(name,seq,want):
    s,e,_=run('entry-'+name,home+seq+' 0','history')
    t=s[-1].text.replace(b' ',b'').rstrip(b'\xe0')
    assert t.endswith(want),(name,t,want)
    assert s[-1].sp=='ffe5' and s[-1].active and s[-1].stacks[0]==s[-1].stacks[1]
    r=[bytes.fromhex(x[1]) for x in e if x[0]=='history']
    return s[7:],r[-1]
s,r=example('integral',integ+'28 2d 25 28 15 9',b'X^3/3+C')
assert s[3].text.startswith(b'\x08(\xe0') and s[8].text.startswith(b'\x08(X\x12,X)\xe0')
assert r[23:33]==bytes.fromhex('05 07 07 bb e3 58 0d 2b 58 11')
for i,name in [(8,'entry'),(-1,'integral')]:
    Path('build/call-'+name+'.pbm').write_bytes(b'P4\n96 64\n'+s[i].lcd)
example('nested',factor+alg+'22 28 2d b 14 15 15 9',b'(X+3)(X-3)')
example('expression',integ+'28 2d 25 28 25 21 25 12 15 a 1b 9',b'14')
example('siblings',deriv+'28 2d 25 28 15 a '+deriv+'28 25 28 15 9',b'2X+1')
example('elementary',deriv+'26 28 15 25 28 15 9',b'cos(X)')
example('missing',integ+'28 2d 25 28 9',b'Unevaluated')
example('empty',factor+'15 9',b'Unevaluated')
example('recall',integ+'28 2d 25 28 15 9 4 9 0',b'\x08(X\x12,X)')
example('entry',integ+'28 2d 25 28 15 9 36 9',b'\x08(X\x12,X)')
print('Function insertion, full history, nested calls and native ENTRY passed')
s,_=example('bounds',integ+'28 2d 25 28 25 21 25 12 15 9',b'9')
assert all(any(s[-1].lcd[i:i+96]) for i in range(0,384,96))
Path('build/call-bounds.pbm').write_bytes(b'P4\n96 64\n'+s[-1].lcd)
example('solve',alg+'12 28 2d b 14 36 2f 22 21 25 28 15 9',b'X=3,-3')
example('chain',deriv+'26 28 2d 15 25 28 15 9',b'2Xcos(X^2)')
example('cursor','22 a 28 2d 2 2 '+deriv+'3 3 25 28 15 9',b'2X+1')
example('overwrite','22 1a 12 2 2 1b 9',b'153153')
example('insert','22 1a 12 2 2 36 38 1b 9',b'15231523')
example('delete',factor+'28 2d 15 2 2 2 2 38 3 3 38 9',b'X^2')
wide=factor+alg+'22 1d 28 a 22 15 2d 15 15 '
s,_=example('wrap',wide+'9 0 4 9 0 9',b'(X+1)(X+1)')
line=b'factor(expand((X+1)\x12))'
for i in [13,18]:
    assert s[i].text.replace(b' ',b'').rstrip(b'\xe0').endswith(line)
print('Wrapped nested entry, recall, editing and chain rule passed')
example('partial-y',deriv+'28 2d 30 22 a 28 30 22 2d 25 30 22 15 9',b'X^2+2XY')
example('integral-y',integ+'28 30 22 d 1a 25 30 22 15 9',b'XY^2/4+C')
