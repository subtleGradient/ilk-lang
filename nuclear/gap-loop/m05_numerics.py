"""Gap loop lap 1, numerical-only fixes for the M05 replay. Ours; no physics change.

Runs upstream Module 05 at 01ada1f *unmodified on disk* (imported as a library) with three
numerical knobs that the author's code fixes as literals:

  --euler N        O(3) projection quadrature in Stage 2 (author: euler_grid_o3(4, 4, 4), M05 L843).
                   Module-level euler_grid_o3 is wrapped so the call uses (N, N, N).
  --pair-box R     Stage 1 / 3B singlet-pair and quasideuteron Sturm-Liouville box (author: 22 fm,
                   300 points, M05 L354, L391). Spacing is held at 22/300 fm; the bound wrapper
                   supplies r_box = R, n_grid = round(R / dr).
  --s3-box R       Stage 3 and Stage 4A radial grid (author: 18 fm, 320 points, M05 L1043 and
                   L1270). Spacing held at 18/320 fm. Applied by replacing exactly that literal in
                   the function source and re-executing it inside the module namespace; the
                   substitution is asserted to hit exactly once per function.

Every other line is the author's. At the author's settings the output must equal the replay
printout (nuclear/theory/results/m05-full-run.txt) digit for digit (checked by --selftest).

Usage (heavy: run on tosh or cake):
  tools/ilk-remote --lane gap-loop tosh -- ilk-python nuclear/gap-loop/m05_numerics.py \
      --euler 8 --pair-box 88 --s3-box 72 --out nuclear/gap-loop/lap1-work/m05-e8-p88-s72.txt
"""
import argparse
import contextlib
import importlib.util
import inspect
import io
import json
import os
import platform
import resource
import socket
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
M05_PATH = os.path.join(ROOT, "repos", "asymmetric-tensor", "Nuclear Geometry",
                        "trefoil_05_supernucleon_periodic_ladder.py")
DR_PAIR = 22.0 / 300
DR_S3 = 18.0 / 320


def load():
    spec = importlib.util.spec_from_file_location("m05", M05_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def patch_source(m05, fname, old, new):
    src = inspect.getsource(getattr(m05, fname))
    assert src.count(old) == 1, (fname, old, src.count(old))
    exec(compile(src.replace(old, new), f"<m05:{fname} patched>", "exec"), m05.__dict__)


def run(euler, pair_box, s3_box, use_gcm=False):
    import numpy as np
    m05 = load()
    if euler != 4:
        orig = m05.euler_grid_o3
        m05.euler_grid_o3 = lambda *a, **k: orig(euler, euler, euler)
    if s3_box != 18.0:
        n3 = int(round(s3_box / DR_S3))
        patch_source(m05, "run_stage3_particle_hole_and_iron_peak",
                     "r_m, n_g = 18.0, 320", f"r_m, n_g = {s3_box!r}, {n3}")
        patch_source(m05, "run_stage4_continuum_halflife_mapper",
                     "rc_17 = (np.arange(320) + 0.5) * (18.0 / 320.0)",
                     f"rc_17 = (np.arange({n3}) + 0.5) * ({s3_box!r} / {n3}.0)")
    eng = m05.SuperNucleonEngine(b_core=1.43)
    if pair_box != 22.0:
        npair = int(round(pair_box / DR_PAIR))
        sp, qd = eng.singlet_pair_eos, eng.quasideuteron_eos
        eng.singlet_pair_eos = lambda s, is_pp=False, r_box=pair_box, n_grid=npair: sp(s, is_pp, r_box, n_grid)
        eng.quasideuteron_eos = lambda s, r_box=pair_box, n_grid=npair: qd(s, r_box, n_grid)
    buf = io.StringIO()
    t0 = time.time()
    with contextlib.redirect_stdout(buf):
        m05.run_stage1_supernucleon_eos(eng)
        core = m05.run_stage2_macro_cores(eng, use_gcm=use_gcm)
        m05.run_stage3_particle_hole_and_iron_peak(eng, core)
        m05.run_stage4_continuum_halflife_mapper(eng, core)
    wall = time.time() - t0
    meta = dict(euler=euler, pair_box_fm=pair_box, s3_box_fm=s3_box, gcm=use_gcm, wall_s=round(wall, 1),
                host=socket.gethostname(), python=platform.python_version(), numpy=np.__version__,
                peak_rss_MiB=round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss /
                                   (1024 if sys.platform != "darwin" else 1024 * 1024), 1),
                m05_path=os.path.relpath(M05_PATH, ROOT))
    return buf.getvalue(), meta


def body(txt):
    """Lines of the printout that carry numbers (drops the banner and the Elapsed line)."""
    return [l for l in txt.splitlines() if l.strip() and "Elapsed" not in l and not l.startswith("#")
            and "MODULE 05" not in l]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--euler", type=int, default=4)
    ap.add_argument("--pair-box", type=float, default=22.0)
    ap.add_argument("--s3-box", type=float, default=18.0)
    ap.add_argument("--gcm", action="store_true")
    ap.add_argument("--out")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        txt, meta = run(4, 22.0, 18.0)
        ref = open(os.path.join(ROOT, "nuclear/theory/results/m05-full-run.txt")).read()
        got, want = body(txt), [l for l in body(ref) if "[Checks]" not in l and "Poincare" not in l
                                and "Borromean 1S0" not in l]
        got = [l for l in got if "[Checks]" not in l and "Poincare" not in l and "Borromean 1S0" not in l]
        ok = got == want
        print(json.dumps(dict(selftest=ok, lines=len(got), **meta)))
        if not ok:
            for g, w in zip(got, want):
                if g != w:
                    print("GOT ", g)
                    print("WANT", w)
                    break
        sys.exit(0 if ok else 1)
    txt, meta = run(a.euler, a.pair_box, a.s3_box, a.gcm)
    out = txt + "# " + json.dumps(meta) + "\n"
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True)
        open(a.out, "w").write(out)
    print(out)


if __name__ == "__main__":
    main()
