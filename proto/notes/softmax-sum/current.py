"""current: does every record of this host in the ledger still count? Prints the labels' tally, anything below `sampled`, and drivers whose
end-to-end evidence isn't for the unit `ilk build` would publish now. Runs nothing; hashes the weights.

    tools/ilk-remote --no-merge cake -- env DLLM_WEIGHTS=... ilk-python proto/notes/softmax-sum/current.py      (tosh, gold the same)"""
import collections
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "ilk"))
import ilk  # noqa: E402

for name in ("common", "mayaz", "dllm"):
    prog = ilk.parse(ROOT / "proto" / f"{name}.ilk")
    out = subprocess.run([sys.executable, str(ROOT / "ilk/ilk.py"), "status", str(prog.path)], capture_output=True, text=True).stdout
    rows = [x.strip() for x in out.splitlines() if f"@{ilk.os_arch()}" in x]
    top = collections.Counter(r.split(None, 1)[1].split(" · ")[0] for r in rows)
    led = ilk.load_ledger(prog)
    bind = ilk.binding(prog, led)
    print(f"{name}@{ilk.os_arch()}: {dict(top)} · unbound {sorted({c.name for c in prog.columns} - set(bind))} · "
          f"drivers with stale evidence {ilk.stale_drivers(prog, led, bind, ilk.unit_hash(prog, ilk.effective(prog, bind)))}")
    print("".join(f"    {r}\n" for r in rows if r.split(None, 1)[1].startswith("built")), end="")
