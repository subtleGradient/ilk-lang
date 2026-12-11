"""Encodings each AArch64 cell needs beyond the admitted ones (ilk/lean/test/encodings.txt = [isa] in subset.toml).

    python3 proto/notes/lawdd-retro-1/count.py            the committed listings (stdlib, any host)
    python3 proto/notes/lawdd-retro-1/count.py DRAFTS.o   ... and each symbol of an assembled object (needs objdump)"""
import collections
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ilk" / "mc"))
import mclist  # noqa: E402

ADMITTED = [(a, int(m, 16), int(v, 16)) for a, m, v in
            (ln.split() for ln in (ROOT / "ilk/lean/test/encodings.txt").read_text().splitlines() if ln.strip())]


def show(name, words):
    isa, used, new, data = mclist.isa(), set(), collections.Counter(), 0
    for w in words:
        d = isa.decode(w)
        if d is None:
            data += 1          # a constant table, not an instruction
            continue
        hit = next((a for a, m, v in ADMITTED if w & m == v), None)
        used.add(hit) if hit else new.update([d[0].name + (f".{d[1]}" if d[1] else "")])
    print(f"{name:16s} {len(words) - data:4d} instructions  {len(used):3d} admitted encodings used  "
          f"{len(new):3d} not admitted ({sum(new.values())} instructions) {' '.join(sorted(new))}")


for f in sorted(ROOT.glob("proto/*.ilk/impl/aarch64/*.a64.htm")):
    show(f.name.split(".")[0], mclist.read_file(f).words)
if len(sys.argv) > 1:
    cells, cur = collections.defaultdict(list), None
    for ln in subprocess.run(["objdump", "-d", sys.argv[1]], capture_output=True, text=True, check=True).stdout.splitlines():
        if ln.endswith(">:"):
            cur = ln.split("<")[1][:-2]
        elif cur and "\t" in ln:
            cells[cur].append(int(ln.split("\t")[1], 16))
    for name, words in cells.items():
        show(name + " (draft)", words)
