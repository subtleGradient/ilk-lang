"""Gap-loop ledger: our calculators' gaps beside the best conventional gap, on the same cards.

    python3 -B nuclear/gap-loop/ledger.py --split dev  [--csv OUT.csv] [--json OUT.json]
    python3 -B nuclear/gap-loop/ledger.py --split holdout ...     (lap end only, once)

Stdlib only. Reads existing calculator outputs (residual CSVs, derived JSONs, the M05 replay
printout) and the measured layer; computes nothing physical itself. Every card passes through
holdout.py and lockbox.py BEFORE any residual is formed: a card enters the chosen split only if
holdout.py puts it there and lockbox.py does not list it. Lockbox residuals are never formed.

Rows are (class, calculator, comparator) summaries: n, rms, median |gap|, mean (signed), plus
coverage counts (cards the calculator covers in dev / holdout / lockbox), so that coverage is
part of the finding. Sign convention everywhere: gap = model - measured (positive = model
larger; for binding B, positive = overbinds).

`--m05 FILE` lets the same scorer read a re-run of the M05 printout (lap fixes); default is the
replay at nuclear/theory/results/m05-full-run.txt.
"""
import argparse
import csv
import gzip
import json
import math
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import holdout  # noqa: E402
import lockbox  # noqa: E402
sys.path.insert(0, str(HERE.parent / "cards/build"))
import ensure  # noqa: E402

NUC = HERE.parent
RES = NUC / "theory/results"
MEAS = NUC / "cards/data/measured"
DER = NUC / "cards/data/derived"

BOX = lockbox.lockbox()


def where(card):
    base = "-".join(card.split("-")[:3])
    if base in BOX:
        return "lockbox"
    return holdout.side(card)


def stats(xs):
    xs = [x for x in xs if x is not None and not (isinstance(x, float) and math.isnan(x))]
    if not xs:
        return dict(n=0, rms=None, med=None, mean=None)
    return dict(n=len(xs), rms=math.sqrt(sum(x * x for x in xs) / len(xs)),
                med=statistics.median(abs(x) for x in xs), mean=sum(xs) / len(xs))


def fnum(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


class Ledger:
    def __init__(self, split):
        self.split = split
        self.rows = []
        self.coverage = []
        self.dropped = defaultdict(set)  # calculator -> cards dropped by lockbox although holdout.py said split

    def cover(self, calc, cls, cards):
        c = defaultdict(int)
        for k in set(cards):
            c[where(k)] += 1
            if where(k) == "lockbox" and holdout.side(k) == self.split:
                self.dropped[calc].add(k)
        self.coverage.append(dict(calculator=calc, cls=cls, dev=c["dev"], holdout=c["holdout"],
                                  lockbox=c["lockbox"], total=len(set(cards))))

    def keep(self, card):
        return where(card) == self.split

    def add(self, cls, who, kind, unit, gaps, note=""):
        s = stats(gaps)
        self.rows.append(dict(cls=cls, who=who, kind=kind, unit=unit, note=note, **s))


# ------------------------------------------------------------------ measured layer
def measured(prop):
    out = {}
    with open(MEAS / "properties.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["property"] == prop and r["kind"] == "measured" and r["card_id"] not in out:
                v = fnum(r["value"])
                if v is not None:
                    out[r["card_id"]] = v
    return out


def model_gaps(prop, keep):
    """{model: {card: model - measured}} from comparison-models (diff there = observed - theory)."""
    out = defaultdict(dict)
    with gzip.open(MEAS / "comparison-models.csv.gz", "rt", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["property"] != prop or not keep(r["card_id"]):
                continue
            d = fnum(r["diff"])
            if d is not None:
                out[r["theory_source"].replace("model:", "")][r["card_id"]] = -d
    return out


def best_conventional(mg, cards, scale=None, min_frac=0.9):
    """Lowest-rms published model covering >= min_frac of `cards`; scale(card, gap) converts units."""
    best = None
    for m, g in mg.items():
        common = [c for c in cards if c in g]
        if len(common) < min_frac * len(cards) or not common:
            continue
        gaps = [scale(c, g[c]) if scale else g[c] for c in common]
        s = stats(gaps)
        if best is None or s["rms"] < best[1]["rms"]:
            best = (m, s, gaps)
    return best


def zna(card):
    _, z, n = card.split("-")[:3]
    return int(z), int(n), int(z) + int(n)


# ------------------------------------------------------------------ classes
def cls_binding(L, mg_be):
    rows = list(csv.DictReader(open(RES / "block-bond-v2-residuals.csv", newline="")))
    rows = [r for r in rows if r["status"] == "measured"]
    allcards = [f"nuc-{r['Z']}-{r['N']}" for r in rows]
    L.cover("block-bond v2 (BB2-0)", "binding", allcards)
    keep = [r for r in rows if L.keep(f"nuc-{r['Z']}-{r['N']}")]
    cards = [f"nuc-{r['Z']}-{r['N']}" for r in keep]
    conv_scale = lambda c, g: g * zna(c)[2] / 1000.0  # keV/nucleon -> MeV total
    bands = [("all", 0, 999), ("A 2-19", 2, 19), ("A 20-59", 20, 59), ("A 60-119", 60, 119),
             ("A 120-199", 120, 199), ("A 200+", 200, 999)]
    for lbl, lo, hi in bands:
        sel = [r for r in keep if lo <= int(r["A"]) <= hi]
        sc = [f"nuc-{r['Z']}-{r['N']}" for r in sel]
        cl = f"B total (MeV), {lbl}"
        L.add(cl, "BB2-0 (k=0)", "ours", "MeV", [fnum(r["dB_bb2"]) for r in sel])
        L.add(cl, "block-bond v1 BB-0 (k=0)", "ours", "MeV", [fnum(r["dB_v1"]) for r in sel])
        L.add(cl, "BB2-fit split-H oos (k=5)", "ours-fitted", "MeV", [fnum(r["dB_fitH"]) for r in sel])
        L.add(cl, "Geant4 liquid drop (k=0 here)", "conventional", "MeV", [fnum(r["dB_ldg4"]) for r in sel])
        L.add(cl, "LD-refit split-H oos (k=5)", "conventional", "MeV", [fnum(r["dB_ldH"]) for r in sel])
        b = best_conventional(mg_be, sc, conv_scale)
        if b:
            L.add(cl, f"best published: {b[0]}", "conventional", "MeV", b[2],
                  note=f"on {b[1]['n']}/{len(sc)} same cards")
    # neutron-excess slope of BB2-0 vs LD (structure of the gap)
    for lbl, key in (("BB2-0", "dB_bb2"), ("Geant4 LD", "dB_ldg4"), ("LD-refit oos", "dB_ldH")):
        xs, ys = [], []
        for r in keep:
            a, z = int(r["A"]), int(r["Z"])
            if a < 20:
                continue
            i = (a - 2 * z) / a
            xs.append(i * i * a)
            ys.append(fnum(r[key]))
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        L.rows.append(dict(cls="B: slope of gap vs I^2 A (A>=20)", who=lbl,
                           kind="ours" if lbl.startswith("BB2") else "conventional",
                           unit="MeV per unit I^2A", n=len(xs), rms=None, med=None, mean=slope,
                           note="mean column holds the slope"))
    # alpha-conjugate subset
    ac = [r for r in keep if r["Z"] == r["N"] and int(r["Z"]) % 2 == 0 and int(r["A"]) >= 8]
    sc = [f"nuc-{r['Z']}-{r['N']}" for r in ac]
    L.add("B total, alpha-conjugate N=Z", "BB2-0", "ours", "MeV", [fnum(r["dB_bb2"]) for r in ac],
          note="cards: " + " ".join(sc))
    b = best_conventional(mg_be, sc, conv_scale)
    if b:
        L.add("B total, alpha-conjugate N=Z", f"best published: {b[0]}", "conventional", "MeV", b[2])
    return keep


def cls_radius(L, mg_r, rmeas):
    rows = [r for r in csv.DictReader(open(RES / "block-bond-v2-residuals.csv", newline=""))
            if r["dr_bb2"] not in ("", None)]
    allc = [f"nuc-{r['Z']}-{r['N']}" for r in rows]
    L.cover("block-bond v2 radius", "charge radius", allc)
    keep = [r for r in rows if L.keep(f"nuc-{r['Z']}-{r['N']}")]
    v1 = {f"nuc-{r['Z']}-{r['N']}": fnum(r["dr_bb"]) for r in
          csv.DictReader(open(RES / "block-bond-residuals.csv", newline="")) if r["dr_bb"]}
    for lbl, lo, hi in (("all", 0, 999), ("A 2-19", 2, 19), ("A 20-59", 20, 59), ("A 60+", 60, 999)):
        sel = [r for r in keep if lo <= int(r["A"]) <= hi]
        sc = [f"nuc-{r['Z']}-{r['N']}" for r in sel]
        cl = f"charge radius (fm), {lbl}"
        L.add(cl, "BB2-0", "ours", "fm", [fnum(r["dr_bb2"]) for r in sel])
        L.add(cl, "block-bond v1", "ours", "fm", [v1.get(c) for c in sc])
        b = best_conventional(mg_r, sc, min_frac=0.6)
        if b:
            L.add(cl, f"best published: {b[0]}", "conventional", "fm", b[2],
                  note=f"on {b[1]['n']}/{len(sc)} same cards")
        # zero-parameter-ish baseline: r = 1.2 A^(1/3) is not measured-free either; report r0 A^(1/3) with r0 from AME-free 1.2
        L.add(cl, "r = 1.2 A^(1/3) (textbook, k=0)", "conventional", "fm",
              [1.2 * int(r["A"]) ** (1 / 3) - fnum(r["r_meas_fm"]) for r in sel])


def cls_moment(L):
    rows = list(csv.DictReader(open(RES / "odd-block-moment-residuals.csv", newline="")))
    rows = [r for r in rows if r["scored"] == "True"]
    L.cover("odd-block-moment", "magnetic moment", [r["card_id"] for r in rows])
    keep = [r for r in rows if L.keep(r["card_id"])]
    for lbl, f in (("all", lambda r: True), ("J = l+1/2", lambda r: r["branch"] == "l+1/2"),
                   ("J = l-1/2", lambda r: r["branch"] == "l-1/2"),
                   ("odd proton (p/t)", lambda r: r["block"] in ("p", "t")),
                   ("odd neutron (n/h)", lambda r: r["block"] in ("n", "h"))):
        sel = [r for r in keep if f(r)]
        cl = f"magnetic moment (mu_N), {lbl}"
        e = lambda r, k: fnum(r[k]) - fnum(r["mu_exp"])
        L.add(cl, "odd-block (hub g_l = Z/A)", "ours", "mu_N", [e(r, "mu_model") for r in sel])
        L.add(cl, "Schmidt, free g (k=0)", "conventional", "mu_N", [e(r, "mu_schmidt") for r in sel])
        L.add(cl, "Schmidt, g_s x0.7 (fitted)", "conventional", "mu_N", [e(r, "mu_schmidt_q") for r in sel])


def cls_rotor(L):
    rows = [r for r in csv.DictReader(open(RES / "cluster-rotor.csv", newline="")) if r["variant"] == "raw"]
    L.cover("cluster-rotor", "E(2+), B(E2)", [r["card_id"] for r in rows if r["meas_E2_keV"] or r["meas_BE2_e2fm4"]])
    keep = [r for r in rows if L.keep(r["card_id"])]
    lr = []
    for r in keep:
        if r["E2_keV"] and r["meas_E2_keV"]:
            lr.append(math.log(fnum(r["E2_keV"]) / fnum(r["meas_E2_keV"])))
    L.add("E(2+) ln(model/meas)", "cluster-rotor raw", "ours", "ln", lr,
          note="no conventional E(2+) table in repo")
    # B(E2): rotor vs beta2 tables (Raman convention B(E2 up) = (3 Z R0^2 beta/4pi)^2, R0 = 1.2 A^1/3; down = up/5)
    br, conv = [], defaultdict(list)
    absent = 0
    for r in keep:
        bm = fnum(r["meas_BE2_e2fm4"])
        if not bm:
            continue
        bp = fnum(r["BE2_obs"])
        if bp is None or bp < 1e-3:  # cluster-rotor.md marks these "absent" (e.g. 48Cr 2.8e-6)
            absent += 1
        else:
            br.append(math.log(bp / bm))
        z = int(r["card_id"].split("-")[1])
        a = int(r["A"])
        for m in ("FRDM2012", "HFB-24", "BSkG3"):
            b2 = fnum(r[f"{m}_beta2"])
            if b2:
                bup = (3 * z * (1.2 * a ** (1 / 3)) ** 2 * abs(b2) / (4 * math.pi)) ** 2
                conv[m].append(math.log(bup / 5 / bm))
    L.add("B(E2) ln(model/meas)", "cluster-rotor raw", "ours", "ln", br,
          note=f"{absent} more measured cards where the rotor gives B=0 or no state (absent)")
    for m, xs in conv.items():
        L.add("B(E2) ln(model/meas)", f"beta2 table: {m}", "conventional", "ln", xs,
              note="beta2=0 cards excluded")


# Measured E above the n-alpha threshold, as cited in theory/results/alpha-gas.md section 5
# (ENSDF / Adachi 2021 / Fujikawa 2023). 8Be and 12C are left out: 12C calibrates our model and
# 8Be calibrates Yamada-Schuck, so neither is a like-for-like gap. Yamada-Schuck values from the same table (PRC 69 024309).
AGAS_MEAS = {"nuc-8-8": (0.660, 0.11, "16O 0+6 (disputed)"), "nuc-10-10": (4.43, 1.11, "20Ne (tentative)"),
             "nuc-12-12": (4.82, 3.13, "24Mg (tentative)")}


def cls_agas(L):
    d = json.load(open(DER / "alpha-gas-0plus.json"))["values"]
    L.cover("alpha-gas-0plus", "n-alpha 0+ above threshold", list(d))
    ours, ys, notes = [], [], []
    for c, (m, ysv, lbl) in AGAS_MEAS.items():
        if c in d and L.keep(c):
            ours.append(d[c]["value"] / 1000.0 - m)
            notes.append(lbl)
            ys.append(ysv - m)
    L.add("n-alpha 0+ E - E_thr (MeV)", "alpha-gas D1 (pairwise V_BO)", "ours", "MeV", ours,
          note="; ".join(notes))
    L.add("n-alpha 0+ E - E_thr (MeV)", "Yamada-Schuck point-alpha (cited)", "conventional", "MeV", ys,
          note="same cards")


def cls_ff(L, rmeas):
    s = json.load(open(RES / "trinucleon-ff-work/score.json"))
    cards = {"3H": "nuc-1-2", "3He": "nuc-2-1"}
    L.cover("trinucleon-ff (M03)", "elastic charge form factor", list(cards.values()))
    for iso, c in cards.items():
        if not L.keep(c):
            continue
        d = s["isotopes"][iso]
        L.rows.append(dict(cls=f"{iso} |F| median rel. error (Collard, 10 rows)", who="M03 model",
                           kind="ours", unit="frac", n=10, rms=None, med=d["model"]["median_abs_rel"],
                           mean=None, note="model below data at every row"))
        L.rows.append(dict(cls=f"{iso} |F| median rel. error (Collard, 10 rows)", who="Argonne AV18+UX x Kelly",
                           kind="conventional", unit="frac", n=10, rms=None, med=d["argonne"]["median_abs_rel"],
                           mean=None, note=""))
        slope = json.load(open(DER / "trinucleon-ff.json"))["values"][c]["r_ch_slope_fm"]
        if c in rmeas:
            L.add(f"{iso} charge radius (fm)", "M03 slope radius", "ours", "fm", [slope - rmeas[c]])


M05_CARDS = {"16O": "nuc-8-8", "20Ne": "nuc-10-10", "24Mg": "nuc-12-12", "28Si": "nuc-14-14",
             "32S": "nuc-16-16", "36Ar": "nuc-18-18", "40Ca": "nuc-20-20", "52Fe": "nuc-26-26",
             "56Ni": "nuc-28-28"}
# Stage 3A rows: system -> (card(s) whose measured quantity is printed as Exp)
M05_3A = {"17O  (16O + B_n)": ["nuc-8-9"], "17O* (16O + B_n)": ["nuc-8-9"], "17F  (16O + B_p)": ["nuc-9-8"],
          "15N  (16O - B_p)": ["nuc-7-8", "nuc-8-8"], "15O  (16O - B_n)": ["nuc-8-7", "nuc-8-8"],
          "41Ca (40Ca + B_n)": ["nuc-20-21"], "41Ca*(40Ca + B_n)": ["nuc-20-21"],
          "41Sc (40Ca + B_p)": ["nuc-21-20"], "39K  (40Ca - B_p)": ["nuc-19-20", "nuc-20-20"],
          "39Ca (40Ca - B_n)": ["nuc-20-19", "nuc-20-20"]}
M05_3B = {"54Fe": ("nuc-26-28", 54), "56Fe": ("nuc-26-30", 56)}


def parse_m05(path):
    txt = open(path).read()
    st2 = {}
    for m in re.finditer(r"^\s+(\w+)\s+\(\s*\d+a,\d+\) \| ([+-][\d.]+) \(\s*[+-][\d.]+%\) \| ([+-][\d.]+) "
                         r"\(\s*[+-][\d.]+%\) \| ([+-][\d.]+) \|\s+([\d.]+) / ([\d.]+)", txt, re.M):
        st2[m.group(1)] = dict(E_C3=float(m.group(2)), E_IE4=float(m.group(3)), rE=float(m.group(5)))
    st3 = []
    for m in re.finditer(r"^\s+(\S.{21}) \| (.{14}) \|\s+([+-][\d.]+)\s+([+-][\d.]+) \|", txt, re.M):
        st3.append(dict(sys=m.group(1).rstrip(), orb=m.group(2).strip(), mod=float(m.group(3)), exp=float(m.group(4))))
    st3b = {}
    for m in re.finditer(r"^\s+(54Fe|56Fe) \(.*?\|\s+([\d.]+)\s+\|\s+([\d.]+)", txt, re.M):
        st3b[m.group(1)] = (float(m.group(2)), float(m.group(3)))
    hl = []
    for m in re.finditer(r"^\s+(\S+)\s+->\s+.*?\|\s+([\d.e+-]+) s\s+([\d.e+-]+) s", txt, re.M):
        hl.append((m.group(1), float(m.group(2)), float(m.group(3))))
    return st2, st3, st3b, hl


# Rows a lap-1 numerical check showed to be box artefacts (lap1.md, N3): the 17O 0d3/2 "resonance"
# moves +0.58 -> +0.49 -> +0.14 MeV as the Stage 3 box goes 18 -> 36 -> 72 fm, and the 17O* n
# half-life is computed from it. With --drop-unconverged they are not scored.
UNCONVERGED_3A = {("17O* (16O + B_n)", "0d_3/2 (3/2+)")}
UNCONVERGED_HL = {"17O*(3/2+)"}
DROP_UNCONVERGED = False

HL_CARDS = {"17O*(3/2+)": "nuc-8-9", "212Po": "nuc-84-128", "216Rn": "nuc-86-130", "220Ra": "nuc-88-132",
            "224Th": "nuc-90-134", "238U": "nuc-92-146", "n^0": "nuc-0-1", "3H": "nuc-1-2",
            "15O": "nuc-8-7", "17F": "nuc-9-8", "39Ca": "nuc-20-19", "41Sc": "nuc-21-20"}


def cls_m05(L, m05_path, bmeas, rmeas, mg_be, mg_r, mg_sn, mg_sp):
    st2, st3, st3b, hl = parse_m05(m05_path)
    allc = set(M05_CARDS.values()) | {c for v in M05_3A.values() for c in v} | \
        {v[0] for v in M05_3B.values()} | set(HL_CARDS.values())
    L.cover("M05 replay (01ada1f, named scales)", "cores, s.p. levels, Fe step, half-lives", allc)
    e3, ei, rr, cc = [], [], [], []
    for nm, c in M05_CARDS.items():
        if nm in st2 and L.keep(c) and c in bmeas:
            a = zna(c)[2]
            b = bmeas[c] * a / 1000.0
            e3.append(-st2[nm]["E_C3"] - b)
            ei.append(-st2[nm]["E_IE4"] - b)
            cc.append(c)
            if c in rmeas:
                rr.append((c, st2[nm]["rE"] - rmeas[c]))
    note = "cards: " + " ".join(cc) + " (scales named per nucleus: replay, not prediction)"
    L.add("M05 Stage 2 core B (MeV)", "M05 E_C3", "ours-replay", "MeV", e3, note=note)
    L.add("M05 Stage 2 core B (MeV)", "M05 E_IE4", "ours-replay", "MeV", ei, note=note)
    b = best_conventional(mg_be, cc, lambda c, g: g * zna(c)[2] / 1000.0)
    if b:
        L.add("M05 Stage 2 core B (MeV)", f"best published: {b[0]}", "conventional", "MeV", b[2])
    L.add("M05 Stage 2 core charge radius (fm)", "M05 rE", "ours-replay", "fm", [g for _, g in rr])
    b = best_conventional(mg_r, [c for c, _ in rr], min_frac=0.6)
    if b:
        L.add("M05 Stage 2 core charge radius (fm)", f"best published: {b[0]}", "conventional", "fm", b[2],
              note=f"on {b[1]['n']}/{len(rr)} cards")
    # Stage 3A
    gs, ex, conv, used = [], [], [], []
    for r in st3:
        if DROP_UNCONVERGED and (r["sys"], r["orb"]) in UNCONVERGED_3A:
            continue
        cards = M05_3A.get(r["sys"])
        if not cards or not all(L.keep(c) for c in cards):
            continue
        g = r["mod"] - r["exp"]
        used.append(f"{r['sys'].split()[0]} {r['orb'].split()[0]} {g:+.2f}")
        (ex if "*" in r["sys"] else gs).append(g)
        if "*" not in r["sys"]:
            # conventional: separation energy of the same card (particle: S of A+1 card; hole: S of core)
            if "+ B_n" in r["sys"]:
                m = mg_sn.get("BSkG3", {}).get(cards[0])
            elif "+ B_p" in r["sys"]:
                m = mg_sp.get("BSkG3", {}).get(cards[0])
            elif "- B_n" in r["sys"]:
                m = mg_sn.get("BSkG3", {}).get(cards[1])
            else:
                m = mg_sp.get("BSkG3", {}).get(cards[1])
            if m is not None:
                conv.append(-m / 1000.0)  # model S - meas S (keV) -> energy gap sign: E = -S
    L.add("M05 Stage 3A s.p./hole energy, ground states (MeV)", "M05", "ours-replay", "MeV", gs,
          note="; ".join(u for u in used if "*" not in u.split()[0]))
    L.add("M05 Stage 3A s.p./hole energy, ground states (MeV)", "BSkG3 separation energy", "conventional",
          "MeV", conv, note="same cards; E = -S")
    L.add("M05 Stage 3A excited s.p. levels (MeV)", "M05", "ours-replay", "MeV", ex,
          note="no conventional level table in repo")
    for nm, (c, a) in M05_3B.items():
        if nm in st3b and L.keep(c):
            mod, exp = st3b[nm]
            L.add(f"M05 Stage 3B {nm} B (MeV)", "M05", "ours-replay", "MeV", [-(mod - exp) * a],
                  note="from printed M/A; built on the 56Ni core")
            b = best_conventional(mg_be, [c], lambda c, g: g * zna(c)[2] / 1000.0)
            if b:
                L.add(f"M05 Stage 3B {nm} B (MeV)", f"best published: {b[0]}", "conventional", "MeV", b[2])
    a_l, b_l = [], []
    for nm, mod, exp in hl:
        c = HL_CARDS.get(nm)
        if DROP_UNCONVERGED and nm in UNCONVERGED_HL:
            continue
        if c and L.keep(c) and mod > 0 and exp > 0:
            (a_l if nm[0].isdigit() and nm not in ("3H", "15O", "17F", "39Ca", "41Sc") else b_l).append(
                math.log10(mod / exp))
    L.add("M05 Stage 4 half-life log10(model/meas), alpha + n", "M05", "ours-replay", "dex", a_l,
          note="no conventional half-life table for these in repo")
    L.add("M05 Stage 4 half-life log10(model/meas), beta", "M05", "ours-replay", "dex", b_l)


def cls_hlike(L):
    rows = [r for r in csv.DictReader(open(MEAS / "comparison.csv", newline="", encoding="utf-8"))
            if r["theory_source"] == "derived:hydrogenic-1s"]
    L.cover("hydrogenic-1s", "H-like 1s ionization", [r["card_id"] for r in rows])
    rel = defaultdict(list)
    for r in rows:
        if L.keep(r["card_id"]):
            z = int(r["card_id"].split("-")[1])
            band = "Z 1-10" if z <= 10 else ("Z 11-50" if z <= 50 else "Z 51+")
            rel[band].append(-fnum(r["diff"]) / fnum(r["observed"]) * 1e6)
    for band in ("Z 1-10", "Z 11-50", "Z 51+"):
        L.add(f"H-like IE rel. gap (ppm), {band}", "hydrogenic-1s (Dirac x mu, no QED)", "ours", "ppm", rel[band],
              note="comparator = NIST ASD, itself bound-state QED; gap is out of scope per #109")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", choices=("dev", "holdout"), required=True)
    ap.add_argument("--m05", default=str(RES / "m05-full-run.txt"))
    ap.add_argument("--drop-unconverged", action="store_true",
                    help="do not score rows a numerical check showed to be unconverged (lap-1 fix N3)")
    ap.add_argument("--csv")
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    ensure.tables()
    global DROP_UNCONVERGED
    DROP_UNCONVERGED = a.drop_unconverged
    L = Ledger(a.split)
    bmeas = measured("binding_energy_per_nucleon")
    rmeas = measured("charge_radius")
    mg_be = model_gaps("binding_energy_per_nucleon", L.keep)
    mg_r = model_gaps("charge_radius", L.keep)
    mg_sn = model_gaps("s_n", L.keep)
    mg_sp = model_gaps("s_p", L.keep)
    cls_binding(L, mg_be)
    cls_radius(L, mg_r, rmeas)
    cls_moment(L)
    cls_rotor(L)
    cls_agas(L)
    cls_ff(L, rmeas)
    cls_m05(L, a.m05, bmeas, rmeas, mg_be, mg_r, mg_sn, mg_sp)
    cls_hlike(L)

    def f(x, p=3):
        return "" if x is None else (f"{x:.{p}g}" if abs(x) < 1e-2 and x != 0 else f"{x:.{p}f}")

    print(f"# split = {a.split}; lockbox cards = {len(BOX)}")
    print("\n## Coverage (cards with a calculator value and a measured comparand)\n")
    print("| calculator | class | dev | holdout | lockbox | total | dropped from "
          f"{a.split} by lockbox |")
    print("|---|---|---:|---:|---:|---:|---:|")
    for c in L.coverage:
        print(f"| {c['calculator']} | {c['cls']} | {c['dev']} | {c['holdout']} | {c['lockbox']} | "
              f"{c['total']} | {len(L.dropped[c['calculator']])} |")
    allc = set().union(*L.dropped.values()) if L.dropped else set()
    print(f"\nDistinct cards dropped from {a.split} by the lockbox across calculators: {len(allc)}")
    print("\n## Gaps (model - measured)\n")
    print("| class | who | kind | n | rms | median abs | mean | note |")
    print("|---|---|---|---:|---:|---:|---:|---|")
    for r in L.rows:
        print(f"| {r['cls']} | {r['who']} | {r['kind']} | {r['n']} | {f(r['rms'])} | {f(r['med'])} | "
              f"{f(r['mean'])} | {r['note']} |")
    if a.csv:
        with open(a.csv, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=["cls", "who", "kind", "unit", "n", "rms", "med", "mean", "note"])
            w.writeheader()
            w.writerows(L.rows)
    if a.json:
        json.dump(dict(split=a.split, coverage=L.coverage,
                       dropped_by_lockbox={k: sorted(v) for k, v in L.dropped.items()},
                       rows=L.rows), open(a.json, "w"), indent=1)


if __name__ == "__main__":
    main()
