#!/usr/bin/env python3
"""Computed theory and conventional comparators for the per-nuclide papers (used by make_paper.py).

Every number comes from a file **as committed at HEAD** (`git show HEAD:path`): a results file, its committed
data, or a committed comparator table. An uncommitted or modified result never reaches a paper. Stdlib only.
Nothing here is calculated beyond unit conversion, theory − measured and B = −E/A.

Residuals ("Δ") on sealed cards (the gap-loop lockbox) read `SEALED`. Predictions are always shown. The one
exception: round-1 sources print a residual there where a committed results file already reports that comparison
(`pub=True`). Everything added in round 2 (`sd()`, or `delta()` without `pub`) is `SEALED` there without exception.
The heavy-anchor forecast is read from its committed predictions (659d9b2) and lap-end score (c77891b); the score
holds no truth for a lockbox row.
"""
import csv, functools, gzip, hashlib, io, json, math, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RES = "nuclear/theory/results/"
COMP = "nuclear/cards/data/comparators/"
AUDIT = RES + "m05-final-audit-work/"
LOCKBOX_SHA = "60332998bfeaf87b"
WHELD = "SEALED"


@functools.cache
def blob(path):
    data = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{path}"], check=True, capture_output=True).stdout
    return gzip.decompress(data) if path.endswith(".gz") else data


def text(path):
    return blob(path).decode("utf-8")


def js(path):
    return json.loads(text(path))


def table(path):
    return list(csv.DictReader(io.StringIO(text(path))))


@functools.cache
def sealed():
    ns = {"__file__": str(ROOT / "nuclear/gap-loop/lockbox.py"), "__name__": "lockbox"}
    exec(compile(text("nuclear/gap-loop/lockbox.py"), "lockbox.py", "exec"), ns)
    box = ns["lockbox"]()
    digest = hashlib.sha256(("\n".join(sorted(box)) + "\n").encode()).hexdigest()
    assert digest.startswith(LOCKBOX_SHA), "lockbox list changed"
    return box


def link(path):
    name = path.rsplit("/", 1)[-1]
    return f"[{name}]({'../' + path[len('nuclear/'):]})"


# --- source registry: key -> (tag, what, pin, results file, verdict) ------------------------------------------
M05, M04, M03 = "03af72a", "03af72a", "d2bda8d"
REPLAY = "replay of exposed values; no verdict"
OURS_VAR = "our variant, exposed; no verdict"
SRC = {}


def src(key, tag, what, pin, path, verdict):
    pin = " / ".join(dict.fromkeys(pin.split(" / ")))
    SRC[key] = (tag, what, pin, link(path), verdict)
    return key


audit_md = RES + "m05-final-audit.md"
S2P = src("m05-2a", "computed", "Binyamin's M05 Stage 2A as printed (`run_stage2_macro_cores`; hand-typed architectures and scale grids; couplings fitted at A = 2 only)", M05, audit_md, REPLAY)
S2C = src("m05-2a-conv", "computed", "ours: M05 Stage 2A architectures with the scale minimised and the Euler grid converged (N = 32/40)", M05, audit_md, OURS_VAR)
S3B = src("m05-3b", "computed", "M05 Stage 3B M(A,Z)/A as printed (mixes E_LOCV4 and E_C3 columns, audit §4)", M05, audit_md, REPLAY)
S3BC = src("m05-3b-conv", "computed", "ours: M05 Stage 3B rerun on the variational cores", M05, audit_md, OURS_VAR)
S3AC = src("m05-3a-conv", "computed", "ours: M05 Stage 3A rerun on the variational cores", M05, audit_md, OURS_VAR)
OSR = src("m05-3a-scan", "computed", "M05 Stage 3A fields, ours: every (ℓ, j) root scanned (`odd_spins.py replay`)", M05, RES + "odd-spins-replay.md", REPLAY)
OSF = src("m05-3a-forecast", "computed", "M05 Stage 3A fields on the ⁵⁶Ni core (`odd_spins.py forecast`)", M05, RES + "odd-spins-score.md", "preregistered test: M05 **does not earn credit** vs WS Universal")
POLE = src("m05-pole", "computed", "M05 Stage 4A box-free Breit–Wigner pole and neutron WKB; converged width is our finer energy scan", M05, audit_md, REPLAY)
A4R = src("m05-4a-replay", "computed", "M05 Stage 4A α WKB on its own five examples (measured Qα input; typed constants)", M05, audit_md, REPLAY)
A4W = src("m05-4a-chart", "computed", "M05 Stage 4A α WKB, unchanged (measured Qα input; typed G, our extension G = 22 / 24 at N = 126)", M05, RES + "alpha-chartwide.md",
          "preregistered test: PASS vs Viola–Seaborg on even–even rms only; loses to Royer in every Z subset (post hoc), so no evidence of an advantage")
B4T = src("m05-4b", "computed-then-tuned", "M05 Stage 4B with its typed M_GT² and one typed Σ per transition (tuned: our classification; the Σ close the gap to this T½)", M05, audit_md, REPLAY)
B40 = src("m05-4b-sigma0", "computed", "ours: M05 Stage 4B with typed M_GT² and Σ = 0 (measured Q input)", M05, audit_md, OURS_VAR)
B4N = src("m05-4b-neutron", "computed", "M05 Stage 4B as printed (its typed Σ is 0 for this transition; measured Q input)", M05, audit_md, REPLAY)
E2S = src("m05-4c", "computed", "M05 Stage 4C B(E2) and γ half-life (measured Eγ input)", M05, audit_md, REPLAY)
E2T = src("m05-4c-tuned", "computed-then-tuned", "M05 Stage 4C ¹⁷F E2 with a typed 1.12 radial factor (tuned: our classification)", M05, audit_md, REPLAY)
FF3 = src("m04-ff-a3", "computed", "M04 LOCV states, ours: one-body charge operator with M01 nucleon factors", M04, RES + "trinucleon-ff-locv.md",
          "preregistered source retest: screen PASS (narrow); Argonne better; no practical promotion")
FF3M3 = src("m03-ff-a3", "computed", "M03 states, same operator (value quoted in the LOCV results table)", M03, RES + "trinucleon-ff-locv.md", "first preregistered test: STOP")
EN4 = src("m04-energy", "computed", "M04 ground-state energy from the committed state export (couplings fitted at A = 2 only)", M04, RES + "trinucleon-ff-locv.md", REPLAY)
FF4 = src("m04-ff-he4", "computed", "M04 ⁴He state, ours: unchanged one-body charge operator", M04, RES + "he4-ff.md", "preregistered test: **STOP** (C3–C5 fail)")
MU3 = src("m03-mu", "computed", "M03 states, ours: one-body magnetic operator", M03, RES + "a3-moments.md", "preregistered test: **FAIL**")
MU4 = src("m04-mu", "computed", "M04 LOCV states, ours: one-body magnetic operator", M04, RES + "a3-moments.md", "preregistered test: **FAIL**")
GT3 = src("m03-gt", "computed", "M03 states, ours: one-body Gamow–Teller operator", M03, RES + "gt-matrix.md", "preregistered test: **FAIL** (ft and one-body benchmark)")
GT4 = src("m04-gt", "computed", "M04 LOCV states, ours: one-body Gamow–Teller operator", M04, RES + "gt-matrix.md", "preregistered test: **FAIL** (ft and one-body benchmark)")
GT3T = src("m03-gt-t", "computed-then-tuned", "M05 Stage 4B with the M03 B_GT and M05's typed Σ = 0.18", f"{M03} / {M05}", RES + "gt-matrix.md", "substitution, not a preregistered pass rule")
GT4T = src("m04-gt-t", "computed-then-tuned", "M05 Stage 4B with the M04 B_GT and M05's typed Σ = 0.18", f"{M04} / {M05}", RES + "gt-matrix.md", "substitution, not a preregistered pass rule")
GT30 = src("m03-gt-0", "computed", "M05 Stage 4B with the M03 B_GT and Σ = 0", f"{M03} / {M05}", RES + "gt-matrix.md", "substitution, not a preregistered pass rule")
GT40 = src("m04-gt-0", "computed", "M05 Stage 4B with the M04 B_GT and Σ = 0", f"{M04} / {M05}", RES + "gt-matrix.md", "substitution, not a preregistered pass rule")
C14 = src("m04-c14", "computed", "M04 ¹⁴C and ¹⁴N states, ours: one-body Gamow–Teller operator", M04, RES + "c14-gt.md", "preregistered test: **FAIL** (both rules)")
C14E = src("m04-c14-energy", "computed", "M04 A = 14 ground-state energy from the committed state export", M04, RES + "c14-gt.md", "binding gate passed; not a mass test")
C14T = src("m04-c14-t", "computed", "M05 Stage 4B with the M04 B_GT, Σ = 0, measured endpoint", f"{M04} / {M05}", RES + "c14-gt.md", "preregistered test: **FAIL**")
C14TT = src("m04-c14-tt", "computed", "same, with Σ = 0.30 transferred from M05's ¹⁵O value (preregistered sensitivity check)", f"{M04} / {M05}", RES + "c14-gt.md", "sensitivity check only")

cmp_md = COMP + "README.md"
VS = src("vs", "conventional", "Viola–Seaborg, Sobiczewski–Patyk–Ćwiok 1989 coefficients (fitted Z ≥ 84)", "—", cmp_md, "comparator")
ROY = src("royer", "conventional", "Royer 2000", "—", cmp_md, "comparator")
LDF = src("ld-g4", "conventional", "liquid drop, Geant4 11.2.0 analytic coefficients", "—", cmp_md, "comparator")
LDR = src("ld-refit", "conventional", "liquid drop, five coefficients refitted to all measured AME2020 binding (**fitted, in-sample**)", "—", cmp_md, "comparator")
WS = src("ws", "conventional", "spherical Woods–Saxon 'Universal' (Dudek 1982), no refit; single-particle proxy", "—", cmp_md, "comparator")
WSO = src("ws-odd", "conventional", "Woods–Saxon 'Universal' as scored in the odd-spins study (25 fm box)", "—", RES + "odd-spins-replay.md", "comparator")
WSF = src("ws-odd-f", "conventional", "Woods–Saxon 'Universal' as scored in the odd-spins forecast", "—", RES + "odd-spins-score.md", "comparator")
BPS = src("beta-f", "conventional", "allowed continuum β phase space, point-charge F₀ (no EC, no radiative or shape corrections)", "—", cmp_md, "comparator (an input to a half-life, not a prediction of one)")
AFF = src("argonne", "conventional", "Argonne AV18+UIX / UX densities folded with nucleon form factors", "—", RES + "trinucleon-ff-locv.md", "comparator")
AFF4 = src("argonne4", "conventional", "Argonne AV18+UX VMC density × Kelly (one-body only)", "—", RES + "he4-ff.md", "comparator")
AMU = src("av18-ia-mu", "conventional", "AV18+UIX one-body (HH), Pastore et al., PRC 87, 035503 (2013)", "—", RES + "a3-moments.md", "comparator")
AGT = src("av18-ia-gt", "conventional", "AV18/UIX one-body g, Baroni et al., arXiv:1605.01620", "—", RES + "gt-matrix.md", "comparator")
STDF = src("std-f", "conventional", "standard f and λ = 1.2754 with M05's typed matrix elements", "—", audit_md, "comparator")
BM = src("e2-bm", "conventional", "Bohr–Mottelson effective charges (0.5, 1.5), oscillator radial integral", "—", audit_md, "comparator")
USD = src("e2-usd", "conventional", "USD effective charges (0.45, 1.36), oscillator radial integral", "—", audit_md, "comparator")
MAR = src("maris", "conventional", "Maris et al., PRL 106, 202502 (2011), no-core shell model", "—", RES + "c14-gt.md", "comparator")


# --- per-card store --------------------------------------------------------------------------------------------
class Card:
    def __init__(self):
        self.rows = {}    # row key -> {"label", "measured", "th": [(str, delta, src)], "cv": [...]}
        self.levels = {}  # ENSDF level_idx -> {"e": [(str, src)], "jp": [(str, src)]}
        self.gammas = {}  # (start_level_idx, end_level_idx) -> [(str, src)]
        self.arch = []    # (str, src)


CARDS = {}


def card(cid):
    return CARDS.setdefault(cid, Card())


class Ref:
    """Measured value as the paper holds it, for rows whose Δ the generator forms."""
    def __init__(self, nuc, levels):
        self.nuc, self.levels = nuc, levels

    def get(self, cid, col):
        r = self.nuc.get(cid)
        if not r or not r[col]:
            return None
        if col in ("mass_excess_keV", "binding_energy_per_nucleon_keV") and r["mass_excess_label"] != "measured":
            return None
        return float(r[col])


def delta(cid, model, meas, fmt="{:+.3f}", pub=False):
    if model is None or meas is None:
        return "—"
    if cid in sealed() and not pub:
        return WHELD
    return fmt.format(model - meas)


def given(cid, s, pub):
    """A Δ already formatted from a results file."""
    return s if pub or cid not in sealed() else WHELD


def add(cid, key, col, value, source, d="—", label=None, measured=None):
    row = card(cid).rows.setdefault(key, {"label": label or key, "measured": measured, "th": [], "cv": []})
    if measured and not row["measured"]:
        row["measured"] = measured
    row[col].append((value, d, source))


def lowest_level(ref, cid, jp):
    """Lowest ENSDF level with a firm, single J^pi (the proxy of odd_spins_data.py)."""
    best = None
    for r in ref.levels.get(cid, []):
        if r["jp"] != jp or "tentative" in r["jp_flags"] or "jp_multiple" in r["jp_flags"] or not r["energy_keV"]:
            continue
        if best is None or float(r["energy_keV"]) < float(best["energy_keV"]):
            best = r
    return best


def level_add(cid, idx, what, value, source):
    card(cid).levels.setdefault(idx, {"e": [], "jp": []})[what].append((value, source))


# --- M05 -------------------------------------------------------------------------------------------------------
CORE = {"16O": (8, 8), "20Ne": (10, 10), "24Mg": (12, 12), "28Si": (14, 14), "32S": (16, 16), "36Ar": (18, 18),
        "40Ca": (20, 20), "52Fe": (26, 26), "56Ni": (28, 28), "54Fe": (26, 28), "56Fe": (26, 30), "4He": (2, 2),
        "17O": (8, 9), "17F": (9, 8), "15N": (7, 8), "15O": (8, 7), "41Ca": (20, 21), "41Sc": (21, 20),
        "39K": (19, 20), "39Ca": (20, 19), "57Ni": (28, 29), "57Cu": (29, 28), "55Ni": (28, 27), "55Co": (27, 28),
        "n": (0, 1), "3H": (1, 2), "3He": (2, 1), "212Po": (84, 128), "216Rn": (86, 130), "220Ra": (88, 132),
        "224Th": (90, 134), "238U": (92, 146), "14C": (6, 8), "14N": (7, 7)}


def cid_of(name):
    z, n = CORE[name]
    return f"nuc-{z}-{n}"


def binding(cid, e_mev, source, ref, pub, label="B/A (keV)"):
    a = sum(map(int, cid.split("-")[1:]))
    ba = -e_mev / a * 1000
    add(cid, "ba", "th", f"{ba:.1f} (E = {e_mev:.3f} MeV)", source,
        delta(cid, ba, ref.get(cid, "binding_energy_per_nucleon_keV"), "{:+.1f}", pub))


def radius(cid, r, source, ref, pub):
    add(cid, "rch", "th", f"{r:.3f}", source, delta(cid, r, ref.get(cid, "charge_radius_fm"), "{:+.3f}", pub))


def m05(ref):
    run = text(AUDIT + "replay-cake/m05final-run.txt")
    var = text(AUDIT + "variant-cake.txt")
    printed = re.findall(r"^\s+(\d+\w+)\s+\(\s*\d+a\) \| (.+?)\s*\|\s*(-[\d.]+)\s+(-[\d.]+)\s+-[\d.]+\s*\|[^|]*\|\s*([\d.]+) /", run, re.M)
    conv = re.findall(r"^\s+(\d+\w+)\s+(.+?)\s+sc=([\d.]+) grid=(\d+)\s+E_C3=\s*(-[\d.]+) E_LOCV4=\s*(-[\d.]+) rE=([\d.]+)", var, re.M)
    assert len(printed) == 9 and len(conv) == 9
    for rows, source, which in ((printed, S2P, "printed"), (conv, S2C, "converged")):
        for row in rows:
            if which == "printed":
                name, arch, ec3, el4, re_ = row
                how = f"{arch}"
            else:
                name, arch, sc, grid, ec3, el4, re_ = row
                how = f"{arch}, scale {float(sc):.2f} fm, grid {grid}"
            cid = cid_of(name)
            for e, col in ((el4, "E_LOCV4"), (ec3, "E_C3")):
                ba_before = len(card(cid).rows.get("ba", {}).get("th", []))
                binding(cid, float(e), source, ref, True)
                v, d, s = card(cid).rows["ba"]["th"][ba_before]
                card(cid).rows["ba"]["th"][ba_before] = (f"{v} [{col}, {which}]", d, s)
            radius(cid, float(re_), source, ref, True)
            card(cid).arch.append((f"M05 tournament, {which}: {how}", source))
    for txt, source in ((run, S3B), (var, S3BC)):
        rows = re.findall(r"^\s+(4He|16O|40Ca|56Ni|54Fe|56Fe)\s+\([^)]*\)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)", txt, re.M)
        assert len(rows) == 6
        for name, mod, exp in rows:
            cid = cid_of(name)
            add(cid, "ma", "th", mod, source, f"{float(mod) - float(exp):+.4f}", "M/A (MeV/u)", f"{exp} (M05's input literal)")
    # Stage 3A on variational cores: only rows that differ from the printed ones
    orb = lambda t: {cid_of(m[0]) + "|" + m[1] + m[2]: (float(m[4]), bool(m[3])) for m in re.findall(
        r"^\s+(\d+[A-Z][a-z]?)\*?\s*\([^)]*\)\s*\|\s*(\d[spdf])_(\d/2)(\^-1)?[^|]*\|\s*([+-][\d.]+)", t, re.M)}
    base, new = orb(run), orb(var)
    assert len(base) == 11 and base.keys() == new.keys()
    for k, (v, hole) in new.items():
        if v != base[k][0]:
            cid, o = k.split("|")
            eps = -v if hole else v
            add(cid, f"eps:{o}", "th", f"{eps:+.3f}", S3AC, "see measured", f"ε({o}) single-particle (MeV)")


def odd_spins(ref):
    for path, tsrc, wsrc in ((RES + "odd-spins-replay.json", OSR, WSO), (RES + "odd-spins-forecast.json", OSF, WSF)):
        d = js(path)
        for lab, meas in d["measured"].items():
            cid = meas["card_id"]
            mg = next(g for g in d["m05"].values() if lab in g["18/320"])
            eps = {k: v["eps"] for k, v in mg["18/320"][lab]["orbitals"].items()}
            wide = mg["36/640"][lab]["orbitals"]
            ws = d["ws"]["universal"][lab]
            box = lambda o: " (box-limited)" if abs(wide[o]["eps"] - eps[o]) > 0.1 else ""
            wsbox = lambda o: " (box-limited)" if abs(ws["conv_shift"]["h=0.01,box=40.0"][o]) > 0.1 else ""
            pgs, wgs = mg["18/320"][lab]["gs"], ws["gs"]
            mark = lambda j: "agrees" if j == meas["gs_jp"] else "**wrong**"
            add(cid, "jp", "th", f"{pgs['jp']} ({pgs['orbital']})", tsrc, mark(pgs["jp"]))
            add(cid, "jp", "cv", f"{wgs['jp']} ({wgs['orbital']})", wsrc, mark(wgs["jp"]))
            level_add(cid, "0", "jp", f"{pgs['jp']} predicted g.s.", tsrc)
            go = next(o for o, v in meas["orbitals"].items() if v and abs(v["Ex_MeV"]) < 1e-9)
            sign = 1 if meas["kind"] == "particle" else -1
            for o, v in meas["orbitals"].items():
                if not v:
                    continue
                m = f"{v['eps_MeV']:+.3f} (proxy: separation energy and level, ours)"
                add(cid, f"eps:{o}", "th", f"{eps[o]:+.3f}{box(o)}", tsrc, f"{eps[o] - v['eps_MeV']:+.3f}",
                    f"ε({o}) single-particle (MeV)", m)
                add(cid, f"eps:{o}", "cv", f"{ws['orbitals'][o]:+.3f}{wsbox(o)}", wsrc, f"{ws['orbitals'][o] - v['eps_MeV']:+.3f}",
                    f"ε({o}) single-particle (MeV)", m)
                if o == go:
                    continue
                lv = lowest_level(ref, cid, jp_of(o))
                if not lv:
                    continue
                for col, e, source, flag in (("th", eps, tsrc, box(o)), ("cv", ws["orbitals"], wsrc, wsbox(o))):
                    ex = sign * (e[o] - e[go]) * 1000
                    add(cid, f"E:{lv['level_idx']}", col, f"{ex:.0f}{flag}", source, f"{ex - float(lv['energy_keV']):+.0f}")
                    if col == "th":
                        level_add(cid, lv["level_idx"], "e", f"{ex:.0f}{flag}", source)
                        level_add(cid, lv["level_idx"], "jp", f"{jp_of(o)} ({o})", source)
        # converged-variant rows get the same proxy and a Δ
        for lab, meas in d["measured"].items():
            row_card = card(meas["card_id"])
            for o, v in meas["orbitals"].items():
                row = row_card.rows.get(f"eps:{o}")
                if v and row:
                    row["th"] = sorted([(val, f"{float(val.split()[0]) - v['eps_MeV']:+.3f}" if dl == "see measured" else dl, s)
                                 for val, dl, s in row["th"]], key=lambda x: x[2] == S3AC)


def jp_of(orbital):
    l = "spdfgh".index(orbital[1])
    return f"{orbital[2:]}{'-' if l % 2 else '+'}"


def alpha(ref):
    comp = {r["card_id"]: r for r in table(COMP + "alpha_decay.csv")}
    run = {r["card_id"]: r for r in table(RES + "alpha-chartwide-run.csv")}
    rep = js(AUDIT + "checks-cake.json")["alpha_comparators"]
    replay = {cid_of(k): v["log10_T_M05"] for k, v in rep.items()}
    key, label = "talpha", "Partial T½(α) (s); Δ in dex"
    for cid, r in comp.items():
        t = float(r["nominal_alpha_half_life_s"]) if r["nominal_alpha_half_life_s"] else None
        meas = f"{t:.4g} (NUBASE2020 T½ / α branch)" if t else "— (no numeric partial half-life)"
        lt = math.log10(t) if t else None
        # these comparisons are in the committed, lockbox-logged chart-wide score
        d = lambda x: f"{x - lt:+.2f} dex" if lt is not None else "—"
        z = int(r["Z"])
        add(cid, key, "cv", f"{10 ** float(r['royer_log10_half_life_s']):.3g}" + (" (light extrapolation)" if z < 52 else ""),
            ROY, d(float(r["royer_log10_half_life_s"])), label, meas)
        add(cid, key, "cv", f"{10 ** float(r['vs_log10_half_life_s']):.3g}" + (" (**extrapolated**, Z < 84)" if z < 84 else " (in fit range)"),
            VS, d(float(r["vs_log10_half_life_s"])), label, meas)
        if cid in run and run[cid]["status"] == "ok":
            x = float(run[cid]["m05_half_life_s"])
            add(cid, key, "th", f"{x:.3g}", A4W, d(math.log10(x)), label, meas)
        elif cid in replay:
            add(cid, key, "th", f"{10 ** replay[cid]:.3g}", A4R, d(replay[cid]), label, meas)
    assert sum(c in comp for c in run) == 637


def beta_replay(ref):
    chk = js(AUDIT + "checks-cake.json")
    for name, v in chk["beta"].items():
        cid = cid_of(name)
        meas = v["T_exp"]
        # a transition with no typed Σ (the neutron) has one M05 value, not two
        rows = [("th", v["T_M05"], B4T if v["sgs"] else B4N), ("cv", v["T_std_sameM2"], STDF)]
        if v["sgs"]:
            rows.append(("th", v["T_M05_sgs0"], B40))
        for col, t, source in rows:
            add(cid, "t12", col, f"{t:.4g}", source, f"×{t / meas:.3f}")
    # E2
    e = chk["e2"]
    for name, tuned, t_ps, exp_ps in (("17O", False, 1037.7, 178.6), ("17F", True, 334.1, 286.0)):
        cid, source = cid_of(name), E2T if tuned else E2S
        run = text(AUDIT + "replay-cake/m05final-run.txt")
        assert f"T_1/2(gamma) = {t_ps} ps (Exp {exp_ps} ps)" in run
        bexp = e[f"B_exp_implied_{name}"]
        lab = "B(E2; 1/2+ → 5/2+) (e²fm⁴)"
        meas = f"{bexp:.3g} (implied by M05's T½ literal)"
        add(cid, "be2", "th", f"{e[f'B_{name}_M05']:.3g}", source, f"×{e[f'B_{name}_M05'] / bexp:.2f}", lab, meas)
        for k, s in ((f"B_{name} BM (0.5, 1.5) HO radial", BM), (f"B_{name} USD (0.45, 1.36) HO radial", USD)):
            add(cid, "be2", "cv", f"{e[k]:.3g}", s, f"×{e[k] / bexp:.2f}", lab, meas)
        add(cid, "tg", "th", f"{t_ps}", source, f"×{t_ps / exp_ps:.2f}", "T½ of the 1/2+ level (ps)", f"{exp_ps} (M05's input literal)")
        lv = lowest_level(ref, cid, "1/2+")
        card(cid).gammas.setdefault((lv["level_idx"], "0"), []).append((f"B(E2) {e[f'B_{name}_M05']:.3g} e²fm⁴", source))
    # 17O d3/2 neutron resonance
    cid = cid_of("17O")
    lv = lowest_level(ref, cid, "3/2+")
    pa, pc = chk["bw_pole"]["upstream_fn"], chk["bw_pole"]["E600"]
    val = (f"E_res(n) = {pa['E_res']:+.3f} MeV, Γ_n = {pa['Gamma_MeV'] * 1000:.1f} keV printed "
           f"({pc['E_res']:+.3f} MeV, {pc['Gamma_MeV'] * 1000:.1f} keV on a converged scan)")
    level_add(cid, lv["level_idx"], "e", val, POLE)
    lab, meas = "Γ_n of the lowest 3/2+ (keV)", "96.0 (M05's input literal)"
    for x, which in ((pa, "printed"), (pc, "converged")):
        add(cid, "gn", "th", f"{x['Gamma_MeV'] * 1000:.1f} ({which})", POLE, f"{x['Gamma_MeV'] * 1000 - 96.0:+.1f}", lab, meas)


def few_body(ref):
    ff = js(RES + "trinucleon-ff-locv-score.json")["isotopes"]
    model = js(RES + "trinucleon-ff-locv-model.json")["isotopes"]
    m03r = re.search(r"previous M03 states \(fm\) \| ([\d.]+) \| ([\d.]+) \|", text(RES + "trinucleon-ff-locv.md"))
    for i, iso in enumerate(("3H", "3He")):
        cid = cid_of(iso)
        lab = "F_ch(q²): median abs. relative error, 10 Collard rows (%)"
        meas = "data: Collard et al., HEPL-336 (1964)"
        add(cid, "ff", "th", f"{ff[iso]['model']['median_abs_rel'] * 100:.2f}", FF3, "—", lab, meas)
        add(cid, "ff", "cv", f"{ff[iso]['argonne']['median_abs_rel'] * 100:.2f}", AFF, "—", lab, meas)
        binding(cid, model[iso]["E_m04"], EN4, ref, False)
        radius(cid, model[iso]["r_ch_slope"], FF3, ref, False)
        radius(cid, float(m03r.group(i + 1)), FF3M3, ref, False)
    he = js(RES + "he4-ff-score.json")
    m4 = js(RES + "he4-ff-model.json")
    cid = cid_of("4He")
    binding(cid, m4["state"]["energy_m04_mev"], EN4, ref, False)
    radius(cid, m4["checks"]["r2_ch_slope_fm2"] ** 0.5, FF4, ref, False)
    p, a = he["predictors"]["model"], he["predictors"]["argonne_kelly"]
    exp = he["experimental_peak_row"]
    meas = "data: Frosch et al., digitised replot"
    for key, lab, m, x, y in (
            ("ff", "F_ch(q²): median abs. relative error, 20 rows (%)", meas, f"{p['median_abs_rel'] * 100:.2f}", f"{a['median_abs_rel'] * 100:.2f}"),
            ("ffzero", "First zero of F_ch (q², fm⁻²)", "preregistered window 9.5–11.0", f"{p['diffraction']['first_zero_q2_fm2']:.2f}", f"{a['diffraction']['first_zero_q2_fm2']:.2f}"),
            ("ffmax", "Second maximum of the magnitude of F_ch", f"{exp['fch_he4']} ± {exp['dfch_he4']} at q² = {exp['q2_fm2']:g} fm⁻²",
             f"{p['diffraction']['second_max_abs_fch']:.3g} (at q² = {p['diffraction']['second_max_q2_fm2']:.1f})",
             f"{a['diffraction']['second_max_abs_fch']:.3g} (at q² = {a['diffraction']['second_max_q2_fm2']:.1f})")):
        add(cid, key, "th", x, FF4, "—", lab, m)
        add(cid, key, "cv", y, AFF4, "—", lab, m)
    mu = js(RES + "a3-moments-score.json")
    for iso in ("3H", "3He"):
        cid = cid_of(iso)
        meas = mu["measured"]["isotopes"][iso]["mu_N"]
        for m, source in (("M03", MU3), ("M04", MU4)):
            v = mu[m]["isotopes"][iso]
            add(cid, "mu", "th", f"{v['mu_mu_N']:+.4f}", source, f"{v['delta_experiment_mu_N']:+.4f}")
        x = mu["IA_reference"]["isotopes_mu_N"][iso]
        add(cid, "mu", "cv", f"{x:+.3f}", AMU, f"{x - meas:+.4f}")
    gt = js(RES + "gt-matrix-score.json")["rows"]
    cid = cid_of("3H")
    lab, meas = "Gamow–Teller B_GT (³H → ³He)", f"{3 * 0.9511 ** 2:.4f} (3g² of the extracted g = 0.9511(13), Baroni et al.; includes exchange currents)"
    for k, source in (("m03", GT3), ("locv", GT4)):
        add(cid, "bgt", "th", f"{gt[k]['B_GT']:.4f}", source, f"{gt[k]['B_GT'] - 3 * 0.9511 ** 2:+.3f}", lab, meas)
        add(cid, "ft", "th", f"{gt[k]['ft_corrected_s']:.1f}", source, f"{gt[k]['ft_fractional_error'] * 100:+.2f} %",
            "Corrected ft (s)", "1134.6 ± 3.1 (Simpson 1987)")
        for s, tsrc in zip(gt[k]["stage4b"], (GT3T, GT30) if k == "m03" else (GT4T, GT40)):
            assert (s["sigma"] == 0.18) == (tsrc in (GT3T, GT4T))
            add(cid, "t12", "th", f"{s['t_s']:.4g}", tsrc, f"×{s['ratio']:.3f}")
    add(cid, "bgt", "cv", f"{3 * 0.9224 ** 2:.4f} (3g², g = 0.9224)", AGT, f"{3 * (0.9224 ** 2 - 0.9511 ** 2):+.3f}", lab, meas)
    c = js(RES + "c14-gt-score.json")
    cid = cid_of("14C")
    meas = f"{c['ft_implied_B_GT']:.3g} (inferred from ENSDF log ft)"
    lab = "Gamow–Teller B_GT (¹⁴C → ¹⁴N g.s.)"
    add(cid, "bgt", "th", f"{c['B_GT']:.3f}", C14, f"×{c['ratio_to_ft_implied_B_GT']:.3g}", lab, meas)
    for k, name in (("NN", "NN only"), ("NN_3N_cD_m0p2", "NN+3N, c_D = −0.2"), ("NN_3N_cD_m2", "NN+3N, c_D = −2.0, preferred by this decay")):
        x = c["Maris_Nmax8_B_GT"][k]
        add(cid, "bgt", "cv", f"{x:.3g} ({name})", MAR, f"×{x / c['ft_implied_B_GT']:.3g}", lab, meas)
    add(cid, "logft", "th", f"{c['implied_log_ft']:.3f}", C14, f"{c['implied_log_ft'] - c['ENSDF_log_ft']:+.3f}")
    for k, source in (("zero", C14T), ("transferred_15O", C14TT)):
        v = c["stage4b"]["rates"][k]
        add(cid, "t12", "th", f"{v['half_life_s']:.4g}", source, f"×{v['ratio_to_NUBASE2020']:.3g}")
    states = js(RES + "c14-gt-states.json")["states"]
    for name in ("14C", "14N"):
        binding(cid_of(name), states[name]["energy_MeV"], C14E, ref, False)


def comparators(ref):
    for r in table(COMP + "liquid_drop.csv"):
        cid, a = r["card_id"], int(r["A"])
        for col, source in (("fixed", LDF), ("refit_all", LDR)):
            me = float(r[f"{col}_atomic_mass_excess_MeV"]) * 1000
            ba = float(r[f"{col}_binding_MeV"]) / a * 1000
            add(cid, "me", "cv", f"{me:.0f}", source, delta(cid, me, ref.get(cid, "mass_excess_keV"), "{:+.0f}"))
            add(cid, "ba", "cv", f"{ba:.1f}", source, delta(cid, ba, ref.get(cid, "binding_energy_per_nucleon_keV"), "{:+.1f}"))
    for r in table(COMP + "beta_ground_endpoints.csv"):
        sym = "β⁻" if r["decay"] == "B-" else "β⁺"
        add(r["parent_id"], f"f{r['decay']}", "cv", f"{float(r['log10_f']):.3f} (endpoint {float(r['endpoint_keV']):.1f} keV)", BPS,
            "—", f"log₁₀ f, {sym} ground → ground", "— (energetically possible; not a measured branch)")
    # Woods-Saxon around the other cores; the odd-spins neighbours already carry their scored values
    scored = {m["card_id"] for p in ("odd-spins-replay.json", "odd-spins-forecast.json") for m in js(RES + p)["measured"].values()}
    for r in table(COMP + "woods_saxon.csv"):
        cid = r["card_id"]
        if cid in scored or r["root_kind"] != "bound" or cid not in ref.nuc:
            continue
        what = f"{r['kind']} on {r['core_id']}, {r['species']}"
        add(cid, f"eps:{r['orbital']}:{r['species']}:{r['kind']}", "cv", f"{float(r['epsilon_MeV']):+.3f}", WS, "—",
            f"ε({r['orbital']}) single-particle, {what} (MeV)")
        if r["model_ground"] == "1":
            g = ref.nuc[cid]
            same = "—"
            if g["spin_parity"] and "systematics" not in g["spin_parity_flags"] and g["existence"] == "observed":
                bare = re.sub(r"[()#* ]", "", g["spin_parity"])
                same = given(cid, "agrees" if bare == r["Jpi"] else "differs", False)
            add(cid, "jp", "cv", f"{r['Jpi']} ({r['orbital']})", WS, same)
        elif r["excitation_MeV"]:
            lv = lowest_level(ref, cid, r["Jpi"])
            if lv and lv["level_idx"] != "0":
                ex = float(r["excitation_MeV"]) * 1000
                key = f"E:{lv['level_idx']}"
                if not any(s == WS for _, _, s in card(cid).rows.get(key, {}).get("cv", [])):
                    add(cid, key, "cv", f"{ex:.0f} ({r['orbital']})", WS, delta(cid, ex, float(lv["energy_keV"]), "{:+.0f}"))


# --- round 2 --------------------------------------------------------------------------------------------------
def sd(cid, model, meas, fmt="{:+.3f}"):
    """Round-2 Δ: SEALED on every lockbox card, whether or not there is anything to compare."""
    return WHELD if cid in sealed() else delta(cid, model, meas, fmt)


def sg(cid, s):
    return WHELD if cid in sealed() else s


def excited(ref, cid, jp, above=1.0):
    """Lowest firm J^pi level above `above` keV."""
    rows = [r for r in ref.levels.get(cid, []) if r["jp"] == jp and "tentative" not in r["jp_flags"]
            and "jp_multiple" not in r["jp_flags"] and r["energy_keV"] and float(r["energy_keV"]) > above]
    return min(rows, key=lambda r: float(r["energy_keV"]), default=None)


# heavy closed-shell anchors
anchor_md = RES + "anchor-forecast.md"
ANCHOR_PIN = "01ada1f span (byte-identical in 03af72a)"
SEALED_PANELS = "four panels incomplete (lockbox SEALED)"
READINGS = {  # reading -> (source key, short label, what, verdict from the results file)
    "primary": ("primary", "primary (κ = ½, pair Σ̄)", f"fails Ca shift and skins; mass ordering unresolved; {SEALED_PANELS}; no chart-wide follow-up"),
    "global": ("global stress", "particle-weighted global Σ̄", f"variant: mass ordering passes; fails Ca shift and skins; {SEALED_PANELS}"),
    "kappa0": ("κ = 0", "κ = 0", f"variant: fails Ca shift; ordering and skins unresolved; {SEALED_PANELS}"),
    "kappa1": ("κ = 1", "κ = 1", f"variant: mass ordering passes; fails Ca shift and skins; {SEALED_PANELS}"),
    "secant": ("secant", "scalar secant", f"variant: mass ordering passes; fails Ca shift and skins; {SEALED_PANELS}"),
    "curvature": ("curvature", "scalar curvature", f"variant: ordering, Ca shift and skins unresolved (large start dependence); {SEALED_PANELS}"),
}
for _r, (_short, _what, _verdict) in READINGS.items():
    src(f"ah-{_r}", "computed", f"ours: spherical Slater determinant (K = 0, M05 operators) on Binyamin's #105 sketch, reading {_what}; couplings not fitted to these nuclides",
        ANCHOR_PIN, anchor_md, f"preregistered forecast (predictions 659d9b2, scored once c77891b): {_verdict}")
AH_CV = {k: src(f"ah-{k.lower()}", "conventional", f"{k} even-even table (BMEX e13ecb2)" + (", Ca and Pb in its calibration" if k == "UNEDF0" else ""),
                "—", anchor_md, "frozen decision control" if k == "UNEDF0" else "shown alongside") for k in ("UNEDF0", "SLy4")}
AH_LD = {k: src(f"ah-{k.lower()}", "conventional", what, "—", anchor_md, "frozen decision control")
         for k, what in (("LD_G4", "Geant4 liquid drop, fixed coefficients (anchor-forecast control)"),
                         ("LD_refit", "five-coefficient liquid drop refitted on dev cards only (anchor-forecast control)"))}


def anchors(ref):
    pred = js(RES + "anchor-forecast-predictions.json")
    score = js(RES + "anchor-forecast-score.json")
    ids = {name: v["id"] for name, v in pred["roster"].items()}
    box = {name for name, v in ids.items() if v in sealed()}
    assert box == {"68Ni", "66Ni", "56Ni", "100Sn"} and not score["custody"]["lockbox_opened"]
    truth = score["truth"]
    assert not any(box & set(truth[k]) for k in ("binding", "radii", "skins"))
    skin_lab = "Neutron skin, r_n − r_p, intrinsic (fm)"

    def skin_meas(name):
        if name in box:
            return None
        t = truth["skins"].get(name)
        return f"{t['value']} ± {t['sigma']:.3f} ({t['source']})" if t else "—"
    for reading, (short, _, _) in READINGS.items():
        source = f"ah-{reading}"
        data = pred["readings"][reading]
        for name, cid in ids.items():
            e = data["endpoints"][name]
            fine, flag = e["fine"], "" if e["converged"] else "†"
            a = sum(map(int, cid.split("-")[1:]))
            ba, r, skin = fine["B_AME_MeV"] / a * 1000, fine["rE"], fine["skin_int"]
            add(cid, "ba", "th", f"{ba:.1f}{flag} [{short}]", source, sd(cid, ba, ref.get(cid, "binding_energy_per_nucleon_keV"), "{:+.1f}"))
            add(cid, "rch", "th", f"{r:.3f}{flag} [{short}]", source, sd(cid, r, ref.get(cid, "charge_radius_fm")))
            t = None if name in box else truth["skins"].get(name)
            add(cid, "skin", "th", f"{skin:+.4f}{flag} [{short}]", source, sg(cid, f"{skin - t['value']:+.4f}" if t else "—"),
                skin_lab, skin_meas(name) or "—")
    # contrasts: (name, card, row label, sealed endpoint?)
    contrasts = (("68Ni S2n", "68Ni", "S_2n from the anchor energies (MeV)", True),
                 ("208Pb S2n", "208Pb", "S_2n from the anchor energies (MeV)", False),
                 ("Ca mean gain", "48Ca", "Mean neutron gain (B₄₈ − B₄₀)/8 (MeV)", False),
                 ("Sn mean gain", "132Sn", "Mean neutron gain (B₁₃₂ − B₁₀₀)/32 (MeV)", True),
                 ("Ca shift", "48Ca", "r_ch²(⁴⁸Ca) − r_ch²(⁴⁰Ca) (fm²)", False),
                 ("Pb-Ca skin", "208Pb", "Skin(²⁰⁸Pb) − skin(⁴⁸Ca) (fm)", False))
    panels = {"208Pb S2n": "local_neutron_addition", "Ca mean gain": "mean_neutron_gain", "Ca shift": "ca_shift"}
    for name, where, label, shut in contrasts:
        cid, key = ids[where], "ah:" + name
        for reading, (short, _, _) in READINGS.items():
            c = pred["readings"][reading]["contrasts"][name]
            value = c["value"]  # mean gains are stored per neutron
            flag = "" if c["endpoints_converged"] and c.get("spread_ok", True) else "†"
            if shut:
                assert name in score["readings"][reading]["panels"]["local_neutron_addition" if "S2n" in name else "mean_neutron_gain"]["sealed_rows"]
                add(cid, key, "th", f"{value:.4f}{flag} [{short}]", f"ah-{reading}", WHELD, label, WHELD)
                continue
            res = score["readings"][reading]
            if name == "Pb-Ca skin":
                row = res["Pb_minus_Ca_skin"]
            elif name == "Ca shift":
                row = res["panels"][panels[name]]["rows"][name]
            else:
                row = res["panels"][panels[name]]["open_diagnostics"]["rows"][name]
            assert abs(row["prediction"] - value) < 1e-6, (name, reading, row["prediction"], value)
            t = row["truth"]
            meas = f"{t['value']:.4g}" + (f" ± {t['sigma']:.2g}" if t.get("sigma") else "") + f" ({t['source']})"
            add(cid, key, "th", f"{value:.4f}{flag} [{short}]", f"ah-{reading}", f"{row['residual']:+.4f}", label, meas)
            if reading == "primary":
                for ctl, v in row["controls"].items():
                    add(cid, key, "cv", f"{v['prediction']:.4f} [{ctl}]", AH_CV.get(ctl) or AH_LD[ctl], f"{v['residual']:+.4f}", label, meas)
    # controls on the endpoints
    for ctl, rows in score["controls"].items():
        for name, v in rows.items():
            if name not in ids:
                continue
            cid = ids[name]
            a = sum(map(int, cid.split("-")[1:]))
            source = AH_CV.get(ctl) or AH_LD[ctl]
            ba = v["B_AME_MeV"] / a * 1000
            add(cid, "ba", "cv", f"{ba:.1f}", source, sd(cid, ba, ref.get(cid, "binding_energy_per_nucleon_keV"), "{:+.1f}"))
            if "rE" in v:
                add(cid, "rch", "cv", f"{v['rE']:.3f}", source, sd(cid, v["rE"], ref.get(cid, "charge_radius_fm")))
                t = None if name in box else truth["skins"].get(name)
                add(cid, "skin", "cv", f"{v['skin_int']:+.4f}", source, sg(cid, f"{v['skin_int'] - t['value']:+.4f}" if t else "—"),
                    skin_lab, skin_meas(name) or "—")


# M04 at 03af72a: Hoyle and 13C
M04F = src("m04-final", "computed", "M04 full run, unmodified (`trefoil_04_part2_quantum_gcm_z3_to_z7.py`; cake)", M04, audit_md,
           "replay of printed numbers; no verdict. Hoyle state 2.800 MeV below the model's own 3α threshold; ¹³C neutron-unbound in the model")


def m04_final(ref):
    out = text(AUDIT + "m04/m04-full-cake.txt")
    pick = lambda pat: float(re.search(pat, out).group(1))
    for name, cid in (("12C", "nuc-6-6"), ("13C", "nuc-6-7")):
        row = re.search(rf"^\s+{name} \([^)]*\)\s*\|\s*(-[\d.]+) /\s*-[\d.]+ \|\s*([\d.]+) /", out, re.M)
        binding(cid, float(row.group(1)), M04F, ref, False)
        radius(cid, float(row.group(2)), M04F, ref, False)
    ex = pick(r"3a-Jacobi E=-87\.530 MeV -> Ex=([\d.]+) MeV") * 1000
    cid = "nuc-6-6"
    lv = excited(ref, cid, "0+")
    assert 7600 < float(lv["energy_keV"]) < 7700
    val = f"{ex:.0f} (Hoyle; E = −87.530 MeV, 2.800 MeV below the model's 3α threshold)"
    level_add(cid, lv["level_idx"], "e", val, M04F)
    add(cid, f"E:{lv['level_idx']}", "th", val, M04F, sd(cid, ex, float(lv["energy_keV"]), "{:+.0f}"))
    s3a = pick(r"12C -> 3 x 4He\s*: S_weak =\s*([+-][\d.]+)")
    add(cid, "s3a", "th", f"{s3a:.3f}", M04F, sg(cid, f"{s3a - 7.275:+.3f}"), "3α separation energy (MeV)", "7.275 (as printed by the code)")
    sn = pick(r"13C -> 12C \+ n\s*: S_weak =\s*([+-][\d.]+)") * 1000
    add("nuc-6-7", "sn", "th", f"{sn:.0f} (negative: unbound in M04; the printed ¹²C(n,γ₀) line is −1473.9 keV)", M04F,
        sd("nuc-6-7", sn, ref.get("nuc-6-7", "s_n_keV"), "{:+.0f}"))
    s2n = pick(r"14C -> 12C \+ 2n\s*: S_weak =\s*([+-][\d.]+)")
    add("nuc-6-8", "s2n", "th", f"{s2n:.3f}", M04F, sd("nuc-6-8", s2n, 13.123), "S_2n (MeV)", "13.123 (as printed by the code)")


# A = 7 mirror M1 replay
a7_md = RES + "gamma-a7-replay.md"
A7 = src("m04-a7", "computed", "M04 A = 7 GCM (18 hand-placed α + t/h configurations; only G_S, C_FB calibrated, at A = 2)", "01ada1f", a7_md,
         "replay of a benchmarked control, not blind; ⁷Be* within 1.5 keV, ⁷Li* misses by 23 keV")
A7CF = src("m04-a7-closed", "computed", "M04 closed-form cluster-limit formula (no wavefunction); inputs are measured nucleon moments, a model offset and g_l = Z/A",
           "01ada1f", a7_md, "replay; tests the formula and the t/h moments, not the Hamiltonian")
CKM = src("ck-a7", "conventional", "Cohen–Kurath p-shell shell model, as tabulated by Pervin, Pieper and Wiringa (2007)", "—", a7_md, "comparator")
GFMC = src("gfmc-a7", "conventional", "GFMC, impulse approximation, Pervin, Pieper and Wiringa (2007)", "—", a7_md, "comparator")


def a7(ref):
    v = js(RES + "m04-work/a7-replay-cake.json")["values"]
    md = text(a7_md)
    two = lambda pat: [float(x.replace("−", "-")) for x in re.search(pat, md).groups()]
    for iso, cid, k in (("Li", "nuc-3-4", "7li"), ("Be", "nuc-4-3", "7be")):
        binding(cid, v[f"e{k}"], A7, ref, False)
        radius(cid, v[f"re{k}"], A7, ref, False)
        lv = lowest_level(ref, cid, "1/2-")
        ex = (v[f"e{k}_x"] - v[f"e{k}"]) * 1000
        level_add(cid, lv["level_idx"], "e", f"{ex:.1f}", A7)
        level_add(cid, lv["level_idx"], "jp", "1/2- (input to the GCM projection)", A7)
        add(cid, f"E:{lv['level_idx']}", "th", f"{ex:.1f}", A7, sd(cid, ex, float(lv["energy_keV"]), "{:+.1f}"))
        eg, obs = two(rf"\*\*E_γ ⁷{iso}\\\* → g\.s\., keV\*\* \| \*\*([\d.]+)\*\* \| \*\*([\d.]+)\*\*")
        add(cid, "egamma", "th", f"{eg:.3f}", A7, sg(cid, f"{eg - obs:+.3f}"), "E_γ, 1/2⁻ → 3/2⁻ (keV)", f"{obs} (ENSDF)")
        b = v[f"bm1_{k}"]
        bobs = two(rf"B\(M1↓; ⁷{iso}\\\*\), μ_N² \(closed form\) \| [\d.]+ = [\d.]+ W\.u\. \| [\d.]+ W\.u\. = ([\d.]+)")[0]
        lab, meas = "B(M1; 1/2⁻ → 3/2⁻) (μN²)", f"{bobs} (ENSDF)"
        add(cid, "bm1", "th", f"{b:.3f} (closed form)", A7CF, sg(cid, f"×{b / bobs:.3f}"), lab, meas)
        card(cid).gammas.setdefault((lv["level_idx"], "0"), []).append((f"B(M1) {b:.3f} μN² (closed form)", A7CF))
        ck = (4.46,) if iso == "Li" else ()
        for x, s in [(c, CKM) for c in ck] + [(3.59 if iso == "Li" else 2.83, GFMC)]:
            assert f"{x}" in md
            add(cid, "bm1", "cv", f"{x}", s, sg(cid, f"×{x / bobs:.3f}"), lab, meas)
        add(cid, "mu", "th", f"{v[f'mu_{k}_emp']:+.4f} (closed form)", A7CF,
            sd(cid, v[f"mu_{k}_emp"], float(ref.levels[cid][0]["magnetic_moment_mu_N"] or "nan") if ref.levels[cid][0]["magnetic_moment_mu_N"] else None, "{:+.4f}"))
    cid = "nuc-3-4"
    mod, obs = two(r"\*\*Mirror shift E_γ\(Li\) − E_γ\(Be\), keV\*\* \| \*\*([\d.]+)\*\* \| \*\*([\d.]+)\*\*")
    add(cid, "mirror", "th", f"{mod:.3f}", A7, sg(cid, f"{mod - obs:+.3f}"), "Mirror difference E_γ(⁷Li*) − E_γ(⁷Be*) (keV)", f"{obs}")
    add(cid, "tau", "th", f"{v['tau_7li_fs']:.1f} (uses the measured 477.61 keV)", A7CF, sg(cid, f"×{v['tau_7li_fs'] / 104.5:.3f}"),
        "τ of the 1/2⁻ level (fs)", "104.5 (from Γ_M1 = 6.30(31) meV, Pervin et al.)")


# alpha-gas and alpha-gas-3b
ag_md, ag3_md = RES + "alpha-gas.md", RES + "alpha-gas-3b.md"
AG = src("alpha-gas", "computed", "ours: point-α hyperspherical machine with M04's α–α curve used pairwise; no fitted parameter. Lowest quasi-bound 0⁺ (our deviation D1)",
         "d2bda8d", ag_md, "⁸Be and ¹²C are calibration; preregistered held-out n = 4–7: **no hit**, the n-trend fails")
AGP = src("alpha-gas-prereg", "computed", "same, preregistered selection rule (largest inner rms)", "d2bda8d", ag_md,
          "preregistered rule: no hit; unconverged for n ≥ 4")
YS = src("yamada-schuck", "conventional", "Yamada–Schuck point-α model, PRC 69, 024309 (2004), as tabulated in the results", "—", ag_md,
         "comparator (its 2α potential is fitted to ⁸Be)")
AG3E = src("alpha-gas-3b-e", "computed", "ours: pairwise α-gas plus a Gaussian 3α force fixed on the ¹²C ground energy (variant e)", "d2bda8d", ag3_md,
           "preregistered regression test: **FAIL** (n ≥ 5 collapses)")
AG3P = src("alpha-gas-3b-bcd", "computed", "Binyamin's #106 repairs on the α-gas machine (b Pauli floor, c spectator dressing, d both)", "d2bda8d", ag3_md,
           "regression test: right sign, **no state** for n = 5, 6; the mechanical PASS is not counted")


def alpha_gas(ref):
    d = js("nuclear/cards/data/derived/alpha-gas-0plus.json")["values"]
    dx = js("nuclear/cards/data/derived/alpha-gas-0plus-ex.json")["values"]
    meas = {"nuc-4-4": (91.84, "established"), "nuc-6-6": (379, "established; calibration"), "nuc-8-8": (660, "disputed candidate"),
            "nuc-10-10": (4430, "tentative candidate"), "nuc-12-12": (4820, "tentative candidate"), "nuc-14-14": (None, "no candidate")}
    ys = {"nuc-6-6": -10, "nuc-8-8": 110, "nuc-10-10": 1110, "nuc-12-12": 3130, "nuc-14-14": 5580}
    assert set(d) == set(meas)
    lab = "α-gas 0⁺ energy above the nα threshold (keV)"
    for cid, v in d.items():
        m, status = meas[cid]
        mtxt = f"{m:+g} ({status})" if m is not None else f"— ({status})"
        cal = "calibration, " if v.get("calibration") else ""
        unc = f" ± {v['unc']:.0f}" if v["unc"] is not None else ""
        ex = f", E_x = {dx[cid]['value']:.0f}" if cid in dx else ""
        add(cid, "agas", "th", f"{v['value']:+.0f}{unc} ({cal}lowest{ex})", AG, sd(cid, v["value"], m, "{:+.0f}"), lab, mtxt)
        if v.get("prereg_rule_value_keV") not in (None, v["value"]):
            p = v["prereg_rule_value_keV"]
            add(cid, "agas", "th", f"{p:+.0f} ± {v['prereg_rule_sigma_keV']:.0f} (preregistered rule)", AGP, sd(cid, p, m, "{:+.0f}"), lab, mtxt)
        if cid in ys:
            add(cid, "agas", "cv", f"{ys[cid]:+d}", YS, sd(cid, ys[cid], m, "{:+.0f}"), lab, mtxt)
    lv = excited(ref, "nuc-6-6", "0+")
    level_add("nuc-6-6", lv["level_idx"], "e", f"{dx['nuc-6-6']['value']:.0f} (α-gas, calibration)", AG)
    # 3b: the results table, cells as written there
    names = {"b + Pauli floor": ("b, Pauli floor", AG3P), "c + spectator (connected)": ("c, spectator", AG3P),
             "c_x (M05 exact EOS)": ("c_x, exact EOS", AG3P), "c_lit (pair part kept)": ("c_lit", AG3P), "d = b + c": ("d = b + c", AG3P),
             "**e, a3 = 3.0 (verdict)**": ("e, a3 = 3.0, verdict variant", AG3E), "e, a3 = 2.0": ("e, a3 = 2.0", AG3E),
             "e, a3 = 4.5": ("e, a3 = 4.5", AG3E)}
    found = 0
    for line in text(ag3_md).splitlines():
        c = [x.strip() for x in line.split("|")[1:-1]]
        if len(c) != 6 or c[0] not in names:
            continue
        found += 1
        label, source = names[c[0]]
        for cid, cell in zip(("nuc-6-6", "nuc-8-8", "nuc-10-10", "nuc-12-12"), c[1:5]):
            if cell in ("—", "not run", "not finished") or cell.startswith("= "):
                continue
            add(cid, "agas3b", "th", f"{cell.replace('**', '')} [{label}]", source, sg(cid, "see verdict (§8.2)"),
                "α-gas 0⁺ with many-α terms, above the nα threshold (MeV)",
                f"{meas[cid][0] / 1000:+.3f} ({meas[cid][1]})")
    assert found == len(names), found


# block-bond v1 / v2
bb1_md, bb2_md = RES + "block-bond.md", RES + "block-bond-v2.md"
BB1_V = "preregistered; **failed**: does not beat conventional systematics (rms 44.8 MeV vs 14.6 fixed liquid drop; refit 23.4 vs 3.7)"
BB2_V = "preregistered; **failed all four criteria** (rms 288 MeV, worse than v1)"
BB = {  # key -> (file, label, tag, source)
    "v1": ("block-bond-binding", "BB-0", "ours: block-bond BB-0, no mass read (inputs are monograph light-nucleus energies, so ²H…¹⁴N inputs are not tests)", bb1_md, BB1_V, "computed"),
    "v1f": ("block-bond-fit-binding", "BB-fit", "ours: block-bond BB-fit, 9 contact energies **fitted in-sample** to measured masses", bb1_md, BB1_V, "computed-then-tuned"),
    "v2": ("block-bond-v2-binding", "BB2-0", "ours: block-bond v2 BB2-0, calibrated only on NG's light-nucleus energies", bb2_md, BB2_V, "computed"),
    "v2f": ("block-bond-v2-fit-binding", "BB2-fit", "ours: block-bond v2 BB2-fit, 5 factors **fitted to measured masses** (a measured card gets the value from the other fold)", bb2_md, BB2_V, "computed-then-tuned"),
}
BBR = {"v1r": ("block-bond-radius", "BB-0", "ours: block-bond v1 radius", bb1_md, "preregistered; **failed** (radii a median 18 % too large)"),
       "v2r": ("block-bond-v2-radius", "BB2-0", "ours: block-bond v2 radius", bb2_md, BB2_V)}
for _k, (_f, _l, _w, _p, _v, _t) in BB.items():
    src(f"bb-{_k}", _t, _w, "d2bda8d", _p, _v)
for _k, (_f, _l, _w, _p, _v) in BBR.items():
    src(f"bb-{_k}", "computed", _w, "d2bda8d", _p, _v)


def block_bond(ref):
    for key, (f, label, *_) in BB.items():
        for cid, v in js(f"nuclear/cards/data/derived/{f}.json")["values"].items():
            if cid in ref.nuc:
                add(cid, "ba", "th", f"{v['value']:.1f} [{label}]", f"bb-{key}",
                    sd(cid, v["value"], ref.get(cid, "binding_energy_per_nucleon_keV"), "{:+.1f}"))
    for key, (f, label, *_) in BBR.items():
        for cid, v in js(f"nuclear/cards/data/derived/{f}.json")["values"].items():
            if cid in ref.nuc:
                add(cid, "rch", "th", f"{v['value']:.3f} [{label}]", f"bb-{key}", sd(cid, v["value"], ref.get(cid, "charge_radius_fm")))


# cluster rotor
CR = src("cluster-rotor", "computed", "ours: rigid α-cluster rotor on the FCC geometry, Σ̄ = 0.240; no E2 data used (primary variant)", "d2bda8d",
         RES + "cluster-rotor.md", "preregistered test: **FAIL** on both E(2⁺) and B(E2)")


def cluster_rotor(ref):
    meas = {r["card_id"]: r for r in table(RES + "cluster-rotor.csv") if r["variant"] == "raw"}
    val = lambda f: js(f"nuclear/cards/data/derived/cluster-rotor-{f}.json")["values"]
    e2, be2 = val("e2plus"), val("be2")
    for cid, v in e2.items():
        m = meas[cid]
        x = v["value"]
        em = float(m["meas_E2_keV"]) if m["meas_E2_keV"] else None
        d = sg(cid, f"{(x - em) / em:+.2f} relative" if em else "—")
        lv = lowest_level(ref, cid, "2+")
        if lv:
            level_add(cid, lv["level_idx"], "e", f"{x:.0f} (2⁺₁, cluster rotor)", CR)
            add(cid, f"E:{lv['level_idx']}", "th", f"{x:.0f} (cluster rotor)", CR, sd(cid, x, float(lv["energy_keV"]), "{:+.0f}"))
        else:
            add(cid, "e2p", "th", f"{x:.0f}", CR, d, "E(2⁺₁) (keV)", f"{em:g} {m['meas_jp']} (ENSDF)" if em else "—")
    for cid, v in be2.items():
        m = meas[cid]
        x = v["value"]
        bm = float(m["meas_BE2_e2fm4"]) if m["meas_BE2_e2fm4"] else None
        zero = x < 1e-3
        d = "—" if not bm else "absent (predicted zero)" if zero else f"×{x / bm:.3g}"
        add(cid, "cr-be2", "th", "0 (predicted dark)" if zero else f"{x:.3g}", CR, sg(cid, d), "B(E2; 2⁺₁ → 0⁺) (e²fm⁴)",
            f"{bm:.3g} (ENSDF)" if bm else "—")
        lv = lowest_level(ref, cid, "2+")
        if lv:
            card(cid).gammas.setdefault((lv["level_idx"], "0"), []).append((f"B(E2) {'0' if zero else format(x, '.3g')} e²fm⁴", CR))
    beta = val("beta2")
    for cid, v in val("q0").items():
        add(cid, "q0", "th", f"{v['value']:+.3f} (β₂ = {beta[cid]['value']:+.3f})", CR, sg(cid, "—"), "Intrinsic Q₀ (b), with β₂", "— (not an observable)")


@functools.cache
def build_cached(key):
    ref = _REF[key]
    comparators(ref)
    m05(ref)
    odd_spins(ref)
    alpha(ref)
    beta_replay(ref)
    few_body(ref)
    anchors(ref)
    m04_final(ref)
    a7(ref)
    alpha_gas(ref)
    block_bond(ref)
    cluster_rotor(ref)
    return CARDS


_REF = {}


def build(nuc, levels):
    """{card_id: Card}, built once."""
    _REF[0] = Ref(nuc, levels)
    out = build_cached(0)
    unknown = set(out) - set(nuc)
    assert not unknown, f"values for nuclides without a paper: {sorted(unknown)[:5]}"
    return out
