"""Build data/assemblies.json: nuclei as several (2,3) trefoils, placed the way the paper's own code places them.

    tools/ilk-remote tosh --lane wallchart-asm --detach -- ilk-python proto/clebsch/wallchart/build_assemblies.py capture
    tools/ilk-remote fetch tosh JOB --fetch proto/clebsch/wallchart/data/assemblies_capture.json
    uv run --no-project --with numpy python proto/clebsch/wallchart/build_assemblies.py      # build: light, seconds

`capture` is heavy (about 10 to 20 minutes; Module 05 dominates) and belongs on tosh or cake. It imports the
upstream modules from repos/asymmetric-tensor/Nuclear Geometry/ unchanged, runs only the sections that place
trefoils, and records each final (post-optimisation) placement. Nothing is copied out of the modules:
  * Module 02 (static cuts): build_seed_blocks (2H, 3H, 3He, 4He) and every architecture of sections 11 and 12
    (6Li ... 14N), recorded by wrapping run_opt, which every row calls once with its final x.
  * Module 01 (part 1): sections 6 and 8 (3H, 3He, 4He, 4n) and section 9 (8Be, 9Be, 12C, three 16O, four 11Li),
    recorded with sys.setprofile on returns of eval_exact_contact_assembly called directly by the section
    (the minimiser's own calls come from lambdas and are skipped).
  * Module 05: stage 2A macro-core winners (alpha centres in fm), read from its _TOURNAMENT_WINNERS cache.

`build` reads the capture and writes data/assemblies.json: per nuclide, variants; per variant, trefoils with
centre (fm), frame (columns e1, e2, e3 = spin axis), quaternion, b_u, kind, L (fm), tube radius (fm), plus
provenance, paper line references, an OURS list (our choices) and questions for Binyamin. It also checks that
every frame is a proper rotation (one chirality throughout) and that no two trefoils link (Gauss integral).
"""
import importlib.util
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
NG = ROOT / "repos" / "asymmetric-tensor" / "Nuclear Geometry"
TEX = "repos/asymmetric-tensor/Nuclear Geometry/Nuclear Geometry.tex"
M01 = "trefoil_01_part1_hadron_and_static_suite.py"
M02 = "trefoil_02_static_cuts_and_scission_paths.py"
M05 = "trefoil_05_supernucleon_periodic_ladder.py"
UPSTREAM = "asymmetric-tensor upstream 22b2b43"
CAPTURE = HERE / "data" / "assemblies_capture.json"
OUT = HERE / "data" / "assemblies.json"

R0_U, A_U = 3.0 / 5.0, 2.0 / 5.0                       # tex l.189 (eq:exact_cube_constants)
B_U = {"p": math.sqrt(2.0) / 6.0, "n": math.sqrt(2.0) / 3.0}   # tex l.189, l.227


def load(name):
    spec = importlib.util.spec_from_file_location(name.split(".")[0], NG / name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def arr(x):
    return np.asarray(x, float).tolist()


def node_record(name, ip, centre, rf, sx, gm, frame_fn):
    rm = frame_fn(np.asarray(sx, float), np.asarray(rf, float), float(gm))
    return {"name": name, "kind": "p" if ip else "n", "centre": arr(centre), "ref_e2": arr(rf), "spin": arr(sx),
            "gamma": float(gm), "frame": arr(rm)}


# ------------------------------------------------------------------------------------------------------ capture
def capture_m02():
    m = load(M02)
    rp0, tp0 = m.build_arclength_tube(m.B_U_P, m.L_P, m.N_S)
    rn0, tn0 = m.build_arclength_tube(m.B_U_N, m.L_N, m.N_S)
    blks, seed_meta = m.build_seed_blocks(rp0, tp0, rn0, tn0)
    seeds = {k: [node_record(nm, ip, pos, rf, sx, gm, m.frame_from_z_and_ref) for nm, ip, pos, rf, sx, gm in v]
             for k, v in blks.items()}

    rows, order = [], []
    orig = m.run_opt

    def run_opt(fn_spec, seeds_, rp0_, tp0_, rn0_, tn0_, maxit=45):
        res, x = orig(fn_spec, seeds_, rp0_, tp0_, rn0_, tn0_, maxit)
        nucs, _ = fn_spec(x)
        cms = res[9]
        rows.append({"V_static_MeV": float(res[0]), "x_opt": arr(x), "R_cm_fm": float(res[6]),
                     "min_d_over_rsum": float(res[8]),
                     "trefoils": [dict(node_record(n[0], n[1], cms[k], n[5], n[6], n[7], m.frame_from_z_and_ref),
                                       block=n[2]) for k, n in enumerate(nucs)]})
        return res, x

    class Seq(list):
        def __init__(self, key):
            super().__init__()
            self.key = key

        def append(self, item):
            order.append((self.key, item["arch"]))
            super().append(item)

    class Tour(dict):
        def setdefault(self, key, default=None):
            if key not in self:
                self[key] = Seq(key)
            return self[key]

    m.run_opt = run_opt
    registry = {"seed_blocks": seed_meta, "tournaments": Tour(), "rearrangement_paths": {}}
    m.run_sec11_lithium_rings_and_12c(blks, rp0, tp0, rn0, tn0, registry)
    m.run_sec12_be9_b10_c14_tournaments(blks, rp0, tp0, rn0, tn0, registry)
    m.run_opt = orig
    assert len(order) == len(rows)
    for (key, arch), row in zip(order, rows):
        row["key"], row["arch"] = key, arch
    scales = {"L_p": float(m.L_P), "L_n": float(m.L_N), "r_tp": float(m.R_TP), "r_tn": float(m.R_TN)}
    return {"scales": scales, "seed_meta": {k: float(v) for k, v in seed_meta.items()}, "seeds": seeds, "rows": rows}


def capture_m01():
    m = load(M01)
    st_p = m.build_unit_radius_state(m.B_U_P, 1440)
    st_n = m.build_unit_radius_state(m.B_U_N, 1440)
    rst_n, _ = m.gonzalez_maddocks_exact_thickness(st_n)
    rst_p, _ = m.gonzalez_maddocks_exact_thickness(st_p)
    sc = m.compute_v32_relaxed_scales(st_p, st_n, rst_p, rst_n)
    # Module 02's header gives these as Module 01's section-4 static baseline; r2_ep is Module 02's 0.8195^2.
    # Running Module 01's own calibration needs its section-3 BEM (heavy); see OURS in build().
    couplings = (265.97, 506.16, 21.82, 37.92, 0.8195 ** 2)
    d_cat, del_cat = m.run_sec6_contact_spectrum(sc, couplings)
    nds_h3, nds_he4, nds_4n = m.run_sec8_a3_a4_decompositions(sc, couplings, del_cat)
    fr = m.frame_from_z_and_ref
    blocks = {k: [node_record(nm, ip, pos, rf, sx, gm, fr) for nm, ip, pos, rf, sx, gm in v]
              for k, v in (("3H", nds_h3), ("4He", nds_he4), ("4n", nds_4n))}

    got = []

    def prof(frame, event, arg):
        if event == "return" and frame.f_code.co_name == "eval_exact_contact_assembly" \
                and frame.f_back is not None \
                and frame.f_back.f_code.co_name in ("run_sec9_macroblocks_and_11li", "solve_16o_v4_orbit"):
            loc = frame.f_locals
            cms = loc["centers"]
            got.append({"V_static_MeV": float(arg[0]), "xi": float(loc["xi"]), "trefoils": [
                dict(node_record(n[0], n[1], cms[k], n[5], n[6], n[7], fr), block=n[2])
                for k, n in enumerate(loc["blk_nucs"])]})

    sys.setprofile(prof)
    try:
        m.run_sec9_macroblocks_and_11li(sc, couplings, d_cat, del_cat, (nds_h3, nds_he4, nds_4n))
    finally:
        sys.setprofile(None)
    names = ["8Be 2a (SO(3)-relaxed)", "9Be a + n + a (free n-med)", "12C 3a (C_3 Euler-relaxed)",
             "16O 4a V_4 axis-parallel", "16O 4a V_4 protons-inward", "16O 4a V_4 neutrons-inward",
             "11Li 1A 3x(1p+2n) + central 2n bridge", "11Li 1B 3x(1p+2n) + outer eq. (2n)",
             "11Li 2 4He + 3H + two eq. (2n)", "11Li 3 4He + 4n-disph + 3H tri"]
    assert len(got) == len(names), len(got)
    for nm, g in zip(names, got):
        g["arch"] = nm
    scales = {"L_p": float(sc["l_p"]), "L_n": float(sc["l_n"]), "r_tp": float(sc["r_tp"]), "r_tn": float(sc["r_tn"])}
    return {"scales": scales, "couplings": list(couplings),
            "d_cat": {k: {kk: float(vv) for kk, vv in v.items()} for k, v in d_cat.items()},
            "del_cat": {k: {kk: float(vv) for kk, vv in v.items()} for k, v in del_cat.items()},
            "blocks": blocks, "sec9": got}


def capture_m05():
    m = load(M05)
    eng = m.SuperNucleonEngine(b_core=1.43)
    m.run_stage2_macro_cores(eng, use_gcm=False)
    out = {}
    for na, pts in sorted(m._TOURNAMENT_WINNERS.items()):
        pts = np.asarray(pts, float)
        best = None
        for label, fn in m.candidate_architectures(na):
            ref = np.asarray(fn(1.0), float)
            ref = ref - ref.mean(axis=0)
            s = float(np.sum(pts * ref) / np.sum(ref * ref))
            err = float(np.max(np.abs(pts - s * ref)))
            if best is None or err < best[2]:
                best = (label, s, err)
        out[str(na)] = {"architecture": best[0], "scale_fm": best[1], "fit_err_fm": best[2], "centres": arr(pts)}
    return out


def capture():
    t0 = time.time()
    data = {"upstream": UPSTREAM, "python": sys.version.split()[0], "numpy": np.__version__}
    import scipy
    data["scipy"] = scipy.__version__
    print("module 02 ...", flush=True)
    data["m02"] = capture_m02()
    print(f"module 01 ... ({time.time() - t0:.0f} s)", flush=True)
    data["m01"] = capture_m01()
    print(f"module 05 ... ({time.time() - t0:.0f} s)", flush=True)
    data["m05"] = capture_m05()
    data["elapsed_s"] = round(time.time() - t0, 1)
    CAPTURE.write_text(json.dumps(data, indent=1) + "\n")
    print(f"wrote {CAPTURE} ({data['elapsed_s']} s)")


# -------------------------------------------------------------------------------------------------------- build
# What the paper and its code fix for every assembly. Line numbers: tex = Nuclear Geometry.tex, M01/M02 = modules.
SPECIFIED = [
    "Single-nucleon centre line r(phi) = (R0 + a cos 3phi) rho(2phi) + b sin 3phi e_z, R0 = 3/5, a = 2/5 "
    "(tex l.179-191), b_u = sqrt2/6 proton, sqrt2/3 neutron (tex l.189, l.227); same shape as /3d.",
    "Physical size: arc length L_n = r_tn / 0.014954337, L_p = (M_n/M_p) L_n (tex l.306-314; M02 l.43-48, "
    "M01 compute_v32_relaxed_scales l.259-278). Tube radius r_t = hbar c / (sqrt3 M) (tex l.306).",
    "Local frame: the canonical trefoil has its spin axis on local z (M01 build_local_arclength_tube l.123-152, "
    "M02 build_arclength_tube l.121-142); a nucleon's frame is frame_from_z_and_ref(spin, ref_e2, gamma) "
    "(M01 l.89-99, M02 l.79-87).",
    "Centres: blocks are placed on rays u and pushed out to exact steric tube contact xi_touch, plus a "
    "free u_xi^2 (M01 exact_steric_contact_scale l.102-120, eval_exact_contact_single_cluster l.1646-1684; "
    "M02 l.90-104, eval_blk l.150-185, eval_assembly l.258-306). Spins, rays and phases come from each "
    "architecture's Nelder-Mead optimum, recorded here, not re-chosen.",
    "Chirality: only proper rotations are used (rx_pi = diag(1,-1,-1) is a rotation), so every trefoil has the "
    "single nucleon's handedness (Lk_Frenet = -6, tex l.354). Checked below: det(frame) = +1.",
    "No linking between nucleons: tex l.632 takes A disjoint toroidal cavities; the code only enforces "
    "tube contact. The Gauss linking number of every pair is computed per architecture (caption): 0 for every "
    "Module 01 and 02 assembly; only our Module 05 alpha-core pictures, whose alphas cross, have linked pairs.",
]
OURS_ALL = [
    "Phase: the code averages every pair over a synchronous rotation tau in [0, 2pi/3) of each trefoil about "
    "its spin axis (M01 l.1648/1802, M02 l.147/260). We draw the instant tau = 0.",
    "Display: we translate each assembly so the mean of its trefoil centres is the origin. Colours (protons "
    "copper, neutrons steel), lighting and the tube-radius slider are ours; the default radius is the paper's r_t.",
]
QUESTIONS = [
    "Proton shape inside nuclei: tex l.738 says that in an A >= 2 pocket the proton's throat is squeezed onto "
    "the universal self-contacting core (b_u = sqrt2/3, the neutron's), with lengths scaled by Compton length. "
    "Modules 01 and 02 build every assembly with b_u = sqrt2/6 protons. Which should a picture show? "
    "(The page has a toggle; the default follows the code.)",
    "Phase: is tau = 0 a fair instant to draw, or should the trefoils be shown turning together (the code "
    "averages over tau)?",
    "Modules 01 and 02 each build 3H and 4He (M01 sec. 8 with 36 stations and 6 phases and the phase offsets "
    "from its contact spectrum; M02 build_seed_blocks with 18 and 3, and the in-ridge phase fixed at pi/3). "
    "Which is the canonical disphenoid?",
    "Ground-state pictures: Module 02's static ranking puts deuteron rings lowest (6Li 3d, 9Be 4d, 10B 5d, "
    "12C 6d, 14N 7d); the text names the alpha-cluster partitions after Module 04's antisymmetrisation "
    "(tex l.1253-1276, M02 l.15-19). We default to the text's partition drawn with Module 02's static geometry "
    "for it. Is that the intended picture?",
    "Tube contact is enforced only at the code's arc-length stations (Module 02: 18 per nucleon and 3 phases, "
    "M02 l.53-54; Module 01: 36 and 6, M01 l.1321-1322). Between stations the continuous tubes come closer: at "
    "tau = 0 Module 02's 4He reaches 0.68 (r_i + r_j) and Module 01's 0.91, while at the stations both stay >= 1 "
    "(checked by build_assemblies.py). Should contact hold along the whole tube?",
]
M01_COUPLINGS = ("Module 01 was run with the couplings Module 02 states as Module 01's section-4 baseline "
                 "(G_S 265.97, G_M 506.16, G_B 21.82, C_FB 37.92; M02 l.8-11, l.50) and r2_ep = 0.8195^2 "
                 "(M02 l.51), not with its own section-3/4 calibration (M01 l.2671-2675), which needs the BEM.")

ELEMENT = {0: "n", 1: "H", 2: "He", 3: "Li", 4: "Be", 5: "B", 6: "C", 7: "N", 8: "O", 10: "Ne", 12: "Mg", 14: "Si",
           16: "S", 18: "Ar", 20: "Ca", 26: "Fe", 28: "Ni"}

# M02 rows: (nuclide, arch substring, default?, tex refs, extra OURS, extra questions)
M02_ROWS = [
    ("6Li", "Textbook a + d", True, ["l.1211 T-bridge (S_d || r_p - r_n, perpendicular to R_ad)", "l.1258", "l.977"], [], []),
    ("6Li", "Parallel 3H^ + 3He^", False, [], [], []),
    ("6Li", "Tet-Cone 3d Ring", False, ["M02 l.15-19 (static control; overturned by M04)"], [], []),
    ("6Li", "Chiral Vortex 3d", False, ["excited 0+ (3563 keV)"], [], []),
    ("6Li", "Axial Parallel 3d", False, ["excited 3+ (2186 keV)"], [], []),
    ("7Li", "Textbook a + 3H", True, ["l.1212", "l.1260"], [], []),
    ("7Li", "Tet-Cone 3d + n", False, [], [], []),
    ("7Li", "Open d---d---d---n", False, [], [], []),
    ("7Be", "Textbook a + 3He", True, ["l.1212", "l.1262"], [], []),
    ("7Be", "Mirror Tet-Cone 3d + p", False, [], [], []),
    ("11Li", "3x 3H Ring + Polar 2n", True, ["l.1497 (C_3 three-triton core + central axial B_2n)"], [],
     ["11Li: Module 01 sec. 9B (arch 1A) and Module 02 (3t + polar 2n) both build it; which is canonical?"]),
    ("11Li", "3x 3H Ring + Outer 2n", False, [], [], []),
    ("12C", "Closed C3 3a Disphenoid Ring", True, ["l.1223", "l.1270", "l.1310"], [], []),
    ("12C", "Hoyle Open Bent-Arm 3a Hinge", False, ["Hoyle 0+_2, l.1240"], [], []),
    ("12C", "6d Hexagonal Ring", False, [], [], []),
    ("9Be", "2x 4He + Waist Bridge n", True, ["l.1218 (2B_alpha + B_n, pi_3/2 V-hinge)", "l.1266"], [],
     ["9Be: the text calls the ground state a bent C_2v V-hinge with a pi_3/2 neutron (l.1218); Module 02's "
      "nearest static architecture is '2x 4He + waist bridge n'. Is that the V-hinge?"]),
    ("9Be", "4He + 3H^ + dv Triangle", False, [], [], []),
    ("9Be", "3He^ + 3H^ + 3Hv Trimer", False, [], [], []),
    ("9Be", "4x d Chiral Ring + Hub n", False, [], [], []),
    ("9Be", "Open a --- a --- n Chain", False, [], [], []),
    ("10B", "2x 4He + d(1+) Bridge", True, ["l.1218", "l.1268"], [], []),
    ("10B", "4He + 3H^ + 3He^ Triang.", False, [], [], []),
    ("10B", "4He + 3H^ + 3Hev", False, ["excited 0+ (1740 keV)"], [], []),
    ("10B", "5x d Bipyramid (|S|=6)", False, [], [], []),
    ("10B", "5x d Tet-Cone Bipyramid", False, [], [], []),
    ("10B", "5x d Vortex Bipyramid", False, [], [], []),
    ("14C", "3a Ring + Polar +-z 2n", True, ["l.1241", "l.1274"], [],
     ["14C: the text says a cis-bevel 1S0 dineutron cap (l.1241, l.1274; cis = both on one side, l.1162); "
      "Module 02's '3a ring + polar +-z 2n' puts one neutron on each pole. Which is meant?"]),
    ("14C", "3a Ring + Outer Eq 2n", False, [], [], []),
    ("14C", "6d Hex Ring + Polar 2n", False, [], [], []),
    ("14N", "Rearranged 3a+Coax d", True, ["l.1241", "l.1276", "l.1312"], [], []),
    ("14N", "Un-Rearranged nN^+pS^", False, ["excited 1+, trans"], [], []),
    ("14N", "6d Hex Ring + d(1+) Hub", False, [], [], []),
]
M01_ROWS = [
    ("8Be", "8Be 2a", True, ["l.1217", "l.1264"], []),
    ("9Be", "9Be a + n + a", False, [], []),
    ("12C", "12C 3a", False, [], []),
    ("16O", "16O 4a V_4 axis-parallel", True, ["l.1395 (T_d wins 16O)", "l.1412"],
     ["16O: the text's T_d tetrahedron (Module 05, Gaussian packets) has no trefoil orientation; Module 01 sec. 9A "
      "builds three V_4-orbit tetrahedra of trefoil alphas (axis-parallel, protons inward, neutrons inward). "
      "Which, if any, is the 16O picture? We default to axis-parallel, the lowest static energy."]),
    ("16O", "16O 4a V_4 protons-inward", False, [], []),
    ("16O", "16O 4a V_4 neutrons-inward", False, [], []),
    ("11Li", "11Li 1A", False, ["l.1497"], []),
    ("11Li", "11Li 1B", False, [], []),
    ("11Li", "11Li 2 ", False, [], []),
    ("11Li", "11Li 3 ", False, [], []),
]
M05_CORES = {4: "16O", 5: "20Ne", 6: "24Mg", 7: "28Si", 8: "32S", 9: "36Ar", 10: "40Ca", 13: "52Fe", 14: "56Ni"}
TEX_CORE = {4: "l.1412", 5: "l.1413", 6: "l.1414", 7: "l.1415", 8: "l.1416", 9: "l.1417", 10: "l.1418",
            13: "l.1419", 14: "l.1420"}


def curve(t, b_u, lam, n=240):
    phi = np.linspace(0.0, 2.0 * np.pi, n, endpoint=False)
    rho, w = R0_U + A_U * np.cos(3 * phi), b_u * np.sin(3 * phi)
    loc = np.column_stack([rho * np.sin(2 * phi), -rho * np.cos(2 * phi), w]) * lam
    return np.asarray(t["centre"]) + loc @ np.asarray(t["frame"]).T


def ell_u(b_u, n=20000):
    phi = np.linspace(0.0, 2.0 * np.pi, n, endpoint=False)
    rho = R0_U + A_U * np.cos(3 * phi)
    d = np.column_stack([-3 * A_U * np.sin(3 * phi), 2 * rho, 3 * b_u * np.cos(3 * phi)])
    return float(np.sum(np.linalg.norm(d, axis=1)) * 2 * np.pi / n)


def linking(a, b):
    da, db = np.roll(a, -1, 0) - a, np.roll(b, -1, 0) - b
    ma, mb = a + 0.5 * da, b + 0.5 * db
    r = ma[:, None, :] - mb[None, :, :]
    return float(np.sum(np.einsum("ijk,ijk->ij", np.cross(da[:, None, :], db[None, :, :]), r)
                        / np.linalg.norm(r, axis=-1) ** 3) / (4 * np.pi))


def quat(m):
    m = np.asarray(m)
    w = math.sqrt(max(0.0, 1 + m[0, 0] + m[1, 1] + m[2, 2])) / 2
    x = math.copysign(math.sqrt(max(0.0, 1 + m[0, 0] - m[1, 1] - m[2, 2])) / 2, m[2, 1] - m[1, 2])
    y = math.copysign(math.sqrt(max(0.0, 1 - m[0, 0] + m[1, 1] - m[2, 2])) / 2, m[0, 2] - m[2, 0])
    z = math.copysign(math.sqrt(max(0.0, 1 - m[0, 0] - m[1, 1] + m[2, 2])) / 2, m[1, 0] - m[0, 1])
    return [w, x, y, z]


def finish(trefoils, scales):
    """Re-centre, add quaternion/b/L/r_t, and check chirality, linking, contact and spin angles."""
    c = np.mean([t["centre"] for t in trefoils], axis=0)
    lam = {k: scales["L_" + k] / ell_u(B_U[k]) for k in "pn"}
    out = []
    for t in trefoils:
        f = np.asarray(t["frame"])
        det = float(np.linalg.det(f))
        assert abs(det - 1) < 1e-9, (t["name"], det)
        out.append({"name": t["name"], "kind": t["kind"], "block": t.get("block", ""),
                    "centre": [round(v, 6) for v in (np.asarray(t["centre"]) - c)],
                    "frame": [[round(v, 8) for v in row] for row in f], "quat_wxyz": [round(v, 8) for v in quat(f)],
                    "spin": [round(v, 6) for v in f[:, 2]], "b_u": B_U[t["kind"]], "L_fm": scales["L_" + t["kind"]],
                    "r_t_fm": scales["r_t" + t["kind"]], "scale_fm": lam[t["kind"]]})
    pts = [curve(t, t["b_u"], t["scale_fm"]) for t in out]
    links, gaps, angles = [], [], []
    for i in range(len(out)):
        for j in range(i + 1, len(out)):
            lk = linking(pts[i], pts[j])
            links.append(round(lk, 3))
            d = float(np.min(np.linalg.norm(pts[i][:, None] - pts[j][None], axis=-1)))
            gaps.append(d / (out[i]["r_t_fm"] + out[j]["r_t_fm"]))
            angles.append(math.degrees(math.acos(max(-1, min(1, float(np.dot(out[i]["spin"], out[j]["spin"])))))))
    checks = {"det_frames": "all +1", "max_abs_pair_linking": max([abs(x) for x in links], default=0.0),
              "linked_pairs": sum(abs(x) > 0.5 for x in links), "pairs": len(links),
              "pairs_closer_than_contact": sum(g < 0.999 for g in gaps),
              "min_gap_over_rsum_tau0": round(min(gaps), 3) if gaps else None,
              "spin_axis_angles_deg": sorted({round(a, 2) for a in angles})}
    return out, checks


def variant(key, label, nuc, trefoils, scales, source, tex, ours=(), questions=(), extra=None, default=False):
    tr, checks = finish(trefoils, scales)
    dd = [t for t in tr if t["block"] in ("d", "dH")]
    if len(dd) == 2 and len(tr) > 2:
        rest = [t for t in tr if t["block"] not in ("d", "dH")]
        axis = np.mean([t["centre"] for t in dd], 0) - np.mean([t["centre"] for t in rest], 0)
        cosang = abs(float(np.dot(dd[0]["spin"], axis / np.linalg.norm(axis))))
        checks["deuteron_spin_vs_core_axis_deg"] = round(math.degrees(math.acos(min(1.0, cosang))), 1)
    v = {"key": key, "label": label, "default": default, "source": source, "tex": list(tex), "trefoils": tr,
         "checks": checks, "ours": list(ours), "questions": list(questions)}
    if extra:
        v.update(extra)
    return v


def build():
    cap = json.loads(CAPTURE.read_text())
    m02, m01, m05 = cap["m02"], cap["m01"], cap["m05"]
    nuclides = {}

    def add(nuc, z, n, v):
        e = nuclides.setdefault(nuc, {"id": nuc, "Z": z, "N": n, "A": z + n, "variants": []})
        e["variants"].append(v)

    zn = {"1H": (1, 0), "2H": (1, 1), "3H": (1, 2), "3He": (2, 1), "4He": (2, 2), "6Li": (3, 3), "7Li": (3, 4),
          "7Be": (4, 3), "8Be": (4, 4), "9Be": (4, 5), "10B": (5, 5), "11Li": (3, 8), "12C": (6, 6), "14C": (6, 8),
          "14N": (7, 7), "16O": (8, 8)}
    src02 = lambda fn, lines: {"module": M02, "function": fn, "lines": lines, "upstream": UPSTREAM}

    # seed blocks (Module 02 build_seed_blocks, l.145-250)
    seeds = m02["seeds"]
    add("1H", 1, 0, variant("m02-p", "single proton (Module 02 seed 'p')", "1H", seeds["p"], m02["scales"],
                            src02("build_seed_blocks", "l.243"), ["l.220-232"], default=True))
    add("2H", 1, 1, variant(
        "m02-d", "coaxial C3 triplet p-n (Module 02 seed 'd')", "2H", seeds["d"], m02["scales"],
        src02("build_seed_blocks / opt_dimer(p, n, coax_s1=True)", "l.187-203"),
        ["l.867 (2H observables)", "l.977 (B_d: S_d || r_p - r_n)", "M01 sec. 6 mode 1, l.1442"],
        ours=["The paper's deuteron is a coupled 3S1-3D1 quantum state (l.867). We draw the static block the code "
              "places wherever a deuteron sits (6Li, 10B, 14N): Module 02's 'd', the coaxial S = 1 p-n pair "
              "(both spins +z, separation along z), at its optimum spacing and phase."],
        questions=["2H: is Module 02's coaxial triplet block ('d', S_d parallel to r_p - r_n) the deuteron to draw?"],
        extra={"energy": {"V_static_MeV": m02["seed_meta"]["V_d"], "d_fm": m02["seed_meta"]["d_deut_fm"]}},
        default=True))
    for nuc, blk, lines in (("3H", "3H", "l.207-222"), ("3He", "3He", "l.207-222"), ("4He", "4He", "l.224-241")):
        tex = ["l.848-862 (Proposition: C_2v disphenoid, ridges, antiparallel spin axes)", "l.869", "l.898"] \
            if nuc == "4He" else ["l.868", "l.892-896"]
        add(nuc, *zn[nuc], variant(
            f"m02-{nuc}", f"Module 02 seed block '{blk}'", nuc, seeds[blk], m02["scales"],
            src02("build_seed_blocks", lines), tex,
            extra={"energy": {"V_static_MeV": m02["seed_meta"]["V_" + blk]}}, default=True))
    m01src = lambda fn, lines: {"module": M01, "function": fn, "lines": lines, "upstream": UPSTREAM}
    add("3H", 1, 2, variant("m01-3H", "Module 01 sec. 8 polar-equatorial triangle", "3H", m01["blocks"]["3H"],
                            m01["scales"], m01src("run_sec8_a3_a4_decompositions / spec_a3_m1", "l.1692-1715"),
                            ["l.868"], ours=[M01_COUPLINGS]))
    add("4He", 2, 2, variant("m01-4He", "Module 01 sec. 8 exact-contact C_2v disphenoid", "4He",
                             m01["blocks"]["4He"], m01["scales"],
                             m01src("run_sec8_a3_a4_decompositions / spec_disphenoid", "l.1720-1757"),
                             ["l.848-862", "l.869"], ours=[M01_COUPLINGS]))

    # Module 02 tournaments
    for nuc, sub, dflt, tex, ours, qs in M02_ROWS:
        rows = [r for r in m02["rows"] if sub in r["arch"] and r["arch"].startswith(nuc)]
        assert len(rows) == 1, (sub, [r["arch"] for r in rows])
        r = rows[0]
        fn = "run_sec11_lithium_rings_and_12c" if r["key"].rstrip("*") in ("6Li", "7Li", "7Be", "11Li", "12C") \
            else "run_sec12_be9_b10_c14_tournaments"
        add(nuc, *zn[nuc], variant(
            "m02-" + "".join(ch for ch in sub.lower() if ch.isalnum())[:24], r["arch"], nuc, r["trefoils"],
            m02["scales"], src02(fn, "l.359-501" if "sec11" in fn else "l.507-701"), tex, ours, qs,
            extra={"energy": {"V_static_MeV": r["V_static_MeV"]}, "tournament_key": r["key"]}, default=dflt))

    # Module 01 section 9
    for nuc, sub, dflt, tex, qs in M01_ROWS:
        rows = [r for r in m01["sec9"] if r["arch"].startswith(sub)]
        assert len(rows) == 1, sub
        r = rows[0]
        add(nuc, *zn[nuc], variant(
            "m01-" + "".join(ch for ch in r["arch"].lower() if ch.isalnum())[:24], "Module 01 sec. 9: " + r["arch"],
            nuc, r["trefoils"], m01["scales"], m01src("run_sec9_macroblocks_and_11li", "l.1797-2076"), tex,
            [M01_COUPLINGS], qs, extra={"energy": {"V_static_MeV": r["V_static_MeV"]}}, default=dflt))

    # Module 05 alpha cores: centres from the tournament, each alpha drawn as Module 02's 4He block
    he4 = seeds["4He"]
    he4_c = np.mean([t["centre"] for t in he4], axis=0)
    for na, nuc in M05_CORES.items():
        w = m05[str(na)]
        trefs = []
        for i, c in enumerate(w["centres"]):
            for t in he4:
                trefs.append(dict(t, name=f"{t['name']}_a{i}", block=f"a{i}",
                                  centre=(np.asarray(c) + np.asarray(t["centre"]) - he4_c).tolist()))
        z = 2 * na
        add(nuc, z, z, variant(
            "m05-" + nuc, f"Module 05 stage 2A winner: {w['architecture']} (s = {w['scale_fm']:.2f} fm), "
                          f"each alpha drawn as Module 02's 4He block", nuc, trefs, m02["scales"],
            {"module": M05, "function": "run_stage2_macro_cores / candidate_architectures",
             "lines": "l.932-1066, l.1570-1633", "upstream": UPSTREAM},
            [TEX_CORE[na], "l.1370 (alpha centroids R_i of (0s)^2 Gaussian packets, b_w = 1.43 fm)"],
            ours=["Module 05 places alpha centres only (Gaussian packets of width 1.43 fm, spin-isospin scalar); "
                  "it says nothing about the four trefoils inside an alpha or how an alpha is turned. We draw "
                  "Module 02's 4He block, unrotated, at every centre. Its tubes may cross those of a neighbour.",
                  f"The scale s = {w['scale_fm']:.3f} fm is read back from the module's own winner "
                  f"(fit residual {w['fit_err_fm']:.1e} fm); it is one point of a 3-point grid (M05 l.1579-1589)."],
            questions=["Alpha cores: should each alpha carry a definite orientation (and which), or is a trefoil "
                       "picture of a Module 05 core not meaningful?"],
            default=(nuc != "16O")))
    # 56Fe: Module 05 stage 2C winner (fixed s_ico = 2.58, l.1536-1541), alphas + two B_2n
    phi = 0.5 * (1 + math.sqrt(5))
    nrm = math.sqrt(1 + phi ** 2)
    s = 2.58
    c1, c2 = 1.22 * s / nrm, 1.22 * s * phi / nrm
    ico = [[0.0, 0.0, 0.0]]
    for s1 in (-1.0, 1.0):
        for s2 in (-1.0, 1.0):
            ico += [[0.0, s1 * c1, s2 * c2], [s1 * c1, s2 * c2, 0.0], [s2 * c2, 0.0, s1 * c1]]
    u3 = np.ones(3) / math.sqrt(3)
    trefs = []
    for i, c in enumerate(ico):
        for t in he4:
            trefs.append(dict(t, name=f"{t['name']}_a{i}", block=f"a{i}",
                              centre=(np.asarray(c) + np.asarray(t["centre"]) - he4_c).tolist()))
    nn0 = seeds["nn0"]
    nn_c = np.mean([t["centre"] for t in nn0], axis=0)
    for k, sg in enumerate((+1, -1)):
        for t in nn0:
            trefs.append(dict(t, name=f"{t['name']}_2n{k}", block=f"2n{k}",
                              centre=(sg * 1.48 * s * u3 + np.asarray(t["centre"]) - nn_c).tolist()))
    add("56Fe", 26, 30, variant(
        "m05-56Fe", "Module 05 stage 2C winner: D_3d icosahedron 1a+12a + 2 B_2n in antipodal 3-fold dimples",
        "56Fe", trefs, m02["scales"],
        {"module": M05, "function": "run_stage2c_fe56_architecture_tournament", "lines": "l.1511-1568",
         "upstream": UPSTREAM},
        ["l.1397", "l.1422", "l.1502"],
        ours=["As for the alpha cores: Module 02's 4He block, unrotated, at each alpha centre; Module 02's 'nn0' "
              "singlet n-n block, unrotated, at each B_2n centre (+-1.48 s u_111, s = 2.58 fm). In Module 05 "
              "these are Gaussian packet centroids with no trefoil orientation."],
        questions=["56Fe: is a B_2n drawn as Module 02's equatorial singlet n-n pair acceptable?"], default=True))

    order = sorted(nuclides.values(), key=lambda e: (e["Z"], e["N"]))
    for e in order:
        e["label"] = f"{e['A']}{ELEMENT[e['Z']]}"
        assert sum(v["default"] for v in e["variants"]) == 1, e["id"]
        e["variants"].sort(key=lambda v: not v["default"])
    data = {
        "about": "Nuclei as assemblies of (2,3) trefoil nucleons, placed by the paper's own code. UNRATIFIED; "
                 "built by build_assemblies.py from data/assemblies_capture.json.",
        "paper": TEX, "upstream": UPSTREAM,
        "capture": {k: cap[k] for k in ("python", "numpy", "scipy", "elapsed_s")},
        "curve": {"R0_u": R0_U, "a_u": A_U, "b_u": B_U, "local": "lam * [rho sin2phi, -rho cos2phi, b_u sin3phi]",
                  "world": "centre + frame @ local (frame columns e1, e2, e3; e3 = spin axis)", "tex": "l.179-191"},
        "specified": SPECIFIED, "ours": OURS_ALL, "questions": QUESTIONS,
        "proton_in_medium": {"b_u": B_U["n"], "tex": "l.738",
                             "note": "toggle: proton with the neutron's b_u and its own L_p (Compton-scaled)"},
        "nuclides": order,
    }
    OUT.write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(f"wrote {OUT}: {len(order)} nuclides, {sum(len(e['variants']) for e in order)} variants")
    for e in order:
        v = e["variants"][0]
        print(f"  {e['label']:5s} {len(e['variants'])} variants; default {v['key']}: {len(v['trefoils'])} trefoils, "
              f"angles {v['checks']['spin_axis_angles_deg'][:6]}, gap/rsum {v['checks']['min_gap_over_rsum_tau0']}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["capture"]:
        capture()
    else:
        build()
