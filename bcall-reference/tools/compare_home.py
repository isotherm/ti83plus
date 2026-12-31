"""Optional MAME cross-check of the disconnected TilEm home-screen test."""
from pathlib import Path
from hashlib import sha256
import json
import os
import subprocess
import tempfile

if not __debug__:
    raise SystemExit('Run without -O')
base = Path('.cache/mame-test').resolve()
share = base/'usr/share/games/mame'
script = Path('tools/mame-home.lua').resolve()
rom = Path('.cache/ti83plus.rom').read_bytes()
assert sha256(rom).hexdigest() == '9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'
home = json.loads(Path('outcomes.json').read_text())['50CB']['home']
for trial in range(3):
    with tempfile.TemporaryDirectory(dir=base) as directory:
        work = Path(directory)
        slot = work/'roms/ti83p/ti83pv116.bin'
        slot.parent.mkdir(parents=True)
        slot.write_bytes(rom)
        env = dict(os.environ, HOME=directory, SDL_VIDEODRIVER='dummy',
                   SDL_AUDIODRIVER='dummy', LD_LIBRARY_PATH=str(base/'usr/lib/x86_64-linux-gnu'))
        command = [base/'usr/games/mame', '-pluginspath', share/'plugins', '-hashpath', share/'hash',
                   '-noreadconfig',  '-rompath', 'roms', '-video', 'none', '-sound', 'none',
                   '-nothrottle', '-skip_gameinfo', '-window', '-nomouse', '-nojoystick',
                   'ti83p', '-bios', 'v116', '-seconds_to_run', '18', '-autoboot_delay', '0',
                   '-autoboot_script', script, '-nvram_directory', 'nv']
        result = subprocess.run(command, cwd=work, env=env, text=True, timeout=30,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        log = result.stdout
        print('MAME trial', trial+1, 'exit', result.returncode)
        if result.returncode:
            print(log)
            result.check_returncode()
        assert 'WRONG CHECKSUMS' in log and '4ff6ad6bdea55fb424e3a812526137465c562e75' in log
        assert 'SAMPLE end 02A4 |2+3                            5|' in log
        assert 'CALL before PC=02A4 SP='+home['sp'] in log
        assert 'err='+home['intermediate'] in log
        assert f"CALL 10 PC={home['pc']} SP={home['sp']} AF={home['af']} err={home['errNo']}" in log
        assert (work/'nv/ti83p/flash').read_bytes() == rom
        print(log.split('CALL 10 ')[1].splitlines()[0], 'Flash unchanged')
