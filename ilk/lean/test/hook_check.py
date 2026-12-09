#!/usr/bin/env python3
"""Type-check the bias law's machine-level statement against the A64 model (stdlib; needs Lean: a dev host).

    python3 ilk/lean/test/hook_check.py

It assembles one Lean file the way `ilk prove` does (prove.py: the prelude, the law file in its namespace, then
prove.cell_hook's cell words) and appends test/MayazBiasAarch64.hook.lean, which states the law for a run of the
cell with the model's names. Lean must accept the file. No proof is involved.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent))
import prove  # noqa: E402

PKG, COL, TIER = HERE.parent.parent.parent / "proto" / "mayaz.ilk", "bias", "aarch64"


def main() -> int:
    lake = prove.find_tool("lake")
    cell = prove.cell_hook(PKG, COL, TIER)
    if not lake or not cell:
        print("hook_check: " + ("no generated cell term (run ilk/a64cell.py)" if lake else "Lean not found"), file=sys.stderr)
        return 2
    ns = f"{prove.ident(PKG.name.removesuffix('.ilk'))}.{prove.ident(COL)}"
    law = (PKG / "laws" / f"{COL}{prove.EXT}").read_text()
    text = "\n".join([prove.PRELUDE.rstrip("\n"), f"namespace {ns}", law, f"end {ns}", cell,
                      (HERE / "MayazBiasAarch64.hook.lean").read_text()])
    gen = prove.LEAN_DIR / ".lake" / "hook_check.lean"
    gen.parent.mkdir(exist_ok=True)
    gen.write_text(text)
    r = subprocess.run([lake, "env", "lean", gen], cwd=prove.LEAN_DIR, capture_output=True, text=True)
    if r.returncode:
        print(r.stdout + r.stderr)
        print("FAIL the bias law's machine-level statement does not type-check against the model")
        return 1
    print("PASS type-check only (law label: draft): the bias law's shapes (pre, footprint, functional, returns) "
          "instantiate from a run of the model. Nothing is proved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
