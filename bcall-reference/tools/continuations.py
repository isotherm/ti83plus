"""Check nested native error handlers and the low-battery shutdown paths."""
import hashlib,json,subprocess
from pathlib import Path
if not __debug__:raise SystemExit('Run without -O')
cache=Path('.cache')
rom=cache/'ti83plus.rom'
assert hashlib.sha256(rom.read_bytes()).hexdigest()=='9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
def run(mode,arg):
    return subprocess.check_output([cache/'trace',rom,mode,arg],timeout=60,text=True).splitlines()
out={}
for i,key in enumerate(('removed','caught')):
    result,=run('--errorframes',str(i))
    assert result==key+' A234 FF00 A012 B006'
    out[key]=dict(zip(('handler','sp','fps','ops'),result.split()[1:],strict=True))
for key in ('09','0F','00'):
    lcd,result=run('--battery',key)
    digest=hashlib.sha256(bytes.fromhex(lcd)).hexdigest()
    assert digest=='99b9f776b841a0cbf83240577632608ee9e1a61ac21603e780a55a730f6bb12a'
    assert result==key+(' 100' if key=='00' else ' 1')+' 0AA8 FFC5'
    out[key]=dict(lcd_sha256=digest,scans=int(result.split()[1]),halt_pc='00:0AA8',sp='FFC5')
lcd,finish=subprocess.check_output([cache/'trace',rom,'--receive-error'],timeout=30,text=True).splitlines()
digest=hashlib.sha256(bytes.fromhex(lcd)).hexdigest()
assert digest=='451eaa1b2d79d74ae9896f97498f6fc1c30323e8a13e68dfab582b6f4b408d60'
assert finish=='09 1 0AA8 FFC5'
out['8072']=dict(lcd_sha256=digest,key='09',halt_pc='00:0AA8',sp='FFC5')
result=subprocess.check_output([cache/'trace',rom,'--link-error'],timeout=30,text=True).strip()
assert result=='23 23 FF00'
out['50CB']=dict(a='23',errNo='23',sp='FF00')
Path('continuations.json').write_text(json.dumps(out,indent=2)+'\n')
print('Both nested error paths, two shutdown keys and timeout, plus two disconnected link paths checked')
