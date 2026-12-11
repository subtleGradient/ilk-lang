"""Record each tick cell's `bounded` result (laws/<col>_bounded.result.json) in the ledger: the `ilk bounded` command each
<col>_bounded.py prints, run for all three. Run on the platform the results came from (cake), after `ilk check`.
    tools/ilk-remote cake -- ilk-python proto/tick.ilk/laws/record_bounded.py"""
import json
import subprocess
import sys
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
ILK = PKG.parent.parent / "ilk" / "ilk.py"
rc = 0
for col in ("parse", "render", "slots"):
    f = PKG / "laws" / f"{col}_bounded.result.json"
    r = json.loads(f.read_text())
    rc |= subprocess.run([sys.executable, str(ILK), "bounded", str(PKG), "--col", col, "--tier", "aarch64", "--domain", r["domain"],
                          "--count", str(r["cases"]), "--artifact", str(f.relative_to(PKG.parent.parent))]).returncode
sys.exit(rc)
