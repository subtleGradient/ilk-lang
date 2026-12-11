#!/usr/bin/env python3
"""migrate_checks: give ledger records written before check versions (2026-12-11) their new hash and their `checks`, when,
and only when, they were valid under the tool that wrote them.

    python3 ilk/migrate_checks.py [LEDGER] [--dry-run]        # default proto/ledger.json; run it after `ilk merge` brings old records

A record qualifies when the OLD tool (ilk/ at commit OLD, taken from git) computes exactly the hash it holds, from the files
here, for the record's own platform, toolchain and driver (all three are in the ledger, so any host can do it). Then it gets
today's cell hash and the versions in RAN. A driver's unit is moved the same way, if the weights are here. Every other
record is left exactly as it is: it names no checks, so it earns nothing (ilk.py, "Checks"). Safe to run again.

RAN is written down, not computed. It says: the checks at these versions are the ones OLD's `ilk check` ran (the code was
moved into check_ functions, not changed; evidence in .tasks/task-ilk-checker-hash-scope.md). After any later change to a check,
a record migrated here names the older version and rightly reads as changed since its run."""
from __future__ import annotations

import hashlib
import io
import itertools
import json
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path
from unittest import mock

OLD = "1cb3c84"
RAN = {"rand": "7a959c80d818", "empty": "dee987be900d", "exh": "0af68d5a9ebe", "golden": "cdc78ca6b42c", "pairs": "9f4abb1f7315", "bounded": "1e3e907887be"}

HERE = Path(__file__).resolve().parent
REPO = HERE.parent


def hashes(tool: Path, root: Path, ask: list) -> list:
    """In a child process: what `tool` computes for each question. A question is {col, tier, pkg, platform, pin, driver} for
    a cell hash, plus, for a unit, {chain, drivers: {tier: identity}} and optionally the {bind, devs} to use. A unit's
    answer is every [hash, bind, devs] it could be: the device tiers in use and the binding aren't in the record."""
    r = subprocess.run([sys.executable, "-B", __file__, "--child", str(tool), str(root)], input=json.dumps(ask), capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"migrate_checks: {tool}: {r.stderr[-2000:]}")
    return json.loads(r.stdout.splitlines()[-1])


def child(tool, root):
    sys.path.insert(0, tool)
    import ilk
    out = []
    for q in json.loads(sys.stdin.read()):
        osname, arch = q["platform"].split("-", 1)
        keep = {k: v for k, v in ilk._ONCE.items() if k in ("tool",) or k[0] in ("code", "hooks", "law", "checker", "weights") or k == "checker"}
        ilk._ONCE.clear()
        ilk._ONCE.update(keep, tools=q["pin"])
        ilk._ONCE.update({("device", t): d for t, d in q.get("drivers", {q["tier"]: q["driver"]}).items() if d})
        with mock.patch.object(ilk, "DARWIN", osname == "darwin"), mock.patch.object(ilk, "LDFLAGS", [] if osname == "darwin" else ["-Wl,-Bsymbolic"]), \
                mock.patch.object(ilk.platform, "machine", lambda: arch):
            prog = ilk.parse(Path(root) / f"{q['pkg']}.ilk")
            c = next((c for c in prog.columns if c.name == q["col"]), None)
            if c is None or c.impl(q["tier"]) is None:
                out.append(None)
            elif "chain" not in q:
                out.append(ilk.cell_hash(prog, c, q["tier"]))
            else:
                out.append(units(ilk, prog, q))
    print(json.dumps(out))


def units(ilk, prog, q):
    got = []
    have = [t for t in prog.tiers if t in q["drivers"]]
    sets = [q["devs"]] if "devs" in q else [list(s) for n in range(len(have), -1, -1) for s in itertools.combinations(have, n)]
    for devs in sets:
        with mock.patch.object(ilk, "cpu_chain", lambda p: q["chain"]), mock.patch.object(ilk, "device_tiers", lambda p: devs):
            best = {c.name: ilk.candidates(prog, c) for c in prog.columns}
            binds = [q["bind"]] if "bind" in q else [{n: t[0] for n, t in best.items() if t}] + \
                [{n: ([x for x in t if f"{n}/{x}" not in q["held"]] or t)[0] for n, t in best.items() if t}]
            for bind in binds:
                try:
                    got.append([ilk.unit_hash(prog, bind), bind, devs])
                except SystemExit:                         # no weights here
                    pass
    return got


def main(argv) -> int:
    if argv[1:2] == ["--child"]:
        child(*argv[2:4])
        return 0
    args = [a for a in argv[1:] if not a.startswith("-")]
    path = Path(args[0] if args else REPO / "proto" / "ledger.json").resolve()
    led, root = json.loads(path.read_text()), REPO / "proto"
    sys.path.insert(0, str(HERE))
    import ilk
    with tempfile.TemporaryDirectory() as tmp:
        tar = subprocess.run(["git", "-C", str(REPO), "archive", OLD, "ilk", "proto"], capture_output=True, check=True).stdout
        with tarfile.open(fileobj=io.BytesIO(tar)) as t:
            t.extractall(tmp, filter="data")
        old = Path(tmp) / "ilk"
        ask, keys = [], []
        for k, r in led["cells"].items():
            stem, plat = k.rsplit("@", 1)
            if plat in ("proof", "ratify") or "checks" in r or r.get("status") != "pass":
                continue
            pkg, (col, tier) = stem.split(":")[0], stem.split(":")[1].split("/")
            keys.append(k)
            ask.append({"pkg": pkg, "col": col, "tier": tier, "platform": plat, "pin": led["toolchains"].get(r.get("toolchain"), {}), "driver": r.get("driver")})
        was, now = hashes(old, root, ask), hashes(HERE, root, ask)
        moved, left = {}, {}
        for k, q, o, n in zip(keys, ask, was, now):
            scope = f"{q['pkg']}@{q['platform']}"
            if o is None or o != led["cells"][k]["hash"]:
                left[scope] = left.get(scope, 0) + 1
                continue
            moved.setdefault(scope, []).append((k, q, o, n))
        progs = {}
        unit_note = {}
        for scope, rows in moved.items():
            pkg, plat = scope.split("@")
            prog = progs.setdefault(pkg, ilk.parse(root / f"{pkg}.ilk"))
            drivers = {q["tier"]: q["driver"] for _, q, _, _ in rows if q["driver"]}
            held = [f"{q['col']}/{q['tier']}" for k, q, _, _ in rows if any(
                r.get("speed", {}).get("verdict") == "slower" for j, r in led["cells"].items() if j.startswith(k.rsplit("@", 1)[0] + "@"))]
            for k, q, o, n in rows:
                r = led["cells"][k]
                c = prog.col(q["col"])
                unknown = set(ilk.checks_of(c)) - set(RAN)          # a check OLD didn't have: the record doesn't name it
                r = {"status": r.pop("status"), "hash": n, "checks": {x: RAN[x] for x in ilk.checks_of(c) if x not in unknown}, **r, "hash": n}
                if r.get("bounded", {}).get("hash") == o:
                    h = hashlib.sha256()
                    laws = Path(tmp) / Path(c.home).resolve().relative_to(REPO) / "laws"       # the harness as OLD had it
                    for f in sorted(laws.glob(f"{c.name}_bounded.*")):
                        if not f.name.endswith(".result.json"):
                            h.update(f.name.encode() + b"\0" + f.read_bytes() + b"\0")
                    b = r["bounded"]
                    r["bounded"] = {"status": b.pop("status"), "hash": n, "check": {"version": RAN["bounded"], "harness": h.hexdigest()[:16]},
                                    **b, "hash": n}
                    print(f"  bounded {k}: moved")
                for p, u in list(r.get("units", {}).items()):
                    chain = [t for t in p.removeprefix(plat).split("-") if t] + ["c99"]
                    uq = {**q, "chain": chain, "drivers": drivers, "held": held}
                    hit = next((g for g in hashes(old, root, [uq])[0] or [] if g[0] == u), None)
                    if hit:
                        r["units"][p] = hashes(HERE, root, [{**uq, "bind": hit[1], "devs": hit[2]}])[0][0][0]
                    unit_note.setdefault(scope, []).append(bool(hit))
                led["cells"][k] = r
    for scope in sorted({*moved, *left}):
        u = unit_note.get(scope)
        print(f"{scope:24s} moved {len(moved.get(scope, [])):3d}, left as stale {left.get(scope, 0):3d}"
              + (f"; units moved {sum(u)} of {len(u)}" if u else ""))
    if "--dry-run" not in argv:
        tmpf = path.with_suffix(".json.tmp")
        tmpf.write_text(json.dumps(led, indent=1, ensure_ascii=False) + "\n")
        tmpf.replace(path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
