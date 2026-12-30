"""Execute identical fixtures via selector and near CALL against an isolated ROM."""
import json
import subprocess
from pathlib import Path

DATA = {'4243','4246','4249','424C'}
CACHE = Path('.cache')
if __name__=='__main__':
    rows=json.loads(Path('evidence.json').read_text())
    entries=''.join(f"{k} {r['target']}\n" for k,r in rows.items() if k not in DATA)
    subprocess.run([CACHE/'trace',CACHE/'ti83plus.rom','--compare',CACHE/'compare.log'],
                   input=entries, text=True, check=True)
