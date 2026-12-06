#!/usr/bin/env python3
"""routing_test: every engine x every consumer reaches the library, driver and handle its platform folder's manifest
names, and wrong routes refuse instead of running somewhere else.

    python ilk/routing_test.py PKG [FOLDER...]      (in the numpy environment; e.g. PKG = proto/mayaz.ilk)

For each published folder under PKG/bin/ that matches this host (or each FOLDER named), in a scratch copy:

  legacy    a folder published before platform.toml (a PLATFORM file): the runner and mayaz_ctypes still read it,
            and today's bench refuses it with the migration step. A folder `ilk build` published with its manifest
            skips this stage and is tested as it is under manifest.
  manifest  the folder as `ilk build` now publishes it: its manifest from `ilk migrate`'s derivation, device
            libraries under their new names (lib<NAME>_<tier>.<gpu|npu>), today's bench, no PLATFORM. Then, per
            engine, the consumers: the runner (`bin/<NAME> routes`), bench (`bench route E`, `bench selftest E`, which
            reports the tier that ran) and mayaz_ctypes (`route`, `load`, `Model(engine=E)` on one golden item). Each
            must reach the record's library, driver and handle, and the record must agree with the binding and the
            spec's driver signatures.
  mutations a dummy device tier that sorts first (its library also exports every real driver); one engine's library
            deleted; an unknown engine; a handle passed across engines.

Exit 0 when every assertion holds; prints one line per check.
"""
from __future__ import annotations

import json
import re
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ilk  # noqa: E402

FAILS: list = []


def check(ok: bool, what: str, detail: str = ""):
    print(f"  {'ok  ' if ok else 'FAIL'} {what}" + (f": {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(what)


def sh(cmd, env=None, cwd=None):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, env={**os.environ, **(env or {})}, cwd=cwd)
    return r.returncode, r.stdout, r.stderr


def py(code: str, env: dict):
    """mayaz_ctypes in a child (a fresh process per folder: ctypes caches loaded libraries by path)."""
    return sh([sys.executable, "-c", f"import sys; sys.path.insert(0, {str(PROTO)!r}); import mayaz_ctypes as mz\n" + code],
              env=env)


def build_bench(prog, folder: Path):
    so = ilk.SO
    rc, _, err = sh(["gcc", "-O2", "-o", folder / "bench", prog.path / "demo" / "bench.c", f"-L{folder}", f"-l{prog.name}",
                     f"-Wl,-rpath,{ilk.ORIGIN}", "-lm", "-lpthread", "-ldl"])
    if rc:
        raise SystemExit(f"bench.c does not build against {folder}: {err[-2000:]}")
    if not ilk.DARWIN:
        assert (folder / f"lib{prog.name}{so}").exists()


def new_style(prog, legacy: Path, dest: Path) -> dict:
    """The published folder as `ilk build` now writes it (see the module docstring)."""
    rec = ilk.migrate_folder(prog, legacy, set())
    shutil.copytree(legacy, dest)
    (dest / ilk.LEGACY_MANIFEST).unlink()
    for e, r in rec["engine"].items():
        if r["handle"] and not r["lib"].endswith(f".{r['handle']}{ilk.SO}"):
            new = r["lib"][: -len(ilk.SO)] + f".{r['handle']}{ilk.SO}"
            if (dest / r["lib"]).exists():
                (dest / r["lib"]).rename(dest / new)
            for r2 in rec["engine"].values():
                if r2["lib"] == r["lib"]:
                    r2["lib"] = new
    build_bench(prog, dest)
    rec["folder"], rec["provenance"]["migrated"] = dest.name, "routing_test fixture"
    rec["sha256"] = {f.name: ilk._sha(f.read_bytes()) for f in sorted(dest.iterdir()) if f.is_file()}
    (dest / ilk.MANIFEST).write_text(ilk.manifest_toml(rec, prog))
    return rec


def runner_routes(runner: Path, folder: Path, env: dict) -> dict:
    rc, out, err = sh([runner, "routes"], env={**env, "MAYAZ_PLATFORM": folder.name})
    rows = {}
    for line in out.splitlines()[1:]:
        parts = line.split(None, 4)
        if len(parts) == 5:
            rows[parts[0]] = {"tier": parts[1], "lib": parts[2], "driver": parts[3], "verdict": parts[4]}
    return rows


def expect(prog, rec: dict) -> dict:
    """What every engine must reach, from the binding and the spec (independently of the manifest's routes)."""
    bind = dict(kv.split("=", 1) for kv in rec["provenance"].get("binding", "").split())
    kinds = ilk.handle_kinds(prog)
    out = {}
    for c, e in ilk.drivers(prog):
        if e in rec["engine"]:
            out[e] = {"tier": bind.get(c.name, rec["engine"][e]["tier"]), "driver": f"ilk_{c.name}",
                      "handle": kinds[c.name] or ""}
    return out


def consumers(prog, runner: Path, folder: Path, env: dict, item: dict, label: str, skip_run=()):
    """Every engine of a folder through every consumer: returns {engine: {consumer: (tier, lib, driver, handle)}}."""
    rec = ilk.toml_loads((folder / ilk.MANIFEST).read_text())
    rows = runner_routes(runner, folder, env)
    seen = {}
    for e, r in rec["engine"].items():
        want = (r["tier"], r["lib"], r["driver"], r["handle"] or "-")
        got = {"runner": (rows.get(e, {}).get("tier"), rows.get(e, {}).get("lib"), rows.get(e, {}).get("driver"), want[3])}
        rc, out, err = sh([folder / "bench", "route", e], env=env)
        got["bench"] = tuple(out.split()) if rc == 0 else ("refused", err.strip())
        code = (f"r = mz.route(mz.Path({str(folder)!r}), {e!r}); lib = mz.load(r)\n"
                f"print(r.tier, r.lib.name, r.driver, r.handle or '-')")
        rc, out, err = py(code, env)
        got["ctypes"] = tuple(out.split()) if rc == 0 else ("refused", err.strip().splitlines()[-1:])
        for k, v in got.items():
            check(tuple(v) == want, f"{label}: engine {e} via {k} reaches {want[1]}:{want[2]} on {want[0]}", f"got {v}")
        seen[e] = got
        if e in skip_run:
            continue
        verdict = rows.get(e, {}).get("verdict", "")
        if verdict != "ok":
            print(f"  note {label}: engine {e} not usable on this host ({verdict}); its decisions are not run")
            continue
        rc, out, err = sh([folder / "bench", "selftest", e], env=env)
        check(rc == 0 and f"tier={r['tier']}" in out, f"{label}: bench selftest {e} ran on tier {r['tier']}", out + err)
        code = (f"import json; it = json.loads({json.dumps(json.dumps(item))})\n"
                f"m = mz.Model(engine={e!r}); z = m.logits(it); m.close()\n"
                f"import numpy as np; print(m.tier, m.route.lib.name, float(np.abs(z - np.asarray(it['logits'])).max()))")
        rc, out, err = py(code, {**env, "MAYAZ_BIN": str(folder)})
        ok = rc == 0 and out.split()[:2] == [r["tier"], r["lib"]] and float(out.split()[2]) <= r["tol"]
        check(ok, f"{label}: Model(engine={e}) decides on {r['tier']} within {r['tol']:g}", out + err[-400:])
    return seen


def run(prog, legacy: Path, scratch: Path):
    print(f"== {legacy.name}")
    item = json.loads((PROTO / "golden" / "items.jsonl").read_text().splitlines()[0])
    pkg = scratch / prog.path.name
    (pkg / "bin").mkdir(parents=True)
    shutil.copy2(prog.path / "bin" / prog.name, pkg / "bin" / prog.name)
    shared = prog.root / "common.ilk" / "runner.sh"     # the runner's shared body, sourced as ../../common.ilk/runner.sh
    if shared.is_file():
        (scratch / "common.ilk").mkdir()
        shutil.copy2(shared, scratch / "common.ilk" / "runner.sh")
    shutil.copytree(prog.path / "demo", pkg / "demo")
    runner = pkg / "bin" / prog.name
    env = {"MAYAZ_DATA": str(PROTO / "golden"), "XDG_CACHE_HOME": str(scratch / "cache")}

    # legacy: as published, when it was published before platform.toml (today's `ilk build` writes the manifest)
    published = (legacy / ilk.MANIFEST).is_file()
    if not published:
        old = pkg / "bin" / legacy.name
        shutil.copytree(legacy, old)
        rows = runner_routes(runner, old, env)
        want = ilk.migrate_folder(prog, old, set())["engine"]
        check(set(rows) == set(want) and all(rows[e]["tier"] == r["tier"] and rows[e]["lib"] == r["lib"] for e, r in want.items()),
              "legacy: the runner reads PLATFORM: the engines and tiers of its binding", f"{rows} vs {want}")
        rc, out, err = py(f"d = mz.Path({str(old)!r}); print(' '.join(e + '=' + mz.route(d, e).tier for e in mz.engines(d)))", env)
        check(rc == 0 and out.split() == [f"{e}={r['tier']}" for e, r in want.items()], "legacy: mayaz_ctypes reads PLATFORM", out + err)
        probe = scratch / "probe-legacy"
        shutil.copytree(legacy, probe)
        build_bench(prog, probe)
        rc, out, err = sh([probe / "bench", "route", "cpu"], env=env)
        check(rc == 2 and re.search(r"ilk(/ilk\.py)? migrate", err) is not None, "legacy: today's bench refuses a folder without platform.toml, naming the migration", err)

    # manifest: the folder as published from now on (a published one as it is; a legacy one as `build` would write it)
    new = pkg / "bin" / (legacy.name + ".new")
    if published:
        shutil.copytree(legacy, new)
        want_id = ilk.read_manifest(legacy)["id"]
    else:
        new_style(prog, legacy, new)
        shutil.rmtree(old)
        want_id = legacy.name
    parsed = ilk.toml_loads((new / ilk.MANIFEST).read_text())
    try:
        import tomllib
        check(tomllib.loads((new / ilk.MANIFEST).read_text()) == parsed, "manifest: tomllib reads it as the subset reader does")
    except ImportError:
        print("  note this Python has no tomllib (3.11+): the subset reader alone was used")
    check(parsed["id"] == want_id and parsed["host"]["os"] and parsed["sha256"], "manifest: id, host and file hashes round-trip")
    exp = expect(prog, parsed)
    check(all(parsed["engine"][e][k] == v for e, x in exp.items() for k, v in x.items()),
          "manifest: every route agrees with the binding and the spec's driver signatures", f"{parsed['engine']} vs {exp}")
    base = consumers(prog, runner, new, env, item, "manifest")
    engines = list(parsed["engine"])
    print(f"  engines here: {', '.join(engines)}")

    # mutation 1: a dummy device tier that sorts first; its library also exports every real driver and handle call
    m1 = pkg / "bin" / (legacy.name + ".m1")
    shutil.copytree(new, m1)
    syms = sorted({r[k] for r in parsed["engine"].values() for k in ("driver", "open", "close", "poison") if r[k]})
    src = scratch / "dummy.c"
    src.write_text("".join(f"long {s}(void) {{ return -1; }}\n" for s in syms + ["ilk_decide_aaa"]))
    dummy = f"lib{prog.name}_aaa.gpu{ilk.SO}"
    rc, _, err = sh(["gcc", "-shared", "-fPIC", "-o", m1 / dummy, src])
    check(rc == 0, "mutation dummy: the dummy library builds", err)
    text = (m1 / ilk.MANIFEST).read_text()
    first = text.index("\n[engine.")
    text = text[:first] + (f'\n\n[engine.aaa]\ncolumn = "decide_aaa"\ndriver = "ilk_decide_aaa"\ntier = "aaa"\n'
                           f'lib = "{dummy}"\nhandle = ""\nopen = ""\nclose = ""\npoison = ""\nselftest = "cpu"\ntol = 0.0001') + text[first:]
    (m1 / ilk.MANIFEST).write_text(text)
    got = consumers(prog, runner, m1, env, item, "mutation dummy", skip_run=("aaa",))
    check(all(got[e] == base[e] for e in engines), "mutation dummy: no real route changed")
    rows = runner_routes(runner, m1, env)
    check(rows.get("aaa", {}).get("verdict") != "ok", "mutation dummy: the runner does not admit the dummy engine")

    # mutation 2: delete one engine's library (the last device engine's; else the cpu one, in its own copy)
    victim = next((e for e in reversed(engines) if parsed["engine"][e]["handle"]), "cpu")
    m2 = pkg / "bin" / (legacy.name + ".m2")
    shutil.copytree(new, m2)
    lib = parsed["engine"][victim]["lib"]
    if victim != "cpu":
        (m2 / lib).unlink()
        gone = [e for e in engines if parsed["engine"][e]["lib"] == lib]
        rc, out, err = sh([m2 / "bench", "route", victim], env=env)
        check(rc == 2 and victim in err and m2.name in err, f"mutation missing lib: bench refuses engine {victim}, naming it and the folder", err)
        rc, out, err = py(f"mz.load(mz.route(mz.Path({str(m2)!r}), {victim!r}))", env)
        check(rc != 0 and f"engine {victim}" in err and lib in err, f"mutation missing lib: mayaz_ctypes refuses engine {victim}", err[-300:])
        rows = runner_routes(runner, m2, env)
        check(lib in rows.get(victim, {}).get("verdict", "") and "missing" in rows[victim]["verdict"],
              f"mutation missing lib: the runner does not offer engine {victim}, and says why", str(rows.get(victim)))
        rest = [e for e in engines if e not in gone]
        rc, out, err = sh([m2 / "bench", "selftest", rest[0]], env=env)
        check(rc == 0, f"mutation missing lib: the other engines still work ({rest[0]} self-test)", out + err)
        check(all(rows.get(e, {}).get("verdict") == base_verdict for e in rest
                  for base_verdict in [runner_routes(runner, new, env).get(e, {}).get("verdict")]),
              f"mutation missing lib: the runner's verdicts on {', '.join(rest)} are unchanged")
    else:
        print("  note no device engine here: the missing-library mutation removes nothing but the cpu library")

    # mutation 3: an unknown engine, and handles across engines
    rc, out, err = sh([new / "bench", "route", "warp"], env=env)
    check(rc == 2 and "warp" in err and new.name in err, "unknown engine: bench refuses, naming it and the folder", err)
    rc, out, err = sh([new / "bench", "latency", "warp"], env=env)
    check(rc == 2 and "warp" in err, "unknown engine: bench latency refuses before any work", err)
    rc, out, err = py(f"mz.route(mz.Path({str(new)!r}), 'warp')", env)
    check(rc != 0 and "warp" in err and new.name in err, "unknown engine: mayaz_ctypes refuses", err[-300:])
    rc, out, err = py("mz.Model(engine='warp')", {**env, "MAYAZ_BIN": str(new), "MAYAZ_ENGINES": " ".join(engines)})
    check(rc != 0 and "warp" in err, "unknown engine: Model refuses", err[-300:])
    rc, out, err = sh([runner, "golden", "warp"], env={**env, "MAYAZ_PLATFORM": new.name})
    check(rc == 2 and "warp" in err, "unknown engine: the golden demo refuses", err)
    usable = [e for e in engines if runner_routes(runner, new, env).get(e, {}).get("verdict") == "ok"]
    handled = [e for e in usable if parsed["engine"][e]["handle"]]
    pairs = [(a, b) for a in usable for b in usable if (parsed["engine"][a]["handle"] != parsed["engine"][b]["handle"])]
    for a, b in pairs:
        rc, out, err = sh([new / "bench", "selftest", a, "--handle-from", b], env=env)
        check(rc == 2 and "handle" in err, f"cross handle: bench refuses engine {a} with engine {b}'s handle", out + err)
        rc, out, err = py(f"g = mz.Model(engine={b!r}); mz.Model(engine={a!r}, share=g)", {**env, "MAYAZ_BIN": str(new)})
        check(rc != 0 and "handle" in err, f"cross handle: Model refuses engine {a} sharing engine {b}'s handle", err[-300:])
    same = [(a, b) for a in handled for b in handled if a != b and parsed["engine"][a]["handle"] == parsed["engine"][b]["handle"]]
    for a, b in same[:1]:
        rc, out, err = sh([new / "bench", "selftest", a, "--handle-from", b], env=env)
        check(rc == 0, f"same handle kind: engine {a} runs on engine {b}'s handle", out + err)
    if not pairs:
        print("  note one usable engine here: no handle to pass across")


PROTO = None                 # the package root (PKG/..): mayaz_ctypes.py, golden/; set by main


def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return 2
    global PROTO
    prog = ilk.parse(argv[1])
    PROTO = prog.root
    bindir = prog.path / "bin"
    names = argv[2:] or [d.name for d in sorted(bindir.iterdir()) if ilk.read_manifest(d)]
    here = ilk.host_tokens() + ilk.cpu_chain(prog)[:-1]     # names, plus the feature tiers whose probe passed
    sysname, mach = ilk.platform.system().lower(), ilk.platform.machine()
    picked = []
    for n in names:
        m = ilk.read_manifest(bindir / n)
        h = m.get("host", {})
        osn, arch = (h.get("os"), h.get("arch")) if isinstance(h, dict) else (m.get("os"), m.get("arch"))
        need = h.get("names", []) if isinstance(h, dict) else m.get("host", "").split()
        if osn == sysname and arch == mach and all(t in here for t in need):
            picked.append(n)
        elif argv[2:]:
            print(f"{n}: does not match this host; skipped")
    print(f"host {sysname}-{mach} ({' '.join(here)}): {', '.join(picked) or 'no published folder matches'}")
    for n in picked:
        with tempfile.TemporaryDirectory(prefix="routing-") as tmp:
            run(prog, bindir / n, Path(tmp))
    print(f"\n{len(FAILS)} failed" + (": " + "; ".join(FAILS) if FAILS else ""))
    return 1 if FAILS or not picked else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
