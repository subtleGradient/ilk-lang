"""Tripwire catalogue v0: what Binyamin computed, with source, value and his own precision. UNRATIFIED.

    python3 catalogue.py build [--reserved PATH]   # ONCE, at the freeze: writes catalogue-v0.dev.json (here) and the
                                                   # reserved file (outside the repo), prints both sha256 for the toml
    python3 catalogue.py check                     # sources unchanged since the freeze? dev file matches its hash?
    python3 catalogue.py counts                    # item counts per kind and split (no reserved value is printed)

Two layers.

1. Raw items: every number printed in the Nuclear Geometry modules' *_Output.txt files and in the paper's tables
   (tex `table` environments). Each has its file:line, the logical line it sits on, its value, and a tolerance of half
   a unit in its last printed digit (his precision, not ours). The outputs are hard-wrapped (68 columns for modules
   00-03, 87 for 04-06); a physical line of exactly that width continues on the next, so a logical line keeps the
   whole span ("l.10-11"). A raw item is scored only when a contestant claims it (returns a value for its id).
2. Curated items, which the judge can compute itself:
   - constant   per-kind constants a model must use (L, r_t, b_u, T_rot, ...), bound to raw items
   - placement  his default (star) Module 02 placements, from data/assemblies.json (his code's output, captured)
   - static_v   his printed Module 02 static V of an architecture whose placement was captured (sec. 11-12), and
                the four seed blocks' V (his code, captured; not printed)
   - ranking    orderings he states: star (tex Table z3-z7 partitions) below every other listed architecture;
                M02 header claims (11Li polar < outer, 12C closed < Hoyle, 14N cis < trans, Nd rings lose)
   - predicate  qualitative rules as checkable predicates (no tube crossing, proper frames, no linking,
                4He spin nulls and angles, rigid blocks)
   - law        Lean statements that constrain mechanics (momentum, angular momentum incl. spin, energy; the
                invariances behind them)

Split: dev (contestants may read) or reserved (scored only at gates, never shown, never tuned on). Stratified: within
each stratum, items are ordered by sha256(secret salt + id) and the first ceil(0.3 n) are reserved (at least one when
n >= 2, at least one left dev). The salt is in the reserved file, so the repo does not say which items are reserved.
Items already used by a contestant before the freeze are "burned" (forced dev); see BURNED. Laws and universal
predicates are dev only: hiding a conservation law would only make contestants break it unknowingly.

Pure Python (json, hashlib, re). No value is chosen to make anything pass.
"""
import hashlib
import json
import math
import os
import re
import secrets
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
UP = ROOT / "repos" / "asymmetric-tensor"
NG = UP / "Nuclear Geometry"
TEX = NG / "Nuclear Geometry.tex"
ASSEMBLIES = ROOT / "proto" / "clebsch" / "wallchart" / "data" / "assemblies.json"
DEV_FILE = HERE / "catalogue-v0.dev.json"
RESERVED_DEFAULT = Path(os.environ.get("TRIPWIRE_RESERVED",
                                       Path.home() / ".local" / "share" / "clebsch-tripwire" / "reserved-v0.json"))
VERSION = "tripwire-v0"
RESERVE_FRACTION = 0.3

OUTPUTS = {  # tag: (file, wrap width)
    "M00": ("trefoil_00_Output.txt", 68), "M01": ("trefoil_01_Output.txt", 68),
    "M02": ("trefoil_02_Output.txt", 68), "M03": ("trefoil_03_Output.txt", 68),
    "M04": ("trefoil_04_Output.txt", 87), "M05": ("trefoil_05_Output.txt", 87),
    "M06": ("trefoil_06_Output.txt", 87),
}
LEAN = {
    "FieldCalculus": UP / "AsymmetricTensor" / "FieldCalculus.lean",
    "MechanicsMass": UP / "AsymmetricTensor" / "Applications" / "MechanicsMass.lean",
}

# Used by a contestant before this judge existed (dyn.py LIGHT list, SPEC/RESULTS, the tether tuned on 12C, the 4He
# angle target H7): reserving them would pretend they are unseen.
BURNED_NUCLIDES = {"1H", "2H", "3H", "3He", "4He", "6Li", "7Li", "8Be", "12C"}

NUM = re.compile(r"(?<![A-Za-z_^/\d.])([+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)(?![A-Za-z_\d/.])")
PAIR = re.compile(r"(\d\.\d+)/(?=[+-]?\d+\.\d)")     # "1.35/1.35" -> two values; "7/2" stays a label


def numbers(body):
    return NUM.finditer(PAIR.sub(r"\1 / ", body))


def sha256_file(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def rel(p):
    return str(Path(p).resolve().relative_to(ROOT))


def tol_of(tok):
    """Half a unit in the last printed digit."""
    m = re.match(r"[+-]?(\d+)(?:\.(\d+))?(?:[eE]([+-]?\d+))?$", tok)
    dec = len(m.group(2) or "")
    ex = int(m.group(3) or 0)
    return 0.5 * 10.0 ** (ex - dec)


# ------------------------------------------------------------------------------------------------ raw: outputs
def logical_lines(path, width):
    """[(first, last, text)] with hard-wrapped physical lines joined (1-based line numbers)."""
    lines = Path(path).read_text().split("\n")
    out, i = [], 0
    while i < len(lines):
        j, text = i, lines[i]
        while len(lines[j]) >= width and j + 1 < len(lines):
            j += 1
            text += lines[j]
        out.append((i + 1, j + 1, text))
        i = j + 1
    return out


def raw_outputs():
    items = []
    for tag, (fname, width) in OUTPUTS.items():
        section = ""
        for a, b, text in logical_lines(NG / fname, width):
            s = text.strip()
            if not s:
                continue
            if s.startswith("===") or re.match(r"^\[?Stage|^\d+\.\s|^\[Cascade|^---", s):
                section = s[:90]
            body = re.sub(r"^\s*(=== ?)?\d+[A-Z]?\.\s", " ", text)      # drop section numbering
            body = re.sub(r"\[Stage \d/\d", " ", body)
            for k, m in enumerate(numbers(body)):
                tok = m.group(1)
                items.append({
                    "id": f"{tag}:{a}:{k}", "layer": "raw", "kind": "printed",
                    "source": f"{rel(NG / fname)}:{a}" + (f"-{b}" if b != a else ""),
                    "stratum": f"{tag}|{section[:40]}|{'int' if re.fullmatch(r'[+-]?\d+', tok) else 'dec'}",
                    "value": float(tok), "printed": tok, "tolerance": tol_of(tok),
                    "context": s[:240], "section": section,
                })
    return items


# ------------------------------------------------------------------------------------------------ raw: tex tables
STRIP = [r"\\label\{[^}]*\}", r"\\cite[pt]?\{[^}]*\}", r"\\ref\{[^}]*\}", r"\\(?:eq)?ref\{[^}]*\}",
         r"\\frac\{[^}]*\}\{[^}]*\}", r"\^\{[^}]*\}", r"_\{[^}]*\}", r"\^[0-9A-Za-z+\-]", r"_[0-9A-Za-z]",
         r"\\addlinespace\[[^\]]*\]", r"\\setlength\{[^}]*\}\{[^}]*\}", r"\\renewcommand\{[^}]*\}\{[^}]*\}",
         r"\\begin\{tabularx?\}\{[^}]*\}(\{[^}]*\})?", r"p\{[0-9.]*\\(?:text|column|line)width\}",
         r"\[[0-9.]+pt\]", r"\\(?:scriptsize|footnotesize|small|centering)", r"\\[A-Za-z]+\d+",
         r"\\multirow\{[^}]*\}\{[^}]*\}", r"\\multicolumn\{[^}]*\}\{[^}]*\}"]


def raw_tex():
    items = []
    lines = TEX.read_text().split("\n")
    in_tab, caption = False, ""
    for n, line in enumerate(lines, 1):
        if r"\begin{table" in line:
            in_tab, caption = True, ""
            continue
        if r"\end{table" in line:
            in_tab = False
            continue
        if not in_tab:
            continue
        if r"\caption" in line:
            caption = re.sub(r"\s+", " ", line)[:120]
        body = line
        for pat in STRIP:
            body = re.sub(pat, " ", body)
        body = body.replace("{,}", "")                                 # 14{,}805.4
        for k, m in enumerate(numbers(body)):
            tok = m.group(1)
            items.append({
                "id": f"TEX:{n}:{k}", "layer": "raw", "kind": "printed",
                "source": f"{rel(TEX)}:{n}",
                "stratum": f"TEX|{caption[9:50]}|{'int' if re.fullmatch(r'[+-]?\d+', tok) else 'dec'}",
                "value": float(tok), "printed": tok, "tolerance": tol_of(tok),
                "context": re.sub(r"\s+", " ", line.strip())[:240], "section": caption,
            })
    return items


def find_raw(raw, src_tag, line, printed, nth=None):
    """The raw item on logical line `line` of source tag (M01 or TEX) whose printed token is `printed` (the nth one
    when the line prints it more than once, e.g. Lk_F = (-6.0000, -6.0000) for (n, p))."""
    hits = [r for r in raw if r["id"].startswith(f"{src_tag}:{line}:") and r["printed"] == printed]
    if nth is not None:
        hits = hits[nth:nth + 1]
    if len(hits) != 1:
        raise KeyError(f"{src_tag}:{line} {printed!r}: {len(hits)} matches")
    return hits[0]


# ------------------------------------------------------------------------------------------------ curated
def constants(raw):
    """Per-kind constants, bound to the raw item that prints them (tolerance = its printed precision)."""
    spec = [  # (key, kind, src, line, printed, what)
        ("L_fm", "p", "M00", 2, "8.1195", "arc length L_p"),
        ("L_fm", "n", "M00", 2, "8.1083", "arc length L_n"),
        ("rt_over_L", "n", "M00", 2, "0.014954337", "(r_t/L)_n"),
        ("T_rot_MeV", "*", "M00", 2, "81.68", "rotor constant T_rot = hbar^2/(2 I_z)"),
        ("r_t_fm", "p", "M01", 37, "0.12142", "tube radius r_t(p)"),
        ("r_t_fm", "n", "M01", 37, "0.12125", "tube radius r_t(n)"),
        ("R_max_fm", "p", "M01", 5, "0.8130", "R_max(p)"),
        ("R_max_fm", "n", "M01", 5, "0.7059", "R_max(n)"),
        ("b_u", "p", "M01", 459, "0.2357", "b_u(p+) = sqrt2/6"),
        ("b_u", "n", "M01", 459, "0.4714", "b_u(n0) = sqrt2/3"),
        ("Wr", "n", "M01", 455, "-3.90050", "writhe, unit contact"),
        ("Wr", "p", "M01", 455, "-3.64467", "writhe, unit contact"),
        ("Tw", "n", "M01", 455, "-2.09949", "Frenet twist"),
        ("Tw", "p", "M01", 455, "-2.35532", "Frenet twist"),
        ("Lk", "n", "M01", 15, "-6.0000", "Frenet linking Lk_F", 0),
        ("Lk", "p", "M01", 15, "-6.0000", "Frenet linking Lk_F", 1),
        ("W_B", "n", "M01", 457, "1.94979", "binormal winding W_B"),
        ("W_B", "p", "M01", 457, "2.18482", "binormal winding W_B"),
    ]
    out = []
    for key, kind, tag, line, printed, what, *nth in spec:
        r = find_raw(raw, tag, line, printed, nth[0] if nth else None)
        out.append({"id": f"const:{key}:{kind}", "layer": "curated", "kind": "constant", "key": key, "of": kind,
                    "value": r["value"], "tolerance": r["tolerance"], "source": r["source"], "raw": r["id"],
                    "what": what, "stratum": "constant", "mandatory": key in ("L_fm", "r_t_fm", "b_u")})
    return out


def his_placements():
    d = json.loads(ASSEMBLIES.read_text())
    out = {}
    for n in d["nuclides"]:
        for v in n["variants"]:
            out[(n["id"], v["key"])] = (n, v)
    return d, out


def state_of(v):
    tr = v["trefoils"]
    return {"names": [t["name"] for t in tr], "kinds": [t["kind"] for t in tr],
            "blocks": [t.get("block", "") for t in tr],
            "C": [t["centre"] for t in tr], "F": [t["frame"] for t in tr]}


FLOORS = HERE / "ansatz-floors-v0.json"
PRINT_TOL = {"pair_distance_fm": 0.005, "relative_turn_deg": 0.05}
PRINT_TOL_SOURCE = {"pair_distance_fm": "M01 output l.312-322: pair centre distances d_cm printed to 0.01 fm",
                    "relative_turn_deg": "M01 output l.146: relative gear phase dphi printed to 0.1 deg"}


def floors():
    if not FLOORS.exists():
        raise SystemExit(f"{FLOORS.name} missing: run `ansatz.py floors` (tosh) before building the catalogue")
    return json.loads(FLOORS.read_text())["rows"]


def placements(asm):
    """His star placements. Module 02 ones are his code's own optimised output: gated, in his ansatz coordinates
    (ansatz.py), with a tolerance of max(his printed precision, his own convergence gap). Module 01 ones were
    captured with Module 02's couplings (build_assemblies M01_COUPLINGS), not his run: listed, not gated. Module 05
    'cores' are alpha centres we draw with 4He blocks, not placements his code computed: not in the catalogue."""
    fl = floors()
    out = []
    for (nid, key), (n, v) in asm.items():
        if not v.get("default"):
            continue
        mod = v["source"]["module"][:10]
        if mod == "trefoil_05":
            continue
        gated = mod == "trefoil_02"
        it = {"id": f"place:{nid}", "layer": "curated", "kind": "placement", "nuclide": nid,
              "Z": n["Z"], "N": n["N"], "variant": key, "arch": v["label"].strip(), "gated": gated,
              "why": ("his Module 02 code's optimised placement (captured, unchanged)" if gated else
                      "Module 01 placement captured with Module 02's couplings, not his own calibration: its "
                      "printed values are not reproduced; listed, not gated"),
              "source": f"{rel(NG / v['source']['module'])} {v['source']['function']} {v['source']['lines']}",
              "tex": v.get("tex", []), "state": state_of(v),
              "tolerance_print": PRINT_TOL, "tolerance_source": PRINT_TOL_SOURCE,
              "stratum": "placement" if gated else "placement-ungated"}
        f = fl.get(nid) if gated else None
        if f:
            it["ansatz"] = {"key": f["ansatz"], "note": f["note"], "x_opt": f["x_opt"], "n_params": f["n_params"]}
            it["tolerance_floor"] = {"pair_distance_fm": f["dd_fm"], "relative_turn_deg": f["turn_deg"],
                                     "dV_MeV": f["dV_MeV"],
                                     "source": "ansatz-floors-v0.json: his V polished in his ansatz from his "
                                               "x_opt (his convergence gap)"}
            it["tolerance"] = {k: max(PRINT_TOL[k], it["tolerance_floor"][k]) for k in PRINT_TOL}
        else:
            it["tolerance"] = dict(PRINT_TOL)
        out.append(it)
    return out


def static_vs(raw, asm):
    """Printed Module 02 static V (sec. 11-12) bound to the captured placement of the same architecture. For a star
    variant the tolerance is max(printed precision, his convergence gap dV) (ansatz-floors-v0.json)."""
    fl = floors()
    out = []
    m02 = [r for r in raw if r["id"].startswith("M02:")]
    for (nid, key), (n, v) in asm.items():
        if not key.startswith("m02-") or v["source"]["module"][:10] != "trefoil_02":
            continue
        lab = v["label"].strip()
        V = (v.get("energy") or {}).get("V_static_MeV")
        if V is None:
            continue
        hit = [r for r in m02 if lab in r["context"] and "|" in r["context"]]
        if hit:
            line = hit[0]["id"].split(":")[1]
            vals = [r for r in m02 if r["id"].startswith(f"M02:{line}:") and "." in r["printed"]
                    and abs(r["value"] - V) < 1.0]
            r = vals[0]
            out.append({"id": f"V:{nid}:{key}", "layer": "curated", "kind": "static_v", "nuclide": nid,
                        "variant": key, "default": bool(v.get("default")), "value": r["value"],
                        "tolerance": r["tolerance"], "source": r["source"], "raw": r["id"],
                        "what": f"Module 02 static V of '{lab}' (MeV)", "state": state_of(v),
                        "stratum": "static_v-printed"})
        else:
            out.append({"id": f"V:{nid}:{key}", "layer": "curated", "kind": "static_v", "nuclide": nid,
                        "variant": key, "default": bool(v.get("default")), "value": round(V, 2),
                        "tolerance": 0.005,
                        "tolerance_source": "not printed; Module 02 prints static V to 0.01 MeV (output l.7-77)",
                        "source": f"{rel(NG / v['source']['module'])} {v['source']['function']} "
                                  f"{v['source']['lines']} (seed_meta, his code, captured)",
                        "what": f"Module 02 static V of seed '{lab}' (MeV)", "state": state_of(v),
                        "stratum": "static_v-seed"})
    for it in out:
        f = fl.get(it["nuclide"]) if it["default"] else None
        if f and abs(f["dV_MeV"]) > it["tolerance"]:
            it["tolerance_print"] = it["tolerance"]
            it["tolerance"] = abs(f["dV_MeV"])
            it["tolerance_floor_source"] = "ansatz-floors-v0.json dV_MeV: his optimiser stopped this far above " \
                                           "his own optimum in his ansatz"
    return out


def rankings(asm):
    """E(star) < E(rival) for every other listed architecture of the same nuclide (tex Table z3-z7 names the star
    partition as the ground state, tex l.1253-1276), plus the Module 02 header's explicit claims."""
    header = {("11Li", "m02-3x3hringouter2n"): "M02 l.12-13: static contact selects 11Li 3t + polar 2n over outer 2n",
              ("12C", "m02-hoyleopenbentarm3ahinge"): "M02 l.13-14: 12C closed C3 3a over open Hoyle hinge",
              ("14N", "m02-unrearrangednnps"): "M02 l.14: 14N cis 3a + d over unrearranged trans n + p"}
    rings = {"m02-tetcone3dring", "m02-chiralvortex3d", "m02-axialparallel3d", "m02-tetcone3dn",
             "m02-mirrortetcone3dp", "m02-4xdchiralringhubn", "m02-5xdbipyramids6", "m02-5xdtetconebipyramid",
             "m02-5xdvortexbipyramid", "m02-6dhexagonalring", "m02-6dhexringpolar2n", "m02-6dhexringd1hub"}
    out = []
    stars = {nid: (key, v) for (nid, key), (n, v) in asm.items() if v.get("default")}
    for (nid, key), (n, v) in asm.items():
        if v.get("default") or not key.startswith("m02-") or nid not in stars:
            continue
        skey, sv = stars[nid]
        if not skey.startswith("m02-"):
            continue
        if (nid, key) in header:
            src, strat = header[(nid, key)], "ranking-header"
        elif key in rings:
            src, strat = ("M02 l.15-19: Nd deuteron rings, falsely favoured by static V, lose to the star in "
                          "Module 04 by +18.7 to +34.5 MeV (tex Table z3-z7 l.1245-1276 margins)"), "ranking-ring"
        else:
            src, strat = "tex l.1253-1276: the star partition is the ground state", "ranking-star"
        out.append({"id": f"rank:{nid}:{key}", "layer": "curated", "kind": "ranking", "nuclide": nid,
                    "lower": skey, "higher": key, "source": src, "tolerance": "sign",
                    "states": {"lower": state_of(sv), "higher": state_of(v)}, "stratum": strat})
    return out


def predicates():
    tex = rel(TEX)
    m02 = rel(NG / "trefoil_02_static_cuts_and_scission_paths.py")
    return [
        {"id": "pred:no-crossing", "kind": "predicate", "scope": "every state",
         "rule": "no station pair of two different nucleons closer than r_t,i + r_t,j, at any of his 3 spin phases "
                 "tau in {0, 2pi/9, 4pi/9}, 18 stations per tube (his contact rule)",
         "observable": "min_contact_ratio", "op": ">=", "value": 1.0, "tolerance": 5e-5,
         "tolerance_source": "M01 output l.303-370: d/(r_i+r_j) printed to 4 decimals",
         "source": f"{tex}:900-906 (eq:exact_quadratic_touch); {m02}:90-104, 258-306"},
        {"id": "pred:proper-frames", "kind": "predicate", "scope": "every state",
         "rule": "every frame a proper rotation (one chirality: Lk_F = -6 for p and n)",
         "observable": "min_det", "op": ">=", "value": 1.0, "tolerance": 5e-5,
         "tolerance_source": "M01 output l.15: Lk_F printed to 4 decimals",
         "source": f"{tex}:354, 365-371; {rel(NG / 'trefoil_01_Output.txt')}:15"},
        {"id": "pred:no-linking", "kind": "predicate", "scope": "every state",
         "rule": "no two nucleon centre lines linked (Gauss linking number 0); follows from no-crossing under "
                 "continuous motion from his unlinked placements",
         "observable": "max_abs_linking", "op": "<=", "value": 0.0, "tolerance": 0.5,
         "tolerance_source": "an integer; 0.5 separates 0 from 1",
         "source": f"{tex}:900-906 with his placements (all linking 0)"},
        {"id": "pred:4He-spin-nulls", "kind": "predicate", "scope": "4He star",
         "rule": "sum of the four spin axes = 0 (proposition prop:c2v_disphenoid)",
         "observable": "abs_sum_spins", "op": "<=", "value": 0.0, "tolerance": 0.005,
         "tolerance_source": "tex l.849: numerical residual printed 0.00",
         "source": f"{tex}:848-856"},
        {"id": "pred:4He-angles", "kind": "predicate", "scope": "4He star",
         "rule": "p-n spin axes at 90 deg, p-p and n-n at 180 deg (antiparallel)",
         "observable": "max_abs_dot_error", "op": "<=", "value": 0.0, "tolerance": 0.01,
         "tolerance_source": "M01 output l.387-411: spin vectors printed to 0.01 per component",
         "source": f"{tex}:850-860 (H7 in SPEC)"},
        {"id": "pred:rigid-blocks", "kind": "predicate", "scope": "states that declare blocks",
         "rule": "a declared seed block (4He, 3H, 3He, d) keeps his block's internal geometry: assemblies move "
                 "whole blocks (inst, eval_assembly skips intra-block pairs); sealed A <= 4 super-nucleons",
         "observable": "block_deviation", "op": "<=", "value": 0.0,
         "tolerance": {"pair_distance_fm": 0.005, "relative_turn_deg": 0.05},
         "source": f"{m02}:250-256, 258-283; {tex}:713"},
        {"id": "pred:wall-speed", "kind": "predicate", "scope": "dynamics models", "gated": False,
         "rule": "cavity wall speed |u_wall| <= v_s = sqrt(alpha) c = 0.0854c",
         "observable": "max_wall_speed_c", "op": "<=", "value": 0.08542, "tolerance": 5e-6,
         "source": f"{tex}:472; {rel(NG / 'trefoil_01_Output.txt')}:461-462",
         "ambiguous": "his own M01 l.461 prints a hollow-pipe u/c = 0.3091 > v_s/c and explains it by exterior "
                      "added mass, so which speed the bound limits is unclear: reported, not gated (question)"},
    ]


def laws():
    fc, mm = rel(LEAN["FieldCalculus"]), rel(LEAN["MechanicsMass"])
    return [
        {"id": "law:momentum", "kind": "law", "statement": "closed system: total linear momentum conserved",
         "source": f"{fc}:1123 noether_translational_stress_conservation; {fc}:401 navier_stokes_momentum_conservation",
         "test": "T = gamma = 0 run from a kicked state: |P(t) - P(0)| <= tol (P scale = sum |p_i|)",
         "tolerance": 1e-9, "tolerance_source": "OURS numeric: float64 round-off scale; the law is exact"},
        {"id": "law:angular-momentum", "kind": "law",
         "statement": "closed system: total angular momentum (orbital + spin) conserved",
         "source": f"{fc}:1145 noether_lorentz_spin_conservation (div L + div Sigma = 0)",
         "test": "same run: |J(t) - J(0)| <= tol x J scale, J = sum x_i x p_i + L_i",
         "tolerance": 1e-9, "tolerance_source": "OURS numeric: float64 round-off scale; the law is exact"},
        {"id": "law:energy", "kind": "law", "statement": "closed system: energy conserved",
         "source": f"{fc}:394 bernoulli_energy_conservation (from covariant_conservation l.389)",
         "test": "|H(t) - H(0)| over the run shrinks with the step: err(h)/err(h/2) >= 2.8 (a consistent "
                 "integrator), or err below 1e-9 relative",
         "tolerance": 2.8, "tolerance_source": "OURS numeric: second-order integrators give 4, first order 2"},
        {"id": "law:invariance", "kind": "law",
         "statement": "the closed-system energy is invariant under a global translation and rotation (the "
                      "symmetry premises L_xi U = 0, rot_residual = 0 of the Noether theorems)",
         "source": f"{fc}:1123-1126 (h_trans_sym), {fc}:1145-1150 (h_rot_sym)",
         "test": "|E(shifted, turned) - E| <= tol (1 + |E|); a tether or restraint to fixed positions fails",
         "tolerance": 1e-9, "tolerance_source": "OURS numeric: float64 round-off scale"},
        {"id": "law:shear-nonneg", "kind": "law", "gated": False,
         "statement": "stored Frobenius shear load P_shear >= 0",
         "source": f"{mm}:340 P_shear_hamiltonian_nonneg",
         "test": "only for models that expose a field energy density; trefoil-level models do not",
         "tolerance": 0.0},
    ]


# ------------------------------------------------------------------------------------------------ split
def stratum_of(it):
    return it.get("stratum") or it["kind"]


def split(items, salt):
    """-> {id: 'dev'|'reserved'}."""
    by = {}
    for it in items:
        by.setdefault(stratum_of(it), []).append(it)
    side = {}
    for st, group in by.items():
        forced = [it for it in group if it["kind"] in ("law", "predicate", "constant")
                  or it.get("nuclide") in BURNED_NUCLIDES]
        free = [it for it in group if it not in forced]
        for it in forced:
            side[it["id"]] = "dev"
        if len(group) < 2 or not free:
            for it in free:
                side[it["id"]] = "dev"
            continue
        free.sort(key=lambda it: hashlib.sha256((salt + it["id"]).encode()).hexdigest())
        k = max(1, math.ceil(RESERVE_FRACTION * len(group)))
        k = min(k, len(free) - (0 if forced else 1))
        for i, it in enumerate(free):
            side[it["id"]] = "reserved" if i < k else "dev"
    return side


def sources():
    files = [NG / f for f, _ in OUTPUTS.values()] + [TEX, ASSEMBLIES, FLOORS] + list(LEAN.values())
    return {rel(p): sha256_file(p) for p in files}


def build_all():
    raw = raw_outputs() + raw_tex()
    _, asm = his_placements()
    cur = constants(raw) + placements(asm) + static_vs(raw, asm) + rankings(asm)
    for it in predicates() + laws():
        it["layer"] = "curated"
        it.setdefault("stratum", it["kind"])
        cur.append(it)
    return raw, cur


def cmd_build(reserved_path):
    reserved_path = Path(reserved_path)
    if reserved_path.exists() or DEV_FILE.exists():
        sys.exit(f"refusing: {DEV_FILE.name} or {reserved_path} exists (the catalogue is built once; a new one is "
                 f"a new version)")
    raw, cur = build_all()
    salt = secrets.token_hex(16)
    side = split(raw + cur, salt)
    meta = {"version": VERSION, "upstream": "asymmetric-tensor upstream 22b2b43 (repos/asymmetric-tensor)",
            "sources_sha256": sources(), "reserve_fraction": RESERVE_FRACTION,
            "burned_nuclides": sorted(BURNED_NUCLIDES)}
    dev = {**meta, "split": "dev", "items": [it for it in raw + cur if side[it["id"]] == "dev"]}
    res = {**meta, "split": "reserved", "salt": salt,
           "items": [it for it in raw + cur if side[it["id"]] == "reserved"]}
    DEV_FILE.write_text(json.dumps(dev, indent=1) + "\n")
    reserved_path.parent.mkdir(parents=True, exist_ok=True)
    reserved_path.write_text(json.dumps(res, indent=1) + "\n")
    os.chmod(reserved_path, 0o600)
    print(json.dumps({"dev_file": rel(DEV_FILE), "dev_sha256": sha256_file(DEV_FILE),
                      "reserved_file": str(reserved_path), "reserved_sha256": sha256_file(reserved_path),
                      "dev_items": len(dev["items"]), "reserved_items": len(res["items"])}, indent=1))


def counts(items_dev, items_res=None):
    out = {}
    for split_name, items in (("dev", items_dev), ("reserved", items_res or [])):
        for it in items:
            k = it["kind"] if it["layer"] == "curated" else "printed:" + it["id"].split(":")[0]
            out.setdefault(k, {"dev": 0, "reserved": 0})[split_name] += 1
    return out


def cmd_check():
    dev = json.loads(DEV_FILE.read_text())
    bad = {p: h for p, h in dev["sources_sha256"].items() if sha256_file(ROOT / p) != h}
    print(json.dumps({"dev_sha256": sha256_file(DEV_FILE), "sources_changed": bad}, indent=1))
    return 1 if bad else 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "build":
        cmd_build(a[a.index("--reserved") + 1] if "--reserved" in a else RESERVED_DEFAULT)
    elif a[0] == "check":
        sys.exit(cmd_check())
    elif a[0] == "counts":
        dev = json.loads(DEV_FILE.read_text())["items"]
        res = None
        rp = Path(a[a.index("--reserved") + 1]) if "--reserved" in a else RESERVED_DEFAULT
        if rp.exists():
            res = json.loads(rp.read_text())["items"]
        print(json.dumps(counts(dev, res), indent=1))
    elif a[0] == "dry":           # build in memory, print counts per kind (no files written, no split)
        raw, cur = build_all()
        c = {}
        for it in raw + cur:
            k = it["kind"] if it["layer"] == "curated" else "printed:" + it["id"].split(":")[0]
            c[k] = c.get(k, 0) + 1
        print(json.dumps(c, indent=1))
    else:
        sys.exit(__doc__)
