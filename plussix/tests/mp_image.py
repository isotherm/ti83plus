"""Shared reset and installation steps for native 2.53MP sessions."""
import emu
from devices import PAGE

def setup(fixture,mp=True,package='PlusSixMP',old=False):
    rom=bytearray(fixture)
    init='29 0 29 f '+('' if old else mode(mp))
    hook=0
    if package:
        emu.load_package(package)
        hook=emu.sym['hook']+1
        end=len(rom)//PAGE-22
        pages=5 if package.split('/')[-1]=='PlusSixMP' else 6
        assert rom[(end-pages)*PAGE:end*PAGE]==b'\xff'*(pages*PAGE)
        rom[(end-pages)*PAGE:end*PAGE]=emu.rom[(22-pages)*PAGE:22*PAGE]
        init+='27 1 9 9 f '
    return rom,init,hook

def mode(mp):
    return '37 4 4 4 4 4 4 '+('2 ' if mp else '3 ')+'9 1 36 37 f '
