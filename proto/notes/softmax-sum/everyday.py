"""everyday: would plain `ilk check` catch the 48 blind mutants (proto/notes/blind-six)?

    tools/ilk-remote --no-merge --fetch proto/notes/softmax-sum/ cake -- ilk-python proto/notes/softmax-sum/everyday.py [COL...]    (aarch64; never gold)

For each mutant: a copy of the packages in a scratch folder, where the mutated listing is the cell's only source (with the .s
beside it the listing gate would refuse the build, whatever the mutant does), then `ilk check PKG --col COL` as anyone would run it. Caught
means that cell's line says FAIL, or the check died. `real` is the unchanged listing and must pass; so must the other tiers.
The sweeps' memos are shared between the runs, so the reference is worked out once. Writes everyday.json beside this file."""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "ilk" / "bounded"))
import bounded  # noqa: E402
from bounded import ilk, mclist  # noqa: E402

CELLS = {"expneg": "common", "gelu": "common", "softmax": "common", "ln": "mayaz", "rope": "mayaz", "geglu": "mayaz"}
tmp = Path(tempfile.mkdtemp(prefix="everyday-"))
(tmp / "memo").mkdir()


def check(col, name, edits):
    root = tmp / f"{col}-{name}" / "proto"
    root.mkdir(parents=True)
    for f in (ROOT / "proto").iterdir():
        if f.name in ("common.ilk", "mayaz.ilk"):
            shutil.copytree(f, root / f.name, ignore=shutil.ignore_patterns("bin", "web"))
        elif f.name == "ledger.json":
            shutil.copy(f, root)
        elif f.name != "build":
            (root / f.name).symlink_to(f)
    (root / "build").mkdir()
    (root / "build" / "exh-memo").symlink_to(tmp / "memo")
    shutil.copytree(ROOT / "ilk", root.parent / "ilk", ignore=shutil.ignore_patterns("lean", "__pycache__"))   # a listing's header names it by its relative path
    pkg = root / f"{CELLS[col]}.ilk"
    listing = Path("impl") / "aarch64" / f"{col}.ilk.a64.htm"
    real = ROOT / "proto" / f"{CELLS[col]}.ilk" / listing
    lst = mclist.read_listing(bounded.mutate(real, edits), real)
    listing = pkg / listing
    listing.write_text(mclist.render_listing(real, lst.cell, lst.words, lst.kinds), encoding="utf-8")
    (listing.parent / f"{col}.s").unlink(missing_ok=True)
    try:
        r = subprocess.run([sys.executable, str(root.parent / "ilk" / "ilk.py"), "check", str(pkg), "--col", col], capture_output=True, text=True, timeout=900)
        said, rc = r.stdout + r.stderr, r.returncode
    except subprocess.TimeoutExpired as ex:
        said, rc = "no end in 900 s", -1
    shutil.rmtree(root.parent)
    mine = re.search(rf"^(\w+)\s+{CELLS[col]}:{col}/aarch64@.*\n((?:     .*\n)*)", said, re.M)
    others = re.findall(rf"^FAIL\s+{CELLS[col]}:{col}/(?!aarch64@)(\S+)", said, re.M)
    if mine and rc in (0, 1):
        verdict, why = ("caught" if mine[1] == "FAIL" else "slips"), (mine[2].strip().splitlines() or [""])[-1 if mine[1] != "FAIL" else 0].strip()
    else:
        verdict, why = "caught", f"the check ended with {rc}: " + (said.strip().splitlines() or [""])[-1]
    row = {"verdict": verdict, "report": why[:240] if verdict == "caught" else ""} | ({"other_tiers_failed": others} if others else {})
    print(f"{verdict:6s} {col}/{name}: {row['report']}{'  OTHER TIERS FAILED ' + str(others) if others else ''}", flush=True)
    return col, name, row


cols = sys.argv[1:] or list(CELLS)
jobs = []
for col in cols:
    blind = json.loads((ROOT / "proto" / f"{CELLS[col]}.ilk" / "laws" / f"{col}_blind.json").read_text(encoding="utf-8"))
    check(col, "real", [])                       # first and alone: it fills the memo
    jobs += [(col, k, v["edits"]) for k, v in blind.items()]
with ThreadPoolExecutor(int(os.environ.get("JOBS", "3"))) as ex:
    rows = list(ex.map(lambda j: check(*j), jobs))
f = HERE / "everyday.json"
out = json.loads(f.read_text()) if f.exists() else {}
for col in cols:
    out[col] = {n: r for c, n, r in rows if c == col}
f.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"plain `ilk check` catches {sum(r['verdict'] == 'caught' for _, _, r in rows)} of {len(rows)} blind mutants")
shutil.rmtree(tmp)
