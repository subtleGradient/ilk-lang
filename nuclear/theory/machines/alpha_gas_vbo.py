#!/usr/bin/env python3
"""Machine #2 step 1: tabulate the theory's 2-alpha potential V_BO(R) on a dense mesh.

What this evaluates (Module 04 at the pin, run_section20_covariant_closure, L3122-3172):
for each alpha-alpha separation R a two-alpha "dumbbell" Slater configuration (b_core = 1.43
fm, four nucleons per alpha centre) is built and its J = 0 projected diagonal energy is taken
with the covariant inclusion-exclusion kernel plus the two box-inertia corrections:

    E(R) = <H_c3 + dT_box_cm + dT_gordon_perp + V_LS>_J=0 / <1>_J=0       (beta quadrature, 16+16)
    e(R) = E(R) - 2 E_alpha,   E_alpha = same kernel on one alpha at rest

Upstream then shifts e(R) by its value at the last of 15 mesh points (R = 12.42 fm) and sets
V = 0 beyond. We do NOT repair upstream: this driver imports the pinned Module 04 file
unmodified as a library (the kernel functions ARE the theory's equations; re-deriving a
1000-line Slater/GCM engine would add our errors, not remove his) and only changes the mesh.
The shift/asymptote choice is made later, in alpha_gas.py, and is recorded there (A-AG-2).

    python3 alpha_gas_vbo.py --m04 PATH/trefoil_04_part2_quantum_gcm_z3_to_z7.py --out vbo.json

Needs numpy + scipy (run on tosh/cake: ~0.2 s per mesh point).
"""
import argparse
import hashlib
import importlib.util
import json
import platform
import socket
import sys
import time

import numpy as np


def load_m04(path):
    spec = importlib.util.spec_from_file_location("m04", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)       # module body only defines constants/functions
    return mod


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--m04", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--rmin", type=float, default=0.30)
    ap.add_argument("--rmax", type=float, default=30.0)
    ap.add_argument("--dr", type=float, default=0.10)
    ap.add_argument("--nbeta", type=int, default=16, help="clustered_beta_grid half-size (upstream 16)")
    a = ap.parse_args(argv)
    t0 = time.time()
    m = load_m04(a.m04)
    sha = hashlib.sha256(open(a.m04, "rb").read()).hexdigest()

    # --- verbatim setup from run_section20_covariant_closure (L3122-3141) ---
    eng = m.MultiWidthGCMEngine(b_core=1.43)
    ie = m.build_ie_coeffs(eng)
    bc = eng.b_core
    up, dn = np.array([1.0, 0.0], complex), np.array([0.0, 1.0], complex)
    sp2, sp4 = np.array([up, dn]), np.array([up, dn, up, dn])
    b2, b4 = np.full(2, bc), np.full(4, bc)
    c4 = eng.prep_config(np.zeros((2, 3)), b2, sp2, np.zeros((2, 3)), b2, sp2)
    f4 = m.orb_f_mats(eng, c4)
    sig_a0 = float(np.real(np.linalg.inv(f4[0])[0, 0] - 1.0))
    za, pa = np.array([0.0]), np.array([1.0])
    n4, h4_a, _, vl4 = m.slater_ie_covariant(eng, ie, c4, f4, c4, f4, za, za, za, pa)
    e_4he = float(np.real((h4_a[0] + vl4[0]) / n4[0]))

    # --- per-point body of L3155-3171, on our mesh ---
    upstream_mesh = [1.50 + 0.78 * k for k in range(15)]
    dense = list(np.round(np.arange(a.rmin, a.rmax + 1e-9, a.dr), 6))
    mesh = sorted(set([round(r, 6) for r in upstream_mesh] + dense))
    bq8, wq8 = m.clustered_beta_grid(a.nbeta)
    av8, pv8 = np.zeros_like(bq8), np.ones_like(bq8)
    w8_0 = 0.5 * wq8
    rows = []
    for r in mesh:
        cfg = eng.prep_config(m.make_2alpha_dumbbell(r), b4, sp4, m.make_2alpha_dumbbell(r), b4, sp4)
        fm = m.orb_f_mats(eng, cfg)
        ns, hc3, _, vl = m.slater_ie_covariant(eng, ie, cfg, fm, cfg, fm, av8, bq8, av8, pv8)
        dtb = m.delta_t_box_cm(eng, cfg, fm, cfg, fm, av8, bq8, av8, pv8, sig_a0)
        dgs, _ = m.delta_t_gordon_perp(eng, cfg, fm, cfg, fm, av8, bq8, av8, pv8)
        den = np.sum(w8_0 * ns)
        parts = {k: float(np.real(np.sum(w8_0 * v) / den)) for k, v in
                 (("hc3", hc3), ("dt_box_cm", dtb), ("dt_gordon_perp", dgs), ("v_ls", vl))}
        e = sum(parts.values()) - 2.0 * e_4he
        rows.append({"R": r, "e": e, "norm_J0": float(np.real(den)), **parts})
        print(f"R={r:7.3f}  e(R)-2Ea={e:+10.5f}", file=sys.stderr, flush=True)
    doc = {
        "what": "2-alpha J=0 projected diagonal energy minus 2 E_alpha, Module 04 kernel, no shift",
        "m04_sha256": sha, "e_4he": e_4he, "sig_a0": sig_a0, "nbeta_half": a.nbeta,
        "upstream_mesh": upstream_mesh,
        "host": socket.gethostname(), "platform": platform.platform(),
        "python": sys.version.split()[0], "numpy": np.__version__,
        "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(t0)),
        "wall_seconds": round(time.time() - t0, 1),
        "rows": rows,
    }
    with open(a.out, "w") as fh:
        json.dump(doc, fh, indent=1)


if __name__ == "__main__":
    main()
