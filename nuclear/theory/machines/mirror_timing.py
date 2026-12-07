"""Timing-only probe of the draft mirror-displacement kernel (13C / 13N).

Scope: FINAL.md section 3 of the 2026-12-07 Astra calculator GAN
(log/2026/12/2026-12-07-astrapair-gan-working-calculators/FINAL.md). This measures
cost, not physics. It builds Hamiltonian/norm tiles and throws them away. It never
solves the Hill-Wheeler problem and never touches a binding energy.

Source: repos/asymmetric-tensor/Nuclear Geometry/temp.py, byte-identical at upstream
d2bda8d (local 8ae18a7) and 01ada1f (sha256 8fdf34e9...). Lines 2477-2493 are a pasted
console log, so only lines 1..2476 are executed, with __name__ != "__main__" so main()
never runs.

What is reproduced from main() (cannot be imported, they are main() locals):
  temp.py 1713-1725  engine, IE coefficients, spinors, widths
  temp.py 1764-1766  sig_a0
  temp.py 2223-2243  b_ves() and the five bounded-width 13C packets
13N: species exchanged packet by packet (protons <-> neutrons, widths and spinors move
with their packets). prep_config (temp.py 471-479) recentres every packet on the
mass-weighted centre with M_P/M_N, so recentring by mass is done by the upstream code.

Tile: one call each of slater_ie_covariant, delta_t_box_unified and r2_ilam_cov on a
72-orientation slice for one packet pair (u, v), exactly the body of the loop in
run_full_k_cov (temp.py 1684-1699). Flags follow FINAL.md: use_ie4=True, need_c3=True,
nc_box=6, include_tan=True. NOTE: upstream main() calls the 13C solve with
use_ie4=False (temp.py 2244, positional). slater_ie_covariant computes the complete-3B
and IE4 Hamiltonians in the same pass (temp.py 1350-1352), so the flag only selects
which array is kept and does not change tile cost.

Doubled angular grid: n_az 6 -> 12, n_b_half 4 -> 8 (run_full_k_cov defaults used at
temp.py 2244 are 6, 4). Orientations = n_az^2 * 2 n_b_half * 2 parities = 4608, in 64
tiles of 72 (temp.py 1680: step = 72 unless n_az == 7).
"""

import argparse
import hashlib
import json
import os
import platform
import resource
import sys
import time
from pathlib import Path

CUT_LINE = 2476
ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "repos" / "asymmetric-tensor" / "Nuclear Geometry" / "temp.py"


def peak_rss_mib():
    r = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return r / (1024.0 * 1024.0) if sys.platform == "darwin" else r / 1024.0


def load_temp():
    raw = SRC.read_bytes()
    lines = raw.decode("utf-8").splitlines(keepends=True)
    cut = "".join(lines[:CUT_LINE])
    ns = {"__name__": "temp_defs_mirror_timing", "__file__": str(SRC)}
    exec(compile(cut, str(SRC), "exec"), ns)
    return ns, {
        "path": str(SRC.relative_to(ROOT)),
        "sha256_full": hashlib.sha256(raw).hexdigest(),
        "lines_full": len(lines),
        "cut_line": CUT_LINE,
        "sha256_cut": hashlib.sha256(cut.encode("utf-8")).hexdigest(),
    }


def build_setup(t):
    np = t["np"]
    t0 = time.perf_counter()
    eng = t["MultiWidthGCMEngine"](b_core=1.43)              # temp.py 1713
    t_eng = time.perf_counter() - t0
    ie = t["build_ie_coeffs"](eng)                           # 1714
    bc = eng.b_core
    up, dn = np.array([1.0, 0.0], complex), np.array([0.0, 1.0], complex)
    ux = (up + dn) / np.sqrt(2.0)                            # 1716-1717
    sp2 = np.array([up, dn])
    b2, b6 = np.full(2, bc), np.full(6, bc)
    c4 = eng.prep_config(np.zeros((2, 3)), b2, sp2, np.zeros((2, 3)), b2, sp2)
    f4 = t["orb_f_mats"](eng, c4)
    sig_a0 = float(np.real(np.linalg.inv(f4[0])[0, 0] - 1.0))  # 1764-1766
    eta = t["ETA_CAV_PKT"]

    def b_ves(r_d):                                          # 2223-2225
        sig_loc = 1.15 * np.exp(-((r_d - 1.25) / 1.45) ** 2)
        return float(bc * ((1.0 - eta * (sig_loc / (1.0 + sig_loc))) ** (-0.25)))

    mk = t["make_magic_aqcm_3alpha"]
    zq_a, sq_a = mk(1.12, 0.16)                              # 2227-2230
    zq_b, sq_b = mk(1.48, 0.12)
    zq_c, sq_c = mk(1.88, 0.09)
    c60, s60 = np.cos(np.pi / 3.0), np.sin(np.pi / 3.0)
    raw_13c = [                                              # 2232-2243
        (zq_a, b6, sq_a, np.vstack([zq_a, [[0.0, 0.0, 1.25]]]),
         np.append(b6, b_ves(1.25)), np.vstack([sq_a, [up]])),
        (zq_b, b6, sq_b, np.vstack([zq_b, [[0.0, 0.0, 1.55]]]),
         np.append(b6, b_ves(1.55)), np.vstack([sq_b, [up]])),
        (zq_b, b6, sq_b, np.vstack([zq_b, [[1.55 * c60, 1.55 * s60, 1.05]]]),
         np.append(b6, b_ves(1.85)), np.vstack([sq_b, [ux]])),
        (zq_b, b6, sq_b, np.vstack([zq_b, [[2.05 * c60, 2.05 * s60, 0.0]]]),
         np.append(b6, b_ves(2.05)), np.vstack([sq_b, [up]])),
        (zq_c, b6, sq_c, np.vstack([zq_c, [[1.85 * c60, 1.85 * s60, 1.25]]]),
         np.append(b6, b_ves(2.20)), np.vstack([sq_c, [ux]])),
    ]
    # Mirror: exchange species packet by packet (ours, FINAL.md section 3).
    raw_13n = [(zn, bn, spn, zp, bp, spp) for (zp, bp, spp, zn, bn, spn) in raw_13c]
    return eng, ie, sig_a0, {"13C": raw_13c, "13N": raw_13n}, t_eng


def euler_grid(t, n_az, n_b_half):
    """Same orientation list as run_full_k_cov (temp.py 1655-1668)."""
    np = t["np"]
    bq, _ = t["clustered_beta_grid"](n_b_half)
    alg = np.linspace(0.0, 2.0 * np.pi, n_az, endpoint=False)
    aa, ba, ga, pa = [], [], [], []
    for al in alg:
        for gm in alg:
            for bt in bq:
                for pr in (1.0, -1.0):
                    aa.append(al); ba.append(bt); ga.append(gm); pa.append(pr)
    return tuple(np.array(x) for x in (aa, ba, ga, pa))


def one_tile(t, eng, ie, sig_a0, cfgs, fms, u, v, grid, s0, step=72):
    """Body of run_full_k_cov's chunk loop (temp.py 1684-1699)."""
    av, bv, gv, pv = grid
    sl = slice(s0, s0 + step)
    n_s, hc3, hie4, v_l = t["slater_ie_covariant"](
        eng, ie, cfgs[u], fms[u], cfgs[v], fms[v], av[sl], bv[sl], gv[sl], pv[sl], True)
    dtb = t["delta_t_box_unified"](
        eng, cfgs[u], fms[u], cfgs[v], fms[v], av[sl], bv[sl], gv[sl], pv[sl], sig_a0, 6, True)
    r_p, i_l = t["r2_ilam_cov"](eng, cfgs[u], cfgs[v], av[sl], bv[sl], gv[sl], pv[sl])
    return len(n_s) + len(hie4) + len(dtb) + len(r_p) + len(i_l) + len(v_l) + len(hc3)


def run(args):
    t, src = load_temp()
    np = t["np"]
    t_setup0 = time.perf_counter()
    eng, ie, sig_a0, raws, t_eng = build_setup(t)
    grid = euler_grid(t, args.n_az, args.n_b_half)
    n_or = len(grid[0])
    n_tiles_pair = -(-n_or // 72)
    tile_starts = [0, (n_tiles_pair // 2) * 72, (n_tiles_pair - 1) * 72][: args.tiles_per_pair]

    rec = {"nuclei": {}, "n_orientations": n_or, "tiles_per_packet_pair": n_tiles_pair,
           "engine_init_s": t_eng}
    for nuc in args.nuclei:
        tp0 = time.perf_counter()
        cfgs = [eng.prep_config(*c) for c in raws[nuc]]
        fms = [t["orb_f_mats"](eng, c) for c in cfgs]
        t_prep = time.perf_counter() - tp0
        pairs = [(0, 0), (4, 4), (2, 2), (0, 1), (2, 4), (1, 3)]
        diag, off = [], []
        # warm-up tile (einsum path caches, BLAS init); recorded separately
        tw = time.perf_counter()
        one_tile(t, eng, ie, sig_a0, cfgs, fms, 0, 0, grid, 0)
        warm = time.perf_counter() - tw
        for (u, v) in pairs[: args.pairs]:
            for s0 in tile_starts:
                ts = time.perf_counter()
                one_tile(t, eng, ie, sig_a0, cfgs, fms, u, v, grid, s0)
                dt = time.perf_counter() - ts
                (diag if u == v else off).append({"u": u, "v": v, "s0": s0, "s": dt})
                print(f"[{nuc}] tile u={u} v={v} s0={s0:5d}  {dt:7.3f} s  rss {peak_rss_mib():8.1f} MiB",
                      flush=True)
        rec["nuclei"][nuc] = {
            "n_packets": len(cfgs), "n_p": len(cfgs[0][0]), "n_n": len(cfgs[0][3]),
            "prep_s": t_prep, "warmup_tile_s": warm, "diag": diag, "off": off,
            "diag_mean_s": float(np.mean([d["s"] for d in diag])) if diag else None,
            "off_mean_s": float(np.mean([d["s"] for d in off])) if off else None,
        }
    if args.full_default:
        # Cross-check: the real builder at the upstream 13C call (temp.py 2244, default
        # grid n_az=6, n_b_half=4: 576 orientations, 8 tiles/pair, 15 pairs = 120 tiles).
        # Matrices are discarded; solve_hw_spectrum is deliberately not called.
        for nuc in args.full_default:
            tf = time.perf_counter()
            out = t["run_full_k_cov"](eng, ie, raws[nuc], [(0.5, -1)], sig_a0, 6,
                                      True, True, True, 6, 4)
            rec.setdefault("full_default", {})[nuc] = {
                "wall_s": time.perf_counter() - tf, "tiles": 120,
                "matrix_shape": list(out[0][0].shape), "peak_rss_mib_after": peak_rss_mib()}
            print(f"[{nuc}] run_full_k_cov default grid: {rec['full_default'][nuc]['wall_s']:.1f} s",
                  flush=True)
            del out
    rec["setup_total_s"] = time.perf_counter() - t_setup0
    rec["peak_rss_mib"] = peak_rss_mib()
    return src, rec


def host_info():
    info = {"hostname": platform.node(), "system": platform.system(), "machine": platform.machine(),
            "python": platform.python_version(), "cpu_count": os.cpu_count()}
    try:
        import numpy, scipy
        info["numpy"], info["scipy"] = numpy.__version__, scipy.__version__
    except Exception:  # pragma: no cover
        pass
    try:
        if sys.platform == "darwin":
            import subprocess
            info["cpu"] = subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"]).decode().strip()
            info["mem_gib"] = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"])) / 2 ** 30
        else:
            for ln in open("/proc/cpuinfo"):
                if ln.startswith("model name"):
                    info["cpu"] = ln.split(":", 1)[1].strip(); break
            for ln in open("/proc/meminfo"):
                if ln.startswith("MemTotal"):
                    info["mem_gib"] = int(ln.split()[1]) / 2 ** 20; break
        info["loadavg_start"] = os.getloadavg()
    except Exception as e:  # pragma: no cover
        info["host_err"] = repr(e)
    info["threads_env"] = {k: os.environ.get(k) for k in
                           ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
                            "MKL_NUM_THREADS")}
    return info


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--nuclei", nargs="+", default=["13C", "13N"])
    ap.add_argument("--n-az", type=int, default=12)
    ap.add_argument("--n-b-half", type=int, default=8)
    ap.add_argument("--pairs", type=int, default=6, help="packet pairs to sample (3 diag then 3 off)")
    ap.add_argument("--tiles-per-pair", type=int, default=2)
    ap.add_argument("--full-default", nargs="*", default=[],
                    help="also time run_full_k_cov at the upstream default grid for these nuclei")
    ap.add_argument("--tag", default="")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    t0 = time.time()
    host = host_info()
    src, rec = run(args)
    out = {"tool": "nuclear/theory/machines/mirror_timing.py", "tag": args.tag,
           "argv": sys.argv[1:], "host": host, "source": src,
           "grid": {"n_az": args.n_az, "n_b_half": args.n_b_half},
           "flags": {"use_ie4": True, "need_c3": True, "nc_box": 6, "include_tan": True},
           "wall_s": time.time() - t0, **rec}
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(out, indent=1))
    print(json.dumps({k: out[k] for k in ("wall_s", "peak_rss_mib", "tiles_per_packet_pair")}))
    for nuc, r in out["nuclei"].items():
        print(nuc, "diag mean", r["diag_mean_s"], "off mean", r["off_mean_s"])


if __name__ == "__main__":
    main()
