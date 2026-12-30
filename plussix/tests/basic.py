"""Enter and run TI-BASIC through PRGM, with no injected program bytes."""
from emu import prepare,run,home,third
prepare('PlusSix')
real='2f 2 2 1a '
quote='30 a '
def program(name,body,want):
    s=run('program-'+name,home+'1f 3 3 9 2f 9 '+body+' 36 37 1f 9 9 0 f '+third)[0]
    result=s[-6]
    assert result.text.replace(b' ',b'').rstrip(b'\xe0')==b'prgmA'+want,result.text
    assert result.stacks[0]==result.stacks[1] and result.sp=='ffe5'
    assert s[-1].text[78:112:16]==b'1-3'
def call(key,args):
    return real+'13 '+key+' 25 '+quote+args+' '+quote+'15 '
program('native',real+'24 15',b'7')
program('symbolic',call('22','28 2d 25 28'),b'2X')
program('number',call('1a','28 2d 25 28 25 21 25 12')+'a 1b',b'14')
program('store',call('1a','28 2d 25 28 25 21 25 12')+'2a 28 9 28 2d',b'81')
program('unsupported',call('22','28 e 14 25 28'),b'?')
program('defint',call('12','28 2d 25 21 25 12'),b'9')
program('limit',call('23','26 28 15 d 28 25 28 25 21'),b'1')
program('series',call('1b','26 28 15 25 28 25 12'),b'X-X^3/6')
program('partial',call('13','28 2d 30 22 25 30 22'),b'X^2')
program('repeat',call('22','28 2d 25 28')+'9 '+call('1a','28 25 28 25 21 25 1a'),b'2')
# A returned temporary string may immediately become the next operand.
program('nested',real+'13 22 25 '+call('22','28 e 12 25 28')+'15',b'6X')
program('fps','1a c '+call('22','28 25 28')+'a 12',b'5')
