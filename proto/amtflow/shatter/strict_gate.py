#!/usr/bin/env python3
"""The shatter lane's gate check: every historical 1D/planar path (and the native crun) refuses to run as evidence, and nothing
regularized is reachable from the current 3D runner. Tom's rule: proto/amtflow/AGENTS.md. Register: proto/amtflow/STRICT-GATES.md.

    python shatter/strict_gate.py            every check -> receipts/strict_gate.json (exit 1 if any fails)
    python shatter/strict_gate.py smoke      the in-process checks only (no subprocesses); writes nothing

What it checks:
  A  CLI gates: each historical entrypoint, called the way its receipts were made, exits nonzero, says "gated" and names the flag
     that would replay it as a diagnostic.
  B  library gates: planar2d.Run, core1d.Run and ensemble2d.make refuse without an explicit strict=; a strict 1D Run refuses
     artificial viscosity; lines.run, lines.run_parallel, lines.s1_jobs and lines.call_crun (the native crun) refuse without
     regularized=True.
  C  the gate messages name a flag, so a diagnostic replay stays possible, and `check2d.py smoke --regularized` still runs to its
     end with the same outcome as the ungated code (two known smoke-grid FAILs, pinned in SMOKE2D_KNOWN_FAILS).
  D  the current 3D chain (MEET, its mesh challenge, record3, ensemble3, the MEET admission and causal diagnostics, and their
     checks) reaches no regularized solver: its
     transitive import closure over the repo's module directories holds none of them (nor the native lrun/crun loader); it spawns
     nothing and loads nothing dynamically except meet_mesh's reviewed exec of MEET's own source; and every floor/clamp/offset
     marker in its non-test code is a reviewed measurement tolerance that raises, not a state change. meet_causal, which
     measures the speeds that reject MEET, clips nothing: a negative fastest or nonfinite speed stops it as Unresolved.
  E  source scan: every construction of planar2d.Run, core1d.Run or ensemble2d.make under shatter/ passes strict= explicitly, and
     every call of lines.run/run_parallel/s1_jobs/call_crun passes regularized= explicitly.
  F  the native crun has no strict path (nothing in amtline.ilk declares one), so it may only be reached as a labelled diagnostic.

This file plants nothing and runs no solver: a gate that fires costs a process start. It decides no physics."""
import ast
import json
import os
import platform
import re
import subprocess
import sys
import warnings
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROTO = HERE.parent.parent
ROOT = PROTO.parent
sys.path[:0] = [str(HERE), str(PROTO / "amtline")]

out = {}


def note(name, ok, **kw):
    out[name] = dict(ok=bool(ok), **kw)
    print("ok  " if ok else "FAIL", name, {k: v for k, v in kw.items() if k != "tail"}, flush=True)
    return bool(ok)


# ----------------------------------------------------------------------------------------------------- A  the CLI gates
# (entrypoint, argv as its receipts were made, the flag that replays it as a diagnostic). razors2d also reads SHATTER-LEDGER.md:
# its gate lifts only with a dated amendment SA-3, so this check records whether that amendment exists.
CLI = [
    ("shatter/razors2d.py", ["run", "1", "0", "1"], "--regularized", "E1/E3 (SA-1, SA-2): planar2d regularized, pressure cut-off"),
    ("shatter/sweep1d.py", ["run", "1", "0", "1"], "--regularized", "S1 (numba oracle): core1d regularized, artificial viscosity"),
    ("shatter/sweep1d.py", ["confirm", "1"], "--regularized", "S1 confirmation"),
    ("shatter/s1native.py", ["run", "1", "0", "1"], "--regularized", "S1 through the native crun"),
    ("shatter/s1native.py", ["confirm", "1"], "--regularized", "S1 confirmation, native"),
    ("shatter/check1d.py", [], "--regularized", "known-answer checks of core1d's regularized path"),
    ("shatter/check2d.py", ["full"], "--regularized", "known-answer checks of planar2d's regularized path"),
    ("shatter/floor2d.py", [], "--regularized", "planted hollow-vortex quartet (needs the density floor to exist)"),
    ("shatter/audit2d.py", ["full"], "--regularized", "lineage and cut audit: planted voids, regularized"),
    ("shatter/probe2d.py", ["128"], "--regularized", "closure probe 3: reads the pressure cut-off itself"),
    ("fast/sweepd.py", ["deal", "1"], "--regularized", "rung 0b / S1 through the native lrun (cavity/radial.py's Line)"),
    ("fast/sweepd.py", ["run", "1"], "--regularized", "the same, running"),
]


def cli_gates():
    for rel, argv, flag, what in CLI:
        p = subprocess.run([sys.executable, str(PROTO / "amtflow" / rel)] + argv, capture_output=True, text=True, timeout=900,
                           cwd=str(PROTO / "amtflow"), env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        txt = (p.stdout + p.stderr)
        tail = txt.strip().splitlines()[-1][:400] if txt.strip() else ""
        note(f"gate: {rel} {' '.join(argv)}", p.returncode != 0 and "gated" in txt and flag in txt,
             what=what, rc=p.returncode, flag_named=flag in txt, message=tail)
    amendment = "**SA-3" in (PROTO / "amtflow" / "SHATTER-LEDGER.md").read_text()
    note("gate condition: razors2d's E1/E3 gate lifts only with a dated amendment SA-3, which does not exist", not amendment,
         amendment_in_ledger=amendment)


# ------------------------------------------------------------------------------------------------- B  the library gates
def expect(exc, fn, *a, **k):
    try:
        fn(*a, **k)
    except exc as e:
        return True, str(e)[:200]
    except Exception as e:                                                      # the wrong error is as bad as none
        return False, f"{type(e).__name__}: {e}"[:200]
    return False, "no error"


def library_gates():
    import numpy as np

    import core1d as C
    import ensemble2d as E
    import planar2d as P
    from core1d import Law

    n = 8
    z = np.zeros((n, n))
    ok, msg = expect(TypeError, P.Run, Law(), n, 1.0, np.ones((n, n)), z, z)
    note("library: planar2d.Run without strict= raises TypeError", ok, message=msg)
    ok, msg = expect(TypeError, C.Run, Law(cq=0.0, cl=0.0), 1.0, N=50, n0=5, rout=10.0)
    note("library: core1d.Run without strict= raises TypeError", ok, message=msg)
    ok, msg = expect(TypeError, E.make, "G1", 0.1, 1.0, 0, n, Law())
    note("library: ensemble2d.make without strict= raises TypeError", ok, message=msg)
    ok, msg = expect(ValueError, C.Run, Law(), 1.0, N=50, n0=5, rout=10.0, strict=True)
    note("library: a strict core1d.Run refuses artificial viscosity (his defaults cq=1, cl=0.1)", ok, message=msg)
    ok, msg = expect(P.Unresolved, E.make, "G6", 0.0, 1.0, 0, n, Law(), dP=-3.0, strict=True)
    note("library: a strict G6 start asking for P <= 0 is refused, not clamped", ok, message=msg)

    import lines
    ok, msg = expect(PermissionError, lines.run, [])
    note("library: lines.run (native lrun) without regularized=True raises PermissionError", ok, message=msg)
    ok, msg = expect(PermissionError, lines.run_parallel, [], procs=1)
    note("library: lines.run_parallel (native lrun) without regularized=True raises PermissionError before any worker starts", ok,
         message=msg)
    ok, msg = expect(PermissionError, lines.s1_jobs, [], [])
    note("library: lines.s1_jobs (native crun, S1 rows) without regularized=True raises PermissionError", ok, message=msg)
    ok, msg = expect(PermissionError, lines.call_crun, (0,) * 7, 1, 8, 1, 1, (0, 0, 0, 0, 0), 1)
    note("library: lines.call_crun (one native crun call) without regularized=True raises PermissionError, before any native load",
         ok, message=msg)


# -------------------------------------------------------------------- C  the diagnostic replay is still reachable and labelled
def diagnostic_replay():
    p = subprocess.run([sys.executable, str(HERE / "check2d.py"), "smoke", "--regularized"], capture_output=True, text=True,
                       timeout=1800, cwd=str(PROTO / "amtflow"), env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    txt = p.stdout + p.stderr
    lines_ = txt.strip().splitlines()
    fails = sorted(l[5:].split(" {")[0].strip() for l in lines_ if l.startswith("FAIL "))
    done = bool(lines_) and lines_[-1] in ("all pass", "SOME FAIL")
    note("the gated diagnostic still runs with its flag, to its end, with the same outcome as before the gate: check2d.py smoke "
         "--regularized", p.returncode == 0 and done and fails == SMOKE2D_KNOWN_FAILS, rc=p.returncode, ran_to_end=done,
         fails=fails, expected_fails=SMOKE2D_KNOWN_FAILS, checks=sum(l[:4] in ("ok  ", "FAIL") for l in lines_))


# On the smoke grids (16, 32) two of check2d's known-answer checks fail, and did so before any gate: the unmodified check2d.py,
# planar2d.py, core1d.py and ensemble2d.py of 7458a6d print the same two FAILs with the same numbers (tosh, 2026-12-12). Their pass
# marks are set at the full grids (64-256). This check pins that outcome, so a gate that changed the diagnostic's behaviour shows.
SMOKE2D_KNOWN_FAILS = sorted(["four hollow vortices, ideal medium: edge where Bernoulli puts it; floor per grid",
                              "Rayleigh, empty cylinder to half its radius, against the 1D code"])


# -------------------------------------------------------------------------- D  the 3D runner reaches no regularized solver
# the current 3D chain (task-shatter-engine, -record, -ensemble, -mesh): MEET, its mesh challenge, the replay record and the E3 impulse,
# and the MEET diagnostics that judge it (admission: bound replay and signed openings; causal: characteristic speeds of its law)
RUNNER_3D = ["meet.py", "meet_witness.py", "meet_mesh.py", "meet_mesh_report.py", "check_meet.py", "check_material_faces.py",
             "record3.py", "record3_check.py", "ensemble3.py", "ensemble3_check.py",
             "meet_admission.py", "meet_admission_check.py", "meet_causal.py", "meet_causal_check.py"]
REGULARIZED_MODULES = {"core1d", "planar2d", "ensemble2d", "razors2d", "sweep1d", "s1native", "lines", "radial", "cavity",
                       "check1d", "check2d", "floor2d", "audit2d", "probe2d", "hooks", "rung0b_native", "sweepd"}
# where a bare `import x` from these files can land: their own directory, and the directories other shatter code puts on sys.path
SEARCH = [HERE, PROTO / "amtflow", PROTO / "amtflow" / "cavity", PROTO / "amtflow" / "fast", PROTO / "amtline"]
# dynamic code that was read and is allowed: meet_mesh.instrument execs MEET's own run() source, read with inspect from the imported
# meet module, with literal anchor replacements that fail loudly if MEET changes, in meet's own namespace. It reaches nothing new.
REVIEWED_DYNAMIC = {"meet_mesh.py": ("exec(", ["source = inspect.getsource(meet.run)", "env = dict(vars(meet)",
                                               "exec(compile(source, \"<MEET-mesh>\", \"exec\"), env)"])}


def imports_of(path):
    tree = ast.parse(path.read_text())
    mods = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
            mods.add(node.module.split(".")[0])
    return mods


def resolve(m, near):
    """the repo file a bare `import m` can load: the importing file's directory first, then SEARCH. None: stdlib or site package"""
    for d in [near] + SEARCH:
        for cand in (d / f"{m}.py", d / m / "__init__.py"):
            if cand.exists():
                return cand
    return None


def closure(seeds):
    """the transitive import closure over the repo's module directories (SEARCH), whatever sys.path the entrypoints set"""
    seen, stack, mods = set(), [HERE / s for s in seeds], set()
    while stack:
        f = stack.pop()
        if f in seen:
            continue
        seen.add(f)
        for m in imports_of(f):
            mods.add(m)
            p = resolve(m, f.parent)
            if p is not None:
                stack.append(p)
    return mods, seen


def runner_3d():
    missing = [f for f in RUNNER_3D if not (HERE / f).exists()]
    mods, files = closure([f for f in RUNNER_3D if f not in missing])
    rel = sorted(str(p.relative_to(PROTO)) for p in files)
    bad = sorted(mods & REGULARIZED_MODULES)
    note("the 3D runner's import closure holds no regularized 1D/planar solver or native lrun/crun", not bad and not missing,
         files=rel, imports=sorted(mods), regularized_found=bad, missing_entrypoints=missing)
    spawn, reviewed = {}, {}
    for p in sorted(files):
        src = p.read_text()
        hits = [w for w in ("subprocess", "os.system", "os.exec", "os.spawn", "runpy", "importlib", "__import__", "exec(", "eval(",
                            "ctypes", "multiprocessing") if w in src]
        ok_dyn = REVIEWED_DYNAMIC.get(p.name)
        if ok_dyn and ok_dyn[0] in hits and all(s in src for s in ok_dyn[1]) and src.count(ok_dyn[0]) == 1:
            hits.remove(ok_dyn[0])
            reviewed[p.name] = ok_dyn[1][-1]
        if hits:
            spawn[p.name] = hits
    note("the 3D runner spawns nothing, loads no native code and imports nothing dynamically (no way around the import closure)",
         not spawn, found=spawn, reviewed_exec=reviewed)
    # the 3D chain's own code: every marker of a floor, clamp, offset, cap or nonfinite substitution, each read and listed in
    # MARKERS_REVIEWED (file, the line's text) with what it is. A new marker fails until it is read and listed.
    # The *_check and *_report files are tests and readers: their tolerances are assertions, not part of any evolution.
    found, unreviewed = [], []
    for p in sorted(f for f in files if "check" not in f.stem and "report" not in f.stem):
        for i, line in enumerate(p.read_text().splitlines(), 1):
            code = line.split("#")[0]
            if MARKER.search(code):
                hit = (p.name, code.strip())
                found.append(f"{p.name}:{i}")
                if not any(hit[0] == f and s in hit[1] for f, s, _ in MARKERS_REVIEWED):
                    unreviewed.append(f"{p.name}:{i}: {code.strip()[:160]}")
    note("the 3D chain changes no state to pass a singularity: every floor/clamp/offset/tolerance marker in it is reviewed",
         not unreviewed, markers=found, unreviewed=unreviewed, reviewed=[f"{f}: {s} -- {why}" for f, s, why in MARKERS_REVIEWED])


MARKER = re.compile(r"np\.clip|\.clip\(|np\.maximum|np\.minimum|nan_to_num|np\.where\(.*isfinite|errstate\([^)]*ignore|"
                    r"\b1e-\d+|\bmax\([^)]*,\s*1e|\bmin\([^)]*,\s*1e|\+\s*1e-|finfo|tiny\b")
# (file, text in the line, what it is). None of these touches the evolving state: each is a measurement tolerance whose failure raises,
# a finite-difference step inside a witness, or a declared stop.
MARKERS_REVIEWED = [
    ("meet_witness.py", "stored(1e-7)-stored(-1e-7))/2e-7", "central finite difference of the stored energy in the work witness; "
     "a measurement of the force, compared against the predicted one below; changes no state"),
    ("meet_witness.py", "np.isclose(predicted,measured,rtol=1e-6,atol=1e-11)", "witness tolerance: a mismatch raises ArithmeticError"),
    ("meet_witness.py", "abs(missing-gap)<1e-12", "assert of an identity between two volume books; a mismatch raises"),
    ("ensemble3.py", "1e-12 * _norm(phi)", "check that the synthesized start is real; a larger imaginary part raises, nothing is cut"),
    ("ensemble3.py", "rel_tol=1e-12", "check that the realized rms equals the recipe's; a mismatch raises"),
    ("meet_admission.py", "h = 1e-5", "central-difference step of the rest stress tangent; a measurement, checked against 1+4a/3"),
    ("meet_admission.py", "abs(measured-expected) < 1e-9", "tangent tolerance; a mismatch raises"),
    ("meet_admission.py", "abs(local-missing) < 1e-12", "volume-closure identity of an opening; a mismatch raises"),
    ("meet_admission.py", "require(abs(missing) < 1e-12", "an intact mesh loses no volume; a mismatch raises"),
    ("meet_admission.py", "np.allclose([low, high], [lo, hi], atol=0, rtol=1e-12)", "trace replay identity; a mismatch raises"),
    ("meet_admission.py", "[lo, hi], atol=0, rtol=1e-12)", "final jump identity; a mismatch raises"),
    ("meet_causal.py", "CS = 1e-30", "complex-step size of the tangent (exact to rounding); a measurement"),
    ("meet_causal.py", "FD = 1e-6", "central-difference step of the cross-check tangent; a measurement"),
    ("meet_causal.py", "TOL = dict(closed_vs_complex=1e-12, central_vs_complex=1e-7, major_symmetry=1e-12,",
     "route-agreement tolerances; check_errors raises on any excess"),
    ("meet_causal.py", "reference_vs_spatial_c2=1e-12, closed_vs_complex_c2=1e-12)", "the same TOL dict, second line"),
    ("meet_causal.py", "need(dev <= 1e-12", "rest spectrum identity; a mismatch raises"),
    ("meet_causal.py", "need(np.allclose(U2, c2, rtol=0, atol=1e-15)", "reference = current speed at F = I; a mismatch raises"),
    ("meet_causal.py", "need(worst <= 1e-6", "replay drift bound against the stored MEET receipt; zero references compare exactly"),
    ("meet_causal.py", "need(asym <= 1e-12 and trace <= 1e-12", "stored memory must be symmetric traceless; else raises"),
    ("meet_causal.py", "rejected=bool(rmin-1 > 1e3*report", "verdict margin: superluminal only beyond 1e3 x the tangent error "
     "+ 1e-9, which makes rejection harder, never easier; changes no state"),
]


# ----------------------------------------------------------------------------- E  every call site says which path it took
SOLVERS = {"core1d", "planar2d", "ensemble2d"}
NATIVE_FUNCS = {"run", "run_parallel", "s1_jobs", "call_crun"}


def causal_no_clip():
    """meet_causal.py measures the characteristic speeds that reject MEET: it must stop, not clip (2026-12-12 fix)"""
    src = (HERE / "meet_causal.py").read_text()
    code = "\n".join(l.split("#")[0] for l in src.splitlines())
    clips = [w for w in ("np.maximum", "np.minimum", "np.clip", ".clip(", "nan_to_num", "1e-300") if w in code]
    wired = {"scan checks every frame's speeds before any sqrt": "characteristics(np.stack((slow, mid, fast), axis=-1), N, time)" in code,
             "a negative fastest mode raises Unresolved": "negative fastest squared characteristic speed" in code,
             "zero references compare exactly": "if b == 0:" in code and "need(a == 0" in code}
    note("meet_causal clips no speed and offsets no denominator; negative fastest/nonfinite stop as Unresolved, negative "
         "slowest is kept as instability", not clips and all(wired.values()), clips=clips, wired=wired,
         controls="shatter/meet_causal_check.py characteristics, scan_path, receipt_drift")


def call_sites():
    bad_strict, bad_reg, n_strict, n_reg, indirect = [], [], 0, 0, []
    # every Python file under proto/ (venvs and build trees aside): a solver can be imported from anywhere that puts shatter/ on sys.path
    skip = ("/.venv", "/build/", "/__pycache__/", "/node_modules/")
    for path in sorted(p for p in PROTO.rglob("*.py") if not any(s in str(p) for s in skip)):
        if path.name == "strict_gate.py":
            continue
        try:
            with warnings.catch_warnings():                                     # other files' escape-sequence warnings are not ours
                warnings.simplefilter("ignore", SyntaxWarning)
                tree = ast.parse(path.read_text())
        except SyntaxError as e:                                                # not ours to fix; recorded, not silenced
            bad_strict.append(f"{path.name}: unparsable ({e.msg})")
            continue
        alias, names = {}, {}
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    if a.name in SOLVERS | {"lines"}:
                        alias[a.asname or a.name] = a.name
            elif isinstance(node, ast.ImportFrom) and node.module in SOLVERS:
                for a in node.names:
                    names[a.asname or a.name] = (node.module, a.name)
            elif isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
                # core = hooks._core1d(): amtline.ilk's loader of shatter/core1d.py under another module name
                fn_ = node.value.func
                callee = fn_.attr if isinstance(fn_, ast.Attribute) else fn_.id if isinstance(fn_, ast.Name) else None
                if callee == "_core1d":
                    for t in node.targets:
                        if isinstance(t, ast.Name):
                            alias[t.id] = "core1d"
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            kw = {k.arg for k in node.keywords}
            f = node.func
            mod = fn = None
            if isinstance(f, ast.Attribute) and isinstance(f.value, ast.Name) and f.value.id in alias:
                mod, fn = alias[f.value.id], f.attr
            elif isinstance(f, ast.Name) and f.id in names:
                mod, fn = names[f.id][0], names[f.id][1]
            spread = None in kw                                                  # f(**kw): the flag cannot be read here
            if mod in SOLVERS and fn in ("Run", "make"):
                n_strict += 1
                if "strict" not in kw:
                    (indirect if spread else bad_strict).append(f"{path.name}:{node.lineno} {mod}.{fn}")
            if mod == "lines" and fn in NATIVE_FUNCS:
                n_reg += 1
                if "regularized" not in kw:
                    (indirect if spread else bad_reg).append(f"{path.name}:{node.lineno} lines.{fn}")
    # strictcheck.legacy_hash passes strict=False through kw(cls), so that it also runs against older code that had no strict=
    # at all; that is the one reviewed indirection, and it is the file whose only job is the replay hash.
    unreviewed = [s for s in indirect if not s.startswith("strictcheck.py:")]
    note("every planar2d.Run / core1d.Run / ensemble2d.make call site passes strict= explicitly", not bad_strict and not unreviewed,
         sites=n_strict, offenders=bad_strict, indirect_reviewed=[s for s in indirect if s.startswith("strictcheck.py:")],
         indirect_unreviewed=unreviewed)
    note("every native lrun/crun call site passes regularized= explicitly", not bad_reg, sites=n_reg, offenders=bad_reg)


# ------------------------------------------------------------------------------------- F  the native crun has no strict path
def native_crun():
    spec = (PROTO / "amtline.ilk" / "spec.ilk").read_text()
    col = [b for b in spec.split("-- col ") if b.startswith("crun")]
    impl = sorted((PROTO / "amtline.ilk" / "impl").rglob("*"))
    srcs = [p for p in impl if p.is_file() and p.suffix in (".h", ".c", ".S", ".metal", ".cu")]
    declared = any("strict" in c for c in col) or any("strict" in p.read_text(errors="ignore") for p in srcs)
    note("the native crun declares no strict path (so it may only run as a labelled diagnostic)", not declared,
         column_blocks=len(col), impl_files=len(srcs), strict_found=declared)
    # the markers SHATTER-STRICT section 2 names in crun, read back from the tier source: if one disappears, the audit is stale
    src = "".join(p.read_text(errors="ignore") for p in srcs)
    found = {"artificial viscosity (cq rho dv^2 + cl rho c |dv|)": "S->cq * rho * dvv * dvv" in src,
             "the 1e-12 start density floor": "rho > 1e-12 ? rho : 1e-12" in src,
             "1e-300 clamps under the log and in the vorticity denominator": "1e-300" in src,
             "1e-12 on alpha_s under laws T and H14": "MAX(s, K(1e-12))" in src,
             "1e-12 in the CFL denominator": "+ 1e-12)" in src,
             "a stop at r_wall < 0.01 a0, reported as a death (code 2, 'the cavity closed')": "1e-2 * S.a0[l]" in src}
    note("crun still carries exactly the regularizations the audit lists for it, so the audit is not stale", all(found.values()),
         audit="proto/amtflow/SHATTER-STRICT.md section 2, last row", markers=found)


if __name__ == "__main__":
    smoke = sys.argv[1:2] == ["smoke"]
    library_gates()
    runner_3d()
    causal_no_clip()
    call_sites()
    native_crun()
    if not smoke:
        cli_gates()
        diagnostic_replay()
    ok = all(v["ok"] for v in out.values())
    if not smoke:
        import hashlib
        # a remote lane has no .git, so the commit may be empty: the digests of the files read name the code that was checked
        srcs = sorted({PROTO / "amtflow" / r for r, *_ in CLI} | {HERE / f for f in ("strict_gate.py", "core1d.py", "planar2d.py",
                       "ensemble2d.py", "strictcheck.py")} | {PROTO / "amtline" / "lines.py"} | closure(RUNNER_3D)[1])
        rec = dict(host=platform.node(), platform=f"{platform.system().lower()}-{platform.machine()}", python=platform.python_version(),
                   commit=subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
                   sources={str(p.relative_to(PROTO)): hashlib.sha256(p.read_bytes()).hexdigest()[:16] for p in srcs},
                   rule="proto/amtflow/AGENTS.md (Tom, 2026-12-12)", register="proto/amtflow/STRICT-GATES.md", checks=out)
        (HERE / "receipts").mkdir(exist_ok=True)
        (HERE / "receipts" / "strict_gate.json").write_text(json.dumps(rec, indent=1, default=str) + "\n")
    print("all pass" if ok else "SOME FAIL")
    sys.exit(0 if ok else 1)
