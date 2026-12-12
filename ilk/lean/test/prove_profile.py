#!/usr/bin/env python3
"""Where a proof's Lean time goes, and its errors without the warnings (stdlib). A development aid, not evidence:
it runs Lean on the file `ilk prove` would generate, with the profiler on, outside the subset gate and the ledger.

    tools/ilk-remote tosh -- python3 ilk/lean/test/prove_profile.py PKG COL [--only NAME[,NAME2]] [--tier aarch64]

Prints each error with the theorem it is in, then the declarations that took longest. --only keeps the proof file's
text up to the named theorems' ends and drops every other theorem that comes after the first named one, for a quick
look at one block (the theorems before it stay, as the lemmas it uses)."""
from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ILK = HERE.parent.parent
sys.path[:0] = [str(ILK), str(HERE)]
import bias_mutants  # noqa: E402  (theorem_at)
import prove  # noqa: E402


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "") for a in argv if a.startswith("--"))
    pkg, col, tier = Path(args[0]), args[1], opts.get("tier", "aarch64")
    proof = pkg / "impl" / tier / f"{col}{prove.EXT}"
    text = proof.read_text()
    if opts.get("only"):
        keep = set(opts["only"].split(","))
        parts = re.split(r"(?m)^(?=(?:theorem|def|abbrev) )", text)
        seen, out = False, []
        for p in parts:
            m = re.match(r"(?:theorem|def|abbrev)\s+([\w']+)", p)
            name = m.group(1) if m else None
            seen = seen or name in keep
            if not seen or name in keep or (m and not p.startswith("theorem")):
                out.append(p)
        text = "".join(out)
    with tempfile.TemporaryDirectory(prefix="prove-profile-") as tmp:
        pfile = Path(tmp) / proof.name
        pfile.write_text(text)
        gen_text, segs, laws = prove.generate(pkg, col, tier, pfile)
        if opts.get("only"):
            gen_text = gen_text[:gen_text.index("example :")] if "example :" in gen_text else gen_text
        gen_text = gen_text.replace(prove.PRELUDE, prove.PRELUDE + "set_option profiler true\nset_option profiler.threshold 1000\n", 1)
        gen = Path(tmp) / "gen.lean"
        gen.write_text(gen_text)
        lake = prove.find_tool("lake")
        b = subprocess.run([lake, "build"], cwd=prove.LEAN_DIR, capture_output=True, text=True)
        if b.returncode:
            print((b.stdout + b.stderr)[-6000:])
            return 2
        t0 = time.time()
        r = subprocess.run([lake, "env", "lean", gen], cwd=prove.LEAN_DIR, capture_output=True, text=True)
        out = r.stdout + r.stderr
        print(f"lean rc={r.returncode} in {time.time() - t0:.1f}s")

        def src(n):
            n -= 2                                   # the two set_option lines
            for start, s, first in reversed(segs):
                if n >= start:
                    name = getattr(s, "name", str(s))
                    ln = n - start + first
                    return name, ln, (bias_mutants.theorem_at(text, ln) if name == pfile.name else None)
            return "?", n, None
        blocks = re.split(rf"(?m)^(?={re.escape(str(gen))}:\d+:\d+: )", out)
        for blk in blocks:
            m = re.match(rf"{re.escape(str(gen))}:(\d+):(\d+): (\w+)", blk)
            if not m:
                continue
            name, ln, thm = src(int(m.group(1)))
            if m.group(3) == "error":
                print(f"ERROR {name}:{ln}:{m.group(2)} in `{thm}`\n" + "\n".join(blk.split("\n")[:int(opts.get('lines', 40))]))
            elif "took" in blk.split("\n")[0] or "cumulative profiling" in blk:
                pass
        times = []
        for blk in blocks:
            m = re.match(rf"{re.escape(str(gen))}:(\d+):(\d+): info: (.*)", blk)
            if m:
                name, ln, thm = src(int(m.group(1)))
                for line in blk.split("\n"):
                    t = re.search(r"([\w .]+?) took ([\d.]+)(ms|s)", line)
                    if t:
                        times.append((float(t.group(2)) * (1 if t.group(3) == "s" else 0.001), thm or f"{name}:{ln}", t.group(1).strip()))
        for sec, thm, what in sorted(times, reverse=True)[:int(opts.get("top", 25))]:
            print(f"{sec:8.1f}s  {thm}: {what}")
    return 0 if r.returncode == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
