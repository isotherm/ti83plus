"""Exercise the signed app with real keypad events on a cold TI-83 Plus."""
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from verify import decode, symbols

if not __debug__:
    sys.exit("exercise requires assertions")
sym = symbols(Path("build/Graph3.sym"))
rom = bytearray(Path(sys.argv[1]).read_bytes())
if sha256(rom).hexdigest() != "9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123":
    sys.exit("expected the TI-83 Plus OS 1.16 test ROM")
page = decode(Path("build/Graph3.8xk").read_bytes())
assert len(page) <= 16384 and rom[0x54000:0x58000] == b'\xff' * 16384
rom[0x54000:0x54000+len(page)] = page
screens = {}
FRAME = 8192 + 768 + 2048


class Frame:
    def __init__(self, data):
        self.ram = data[:8192]
        self.lcd = data[8192:8960]
        self.hits = int.from_bytes(data[8960:], "little")

    def read(self, address, n=1):
        i = (sym[address] if isinstance(address, str) else address) - 0x8000
        assert 0 <= i <= len(self.ram) - n
        return self.ram[i:i+n]

    def window(self):
        # All bounds in this fixture are small exact integers in TI real format.
        values = []
        for axis in "xyz":
            for bound in ("Min", "Max"):
                v = self.read("_" + axis + bound, 9)
                assert v[0] in (0, 128) and v[1] in (128, 129) and not any(v[3:])
                value = int(v[2:3].hex()) * (-1 if v[0] else 1)
                integer, remainder = divmod(value, 10 if v[1] == 128 else 1)
                assert remainder == 0
                values.append(integer)
        return tuple(values)


# TilEm scancodes in hex. A zero releases all keys and waits one second.
launch = "27 1 9 0"
start = {"install": launch, "editor": "9 35", "modes": "35"}
quit_mode = "36 37 0"


def session(name, steps):
    keys = []
    stops = {}
    for label, seq in {**start, **steps}.items():
        keys.extend(seq.split())
        stops[label] = len(keys) - 1
    data = subprocess.check_output(["build/runner", *keys], input=rom, timeout=120)
    assert len(data) == FRAME * len(keys)
    frames = [Frame(data[i:i+FRAME]) for i in range(0, len(data), FRAME)]
    result = {key: frames[i] for key, i in stops.items()}
    installed = result["install"]
    for address, hook in [(0x9b90, "HookW"), (0x9b94, "HookG"),
                          (0x9b98, "HookY"), (0x9bb0, "HookA")]:
        assert installed.read(address, 3) == sym[hook].to_bytes(2, "little") + b'\x15', hook
    assert b"GRAPHING MODE" in result["modes"].read(0x8508, 128)
    assert result["quit"].read("YEditHookState") == b'\0'
    assert result["quit"].read(0x8a24, 3) == installed.read(0x8a24, 3)
    def check(*labels, step=None):
        hits = 0
        begin = 0
        end = len(frames)
        if step:
            end = stops[step] + 1
            begin = 1 + max(i for i in stops.values() if i < stops[step])
        for frame in frames[begin:end]:
            hits |= frame.hits
        for label in labels:
            offset = sym[label] - 0x4000
            assert 0 <= offset < len(page), label
            # The OS skips the $83 marker when entering a registered hook.
            if label in vectors:
                assert page[offset] == 0x83
                offset += 1
            assert hits >> offset & 1, (name, label)
        print(name, "executed", ", ".join(labels))

    check("HookA", "HookY", "HookG")
    screens.update(result)
    return result, check


vectors = {"HookW", "HookG", "HookY", "HookA", "MenuHook", "ThreeD@KeyHook",
           "DEQ@ParserHook", "DEQ@KeyHook", "DEQ@MenuHook", "DEQ@RegraphHook", "CursorHook"}

standard, check = session("Standard", {
    "parabola": "22 28 2d 31 0 0", "stock trace": "32 3 0",
    "quit": quit_mode, "uninstall": launch, "stock editor": "9 35 35",
})
assert standard["parabola"].lcd != standard["stock trace"].lcd
assert standard["uninstall"].read(0x8a25, 2) == bytes(2)
assert b"GRAPHING MODE" not in standard["stock editor"].read(0x8508, 128)

de, check = session("Differential equations", {
    "derivative": "1a 0 f 1a 28 1 f 21", "DE window": "34 22",
    "DE format": "36 33", "Euler": "31 " + "0 "*8,
    "Euler trace": "32 0 3 0", "table": "36 31 0 0 0",
    "DE zoom menu": "33 0", "format again": "35 0 36 33",
    "RK + field settings": "1 1 1 1 1 3 9 1 3 9",
    "RK + field": "31 " + "0 "*10, "quit": quit_mode,
})
check("DEQ@Euler", step="Euler")
check("DEQ@Runge", "DEQ@SlopeField", step="RK + field")
check("HookW", "DEQ@KeyHook",
      "DEQ@ParserHook", "DEQ@MenuHook", "DEQ@RegraphHook", "CursorHook")
assert de["RK + field"].read("_Flags")[0] & 3 == 3
assert len({de[k].lcd for k in ("Euler", "Euler trace", "table", "RK + field")}) == 4

three, check = session("3D", {
    "surface": "12 f 28 a 20", "window": "34", "no axes": "31 0 0 0",
    "format": "36 33",
    "axes + labels": "1 1 3 9 1 3 9", "filled": "31 0 0",
    "rotate": "3 0", "wireframe": "31 0", "3D trace": "32 3",
    "zoom menu": "33", "pick point": "22 3", "zoom in": "9 0 0",
    "in bounds": "34", "zoom out": "33 1a 9 0 0", "out bounds": "34",
    "standard view": "33 12 0 0", "reset bounds": "34", "quit": quit_mode,
})
check("ThreeD@DrawPoly", "ThreeD@DrawGraph@LabelLoop", step="filled")
check("ThreeD@WireFrame", step="wireframe")
check("ThreeD@Graph@cxMain@FPMultDivZoomIn", step="zoom in")
check("HookW", "ModeHook", "MenuHook", "ThreeD@KeyHook")
assert three["no axes"].read("_Flags")[0] & 0x60 == 0x20
assert three["no axes"].lcd != three["filled"].lcd
assert three["filled"].read("_Flags")[0] & 0x60 == 0x40
assert len({three[k].lcd for k in ("filled", "rotate", "wireframe", "3D trace")}) == 4
assert three["in bounds"].window() == (-1, 9, -5, 5, -1, 9)
assert three["out bounds"].window() == (-6, 14, -10, 10, -6, 14)
assert three["reset bounds"].window() == (-10, 10) * 3

views, check = session("Axis views", {
    "default surface": "12 31 0 0 0 0", "X view": "30 2a 0",
    "Y view": "30 22 0", "Z view": "30 1a 0", "quit": quit_mode,
    "switch to DE": "35 35 1a 0", "leave DE": quit_mode,
    "restore 3D": "35 35 12 0 31 0 0 0 0 0",
})
assert views["switch to DE"].read("YEditHookState")[0] == sym["DiffEquState"]
assert views["leave DE"].read(0x8a24, 3) == views["install"].read(0x8a24, 3)
assert views["restore 3D"].read("YEditHookState")[0] == sym["ThreeDState"]
assert views["restore 3D"].lcd == views["Z view"].lcd
for axis in "XYZ":
    i = sym[f"ThreeD@Strings@View{axis}Axis"] - 0x4000
    assert views[axis + " view"].read("_RotXX", 18) == page[i:i+18], axis

plane, check = session("Plane", {
    "Z=5 axes off": "12 f 1b 31 0 0 0 0",
    "Z=5 axes on": "36 33 1 1 3 9 31 0 0 0", "quit": quit_mode,
})
assert plane["Z=5 axes off"].lcd != plane["Z=5 axes on"].lcd
assert plane["Z=5 axes on"].read("_Flags")[0] & 0x60 == 0

# Z=X^2+Y^2 over [-10,10]^2. Change only the Z window via WINDOW.
bowl, check = session("Paraboloid", {
    "Bowl Z=[-10,10]": "12 f 28 2d a 20 2d 31 0 0 0 0 0",
    "Bowl Z=[0,200]": "34 1 1 1 1 21 1 1a 21 21 31 0 0 0 0 0",
    "quit": quit_mode,
})
for label, expected in [("Bowl Z=[-10,10]", 9), ("Bowl Z=[0,200]", 121)]:
    # The third byte of each XYZ triple is $80 for an out-of-range point.
    heights = bowl[label].read("_XYZTable", 11 * 11 * 3)[2::3]
    assert sum(z != 0x80 for z in heights) == expected, label

# Nearest-neighbor copies of actual 96 x 64 LCD frames.
labels = ["install", "modes", "parabola", "stock trace",
          "derivative", "Euler", "Euler trace", "table",
          "RK + field settings", "RK + field", "surface", "axes + labels",
          "no axes", "filled", "rotate", "wireframe",
          "3D trace", "zoom menu", "pick point", "in bounds",
          "out bounds", "reset bounds", "default surface", "uninstall",
          "X view", "Y view", "Z view", "restore 3D",
          "Z=5 axes off", "Z=5 axes on", "Bowl Z=[-10,10]", "Bowl Z=[0,200]"]
sheet = Image.new("RGB", (4*208, len(labels)//4*160), "#f6f7f8")
draw = ImageDraw.Draw(sheet)
for i, label in enumerate(labels):
    x, y = i % 4 * 208 + 8, i // 4 * 160 + 4
    draw.text((x, y), label, fill="#182436")
    lcd = Image.frombytes("1", (96, 64), screens[label].lcd).point(lambda p: 255-p)
    sheet.paste(lcd.resize((192, 128), 0), (x, y+20))
sheet.save("build/screens.png")
print("Graph3 keypad and hook checks passed. Captured build/screens.png")
