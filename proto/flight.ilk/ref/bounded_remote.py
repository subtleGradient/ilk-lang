#!/usr/bin/env python3
"""bounded_remote: ilk/bounded/bounded.py's steps for flight's cells, with the build on one AArch64 Linux host and the
bounded run on another. Built on gold (it has a C compiler; run this through tools/gold-slot, each build is one
compile), run on renegade (AArch64 Linux, idle, no compiler), because cake (macOS) was offline.

    tools/gold-slot <venv python> proto/flight.ilk/ref/bounded_remote.py COL [--host renegade.local]

Steps, as bounded.py's run():
  1. build the committed listing's words with laws/COL_bounded.c, twice: a static executable (it runs on the other
     host, whose C library is older) and a shared library for the port check;
  2. port check, here: the harness's ilk_COL__ref under ilk's own checker against spec.ilk's \\law, on the \\ev rand lines;
  3. each mutant (laws/COL_bounded.py's MUTANTS, empty until the blind ones are asked for): \\ev rand here, the bounded
     executable there; a crash or a hang counts as caught;
  4. the bounded run there;
  5. laws/COL_bounded.result.json, with the host that ran it, and the `ilk bounded` command that records it. Gold and
     renegade are both platform linux-aarch64 (ilk's os_arch), so the record is that platform's; the JSON says which
     machine ran the cases.
"""
from __future__ import annotations

import importlib.util
import json
import shlex
import subprocess
import sys
import tempfile
import time
from pathlib import Path

PKG = Path(__file__).resolve().parents[1]
ROOT = PKG.parents[1]
sys.path[:0] = [str(ROOT / "ilk" / "bounded"), str(ROOT / "ilk"), str(ROOT / "ilk" / "mc")]
import bounded  # noqa: E402
import ilk  # noqa: E402
import mcgate  # noqa: E402
import mclist  # noqa: E402

TIER = "aarch64"


def build(prog, col, text, listing, out: Path):
    out.mkdir()
    lst = mclist.read_listing(text, listing)
    tmp = out / listing.name
    tmp.write_text(mclist.render_listing(tmp, lst.cell, lst.words, lst.kinds), encoding="utf-8")
    cell = out / "cell.s"
    cell.write_text(".text\n" + mcgate.listing_source(tmp, col, TIER))
    dirs = ilk.tier_dirs(prog, ilk.cpu_chain(prog))
    inc = [f"-I{ROOT / 'ilk' / 'bounded'}"] + [f"-Wa,-I{d}" for d in dirs]
    src = [str(PKG / "laws" / f"{col}_bounded.c"), str(cell)]
    exe, lib = out / "bounded", out / f"cell{ilk.SO}"
    for extra, to in ((["-static"], exe), (["-shared", "-fPIC"], lib)):
        r = subprocess.run(["cc", "-O2", "-Wall", *extra, *inc, "-o", str(to), *src, "-lm"], capture_output=True, text=True)
        if r.returncode:
            sys.exit(f"build failed:\n{r.stderr}")
    return exe, lib


def remote(host, exe: Path, timeout):
    """Copy exe to host and run it; (rc, stdout, stderr, wall seconds). A hang past timeout is rc 124."""
    name = f"/tmp/flight-bounded-{exe.parent.name}-{int(time.time() * 1000) % 10**9}"
    subprocess.run(["scp", "-q", str(exe), f"{host}:{name}"], check=True)
    t0 = time.time()
    r = subprocess.run(["ssh", host, f"timeout {timeout} {name}; rc=$?; rm -f {name}; exit $rc"],
                       capture_output=True, text=True, errors="backslashreplace")  # malformed digits from number M3/M4
    if r.returncode == 255:
        raise RuntimeError(f"ssh failed: {r.stderr}")
    return r.returncode, r.stdout, r.stderr, time.time() - t0


def main(argv):
    col = argv[1]
    host = argv[argv.index("--host") + 1] if "--host" in argv else "renegade.local"
    spec = importlib.util.spec_from_file_location(f"{col}_bounded", PKG / "laws" / f"{col}_bounded.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    prog = ilk.parse(PKG)
    listing = PKG / "impl" / TIER / f"{col}.ilk.a64.htm"
    chash = ilk.cell_hash(prog, bounded.column(prog, col), TIER)
    table = {}
    with tempfile.TemporaryDirectory(prefix=f"{col}-bounded-") as tmp:
        tmp = Path(tmp)
        exe, lib = build(prog, col, listing.read_text(encoding="utf-8"), listing, tmp / "real")
        ported, fails = bounded.rand(PKG, col, lib, "ref", getattr(mod, "PORT", ()))
        if fails or not ported:
            print(f"the harness's C law differs from \\law: {fails[:1]}")
            return 1
        print(f"port check: ilk_{col}__ref == \\law on {ported} cases", flush=True)
        for name, m in mod.MUTANTS.items():
            mexe, mlib = build(prog, col, bounded.mutate(listing, m["edits"]), listing, tmp / name)
            rr = bounded.verdict([sys.executable, bounded.__file__, "rand", PKG, col, mlib], 300)
            rc, out, err, secs = remote(host, mexe, mod.TIMEOUT)
            said = ((err.strip().splitlines() or out.strip().splitlines() or [""])[-1])[:240]
            rb = {"verdict": "caught" if rc else "slips", "report": ("no return in time: " if rc == 124 else "") + said if rc else "",
                  "seconds": round(secs, 1)}
            table[name] = {"why": m["why"], "edits": [" -> ".join(e).replace("\n", " ⏎ ") for e in m["edits"]],
                           "rand": rr, "bounded": rb, "predicted": list(m["expect"]) if m.get("expect") else None}
            print(f"mutant {name}: \\ev rand {rr['verdict']} ({rr['report'] or 'all equal'}); bounded {rb['verdict']} "
                  f"({rb['report'] or 'all equal'})", flush=True)
        rc, out, err, wall = remote(host, exe, mod.TIMEOUT)
        print((out + err).strip())
        if rc:
            return 1
    f = dict(kv.split("=") for kv in out.split()[1:])
    tool = ilk.toolchain()
    res = {"kind": "bounded", "cell": f"{prog.name}:{col}/{TIER}", "platform": ilk.os_arch(), "cell_hash": chash,
           "domain": mod.DOMAIN, "cases": int(f["cases"]), "parts": {k: v for k, v in f.items() if k not in ("cases",)},
           "seconds": round(wall, 1), "port_check_cases": ported, "mutants": table,
           "built_on": subprocess.run(["uname", "-nmr"], capture_output=True, text=True).stdout.strip(),
           "ran_on": subprocess.run(["ssh", host, "uname -nmr; grep -m1 'CPU part' /proc/cpuinfo"], capture_output=True,
                                    text=True).stdout.strip().replace("\n", "; "),
           "build": "cc -O2 -static (the harness and the listing's words), copied over", "toolchain": tool}
    out_p = PKG / "laws" / f"{col}_bounded.result.json"
    out_p.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    rel = out_p.relative_to(ROOT)
    print(f"cell {chash} on {res['platform']} (ran on {host}). Record it:\nilk bounded {PKG.relative_to(ROOT)} --col {col} "
          f"--tier {TIER} --domain {shlex.quote(mod.DOMAIN)} --count {res['cases']} --artifact {rel}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
