#!/usr/bin/env python3
"""Regenerate the "Theory (Binyamin ...)" section of every dossier from the property machines.

Stdlib only. Reads nuclear/cards/data/derived/*.json (machine outputs) and
nuclear/cards/data/measured/properties.csv (measured / systematics values to compare
against) and rewrites ONLY the section that starts with
"## Theory (Binyamin" up to the next "## " heading. Everything else in a dossier is left
byte-for-byte unchanged, so running it twice gives the same files (idempotent).

Hand-written commentary that must survive regeneration goes inside the section between
    <!-- theory-notes:begin -->
    ...
    <!-- theory-notes:end -->
and is carried over verbatim.

Usage (from the repo root):
    python3 -B nuclear/cards/samples/theory_sections.py            # rewrite all dossiers
    python3 -B nuclear/cards/samples/theory_sections.py --check    # exit 1 if any would change
    python3 -B nuclear/cards/samples/theory_sections.py nuc-82-116 # print one section
"""
import csv, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.normpath(os.path.join(HERE, ".."))
CHECK = "--check" in sys.argv
IDS = [a for a in sys.argv[1:] if not a.startswith("--")]
PRINT_ONLY = bool(IDS)
DER = os.path.join(CARDS, "data", "derived")
sys.path.insert(0, os.path.join(CARDS, "build"))
import ensure  # noqa: E402
ensure.tables()  # properties.csv is git-ignored

# Only committed (git-tracked) machine outputs are used, so dossiers are reproducible from the
# committed state and work in progress in another session is not published early. Files without
# a "machine" key (auxiliary curves) are skipped.
try:
    import subprocess
    TRACKED = set(subprocess.run(["git", "ls-files", "."], cwd=DER, capture_output=True, text=True, check=True).stdout.split())
except Exception:
    TRACKED = None
SKIPPED_UNTRACKED = []
der = {}
for f in sorted(os.listdir(DER)):
    if f.endswith(".json") and f != ensure.GEOMETRY.name:  # git-ignored, regenerated, unused here
        if TRACKED is not None and f not in TRACKED:
            SKIPPED_UNTRACKED.append(f)
            continue
        d = json.load(open(os.path.join(DER, f)))
        if "machine" in d:
            der[d["machine"]] = d
REV = next(iter(der.values()))["upstream_rev"][:7]

meas = {}
ie_elem = {}  # atom-Z ionization_energy[k] by any observed kind (ASD values are per element)
RANK = {"measured": 0, "systematics": 1, "semi-empirical": 2, "theory-calc": 3}
with open(os.path.join(CARDS, "data", "measured", "properties.csv"), newline="") as fh:
    for r in csv.DictReader(fh):
        if r["card_id"].startswith("atom-") and r["property"].startswith("ionization_energy[") and r["kind"] in RANK:
            k = (r["card_id"], r["property"])
            if k not in ie_elem or RANK[r["kind"]] < RANK[ie_elem[k]["kind"]]:
                ie_elem[k] = r
        if r["kind"] in ("measured", "systematics") and r["property"] in ("binding_energy_per_nucleon", "charge_radius", "ionization_energy[1]", "magnetic_moment", "q_alpha"):
            k = (r["card_id"], r["property"])
            # prefer measured over systematics
            if k not in meas or (meas[k]["kind"] != "measured" and r["kind"] == "measured"):
                meas[k] = r

# ENSDF level energies, for state cards that a machine maps onto.
LEVEL_E = {}
with open(os.path.join(CARDS, "data", "ensdf", "levels.csv"), newline="") as fh:
    for r in csv.DictReader(fh):
        if r["energy_keV"]:
            LEVEL_E[r["card_id"]] = (float(r["energy_keV"]), r["energy_unc_keV"])

# alpha-gas-0plus keys its values by ground-state id; the physical object is a 0+ state.
# Map each key to the card that *is* that state (results/alpha-gas.md §5 candidates that have cards).
AG_STATE = {"nuc-4-4": "nuc-4-4", "nuc-6-6": "nuc-6-6-L2", "nuc-8-8": "nuc-8-8-L35"}
AG_CARD = {v: k for k, v in AG_STATE.items()}
AG_NAMES = {"nuc-10-10": "²⁰Ne", "nuc-12-12": "²⁴Mg", "nuc-14-14": "²⁸Si"}


def ag_class(d, sig):
    """Preregistered scoring (alpha-gas-prereg.md §4): hit if |Δ| <= max(σ, 0.30 MeV), consistent if <= 2x."""
    t = max(sig or 0.0, 300.0)
    return "hit" if abs(d) <= t else "consistent" if abs(d) <= 2 * t else "miss"


def alpha_gas_rows(cid):
    """Rows and notes for a card that is an alpha-gas state (via AG_CARD)."""
    ag = der.get("alpha-gas-0plus", {}).get("values", {})
    agx = der.get("alpha-gas-0plus-ex", {}).get("values", {})
    key = AG_CARD.get(cid)
    if not key or key not in ag:
        return [], []
    v, vx = ag[key], agx.get(key, {})
    thr = vx.get("threshold_keV_AME2020")
    rows, notes = [], []
    if key == "nuc-4-4":
        mv = meas.get(("nuc-4-4", "q_alpha"))
        meas_s = "%s E_R = Q_α = %+.2f keV above 2α (AME2020); Γ = 5.57(25) eV (ENSDF)" % (mv["fruit"], float(mv["value"])) if mv else "—"
        mval = float(mv["value"]) if mv else None
        rows.append("| alpha-gas 0⁺ (n = 2, s-wave Numerov on V_BO; 0 fitted parameters) | 🍏 E_R = %+.1f keV, Γ = %.1f keV | %s | Δ = %+.0f keV (calibration, not scored) |" % (v["value"], v["width_keV"], meas_s, v["value"] - mval if mval is not None else float("nan")))
    else:
        e = LEVEL_E.get(cid)
        mthr = e[0] - thr if (e and thr) else None
        meas_s = "🍌 E_x = %s ± %s keV → %+.1f keV above the %dα threshold (ENSDF; AME2020 threshold %.1f keV)" % (e[0], e[1], mthr, int(key.split("-")[1]) // 2, thr) if mthr is not None else "—"
        pv, ps, pw = v.get("prereg_rule_value_keV"), v.get("prereg_rule_sigma_keV"), v.get("prereg_rule_width_keV")
        same = pv is not None and abs(pv - v["value"]) < 0.05
        if pv is not None:
            d = pv - mthr if mthr is not None else None
            rows.append("| alpha-gas 0⁺, **preregistered rule**%s (largest inner rms below the K = 0 barrier; 0 fitted parameters) | 🍏 %+.1f ± %.0f keV above threshold (E_x = %.1f keV)%s | %s | %s |" % (
                " (same state as D1)" if same else "", pv, ps, thr + pv, ", Γ = %.0f keV" % pw if pw else "", meas_s,
                ("Δ = %+.0f keV (calibration, not scored)" % d if v.get("calibration") else "Δ = %+.0f keV → **%s** (prereg §4)" % (d, ag_class(d, ps))) if d is not None else "—"))
        if not same:
            d = v["value"] - mthr if mthr is not None else None
            rows.append("| alpha-gas 0⁺, *post-hoc rule D1* (lowest quasi-bound 0⁺; chosen after seeing n ≥ 4 output) | 🍏 *post hoc*: %+.1f ± %.0f keV above threshold (E_x = %.1f keV) | same | %s |" % (
                v["value"], v["unc"], vx.get("value", thr + v["value"]),
                "Δ = %+.0f keV → %s (prereg §4 tolerance, applied to a post-hoc value)" % (d, ag_class(d, v["unc"])) if d is not None else "—"))
        if not same:
            notes.append("**Two values, prereg first.** The preregistered selection rule's value is primary. The JSON's headline `value` is deviation **D1** (lowest quasi-bound 0⁺), chosen after the n ≥ 4 output was seen; `results/alpha-gas.md` puts D1 on its own tables. The results file reports the prereg-rule state for this nucleus as K-unconverged (a broad continuum pseudo-state), which is why D1 exists. Neither rule scores a hit.\n")
    if v.get("calibration"):
        notes.append("**Not a test on this state:** `%s` is an alpha-gas **calibration** case (A ≤ 12), seen before the preregistration was frozen ([alpha-gas-prereg.md](../../theory/results/alpha-gas-prereg.md) §3). Agreement here is not a prediction.\n" % key)
    else:
        notes.append("**Held-out test:** this state was the preregistered comparator for n = %d ([alpha-gas-prereg.md](../../theory/results/alpha-gas-prereg.md) §4), looked up only after the freeze.\n" % (int(key.split("-")[1]) // 2))
    notes.append("Alpha-gas notes ([alpha-gas results](../../theory/results/alpha-gas.md)):\n")
    notes.append("- **Model.** Point α bosons with the theory's pairwise 2α potential V_BO (\"text\" anchor, A-AG-2); no 3α force (A-AG-3).")
    notes.append("- **Chart-wide verdict.** ¹²C reproduced (+0.372 vs +0.379 MeV, calibration). Held out: ¹⁶O consistent, ²⁰Ne miss, ²⁴Mg miss or consistent-with-σ≈2 MeV; no hits under either rule. For n ≥ 5 the pairwise attraction pulls the gas state *below* the nα threshold, opposite to every candidate and conventional α-boson model.")
    if key == "nuc-4-4":
        notes.append("- **⁸Be.** The model gives +249 keV and Γ = 12.5 keV against +91.84 keV and 5.57 eV; the results file notes this matches the monograph's own statement that the static ⁸Be is unbound by about 0.26 MeV.")
    notes.append("")
    return rows, notes


# cluster-rotor (machine #3): per-nucleus grades and the machine's measured comparators are read
# from the results table (preregistered primary variant = "raw + T2, lowest state").
CR_TABLE = {}
_crp = os.path.join(CARDS, "..", "theory", "results", "cluster-rotor.md")
if "cluster-rotor-e2plus" in der and os.path.exists(_crp):
    _sup = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")
    for line in open(_crp):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 14 and re.match(r"^[⁰¹²³⁴⁵⁶⁷⁸⁹]+[A-Z][a-z]?$", cells[0]):
            a_ = int(re.match(r"^([⁰¹²³⁴⁵⁶⁷⁸⁹]+)", cells[0]).group(1).translate(_sup))
            CR_TABLE["nuc-%d-%d" % (a_ // 2, a_ // 2)] = {"set": cells[1], "E_meas": cells[3], "x": cells[4], "B_meas": cells[7], "r": cells[8], "grade": cells[13]}


def cluster_rotor_rows(gid, a):
    e = der.get("cluster-rotor-e2plus", {}).get("values", {})
    b = der.get("cluster-rotor-be2", {}).get("values", {})
    t = CR_TABLE.get(gid)
    if gid not in e or not t:
        return [], []
    gb, ge = [g.strip() for g in (t["grade"].split("/") + ["·"])[:2]]
    def g(x):
        return "grade **%s**" % x if x not in ("·", "") else "not graded (no measured value)"
    rows = []
    ev, bv = e.get(gid), b.get(gid)
    em = ("🍌 %s keV (ENSDF, the machine's comparator)" % t["E_meas"]) if t["E_meas"] else "no measured E(2⁺₁)"
    bm = ("🍌 %s e²fm⁴ (ENSDF, the machine's comparator)" % t["B_meas"]) if t["B_meas"] else "no measured B(E2)"
    if ev is None:
        rows.append("| cluster-rotor E(2⁺₁) (rigid α rotor, prereg primary; 0 fitted parameters) | 🍏 no 2⁺ in the ground band (boson symmetry) | %s | %s |" % (em, g(ge)))
        rows.append("| cluster-rotor B(E2; 2⁺₁→0⁺) | 🍏 absent | %s | %s |" % (bm, g(gb)))
    else:
        rows.append("| cluster-rotor E(2⁺₁) (rigid α rotor, prereg primary; 0 fitted parameters) | 🍏 %.0f ± %.0f keV | %s | %s%s |" % (ev["value"], ev["unc"], em, ("x = %s, " % t["x"]) if t["x"] else "", g(ge)))
        if bv and bv["value"] < 1e-3:
            rows.append("| cluster-rotor B(E2; 2⁺₁→0⁺) | 🍏 0 (lowest allowed 2⁺ is a dark K = 2 state) | %s | %s |" % (bm, g(gb)))
        elif bv:
            rows.append("| cluster-rotor B(E2; 2⁺₁→0⁺) | 🍏 %.1f ± %.1f e²fm⁴ (multiplicative error) | %s | %s%s |" % (bv["value"], bv["unc"], bm, ("ln ratio = %s, " % t["r"]) if t["r"] and t["r"] != "absent" else "", g(gb)))
    notes = ["\nCluster-rotor notes ([cluster-rotor results](../../theory/results/cluster-rotor.md)):\n",
             "- **Verdict (preregistered test fails).** Held-out (A ≥ 32): 3 of 11 B(E2) hit or near (rule: at least half), median |ln ratio| 1.02 against 0.56–0.71 for the FRDM2012, HFB-24 and BSkG3 β₂ tables; 0 of 16 E(2⁺) hit or near. It works only where cluster physics is known to work (⁸Be/¹²C energies; ²⁰Ne/²⁴Mg/⁶⁸Se B(E2)).",
             "- **Grades** are the results file's per-nucleus grades for the preregistered primary variant (raw FCC geometry, lowest allowed 2⁺): B(E2) hit |ln r| ≤ ln 1.5, near ≤ ln 3; E(2⁺) hit |x| ≤ 0.20, near ≤ 0.50; a predicted zero or missing 2⁺ against a measured one is \"miss (absent)\"."]
    if t["set"] == "cal":
        notes.append("- **Calibration half:** this nucleus (A ≤ 28) is in the error-model calibration set, so its ± band was set partly on it. The predicted value itself used no E2 data.")
    else:
        notes.append("- **Held out:** the ± bands come from A ≤ 28 and are far too narrow here (held-out coverage 0/16 for E(2⁺), 1/11 for B(E2)).")
    notes.append("")
    return rows, notes


BB = der.get("block-bond-binding", {}).get("audit", {})
BBR = der.get("block-bond-radius", {}).get("audit", {})


def band(a):
    return "2-19" if a < 20 else "20-59" if a < 60 else "60-119" if a < 120 else "120-199" if a < 200 else "200+"


def fmt_unc(v, u):
    return "%s ± %s" % (v, u) if u not in (None, "") else str(v)


# Nuclides whose own monograph energies define block-bond inputs (results/block-bond.md, "Only possible win").
BB_INPUTS = {"nuc-1-1", "nuc-1-2", "nuc-2-1", "nuc-2-2", "nuc-3-3", "nuc-3-4", "nuc-4-3", "nuc-6-6", "nuc-6-7", "nuc-6-8", "nuc-7-7"}

HEAD = "## Theory (Binyamin's asymmetric metric/continuum mechanics)\n"


def section(cid):
    lines = [HEAD]
    lines.append("What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `%s`). "
                 "🍏 = derived without this card's measured value; 🍍 = fitted. "
                 "The \"±\" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.\n" % REV)
    m = re.match(r"^nuc-(\d+)-(\d+)(.*)$", cid)
    rows = []
    notes = []
    pre = []
    mu_card = False
    if m:
        z, n, rest = int(m.group(1)), int(m.group(2)), m.group(3)
        a = z + n
        gid = "nuc-%d-%d" % (z, n)
        ag_rows, ag_notes = alpha_gas_rows(cid)
        if rest and ag_rows:
            pre.append("**alpha-gas computes this state** (first rows below). The other machines' values are for the ground state `%s`, listed for context only.\n" % gid)
        elif rest:
            pre.append("No machine computes excited or isomeric states. The machines' ground-state values for `%s` are listed below for context only; they are not predictions for this state.\n" % gid)
        rows.extend(ag_rows)
        for mach, prop, fruit, label in (("block-bond-binding", "binding_energy_per_nucleon", "🍏", "block-bond BB-0 (0 fitted parameters)"),
                                         ("block-bond-fit-binding", "binding_energy_per_nucleon", "🍍", "block-bond BB-fit (9 contact energies refit to AME masses)"),
                                         ("block-bond-v2-binding", "binding_energy_per_nucleon", "🍏", "block-bond v2 BB2-0 (prereg `7d4878f`, 0 fitted parameters)"),
                                         ("block-bond-v2-fit-binding", "binding_energy_per_nucleon", "🍍", "block-bond v2 BB2-fit (5 scale factors, cross-fold)"),
                                         ("alpha-bond-binding", "binding_energy_per_nucleon", "🍏", "alpha-bond (N = Z α-conjugate only)"),
                                         ("block-bond-radius", "charge_radius", "🍏", "block-bond radius (0 fitted parameters)"),
                                         ("block-bond-v2-radius", "charge_radius", "🍏", "block-bond v2 radius (0 fitted parameters)"),
                                         ("alpha-bond-radius", "charge_radius", "🍏", "alpha-bond radius")):
            d = der.get(mach)
            if not d or gid not in d["values"]:
                continue
            v = d["values"][gid]
            mv = meas.get((gid, prop))
            unit = v["unit"]
            if prop == "binding_energy_per_nucleon":
                val = "%s %.1f ± %.1f keV/nucleon" % (fruit, v["value"], v["unc"] or 0)
                if mv:
                    mval = float(mv["value"])
                    dlt = v["value"] - mval
                    comp = "%s %s keV/nucleon (%s) | Δ = %+.0f keV/nucleon = %+.1f MeV total" % (mv["fruit"], mv["value"], "AME2020" if mv["kind"] == "measured" else "AME2020 `#` systematics, not a measurement", dlt, dlt * a / 1000.0)
                else:
                    comp = "no measured or systematic mass | —"
            else:
                val = "%s %.3f ± %.3f fm" % (fruit, v["value"], v["unc"] or 0)
                if mv:
                    mval = float(mv["value"])
                    dlt = v["value"] - mval
                    comp = "%s %s ± %s fm | Δ = %+.2f fm (%+.0f %%)" % (mv["fruit"], mv["value"], mv["unc"], dlt, 100 * dlt / mval)
                else:
                    comp = "no measured radius | —"
            rows.append("| %s | %s | %s |" % (label, val, comp))
        if rows:
            if gid in BB_INPUTS:
                notes.append("**Not a test on this nuclide:** `%s` is one of the 11 nuclides whose own monograph energies define block-bond's inputs (²H, ³H, ³He, ⁴He, ⁶Li, ⁷Li, ⁷Be, ¹²C, ¹³C, ¹⁴C, ¹⁴N; [block-bond results](../../theory/results/block-bond.md)). Agreement here is built in.\n" % gid)
            if "alpha-bond-binding" in der and gid in der["alpha-bond-binding"]["values"] and a <= 28:
                notes.append("**Calibration nuclide:** `%s` (A = %d) is inside alpha-bond's calibration split (A ≤ 28); its alpha-bond uncertainty band was set on these nuclides.\n" % (gid, a))
            b = band(a)
            bb = BB.get("metrics_all_measured_MeV", {}).get(b, {})
            notes.append("Known failure modes ([block-bond results](../../theory/results/block-bond.md)):\n")
            notes.append("- **Chart-wide.** BB-0 has rms 44.8 MeV over 2,548 measured masses, against 14.6 MeV for a fixed liquid drop and 3.7 MeV for a 5-parameter refit liquid drop. BB-fit has out-of-sample rms 23.4 MeV. Block-bond v1 \"does not beat conventional systematics anywhere that counts\".")
            if bb:
                notes.append("- **This card's A band (%s).** BB-0 rms %.1f MeV, mean %+.1f MeV over %d measured nuclides." % (b, bb["rms"], bb["mean"], bb["n"]))
            if n - z >= 20:
                notes.append("- **Neutron excess.** N − Z = %d ≥ 20: BB-0 overbinds such nuclides by a mean of +33 MeV, because the model has no symmetry energy." % (n - z))
            if a % 2 == 1 or (z % 2 == 1 and n % 2 == 1):
                notes.append("- **Odd-even bookkeeping.** Block bookkeeping (t blocks, lone n/p) produces a large spurious odd-even staggering.")
            if not meas.get((gid, "binding_energy_per_nucleon")) or meas[(gid, "binding_energy_per_nucleon")]["kind"] != "measured":
                notes.append("- **Unmeasured or `#` nuclide.** Beyond measured masses, block-bond disagrees with AME `#`/WS4/FRDM by tens to >100 MeV and \"supplies no usable information for the estimated or unmeasured region\".")
            notes.append("- **Radii.** Charge radii are about 18 % too large chart-wide (rms 0.87 fm): the FCC α lattice has about half of saturation density.")
            notes.append("- **Shells.** No shell effects are modelled; errors exceed shell energies.")
            if any(r.startswith("| block-bond v2") for r in rows):
                notes.append("\nBlock-bond v2 ([v2 results](../../theory/results/block-bond-v2.md)):\n")
                notes.append("- **Verdict (preregistered, `7d4878f`): fails all four criteria, and fails worse than v1.** BB2-0 rms 288.3 MeV over 2,548 measured masses (v1 44.8); split-R test 303.8 MeV (v1 47.2); BB2-fit split-H out-of-sample 27.6 MeV against 3.7 for a 5-parameter refit liquid drop.")
                notes.append("- **Cause (from the results file).** Fitting NG's immersion form to NG's light-nucleus seam energies gives χ₂ < 0, so per-contact binding grows with coordination. Each dineutron in a heavy nucleus comes out bound by about 45 MeV (measured S₂ₙ 10–16 MeV), giving a mean overbinding of +486 MeV at A ≥ 200 and no neutron drip line.")
                if z == n and a % 4 == 0 and 8 <= a <= 40:
                    notes.append("- **This card is in v2's one success region.** α-conjugate N = Z nuclei up to ⁴⁰Ca come within +0.3 to +5.3 MeV of experiment with zero fitted parameters (v1: −0.2 to −6.2).")
                if n - z >= 10:
                    notes.append("- **Neutron excess.** N − Z = %d: BB2-0's mean overbinding grows with neutron excess (slope +38.9 MeV per unit I²A for A ≥ 20, about 7× v1's)." % (n - z))
                notes.append("- **Radii.** BB2-0 charge radii have a median error of +27 % (v1 +18 %), rms 1.26 fm over 907 measured radii.")
                notes.append("- **±.** v2's band is a cross-fold q68 of |ΔB| per A band (\"other H fold\"), not calibrated on this card.")
        else:
            notes.append("No machine output for `%s` (block-bond covers AME2020 nuclides plus the WS4/FRDM 'beyond' set; this card is outside it)." % gid)
        notes[:0] = ag_notes
        if not rest:
            cr_rows, cr_notes = cluster_rotor_rows(gid, a)
            rows.extend(cr_rows)
            notes.extend(cr_notes)
        agv = der.get("alpha-gas-0plus", {}).get("values", {})
        if not rest and gid in agv and gid in AG_NAMES:
            v = agv[gid]
            notes.append("\nalpha-gas also predicts an excited %s 0⁺ gas state (not this ground state): preregistered rule 🍏 %+.0f ± %.0f keV above the %dα threshold; post-hoc D1 %+.0f ± %.0f keV. The tentative measured candidates and the scoring are in [alpha-gas results](../../theory/results/alpha-gas.md) §5; no card exists for that state yet." % (AG_NAMES[gid], v["prereg_rule_value_keV"], v["prereg_rule_sigma_keV"], a // 4, v["value"], v["unc"]))
        ob = der.get("odd-block-moment", {}).get("values", {})
        if gid in ob:
            v = ob[gid]
            fl = dict(x.split("=", 1) for x in v.get("flags", "").split(";") if "=" in x)
            flagset = set(v.get("flags", "").split(";"))
            mv = meas.get((gid, "magnetic_moment"))
            if mv and mv["kind"] == "measured":
                comp = "%s %s μN (ENSDF) | Δ = %+.2f μN" % (mv["fruit"], mv["value"], v["value"] - float(mv["value"]))
            else:
                comp = "no measured moment | —"
            mu_card = not rest
            rows.append("| odd-block-moment (block rule, hub g_l = Z/A, 0 fitted parameters) | 🍏 %+.3f ± %.3f μN | %s |" % (v["value"], v["unc"], comp))
            notes.append("\nMoment machine notes ([odd-block-moment results](../../theory/results/odd-block-moment.md)):\n")
            notes.append("- **Input.** The measured ground-state Jπ (`%s`) sets the odd block's orbital l = %s; the moment is conditional on it." % (fl.get("jp_input", "?"), fl.get("l", "?")))
            notes.append("- **Verdict (preregistered test fails).** Chart-wide rms 1.93 μN against 1.42 μN for free Schmidt lines and 0.92 μN for quenched Schmidt; closer than free Schmidt for 39 % of 646 scored nuclei.")
            jm = re.search(r"(\d+)/2", fl.get("jp_input", ""))
            if jm and fl.get("l", "").isdigit():
                twoj, l = int(jm.group(1)), int(fl["l"])
                if twoj == 2 * l + 1:
                    notes.append("- **This card is on the J = l + ½ branch,** where the hub g_l helps: rms 1.24 vs 1.59 μN for free Schmidt, closer for 67 %.")
                elif twoj == 2 * l - 1:
                    notes.append("- **This card is on the J = l − ½ branch,** where the machine is never closer than free Schmidt (0 of 271); the Z/A hub pushes μ the wrong way.")
            if "ng_reported_not_scored" in flagset:
                notes.append("- **Not a test on this nuclide:** its moment is reported in the monograph and excluded from scoring.")
            if v.get("unc_calibrated"):
                notes.append("- **Calibration half:** this card's element is in the error-model calibration split, so the ± band was set partly on it.")
            if "jp_input_tentative" in flagset or "jp_input_conventional" in flagset:
                notes.append("- **Weak input:** the Jπ input is tentative or conventional.")
        if z >= 1:
            h = der.get("hydrogenic-1s", {}).get("values", {})
            hid = "atom-1-%d" % n if z == 1 else "ion-%d-%d-q%d" % (z, n, z - 1)
            if hid in h:
                notes.append("\nRelated card `%s` (the H-like ion of this nucleus) has a 🍏 hydrogenic-1s ionization energy of %.6g eV; see the machine notes in [machines.md](../../theory/machines.md)." % (hid, h[hid]["value"]))
    else:
        mi = re.match(r"^ion-(\d+)-(\d+)-q(\d+)$", cid)
        h = der.get("hydrogenic-1s", {}).get("values", {})
        if mi and cid in h:
            v = h[cid]
            z = int(mi.group(1))
            mv = meas.get((cid, "ionization_energy[1]")) or ie_elem.get(("atom-%d" % z, "ionization_energy[%d]" % z))
            if mv:
                dl = v["value"] - float(mv["value"])
                what = {"theory-calc": "NIST ASD, a QED calculation, not a measurement",
                        "semi-empirical": "NIST ASD semi-empirical", "measured": "NIST ASD"}.get(mv["kind"], mv["kind"])
                comp = "%s %s ± %s eV (%s; element value) | Δ = %+.4g eV (%+.1f ppm)" % (mv["fruit"], mv["value"], mv["unc"] or "?", what, dl, 1e6 * dl / float(mv["value"]))
            else:
                comp = "— | —"
            rows.append("| hydrogenic-1s (Dirac point-nucleus formula with reduced mass, 0 fitted parameters) | 🍏 %.10g eV | %s |" % (v["value"], comp))
        elif mi:
            z, n, q = map(int, mi.groups())
            if q == z:
                hl = der.get("hydrogenic-1s", {}).get("values", {}).get("ion-%d-%d-q%d" % (z, n, z - 1))
                notes.append("This card is a bare nucleus: no electrons, so there is no atomic property to compute. Its formation energy from the H-like ion is the H-like 1s ionization energy%s. The nucleus itself is covered by the nuclide card `nuc-%d-%d`." % ((", for which hydrogenic-1s gives 🍏 %.6g eV (card `ion-%d-%d-q%d`)" % (hl["value"], z, n, z - 1)) if hl else "", z, n))
            else:
              notes.append("No machine covers this card. hydrogenic-1s computes only the H-like ion (charge +%d); this ion has %d electrons. The theory's many-electron atomic pipeline is not built ([property map](../../theory/property-map.md))." % (z - 1, z - q))
        elif re.match(r"ion-\d+-\d+-qm1", cid):
            notes.append("No machine covers this card. It is a negative ion (one electron more than the neutral atom), and electron affinities need the many-electron atomic pipeline, which is not built ([property map](../../theory/property-map.md)).")
        else:
            notes.append("No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).")
    lines += pre
    if rows:
        lines.append("| Machine | Value | Measured (or systematics) | Δ |")
        lines.append("|---|---|---|---|")
        lines += rows
        lines.append("")
    lines += notes
    lines.append("")
    lines.append("Not yet derived: everything else on this card (half-life, decay modes, spin, %slevels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md)." % ("" if mu_card else "moments, "))
    return "\n".join(lines) + "\n"


NOTES_RE = re.compile(r"<!-- theory-notes:begin -->.*?<!-- theory-notes:end -->\n?", re.S)


def rewrite(text, cid):
    i = text.find("## Theory (Binyamin")
    if i < 0:
        k = text.find("\n## Sources")
        if k < 0:
            raise SystemExit("%s: no Theory section and no Sources heading" % cid)
        text = text[:k + 1] + "## Theory (Binyamin's asymmetric metric/continuum mechanics)\n\n" + text[k + 1:]
        i = text.find("## Theory (Binyamin")
    j = text.find("\n## ", i + 5)
    j = len(text) if j < 0 else j + 1
    old = text[i:j]
    keep = NOTES_RE.search(old)
    sec = section(cid)
    if keep:
        # place preserved notes just before the closing "Not yet derived" line
        k = sec.rfind("Not yet derived:")
        sec = sec[:k] + keep.group(0).rstrip("\n") + "\n\n" + sec[k:]
    return text[:i] + sec + "\n" + text[j:]


def main():
    ddir = os.path.join(CARDS, "dossiers")
    if PRINT_ONLY:
        for cid in IDS:
            print(section(cid))
        return 0
    if SKIPPED_UNTRACKED:
        print("skipped untracked derived files (not yet committed upstream): " + " ".join(SKIPPED_UNTRACKED))
    changed = []
    for f in sorted(os.listdir(ddir)):
        if not f.endswith(".md"):
            continue
        cid = f[:-3]
        p = os.path.join(ddir, f)
        old = open(p).read()
        new = rewrite(old, cid)
        if new != old:
            changed.append(cid)
            if not CHECK:
                open(p, "w").write(new)
    print(("would change" if CHECK else "rewrote"), len(changed), "dossier(s)", " ".join(changed))
    return 1 if (CHECK and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
