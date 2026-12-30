"""Extract only the identified TI debugger assets, without running the installer."""
import hashlib
from pathlib import Path
import sys
import zlib

cache = Path('.cache')
cache.mkdir(exist_ok=True)
src = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(src).hexdigest() != '1138e12a61af64491a33413cb094ed30b893d6b90707c882365fc77421b7817f':
    sys.exit('Different installer build. Do not reuse these offsets.')
for start, name, digest in [
    (855377, 'ti83plus.inc', 'df9447565a88d5166eeee0a1ad74e6b7630e03503350a89f878783fbc7747414'),
    (2162049, 'sdk.pdf', '342f3a29cc4e91556769b98dda3e5f1d68da9be3dadfcc573b0a160662aac6b2'),
    (3695666, 'ti83plus.rom', '9ea2b4ea59af356007bb1eded2784112d85132b6f55b00c9db77d0f5542a3123'),
]:
    data = zlib.decompress(src[start:], -15)
    if name.endswith('.rom'):
        data = data[:512 * 1024]  # skip the simulator's trailing state
    if hashlib.sha256(data).hexdigest() != digest:
        sys.exit('Unexpected contents for ' + name)
    (cache / name).write_bytes(data)
