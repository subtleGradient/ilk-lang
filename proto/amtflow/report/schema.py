"""The report's shape as data: REPORT-SHAPE.md and the numbers of PREREG.md (frozen, sha256 94ca1d6c...), in one place.

Every other module of report/ reads its names, shapes, cadences, thresholds and ids from here. Where the docs are
ambiguous, the choice made is marked AMBIGUITY with the reading taken; AMBIGUITIES lists them all (the report and
gaps.md print it).
"""
from __future__ import annotations

import hashlib
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
AMTFLOW = HERE.parent
PREREG = AMTFLOW / "PREREG.md"
PREREG_SHA256 = "94ca1d6c37fa28021dd3227bcb7df8248ca8ace9ab4d0ec88bfa197583245a55"
SCHEMA = "amtflow-report/1"


def prereg_ok() -> bool:
    return PREREG.is_file() and hashlib.sha256(PREREG.read_bytes()).hexdigest() == PREREG_SHA256


# ------------------------------------------------------------------------------------------------- units and times
TAU0 = 0.37758                     # fm/c (PREREG §3)
T1, T2, T3 = 20.0, 60.0, 200.0     # horizons in tau0
T_PLANCK = 1.6163e-20              # fm/c (REPORT-SHAPE §3.4)
STRAIN_SQRT2 = math.sqrt(2.0)      # |S| = sqrt(2 S:S); the CFD core's diag gives sqrt(S:S)

# ------------------------------------------------------------------------------------------------- strata
LEVELS = ["M0r500", "M0r2000", "M1", "M1b", "M2a", "M2b", "M3"]   # A-001: M2 is run as M2a and M2b
READINGS = ["R1", "R2", "R3"]
AMPS = ["A1", "A2"]
PRIMARY = [("M0r2000", "R1", "A1"), ("M2b", "R1", "A1"), ("M0r2000", "R2", "A1")]  # PREREG §2 in order; M2 = M2b (A-001)


def strata():
    """Every stratum PREREG §2 allows: A2 only at M1 and above, and at M0 for R2 and R3 (A-002)."""
    out = []
    for lv in LEVELS:
        for rd in READINGS:
            for am in AMPS:
                if am == "A2" and lv.startswith("M0") and rd == "R1":
                    continue
                out.append((lv, rd, am))
    return out


def stratum_id(s) -> str:
    return ".".join(s)


# ------------------------------------------------------------------------------------------------- initial conditions
# GOVERNING.md §5 (landed 2026-12-10, commit 53e8d34): the set judged by H1b, fixed before any run. `uuu` is the
# b = 0.05 one; `uuu0` (b = 0), the tilt and lag variants and the controls are reported beside it, not counted.
IC_NUCLEON = ["n", "p", "p_med"]
IC_LOBES = ["ddd", "uuu", "uud_lobe", "udd_lobe", "pi8", "b_rope", "b_gk", "b_eb", "b_quad", "b_obl"]   # (+ t25 if run)
IC_LOBES_OPTIONAL = ["t25"]
IC_BESIDE = ["uuu0", "n_tiltp", "n_tiltm", "p_tiltp", "p_tiltm", "n_lagp", "n_lagm", "p_lagp", "p_lagm"]
IC_CONTROLS = ["ring1", "ring3", "tref_x1", "n_bar", "p_bar", "ki_ref"]
CLOSURE_DEFICIT = {"p": 0.0, "n": 1 / 3, "uuu": 1 / 3, "ddd": 2 / 3}   # PREREG §6 P-order (uud = p, udd = n)
MIRROR_OF = {"n_bar": "n", "p_bar": "p"}
MIRRORS_OF_IC = {v: k for k, v in MIRROR_OF.items()}
SWAPS = ["X_b", "X_b_R", "X_scale", "X_M", "X_tw", "X_sgn", "X_oval"]   # X_tw, X_oval on the bundle core (A-003)
LADDER_GRIDS = [144, 192, 256]
LADDER_AXES = ["grid", "dt", "box", "precision", "dealias"]
SEEDS_SWEEP, SEEDS_REFINE, SEEDS_CONTESTED = 3, 8, 16

RUN_ID = re.compile(r"^(?P<ic>[A-Za-z0-9_]+)\.(?P<level>M[0-3][A-Za-z0-9]*)\.(?P<reading>R[123])\.(?P<amp>A[12])"
                    r"\.N(?P<grid>\d+)\.s(?P<seed>\d+)(?:\.(?P<variant>[A-Za-z0-9_:+.-]+))?$")   # '.' in box4.005514


def run_id(ic, stratum, grid, seed, variant=None) -> str:
    lv, rd, am = stratum
    return f"{ic}.{lv}.{rd}.{am}.N{grid}.s{seed}" + (f".{variant}" if variant else "")


def parse_run_id(rid: str):
    m = RUN_ID.match(rid)
    return m.groupdict() if m else None


# ------------------------------------------------------------------------------------------------- run.json
RUN_PARAMS = ["ic", "ic_params", "level", "nu", "Re_Gamma", "amt_terms", "reading", "amplitude", "grid_N", "box_fm",
              "dt", "cfl", "dealias", "precision", "seed", "rotation", "offset_fm", "perturb_amp", "perturb_seed",
              "control", "pair_with", "stage", "tier", "prereg_sha256", "amendments", "tau0_fm_c", "units"]

# ------------------------------------------------------------------------------------------------- stream records (§3)
DIAG = ["E", "Z", "H", "wmax", "smax", "w999", "s999", "eps", "div_rms", "umax", "Gc", "dmin", "Wr", "ncomp", "adet",
        "Vcav", "as_min", "sigma_core", "axial_flux", "centroid_x", "centroid_y", "centroid_z", "impulse_x",
        "impulse_y", "impulse_z", "ang_impulse_x", "ang_impulse_y", "ang_impulse_z"]
# AMBIGUITY A2: "centroid (3)" etc. are vectors in an inline scalars row; stored as _x/_y/_z keys.
CORE_ATTRS = ["arclength", "w", "sigma", "tx", "ty", "tz", "curvature", "torsion", "alpha_s2", "axial_speed", "lobe"]
TRACER_ATTRS = ["ux", "uy", "uz", "w", "alpha_s2", "group"]
AMT7 = ["alpha_s2", "vperp_x", "vperp_y", "vperp_z", "Omega_x", "Omega_y", "Omega_z"]
GRADU = [f"du{a}_d{b}" for a in "xyz" for b in "xyz"]
PROBE_ATTRS = ["station", "lobe", *AMT7, *GRADU, "p"]
SLICE_COMPONENTS = ["ux", "uy", "uz", "wx", "wy", "wz", "S", "alpha_s2", "p", "h"]
SLICES = ["slice_eq", "slice_ax0", "slice_ax1", "slice_ax2", "slice_th0", "slice_th1", "slice_th2"]
VID_COMPONENTS = ["ux", "uy", "uz", "w", "S", "alpha_s2"]
TIERS = ["sweep", "refine", "hero"]

# name: kind, comp_shape (fields/slices) or parts, enc, cadence in tau0 {tier: cadence}, tiers
RECORDS = {
    "diag": dict(kind="scalars", cadence={"*": 0.05}, tiers=TIERS, keys=DIAG),
    "hist_w": dict(kind="hist", bins=128, cadence={"*": 0.5}, tiers=TIERS),
    "hist_s": dict(kind="hist", bins=128, cadence={"*": 0.5}, tiers=TIERS),
    "hist_qr": dict(kind="hist", bins=(64, 64), cadence={"*": 0.5}, tiers=TIERS),
    "spec_E": dict(kind="scalars", cadence={"*": 0.5}, tiers=TIERS),
    "sh_w2": dict(kind="field", shape=[24, 13], enc="f32", cadence={"*": 0.5}, tiers=TIERS),
    "core": dict(kind="polylines", attrs=CORE_ATTRS, enc="f32", cadence={"*": 0.25, "hero": 0.05}, tiers=TIERS),
    "u_lo": dict(kind="field", comp_shape=[3], grid=64, enc="f16", cadence={"*": 1.0}, tiers=TIERS),
    "u_final": dict(kind="field", comp_shape=[3], grid="full", enc="f32", cadence={"*": None}, tiers=TIERS),
    "event": dict(kind="event", names=["rec", "untie", "core_loss", "cav_loss", "near_miss", "abort", "tripwire"], tiers=TIERS),
    **{s: dict(kind="slice", comp_shape=[10], enc="f16", cadence={"*": 0.25, "hero": 0.1}, tiers=["refine", "hero"])
       for s in SLICES},
    "tracers": dict(kind="particles", n=4096, attrs=TRACER_ATTRS, enc="f32", cadence={"*": 0.1, "hero": 0.05}, tiers=["refine", "hero"]),
    "amt_probe": dict(kind="particles", n=72 * 9, attrs=PROBE_ATTRS, enc="f32", cadence={"*": 0.1}, tiers=["refine", "hero"]),
    "u_mid": dict(kind="field", comp_shape=[3], grid=96, enc="f16", cadence={"*": 0.5}, tiers=["refine"]),
    "vid": dict(kind="field", comp_shape=[6], grid=128, enc="f16", cadence={"*": 0.1}, tiers=["hero"]),
    "stream_seeds": dict(kind="particles", n=512, attrs=[], enc="f32", cadence={"*": 0.5}, tiers=["hero"]),
    "stream": dict(kind="polylines", attrs=[], points=256, enc="f32", cadence={"*": 0.5}, tiers=["hero"]),
}
# AMBIGUITY A3: §3 lists `sh_w2` as kind field with shape [24, 13], which is not a grid. Stored as a field with
# comp_shape [] and a 2D "grid" {shape [24, 13], axes [r_shell, l], spacing [2.5/24 fm, 1]}.
# AMBIGUITY A4: `stream` (the integrated streamlines) has no row of its own in §3; it is named in the
# `stream_seeds` row and in V3. Stored as polylines `stream`, 512 lines x 256 points, hero only.
# AMBIGUITY A5: `spec_E` is "scalars ... k = 1..K"; stored as a scalars series named spec_E with keys k001...kKKK.


def records_for(tier: str):
    return {n: r for n, r in RECORDS.items() if tier in r["tiers"]}


def cadence(name: str, tier: str):
    c = RECORDS[name].get("cadence", {})
    return c.get(tier, c.get("*"))


# ------------------------------------------------------------------------------------------------- tables (§4)
TABLE_HEADER = ["schema", "units", "prereg_sha256", "generated", "synthetic_fraction"]
ROW_COMMON = ["stratum", "grid_N", "n_seeds", "synthetic", "runs"]
TABLES = {
    "runs": ["id", "status", "stage", "tier", "wall_s", "steps", "bytes", "t_rec", "t_untie", "t_core", "t_cav",
             "t_life", "censored", "tripwire", "receipt"],
    "ic_check": ["ic", "quantity", "his", "ours", "deviation", "tolerance", "pass", "source"],
    "ladder": ["ic", "metric", "axis", "grids", "values", "p_obs", "richardson", "gci", "converged"],
    "chaos": ["ic", "distance", "growth_rate", "t_sat", "level_sat", "same_kind_spread", "lyapunov", "lyapunov_ci"],
    "pn": ["metric", "p", "n", "log_ratio", "floor", "ratio_to_floor", "frac_window_above_3floors",
           "richardson_effect", "richardson_err", "hedges_g", "hedges_g_ci"],
    "swap": ["swap", "direction", "metric", "effect", "share", "floor"],
    "mirror": ["ic", "metric", "residual", "pass"],
    "lifetimes": ["ic", "t_life_median", "t_life_ci", "censored_count", "class", "cause", "cause_agrees_across_grids"],
    "lobes": ["combination", "geometry", "closure_deficit", "class", "cause", "kendall_tau_P_order"],
    "his_numbers": ["quantity", "his", "source", "measured", "deviation"],
    "budget": ["host", "runs_done", "gpu_hours", "bytes_written", "bytes_free"],
}
TABLE_KEYS = {"runs": ["id"], "ic_check": ["ic", "quantity"], "ladder": ["ic", "stratum", "metric", "axis"],
              "chaos": ["ic", "stratum", "grid_N", "distance"], "pn": ["stratum", "grid_N", "metric"],
              "swap": ["stratum", "swap", "direction", "metric"], "mirror": ["ic", "stratum", "metric"],
              "lifetimes": ["ic", "stratum", "grid_N"], "lobes": ["combination", "stratum"],
              "his_numbers": ["quantity", "stratum"], "budget": ["host"]}
HIS_NUMBERS = [("wall_speed", 0.0854, "NG l.472"), ("pipe_speed", 0.3091, "NG l.475"),
               ("swirl_at_rt", math.sqrt(3), "PREREG §8, A1"), ("circulation_n", 1.31959, "h/M_n"),
               ("helicity_G2_WrTw", None, "H = Gamma^2 (Wr + Tw)"), ("anapole_ratio", 1.3088, "REPORT-SHAPE §4"),
               ("spin_area", None, "REPORT-SHAPE §4")]
IC_CHECK = {  # quantity: (neutron, proton, source) - PREREG §8
    "ell_u": (11.487086, 9.986754, "NG l.296-312"), "L_fm": (8.1083, 8.1195, "NG l.296-312"),
    "R_max_fm": (0.7059, 0.8130, "NG l.312"), "writhe": (-3.90050, -3.64467, "NG Table l.361-375"),
    "frenet_twist": (-2.09949, -2.35532, "NG Table l.361-375"), "total_curvature": (3.24956, 3.25547, "NG Table"),
    "A111_over_L2": (0.020951, 0.027719, "NG Table"), "jam_ratio": (0.0149543, 0.0169615, "NG Table"),
    "r_t_fm": (0.12125, 0.12142, "NG Table"),
}

# ------------------------------------------------------------------------------------------------- figure data (§5)
FIG_TIMES = [0, 5, 10, 20, 40, 60]           # tau0 (F4-F6); F3 uses 5, 10, 20, 40, 60
F1_METRICS = ["E", "Z", "H", "w999", "s999", "wmax", "dmin", "Wr", "Vcav"]
DISTANCES = ["D_spec", "D_sh", "D_qr", "D_hist"]
FIGDATA = {
    "F1": "p and n time series, with floor bands", "F2": "divergence curves", "F3": "grid convergence",
    "F4": "vorticity and shear distributions", "F5": "QR diagrams", "F6": "spectra", "F7": "attribution",
    "F8": "lifetimes of the lobe combinations", "F9": "b_u sweep", "F10": "lobe cross-sections",
    "F11": "core lines over time", "F12": "verdict matrix", "V1": "p and n side by side, |w| volume",
    "V2": "lobe cross-sections", "V3": "tracers and streamlines through the aperture",
    "V4": "a short-lived lobe combination with its cause",
}

# ------------------------------------------------------------------------------------------------- verdicts (§6, PREREG)
HYPOTHESES = ["H0", "H1a", "H1b", "H1c"]
VERDICT_FIELDS = ["hypothesis", "stratum", "verdict", "reason", "grade", "deciding_metric", "statistic", "value",
                  "interval", "threshold", "floor", "grids", "n_seeds", "controls", "ours_terms", "amendments",
                  "synthetic", "runs"]
REASONS = ["not_converged", "controls_incomplete", "inside_floor", "censored", "strata_disagree",
           "negative_control_failed", "instrument_check_failed", "not_run"]
SYNTHETIC_VERDICT = "SYNTHETIC, no verdict"

# PREREG §5: the primary scalars. AMBIGUITY A6: ncomp and adet are integers (topology), not ratio metrics; they are
# judged through events and lifetimes, not by log ratio. Vcav and as_min are judged at every level, as recorded.
PRIMARY_SCALARS = ["E", "Z", "H", "w999", "s999", "wmax", "smax", "Gc", "dmin", "Wr", "Vcav", "as_min", "eps"]

AMBIGUITIES = [
    ("A1", "(resolved) GOVERNING.md and PLAN.md landed in 53e8d34", "IC list from GOVERNING §5; queue from PLAN §3 "
     "(report/plan.py); amendments A-001..A-003 applied"),
    ("A2", "diag vectors (centroid, impulse, ang_impulse) in an inline scalars row", "keys _x/_y/_z"),
    ("A3", "sh_w2 is a field of shape [24, 13], which is no grid", "field with a 2D pseudo-grid (r_shell, l)"),
    ("A4", "`stream` polylines have no row of their own in §3", "polylines `stream`, hero only, 512 x 256"),
    ("A5", "spec_E is a scalars record of a vector E(k)", "keys k001..kKKK in a scalars series named spec_E"),
    ("A6", "ncomp, adet are listed among primary scalars but are integers", "excluded from log-ratio tests; judged via events"),
    ("A7", "LR = ln(m_p/m_n) is undefined for signed metrics (H, Wr, as_min) when signs differ or a value is 0",
     "LR = ln(|m_p|/|m_n|) when signs agree; otherwise the metric cannot reject H0 (less favourable to a "
     "difference) and blocks H0 support (it is not shown to be the same): the stratum stays undecided"),
    ("A8", "'spread' of ln(m_a/m_a') over same-kind pairs", "the largest |ln(m_a/m_a')| over pairs (the wider floor)"),
    ("A9", "after saturation (D_pp' or D_nn' > D_pn/2) 'only ensemble statistics count', but H0 gives no Hedges' g "
     "threshold", "post-saturation samples cannot count toward the 20 %-of-W rejection; g is reported only. "
     "H0 support is still judged on |LR| over all of W"),
    ("A10", "the 90 % interval of LR for H0 support: pointwise or of the time mean", "bootstrap (2000, over seeds) "
     "of the time-mean LR over W; the pointwise bound |LR(t)| < ln 1.1 applies to the seed medians at every t"),
    ("A11", "the Richardson size used for H0 rejection: at which time", "the time mean over W of the effect at each "
     "of three grids, extrapolated; three grids needed, else not_converged"),
    ("A12", "H1a rejection does not say 'at both finest resolutions'", "taken literally: evaluated at the finest "
     "resolution (rejecting H1a is the reading less favourable to a difference); still needs converged metrics"),
    ("A13", "H1c 'in at least 90 % of seed pairs'", "pairs matched by seed index; a pair counts when n's class is "
     "lower or t_p/t_n >= 1.5; a pair with n censored at the horizon cannot count"),
    ("A14", "H1c 'same-kind spread of t_life'", "the larger of the p and n seed ranges"),
    ("A15", "overall verdict rule only defines 'supported overall'", "supported if >= 1 controlled stratum supports "
     "and none rejects; rejected if >= 1 rejects and none supports; 'depends on the reading' if both; else undecided"),
    ("A16", "relative L2 distance of D_sh", "|a - b| / max(|a|, |b|) (the smaller of the usual normalisations)"),
    ("A17", "a negative-control failure 'invalidates the stratum'", "every hypothesis in that stratum: undecided, "
     "negative_control_failed"),
    ("A18", "H1b class 'counts only if the same at the two finest resolutions'", "a combination whose class differs "
     "is not counted short-lived; p counts as short-lived if it is short at either (less favourable to H1b)"),
    ("A19", "Jensen-Shannon distance base", "base 2 (range 0..1), sqrt of the divergence"),
    ("A20", "verdicts on synthetic inputs", f"verdict '{SYNTHETIC_VERDICT}'; the rule's output on the synthetic numbers "
     "is kept in `rule_output_on_synthetic` for pipeline tests only"),
    ("A21", "task-amtflow-fallback-report is blocked by task-amtflow-plan (in progress)", "claimed on the "
     "orchestrator's instruction; built from PREREG (frozen) and REPORT-SHAPE as they stand"),
    ("A22", "'undecided' must carry a reason from a fixed list, none of which fits an H1b/H1a/H1c result between "
     "the support and rejection thresholds", "reason inside_floor, with the fractions or ratios in the row"),
    ("A23", "the mechanism table is applied 'in this order' yet 'unclassified' covers 'more than one'",
     "several matching signatures give unclassified (fewer single causes: less favourable to H1b)"),
    ("A24", "a non-monotone ladder triple whose spread is tiny", "flagged not_converged as §7.2 says literally, "
     "so it can neither support nor reject"),
    ("A25", "W ends at the horizon, but run.json has no horizon key", "the last diag time common to the runs"),
    ("A26", "the class of a run censored before T2", "'intermediate' if censored at >= 10 tau0 (a lower bound), "
     "unknown below that; an unknown class blocks H1b/H1c (reason censored)"),
    ("A27", "H1c: the class of 'p' over several seeds", "the lower median of the seeds' classes"),
    ("A28", "the negative control 'stays under the floor'", "|LR(p_med, n)| <= F(t) at every t in W, at both "
     "finest grids, for every primary scalar"),
    ("A30", "§7.4 'residual above 1e-3 relative' for signed metrics", "|m - m'| / max(|m|, |m'|) with H and Wr "
     "sign-flipped (pseudo-scalars), 0 when both are 0; a residual that cannot be computed is 'unknown', never a "
     "failure (as_min = 0 at t = 0 had given ln(0/0) and falsely invalidated three strata, 2026-12-10 21:47)"),
    ("A31", "§7.4 'or growing faster than the chaos control': how to compare a residual starting at float32 round-off "
     "(~1e-7, all wavenumbers) with a chaos twin seeded at 1e-6 (low wavenumbers)", "verdicts.GROWTH_DEF (v1, then "
     "v2 for curves without a common amplitude band; both counts in gaps.json). Where it fires at a verdict's grids, "
     "the stratum's cells read instrument_check_failed in every reading, as §7.4 freezes it; the queue keeps spending "
     "(orchestrator). The float64 precision test (n/n_bar, p/p_bar at N 96) is reported beside it and changes no cell"),
    ("A32", "the scaled-box p_med run ids (variant box4.005514) were rejected by RUN_ID (no '.' allowed)", "accepted "
     "(fixed 2026-12-11); until then no scaled-box run counted anywhere"),
    ("A29", "when the seeds control (§7.5) is complete", "at least 3 seeds per kind (the broad-sweep set) at the "
     "two finest grids; H0 support separately needs 8"),
]
