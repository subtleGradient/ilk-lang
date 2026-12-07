#!/usr/bin/env python3
"""Computed theory and conventional comparators for the per-nuclide papers (used by make_paper.py).

Every number comes from a file **as committed at HEAD** (`git show HEAD:path`): a results file, its committed
data, or a committed comparator table. An uncommitted or modified result never reaches a paper. Stdlib only.
Nothing here is calculated beyond unit conversion, theory − measured and B = −E/A.

Residuals ("Δ") on sealed cards (the gap-loop lockbox and the heavy-anchor forecast roster) are printed only
where a committed results file already reports that comparison (`pub=True`). Predictions are always shown.
Nothing of the heavy-anchor forecast is read: no predictions are committed, and its outputs are sealed.
"""
import csv, functools, gzip, hashlib, io, json, math, re, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RES = "nuclear/theory/results/"
COMP = "nuclear/cards/data/comparators/"
AUDIT = RES + "m05-final-audit-work/"
LOCKBOX_SHA = "60332998bfeaf87b"
# Roster of the heavy-anchor forecast (log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md), design only.
ANCHORS = {f"nuc-{z}-{n}" for z, n in ((20, 28), (28, 40), (28, 50), (40, 50), (50, 50), (50, 82), (64, 82), (82, 126),
                                        (20, 20), (28, 38), (82, 124), (28, 28))}
WHELD = "withheld (sealed card)"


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
    return box | ANCHORS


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


@functools.cache
def build_cached(key):
    ref = _REF[key]
    comparators(ref)
    m05(ref)
    odd_spins(ref)
    alpha(ref)
    beta_replay(ref)
    few_body(ref)
    return CARDS


_REF = {}


def build(nuc, levels):
    """{card_id: Card}, built once."""
    _REF[0] = Ref(nuc, levels)
    out = build_cached(0)
    unknown = set(out) - set(nuc)
    assert not unknown, f"values for nuclides without a paper: {sorted(unknown)[:5]}"
    return out
