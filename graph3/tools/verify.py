"""Check the signed Graph3 application against the original 2.0 body."""
import hashlib
from pathlib import Path
import sys

# Decoded Graph3.8xk (SHA-256 291c245cfbe606d2c424e9efd612cbb0c5a5ec1852b96940be81e896882bedac)
# through the application length field, excluding the trailing signature.
BODY_SHA256 = "fc8b90235f4df18bf49acdc35675a8a4e433bc155f5de2dfdf1e2740a6ba53cd"


def unpack(package):
    if package[:8] != b"**TIFL**" or len(package) != 78 + int.from_bytes(package[74:78], "little"):
        raise ValueError("invalid TI Flash container")
    lines = package[78:].splitlines()
    if lines[0] != b":020000020000FC" or lines[-1] != b":00000001FF":
        raise ValueError("expected a single Flash page")
    image = bytearray()
    for line in lines[1:-1]:
        record = bytes.fromhex(line[1:].decode("ascii"))
        if (not line.startswith(b":") or len(record) != 5 + record[0]
                or sum(record) % 256 or record[3] != 0
                or int.from_bytes(record[1:3], "big") != 0x4000 + len(image)):
            raise ValueError("invalid or noncontiguous Intel HEX data")
        image.extend(record[4:-1])
    return image[:6 + int.from_bytes(image[2:6], "big")]


raw = Path(sys.argv[1]).read_bytes()
body = unpack(Path(sys.argv[2]).read_bytes())
# RabbitSign fills in the four-byte application length.
if raw[2:6] != bytes(4) or raw[:2] + body[2:6] + raw[6:] != body:
    sys.exit("signed application differs from the assembler output")
if hashlib.sha256(body).hexdigest() != BODY_SHA256:
    sys.exit("application differs from Graph3 2.0")
print(f"Graph3 2.0 matches all {len(body):,} bytes including the Flash header")
