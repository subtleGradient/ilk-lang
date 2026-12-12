"""G35 case 5: independent step, larger static storage, denser output."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy

with redirect_stdout(StringIO()) as buf:
    runpy.run_path(str(Path(__file__).with_name("g35_build.py")))
src = buf.getvalue()
for before, after in [
    ("128*128", "160*160"),
    ("MAX*48", "MAX*80"),
    ("recipe=atoi(argv[2]);", "recipe=5; rate=atoi(argv[2]);"),
    ("n!=128", "n!=128 && n!=160"),
    ("recipe<0 || recipe>7", "(rate!=96 && rate!=192)"),
    ("rate=n==96 ? 64 : 96;", ""),
    ("step<=16*rate", "step<=10*rate"),
    ("rate/8", "rate/32"),
]:
    assert before in src
    src = src.replace(before, after)
print(src)
