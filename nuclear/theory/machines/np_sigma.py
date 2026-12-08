#!/usr/bin/env python3
"""Neutron-proton total cross-section replay of the M03 interaction at upstream d2bda8d.

Archive task: .tasks/task-nuclear-calc-np-archive.md; plan: FINAL.md section 2 of
log/2026/12/2026-12-07-astrapair-gan-working-calculators/. No parameter is fitted here.

Upstream (read-only, Binyamin's):
  M03 = repos/asymmetric-tensor/Nuclear Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py
  at d2bda8d (byte-identical at 01ada1f; the sha256 below is asserted before use).
  Interaction bank M03:118-135; the A = 2 radial operator M03:274-304 (position-dependent
  pocket kinetic term, coupled 3S1-3D1 with tensor), singlet operator M03:336-356.

Ours (this project's extension, not in the upstream source):
  * positive-energy solutions of exactly those finite-difference operators, with the
    outermost mesh point fixed and the interior solved (extending M03:336-356 / 407-422);
  * matching at the last two mesh points to free Riccati-Bessel waves; the triplet
    K-matrix K = -B A^-1 is symmetrised and diagonalised to give eigenphases d1, d2;
  * sigma = pi/k^2 [sin^2 ds + 3 (sin^2 d1 + sin^2 d2)]  (S and coupled S-D waves only;
    P waves omitted; the audit (91-audit.md) estimated them < 1e-4 b at the endpoints);
  * E_cm = E_lab M_p / (M_p + M_n), k^2 = E_cm / (hbar^2 / 2 mu), non-relativistic as in
    M03's own P-wave routine (M03:408-409);
  * Gaussian resolution folding of point predictions with the experiments' stated widths.

Run (needs numpy and scipy):
  uv run --no-project --with numpy --with scipy python3 nuclear/theory/machines/np_sigma.py
Writes nuclear/theory/results/np-sigma-replay.csv and np-sigma-replay-metrics.json.
"""

import csv
import hashlib
import importlib.util
import json
import math
import platform
import resource
import sys
import time
from pathlib import Path

import numpy as np
from scipy.interpolate import CubicSpline
from scipy.linalg import eig_banded, solve_banded
from scipy.special import spherical_jn, spherical_yn

ROOT = Path(__file__).resolve().parents[3]
M03_PATH = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py"
M03_SHA256_D2BDA8D = "6cdebff4e825d0caae28c0acb7830b6dbe7b209b3e99e884c962ec2b550fdd6a"
REF = ROOT / "nuclear/cards/data/reference"
OUT = ROOT / "nuclear/theory/results"

# Meshes (points, outer radius fm). M03's own grid is linspace(0.02, 24, 960) (M03:274).
MESHES = [(960, 24.0), (1920, 24.0), (1920, 48.0), (3840, 48.0), (7680, 48.0)]
BASE, REFINED = (960, 24.0), (3840, 48.0)


def load_m03():
    raw = M03_PATH.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != M03_SHA256_D2BDA8D:
        sys.exit(f"M03 at {M03_PATH} is not the d2bda8d file (sha256 {sha})")
    spec = importlib.util.spec_from_file_location("m03_d2bda8d", M03_PATH)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # main() is guarded by __name__
    return mod


class A2Operator:
    """M03:274-304 / 336-344 finite-difference operators on linspace(0.02, r_max, n)."""

    def __init__(self, m, n, r_max):
        meta, betas, al5, fits, sog = m.unpack_step12_bank()
        self.m = m
        rf = np.linspace(0.02, r_max, n)
        dr = rf[1] - rf[0]
        self.rf, self.dr, self.n = rf, dr, n
        self.hb2 = m.HB2_2MU_NP
        vc = m.eval_sog_radial(rf, betas, sog["VC_pn_ev"])
        vt = m.eval_sog_radial(rf, betas, sog["VT_pn_ev"])
        vt[0] = 0.0
        v0 = m.eval_sog_radial(rf, betas, sog["V0_pn_ev"])

        def pocket(r_arr):
            g5 = np.exp(-(r_arr[:, None] ** 2) * al5[None, :])
            s_ab = np.maximum(0.0, g5 @ fits["s_pn"])
            f2 = 1.0 / (1.0 + s_ab)
            return f2, 2.0 * (g5 @ (al5 * fits["s_pn"])) * (f2 ** 2)

        f2, df2 = pocket(rf)
        r_mid = np.concatenate([[0.5 * dr], 0.5 * (rf[:-1] + rf[1:]), [rf[-1] + 0.5 * dr]])
        f2m, _ = pocket(r_mid)
        fl, fr = f2m[:-1], f2m[1:]
        kd = self.hb2 / dr ** 2
        t_s = kd * (fl + fr) + self.hb2 * df2
        t_d = t_s + 6.0 * self.hb2 * f2 / rf ** 2
        self.off = -kd * fr[:-1]                 # coupling i <-> i+1, same in every channel
        self.diag_s = t_s + vc
        self.diag_d = t_d + vc - 2.0 * vt
        self.coup = np.sqrt(8.0) * vt
        self.diag_1s0 = t_s + v0
        self.tail = {"f2_minus_1": float(abs(f2[-1] - 1.0)),
                     "vc": float(abs(vc[-1])), "vt": float(abs(vt[-1])), "v0": float(abs(v0[-1]))}

    # -- calibration observables (no predictive credit) --------------------------------
    def deuteron(self):
        n = self.n
        ab = np.zeros((3, 2 * n))
        ab[0, 0::2], ab[0, 1::2] = self.diag_s, self.diag_d
        ab[1, 0::2] = self.coup
        ab[2, 0:-2:2], ab[2, 1:-2:2] = self.off, self.off
        ev = eig_banded(ab, lower=True, eigvals_only=True, select="i", select_range=(0, 0))
        return float(ev[0])

    def a_np(self):
        """Exactly M03:336-351 (zero-energy singlet, linear tail extrapolation)."""
        n, rf, dr = self.n, self.rf, self.dr
        m_in = n - 1
        ab = np.zeros((3, m_in))
        ab[0, 1:], ab[2, :-1] = self.off[:-1], self.off[:-1]
        ab[1, :] = self.diag_1s0[:-1]
        rhs = np.zeros(m_in)
        rhs[-1] = -self.off[-1]
        u = np.append(solve_banded((1, 1), ab, rhs), 1.0)
        du = (u[-1] - u[-3]) / (2.0 * dr)
        return float(rf[-2] - u[-2] / du)

    # -- positive energy (ours) ----------------------------------------------------------
    def _match(self, k, ell, u1, u2):
        r1, r2 = self.rf[-2], self.rf[-1]
        x1, x2 = k * r1, k * r2
        mat = np.array([[x1 * spherical_jn(ell, x1), x1 * spherical_yn(ell, x1)],
                        [x2 * spherical_jn(ell, x2), x2 * spherical_yn(ell, x2)]])
        return np.linalg.solve(mat, np.array([u1, u2]))  # (a, b): u = a jhat + b (kr y)

    def singlet_phase(self, e_cm):
        n = self.n
        m_in = n - 1
        ab = np.zeros((3, m_in))
        ab[0, 1:], ab[2, :-1] = self.off[:-1], self.off[:-1]
        ab[1, :] = self.diag_1s0[:-1] - e_cm
        rhs = np.zeros(m_in)
        rhs[-1] = -self.off[-1]
        u = np.append(solve_banded((1, 1), ab, rhs), 1.0)
        k = math.sqrt(e_cm / self.hb2)
        a, b = self._match(k, 0, u[-2], u[-1])
        return math.atan2(-b, a)

    def triplet_eigenphases(self, e_cm):
        n = self.n
        size = 2 * n
        ab = np.zeros((5, size))  # solve_banded (2, 2) layout: ab[2 + i - j, j] = A[i, j]
        diag = np.empty(size)
        diag[0::2], diag[1::2] = self.diag_s - e_cm, self.diag_d - e_cm
        ab[2, :] = diag
        # on-site S-D coupling: A[2i+1, 2i] = A[2i, 2i+1] = coup[i]
        ab[3, 0::2] = self.coup          # (row 2i+1, col 2i)
        ab[1, 1::2] = self.coup          # (row 2i, col 2i+1)
        # neighbour coupling: A[2i+2, 2i] = A[2i, 2i+2] = off[i]
        ab[4, 0:-2] = np.repeat(self.off, 2)
        ab[0, 2:] = np.repeat(self.off, 2)
        # replace the last two rows by boundary conditions u_{n-1}, w_{n-1} = given
        for row in (size - 2, size - 1):
            for col in range(max(0, row - 2), min(size, row + 3)):
                ab[2 + row - col, col] = 0.0
            ab[2, row] = 1.0
        rhs = np.zeros((size, 2))
        rhs[-2, 0], rhs[-1, 1] = 1.0, 1.0
        sol = solve_banded((2, 2), ab, rhs)
        u, w = sol[0::2], sol[1::2]
        k = math.sqrt(e_cm / self.hb2)
        amat, bmat = np.zeros((2, 2)), np.zeros((2, 2))
        for c in range(2):
            amat[0, c], bmat[0, c] = self._match(k, 0, u[-2, c], u[-1, c])
            amat[1, c], bmat[1, c] = self._match(k, 2, w[-2, c], w[-1, c])
        kmat = -bmat @ np.linalg.inv(amat)
        asym = float(abs(kmat[0, 1] - kmat[1, 0]) / max(1e-300, abs(kmat).max()))
        ev = np.linalg.eigvalsh(0.5 * (kmat + kmat.T))
        return np.arctan(ev), asym

    def sigma_b(self, e_lab_mev):
        m = self.m
        e_cm = (m.M_P / (m.M_P + m.M_N)) * e_lab_mev
        k2 = e_cm / self.hb2
        ds = self.singlet_phase(e_cm)
        (d1, d2), asym = self.triplet_eigenphases(e_cm)
        sig_fm2 = math.pi / k2 * (math.sin(ds) ** 2 + 3.0 * (math.sin(d1) ** 2 + math.sin(d2) ** 2))
        return sig_fm2 / 100.0, {"ds": ds, "d1": d1, "d2": d2, "k_asym": asym}


def zero_range_sigma_b(m, e_lab_mev, a_s, e_d):
    """Instantaneous zero-range control (FINAL.md section 2): a_s = a_np, a_t = hbar/sqrt(2 mu |E_d|)."""
    e_cm = (m.M_P / (m.M_P + m.M_N)) * e_lab_mev
    k2 = e_cm / m.HB2_2MU_NP
    a_t = 1.0 / math.sqrt(abs(e_d) / m.HB2_2MU_NP)
    return math.pi * (1.0 / (k2 + 1.0 / a_s ** 2) + 3.0 / (k2 + 1.0 / a_t ** 2)) / 100.0


def read_csv(path):
    rows = [ln for ln in path.read_text().splitlines() if ln and not ln.startswith("#")]
    return list(csv.DictReader(rows))


def endf_interp(e_ev, table):
    xs, ys = table
    i = int(np.searchsorted(xs, e_ev)) - 1
    i = min(max(i, 0), len(xs) - 2)
    t = (e_ev - xs[i]) / (xs[i + 1] - xs[i])
    return ys[i] + t * (ys[i + 1] - ys[i])   # INT=2 (lin-lin) holds for these points


def fold(fun, e0, fwhm, npts=41):
    """Gaussian fold of fun(E) about e0; width given as FWHM; +-4 sigma Gauss-Hermite-free grid."""
    if fwhm <= 0:
        return fun(e0)
    sig = fwhm / (2.0 * math.sqrt(2.0 * math.log(2.0)))
    xs = np.linspace(-4.0, 4.0, npts)
    wts = np.exp(-0.5 * xs ** 2)
    wts /= wts.sum()
    return float(sum(w * fun(e0 + x * sig) for w, x in zip(wts, xs)))


def clement_fwhm_mev(m, e_mev, ns_per_m=0.2):
    """dE/E = 2 dt/t for TOF; t/L = 1/v. 0.2 ns/m is EXFOR 10173003 COMMON EN-RSL."""
    gam = 1.0 + e_mev / m.M_N
    beta = math.sqrt(1.0 - 1.0 / gam ** 2)
    v_m_per_ns = beta * m.C_M_S * 1e-9
    # relativistic: dE = m gamma^3 beta^2 (dv/v); dv/v = dt/t
    de = m.M_N * gam ** 3 * beta ** 2 * (ns_per_m * v_m_per_ns)
    return de


def score(pred, data, err):
    pred, data, err = map(np.asarray, (pred, data, err))
    rel = np.abs(pred - data) / data
    return {"median_abs_rel_pct": float(100 * np.median(rel)),
            "mean_signed_rel_pct": float(100 * np.mean((pred - data) / data)),
            "within_2err": int(np.sum(np.abs(pred - data) <= 2.0 * err)),
            "rows_pred_high": int(np.sum(pred > data)), "rows": int(len(data))}


def main():
    t0 = time.time()
    cpu0 = time.process_time()
    m = load_m03()

    # M03's own A = 2 routine, untouched, as an independent check of the calibration replay.
    meta, betas, al5, fits, sog = m.unpack_step12_bank()
    _, _, _, t_rot = m.verify_a1_virial_csb()
    a2_up = m.run_a2_scattering_capture_and_pwave(meta, betas, al5, fits, sog, t_rot)

    daub = read_csv(REF / "np-sigma-daub-14356002.csv")
    clem = read_csv(REF / "np-sigma-clement-10173003.csv")
    endf_rows = read_csv(REF / "np-sigma-endf-b71-h1-mf3-mt1.csv")
    endf = (np.array([float(r["e_lab_ev"]) for r in endf_rows]),
            np.array([float(r["sigma_b"]) for r in endf_rows]))

    roster = ([("daub", float(r["e_lab_kev"]) / 1000.0, float(r["sigma_b"]), float(r["err_t_b"]),
                float(r["en_rsl_kev"]) / 1000.0) for r in daub] +
              [("clement", float(r["e_lab_mev"]), float(r["sigma_b"]), float(r["err_s_b"]),
                clement_fwhm_mev(m, float(r["e_lab_mev"]))) for r in clem])

    ops, calib, point = {}, {}, {}
    for mesh in MESHES:
        op = A2Operator(m, *mesh)
        ops[mesh] = op
        calib[mesh] = {"e_d_mev": op.deuteron(), "a_np_fm": op.a_np(), "tail": op.tail}
        vals, phases, kasym = [], [], 0.0
        for _, e, *_ in roster:
            s, ph = op.sigma_b(e)
            vals.append(s)
            phases.append(ph)
            kasym = max(kasym, ph["k_asym"])
        point[mesh] = np.array(vals)
        calib[mesh]["sigma_155kev_b"] = op.sigma_b(0.155)[0]
        calib[mesh]["max_kmatrix_asym"] = kasym
        # low-energy consistency of the positive-energy path with M03's a_np: k cot ds -> -1/a
        e_small = 1e-7
        ds = op.singlet_phase(e_small * m.M_P / (m.M_P + m.M_N))
        k_small = math.sqrt(e_small * m.M_P / (m.M_P + m.M_N) / op.hb2)
        calib[mesh]["a_np_from_phase_fm"] = -math.tan(ds) / k_small

    base, ref = point[BASE], point[REFINED]
    mesh_shift = {f"{n}/{r:g}": float(np.max(np.abs(point[(n, r)] / ref - 1.0)) * 100)
                  for (n, r) in MESHES}
    # Continuum-limit estimate at r_max = 48 fm: spacings 0.025, 0.0125, 0.00625 fm.
    s1, s2, s3 = point[(1920, 48.0)], point[(3840, 48.0)], point[(7680, 48.0)]
    with np.errstate(divide="ignore", invalid="ignore"):
        order = np.log2(np.abs((s1 - s2) / (s2 - s3)))
    p_obs = float(np.nanmedian(order))
    rich = s3 + (s3 - s2) / (2.0 ** p_obs - 1.0)   # Richardson with the observed order

    def rich_scalar(key):
        c1, c2, c3 = (calib[(nn, 48.0)][key] for nn in (1920, 3840, 7680))
        p_k = math.log2(abs((c1 - c2) / (c2 - c3)))
        return c3 + (c3 - c2) / (2.0 ** p_k - 1.0), p_k
    mesh_continuum = {
        "observed_order_median": float(np.nanmedian(order)),
        "observed_order_range": [float(np.nanmin(order)), float(np.nanmax(order))],
        "max_abs_shift_base_vs_richardson_pct": float(100 * np.max(np.abs(base / rich - 1))),
        "max_abs_shift_refined_vs_richardson_pct": float(100 * np.max(np.abs(ref / rich - 1))),
        "e_d_richardson_mev_and_order": rich_scalar("e_d_mev"),
        "a_np_richardson_fm_and_order": rich_scalar("a_np_fm"),
        "sigma_155kev_richardson_b_and_order": rich_scalar("sigma_155kev_b"),
    }

    # Folding uses the refined mesh. Two width readings: stated width as FWHM (primary), and
    # as Gaussian sigma (2.355x wider; a bound for the unstated convention).
    # M03 is evaluated exactly on a 2.5 keV grid and folded through a cubic spline; the
    # spline is checked against the exact roster values below.
    op = ops[REFINED]
    grid = np.arange(0.120, 0.6801, 0.0025)
    spline = CubicSpline(grid, [op.sigma_b(e)[0] for e in grid])

    def m03_fun(e):
        return float(spline(e))

    def endf_fun(e):
        return endf_interp(e * 1e6, endf)

    spline_err_pct = float(100 * max(abs(m03_fun(e) / ref[i] - 1) for i, (_, e, *_r) in enumerate(roster)))
    rows_out, by_exp = [], {}
    for i, (exp, e, sig, err, w) in enumerate(roster):
        rec = {"experiment": exp, "e_lab_mev": e, "sigma_exp_b": sig, "err_b": err, "fwhm_mev": w,
               "m03_point_b": float(ref[i]), "m03_point_base_mesh_b": float(base[i]),
               "m03_mesh_shift_pct": float(100 * (base[i] / ref[i] - 1)),
               "m03_point_7680_48_b": float(s3[i]), "m03_richardson_b": float(rich[i]),
               "m03_fold_fwhm_b": fold(m03_fun, e, w),
               "m03_fold_sigma_b": fold(m03_fun, e, w * 2.0 * math.sqrt(2.0 * math.log(2.0))),
               "endf_point_b": endf_fun(e), "endf_fold_fwhm_b": fold(endf_fun, e, w),
               "endf_fold_sigma_b": fold(endf_fun, e, w * 2.0 * math.sqrt(2.0 * math.log(2.0))),
               "zero_range_b": zero_range_sigma_b(m, e, calib[BASE]["a_np_fm"], calib[BASE]["e_d_mev"])}
        rows_out.append(rec)
        by_exp.setdefault(exp, []).append(rec)

    scores = {}
    for exp, recs in by_exp.items():
        d = [r["sigma_exp_b"] for r in recs]
        er = [r["err_b"] for r in recs]
        sc = {}
        for col in ("m03_point_b", "m03_point_base_mesh_b", "m03_richardson_b",
                    "m03_fold_fwhm_b", "m03_fold_sigma_b",
                    "endf_point_b", "endf_fold_fwhm_b", "endf_fold_sigma_b", "zero_range_b"):
            sc[col] = score([r[col] for r in recs], d, er)
        if exp == "daub":  # systematic-sensitivity check from 91-audit.md, not a correction
            d2 = [x * (1 - 0.0035) for x in d]
            sc["shift_-0.35pct"] = {c: score([r[c] for r in recs], d2, er)
                                    for c in ("m03_point_b", "endf_point_b")}
        sc["fold_max_abs_change_pct"] = {
            "m03_fwhm": float(max(abs(r["m03_fold_fwhm_b"] / r["m03_point_b"] - 1) for r in recs) * 100),
            "m03_sigma": float(max(abs(r["m03_fold_sigma_b"] / r["m03_point_b"] - 1) for r in recs) * 100),
            "endf_fwhm": float(max(abs(r["endf_fold_fwhm_b"] / r["endf_point_b"] - 1) for r in recs) * 100)}
        sc["e_range_mev"] = [min(r["e_lab_mev"] for r in recs), max(r["e_lab_mev"] for r in recs)]
        sc["fwhm_range_kev"] = [1000 * min(r["fwhm_mev"] for r in recs), 1000 * max(r["fwhm_mev"] for r in recs)]
        scores[exp] = sc

    metrics = {
        "m03_sha256": M03_SHA256_D2BDA8D,
        "upstream_m03_run_a2": {"e_d_mev": a2_up["e_d"], "a_np_fm": a2_up["a_np"]},
        "calibration_by_mesh": {f"{n}/{r:g}": v for (n, r), v in calib.items()},
        "max_roster_shift_vs_3840_48_pct": mesh_shift,
        "mesh_continuum": mesh_continuum,
        "fold_spline_max_err_pct": spline_err_pct,
        "scores": scores,
        "host": platform.node(), "wall_s": time.time() - t0, "cpu_s": time.process_time() - cpu0,
        "peak_rss_mib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        / (1024.0 ** 2 if sys.platform == "darwin" else 1024.0),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "np-sigma-replay-metrics.json").write_text(json.dumps(metrics, indent=1) + "\n")
    with open(OUT / "np-sigma-replay.csv", "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows_out[0]))
        wr.writeheader()
        for r in rows_out:
            wr.writerow({k: (f"{v:.6g}" if isinstance(v, float) else v) for k, v in r.items()})
    print(json.dumps({k: metrics[k] for k in ("upstream_m03_run_a2", "max_roster_shift_vs_3840_48_pct", "mesh_continuum", "fold_spline_max_err_pct", "host", "peak_rss_mib",
                                              "wall_s", "cpu_s")}, indent=1))
    for mesh, c in calib.items():
        print(mesh, {k: v for k, v in c.items() if k != "tail"})
    for exp, sc in scores.items():
        print(exp, json.dumps(sc, indent=1))


if __name__ == "__main__":
    main()
