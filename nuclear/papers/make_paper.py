#!/usr/bin/env python3
"""Write the measured half of a per-nuclide paper (see template.md) from the card data files.

Usage, from the repo root:  python3 -I nuclear/papers/make_paper.py Z N > nuclear/papers/<name>.md
Check:                      python3 -I nuclear/papers/make_paper.py 6 5 | diff - nuclear/papers/c11.md

Stdlib only. Reads (paths relative to nuclear/):
  cards/data/measured/nuclides.csv          AME2020 + NUBASE2020, one row per state
  cards/data/ensdf/levels.csv.gz            ENSDF adopted levels (IAEA LiveChart)
  cards/data/ensdf/gammas.csv.gz            ENSDF adopted gammas (IAEA LiveChart)
  cards/data/measured/properties-models.csv.gz   conventional mass-model comparators
  cards/data/reference/iaea-decay_rads-<a><el>-<type>.csv   decay radiation, if fetched
  cards/viz/catalog.js                      architecture configurations, if any
Theory sections are emitted as empty slots. Per-nuclide prose lives in NOTES below.
"""
import csv, gzip, math, re, sys
from pathlib import Path

NUC = Path(__file__).resolve().parents[1]
CARDS = NUC / "cards"
ME_C2 = 510.99895000  # keV, CODATA 2018
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
MODE = {"B-": (1, -1, "β⁻"), "B+": (-1, 1, "β⁺"), "EC": (-1, 1, "ε"), "EC+B+": (-1, 1, "ε+β⁺"),
        "p": (-1, 0, "p"), "2p": (-2, 0, "2p"), "n": (0, -1, "n"), "2n": (0, -2, "2n"),
        "A": (-2, -2, "α"), "B+p": (-2, 1, "β⁺p"), "B+A": (-3, -1, "β⁺α"), "B-n": (1, -2, "β⁻n"),
        "B-2n": (1, -3, "β⁻2n"), "B-A": (-1, -3, "β⁻α"), "B-p": (0, -1, "β⁻p"), "IT": (0, 0, "γ (IT)")}
LVLMODE = {"A": "α", "P": "p", "N": "n", "IT": "γ", "3HE": "³He", "EC+B+": "ε+β⁺", "B+": "β⁺",
           "B-": "β⁻", "EC": "ε"}

# Per-nuclide prose that is not in any data file. Everything else comes from the data.
NOTES = {
    (6, 5): {
        "arch": "2α ⊕ h (two α blocks plus a helion block)",
        "arch_src": "Binyamin's pick on [#112](https://github.com/lilalittle/asymmetric-tensor/issues/112), 2026-12-07",
        "blocks": [(2, 2, "α"), (2, 1, "h (helion)")],
        "run": "M04 Full-K ¹¹B/¹¹C run (`trefoil_04_part2_quantum_gcm_z3_to_z7.py`), announced on #112",
        "sibling": (5, 6),
        "extra": [
            "**Binyamin's #112 numbers vs the data.** His S_α = 7.544 MeV and S_p = 8.690 MeV match AME2020. "
            "His T½ = 20.364 min is the ENSDF value, not NUBASE2020's 20.3402(53) min (§4.2). His "
            "β⁺ 99.75 % / ε 0.25 % is a rounding of ENSDF's 99.7669(25) % / 0.233(25) %.",
            "**The task text's \"¹¹N →p ¹¹C\" is not a decay path.** Proton emission from ¹¹N (Z=7, N=4) "
            "gives ¹⁰C. ¹¹N is proton-unbound (T½ = 585 ys, p = 100 %), so its β⁺ branch to ¹¹C is not "
            "observed. No NUBASE2020 state lists a decay that ends on ¹¹C (§4.1).",
        ],
    },
}


def sup(a):
    return str(a).translate(SUP)


def rd(path):
    op = gzip.open if str(path).endswith(".gz") else open
    with op(path, "rt", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pm(v, u="", unit=""):
    s = f"{v} ± {u}" if u not in ("", None) else f"{v}"
    return f"{s} {unit}".strip() if v not in ("", None) else "—"


def ensdf_hl(raw):
    """ENSDF '7.1 fs 5' -> '7.1(5) fs'; 'LT 8.3 fs' -> '< 8.3 fs'; '6 eV +12-2' -> '6(+12−2) eV'."""
    if not raw:
        return "—"
    t = raw.split()
    op = {"LT": "< ", "LE": "≤ ", "GT": "> ", "GE": "≥ ", "AP": "≈ "}.get(t[0], "")
    if op:
        t = t[1:]
    v, unit, unc = t[0], (t[1] if len(t) > 1 else ""), (t[2] if len(t) > 2 else "")
    if unc:
        unc = unc.replace("-", "−")
        m = re.match(r"([0-9.]+)(E[+-]?\d+)$", v)
        v = f"{m.group(1)}({unc}){m.group(2)}" if m else f"{v}({unc})"
    return f"{op}{v} {unit}".strip()


def lvl_modes(s):
    if not s:
        return "—"
    out = []
    for tok in s.split():
        k, _, v = tok.partition("=")
        out.append(f"{LVLMODE.get(k, k)} {v} %" if v else LVLMODE.get(k, k))
    return ", ".join(out)


def nubase_modes(raw):
    """'B+=100;B+A=1.93 4' -> [('B+','100'), ('B+A','1.93 4')]; IS= is abundance, not a mode."""
    out = []
    for part in filter(None, (raw or "").split(";")):
        m = re.match(r"([A-Za-z0-9+\-]+)\s*([=<>~?].*)?$", part.strip())
        if m and m.group(1) != "IS":
            out.append((m.group(1), (m.group(2) or "").lstrip("=").strip()))
    return out


def link(cid, rel="../cards/dossiers"):
    return f"[`{cid}`]({rel}/{cid}.md)" if (CARDS / "dossiers" / f"{cid}.md").exists() else f"`{cid}` (no dossier yet)"


def main(Z, N):
    A = Z + N
    nuc = {r["card_id"]: r for r in rd(CARDS / "data/measured/nuclides.csv")}
    cid = f"nuc-{Z}-{N}"
    g = nuc[cid]
    el = g["element"]
    nm = lambda z, n: f"{sup(z + n)}{nuc[f'nuc-{z}-{n}']['element']}" if f"nuc-{z}-{n}" in nuc else f"(Z={z}, N={n})"
    me = lambda z, n: (float(nuc[f"nuc-{z}-{n}"]["mass_excess_keV"]), float(nuc[f"nuc-{z}-{n}"]["mass_excess_unc_keV"]))
    name = nm(Z, N)
    note = NOTES.get((Z, N), {})
    levels = [r for r in rd(CARDS / "data/ensdf/levels.csv.gz") if r["gs_card_id"] == cid]
    levels.sort(key=lambda r: int(r["level_idx"]))
    gammas = [r for r in rd(CARDS / "data/ensdf/gammas.csv.gz") if r["gs_card_id"] == cid]
    L0 = levels[0] if levels else {}
    ref = CARDS / "data/reference"
    rads = {}
    for t in ("bp", "bm", "a", "g", "e", "x"):
        p = ref / f"iaea-decay_rads-{A}{el.lower()}-{t}.csv"
        if p.exists():
            body = p.read_text(encoding="utf-8").strip()
            rads[t] = rd(p) if "," in body else None
    o = []
    w = o.append

    # thresholds
    thr = []
    for key, lab, sign in (("s_n", "S_n (n + " + nm(Z, N - 1) + ")", 1), ("s_p", "S_p (p + " + nm(Z - 1, N) + ")", 1),
                           ("q_alpha", "S_α (α + " + nm(Z - 2, N - 2) + ")", -1),
                           ("s_2n", "S_2n", 1), ("s_2p", "S_2p", 1)):
        if g[f"{key}_keV"]:
            thr.append((lab, sign * float(g[f"{key}_keV"]), g[f"{key}_unc_keV"], key))
    lowest = min((t for t in thr if t[3] in ("s_n", "s_p", "q_alpha")), key=lambda t: t[1])

    w(f"# {name} (Z = {Z}, N = {N}): measured record and theory slots")
    w("")
    w(f"Card `{cid}` · dossier {link(cid)} · template [template.md](template.md) · generated by "
      f"[make_paper.py](make_paper.py) from the card data files (do not hand-edit; regenerate).")
    w("")
    w("**Tags.** `evaluated`: an evaluation of measurements (AME2020, NUBASE2020, ENSDF), no theory input. "
      "`computed (ours: arithmetic)`: one line of arithmetic on evaluated numbers, shown in the row. "
      "`computed (who, code, pin)`: a theory calculation. `computed-then-tuned`: a calculation with a parameter "
      "fitted to data on this nuclide. `conventional`: a standard-physics model value, named and cited. "
      "Uncertainties are 1σ; `x(y)` means y in the last digits of x.")
    w("")
    w("> **Theory slots are empty on purpose.** They wait for " + note.get("run", "Binyamin's run for this nuclide") +
      ". Nothing in them may come from our own computations or guesses.")
    w("")

    # 1 architecture
    w("## 1. Architecture")
    w("")
    w(f"Proposed block content: **{note.get('arch', '— (not yet proposed)')}**" +
      (f", per {note['arch_src']}." if note.get("arch_src") else "."))
    w("")
    cat = (CARDS / "viz/catalog.js").read_text(encoding="utf-8")
    vid = sorted(set(re.findall(r'"id":"(' + str(A) + el + r'[^"]*)"', cat)))
    w(f"**Picture: THEORY SLOT, empty.** The 3D viewer ([`viz/`](../cards/viz/README.md)) has "
      + (f"configurations {', '.join(f'`{v}`' for v in vid)}." if vid else
         f"no A = {A} {name} configuration. The run must supply block positions and orientations so one can be drawn."))
    w("")
    if note.get("blocks"):
        w("Boundary blocks this nuclide references:")
        w("")
        w("| Block | Nuclide | Card | Viewer id | Mass excess (keV) | Tag, source |")
        w("|---|---|---|---|---|---|")
        for z, n, lab in note["blocks"]:
            b = nuc[f"nuc-{z}-{n}"]
            v = f"{z + n}{b['element']}"
            vcell = f"`{v}`" if '"id":"' + v + '"' in cat else "—"
            w(f"| {lab} | {nm(z, n)} | {link(f'nuc-{z}-{n}')} | {vcell} | "
              f"{pm(b['mass_excess_keV'], b['mass_excess_unc_keV'])} | evaluated, AME2020 |")
        w("")
        # use each listed block once, then repeat them in order until Z and N are used up
        zz, nn, use = Z, N, []
        for z, n, _ in note["blocks"] * 4:
            if zz >= z and nn >= n:
                use.append((z, n)); zz -= z; nn -= n
            if (zz, nn) == (0, 0):
                break
        use.sort(key=lambda b: [x[:2] for x in note["blocks"]].index(b))
        if (zz, nn) == (0, 0):
            tot = sum(me(z, n)[0] for z, n in use) - me(Z, N)[0]
            unc = math.sqrt(sum(me(z, n)[1] ** 2 for z, n in use) + me(Z, N)[1] ** 2)
            lab = " + ".join(nm(z, n) for z, n in use)
            w(f"Breakup threshold into the proposed blocks, {lab}: **{tot:.2f} ± {unc:.2f} keV** "
              f"(computed (ours: arithmetic), Σ ME(blocks) − ME({name}), AME2020).")
            w("")

    # 2 ground state
    w("## 2. Ground state")
    w("")
    w("| Quantity | Value | Tag, source |")
    w("|---|---|---|")
    w(f"| Jπ | {g['spin_parity'] or '—'} | evaluated, NUBASE2020 |")
    if L0.get("jp") and L0["jp"] != g["spin_parity"]:
        w(f"| Jπ | {L0['jp']} | evaluated, ENSDF ({L0['ensdf_cutoff']}) |")
    w(f"| Isospin T | {L0.get('isospin') or '—'} | evaluated, ENSDF |")
    w(f"| Mass excess | {pm(g['mass_excess_keV'], g['mass_excess_unc_keV'], 'keV')} | evaluated, AME2020 |")
    w(f"| Atomic mass | {pm(g['atomic_mass_micro_u'], g['atomic_mass_unc_micro_u'], 'µu')} | evaluated, AME2020 |")
    w(f"| B/A | {pm(g['binding_energy_per_nucleon_keV'], g['binding_energy_per_nucleon_unc_keV'], 'keV')} | evaluated, AME2020 |")
    w(f"| μ | {pm(L0.get('magnetic_moment_mu_N'), L0.get('magnetic_moment_unc'), 'μN')} | evaluated, ENSDF via LiveChart (N.J. Stone tables) |")
    w(f"| Q (spectroscopic) | {pm(L0.get('quadrupole_moment_b'), L0.get('quadrupole_moment_unc'), 'b')} | evaluated, ENSDF via LiveChart (N.J. Stone tables) |")
    w(f"| Charge radius | {pm(g['charge_radius_fm'], g['charge_radius_unc_fm'], 'fm') if g['charge_radius_fm'] else '— (not measured)'} | Angeli & Marinova 2013 |")
    w(f"| Natural abundance | {pm(g['natural_abundance_pct'], g['natural_abundance_unc_pct'], '%') if g['natural_abundance_pct'] else '— (not in nature)'} | NUBASE2020 |")
    w(f"| Discovery | {g['discovery_year'] or '—'} | NUBASE2020 |")
    w("")

    # 3 thresholds
    w("## 3. Thresholds and Q values")
    w("")
    w("| Channel | Energy (keV) | Tag, source |")
    w("|---|---|---|")
    for lab, v, u, key in thr:
        src = "AME2020" + (" (−Q_α)" if key == "q_alpha" else "")
        w(f"| {lab} | {v:.4f} ± {u} | evaluated, {src} |")
    for key, lab in (("q_ec", "Q_EC (→ " + nm(Z - 1, N + 1) + ")"), ("q_beta_minus", "Q_β⁻ (→ " + nm(Z + 1, N - 1) + ")")):
        if g[f"{key}_keV"] and float(g[f"{key}_keV"]) > 0:
            w(f"| {lab} | {g[f'{key}_keV']} ± {g[f'{key}_unc_keV']} | evaluated, AME2020 |")
    w("")
    w(f"Lowest particle threshold: **{lowest[0].split(' (')[0]} = {lowest[1]:.1f} keV**. Levels below it can decay only by γ (or weak decay).")
    w("")

    # 4 parents, daughters, decay modes
    w("## 4. Decay: parents, modes, daughters")
    w("")
    w("### 4.1 Parents")
    w("")
    feeders = []
    for k, r in nuc.items():
        for m, v in nubase_modes(r["decay_modes_raw"]):
            d = MODE.get(m)
            if d and int(r["Z"]) + d[0] == Z and int(r["N"]) + d[1] == N and m != "IT":
                feeders.append((k, r, m, v))
    if feeders:
        w("| Parent state | T½ (NUBASE2020) | Mode | Branch (%) |")
        w("|---|---|---|---|")
        for k, r, m, v in feeders:
            w(f"| {nm(int(r['Z']), int(r['N']))} `{k}` | {r['half_life_raw'] or '—'} | {MODE[m][2]} | {v or '—'} |")
    else:
        w(f"**No NUBASE2020 state lists a decay mode that ends on {name}** (scan of every row's decay modes). "
          "The isobaric neighbours:")
    w("")
    w("| Neighbour | Card | Jπ | T½ | Modes (NUBASE2020) | Goes to | Feeds " + name + "? |")
    w("|---|---|---|---|---|---|---|")
    for z, n in ((Z + 1, N - 1), (Z - 1, N + 1)):
        k = f"nuc-{z}-{n}"
        if k not in nuc:
            continue
        r = nuc[k]
        ms = nubase_modes(r["decay_modes_raw"])
        goes = ", ".join(f"{MODE[m][2]} → {nm(z + MODE[m][0], n + MODE[m][1])}" for m, _ in ms if m in MODE) or "stable"
        feeds = "yes" if any(m in MODE and (z + MODE[m][0], n + MODE[m][1]) == (Z, N) for m, _ in ms) else "no"
        w(f"| {nm(z, n)} | {link(k)} | {r['spin_parity'] or '—'} | {r['half_life_raw'] or '—'} | "
          f"{'; '.join(f'{m}={v}' if v else m for m, v in ms) or '—'} | {goes} | {feeds} |")
    w("")
    w("### 4.2 Half-life and branching per mode")
    w("")
    w("| Quantity | Value | Tag, source |")
    w("|---|---|---|")
    w(f"| T½ | {g['half_life_raw'] or '—'} = {pm(g['half_life_s'], g['half_life_unc_s'], 's')} | evaluated, NUBASE2020 |")
    if L0.get("half_life_raw"):
        w(f"| T½ | {ensdf_hl(L0['half_life_raw'])} = {pm(L0['half_life_s'], L0['half_life_unc_s'], 's')} | evaluated, ENSDF ({L0['ensdf_cutoff']}, {L0['ensdf_authors'].replace('  ', ' ')}) |")
    w(f"| Modes | {'; '.join(f'{m}={v}' for m, v in nubase_modes(g['decay_modes_raw'])) or '—'} | evaluated, NUBASE2020 |")
    if L0.get("decay_modes"):
        w(f"| Modes | {L0['decay_modes']} | evaluated, ENSDF |")
    bp = (rads.get("bp") or []) + (rads.get("bm") or [])
    hl_s, hl_u = (float(L0["half_life_s"]), float(L0["half_life_unc_s"])) if L0.get("half_life_s") else (None, None)
    for r in bp:
        for key, uk, lab in (("intensity_beta", "unc_ib", "β⁺" if "energy_ec" in r else "β⁻"), ("intensity_ec", "unc_ie", "ε")):
            if r.get(key):
                b, bu = float(r[key]) / 100, float(r[uk] or 0) / 100
                w(f"| Branch {lab} → {nm(int(r['d_z']), int(r['d_n']))} level {r['daughter_level_energy']} keV | "
                  f"{r[key]} ± {r[uk]} % | evaluated, ENSDF via LiveChart decay_rads |")
                if hl_s:
                    t = hl_s / b
                    tu = t * math.hypot(hl_u / hl_s, bu / b)
                    d = 1 - math.floor(math.log10(tu))  # two significant digits of the uncertainty
                    w(f"| Partial T½({lab}) | {round(t, d):.{max(d, 0)}f} ± {round(tu, d):.{max(d, 0)}f} s "
                      f"| computed (ours: arithmetic), ENSDF T½ / branch |")
        if r.get("log_ft"):
            w(f"| log ft (→ level {r['daughter_level_energy']} keV) | {r['log_ft']} ± {r['unc_lf']} ({'allowed' if r['transition_type'] == 'A' else r['transition_type']}) | evaluated, ENSDF via LiveChart decay_rads |")
    w("")
    w("### 4.3 Daughters")
    w("")
    sib = note.get("sibling") or (Z - 1, N + 1)
    dl = [r for r in rd(CARDS / "data/ensdf/levels.csv.gz") if r["gs_card_id"] == f"nuc-{sib[0]}-{sib[1]}" and int(r["level_idx"]) <= 1]
    ds = nuc.get(f"nuc-{sib[0]}-{sib[1]}", {})
    w(f"| Daughter | Card | Jπ | T½ | First excited level | Tag, source |")
    w("|---|---|---|---|---|---|")
    if ds:
        ex = next((r for r in dl if r["level_idx"] == "1"), None)
        w(f"| {nm(*sib)} | {link(f'nuc-{sib[0]}-{sib[1]}')} | {ds['spin_parity']} | {ds['half_life_raw'] or '—'} | "
          f"{pm(ex['energy_keV'], ex['energy_unc_keV'], 'keV') + ' ' + ex['jp'] if ex else '—'} | evaluated, NUBASE2020; ENSDF |")
    w("")
    if ds and dl and g["q_ec_keV"] and float(g["q_ec_keV"]) > 0:
        ex = next((r for r in dl if r["level_idx"] == "1"), None)
        if ex and float(ex["energy_keV"]) > float(g["q_ec_keV"]):
            w(f"Q_EC = {g['q_ec_keV']} keV is below the daughter's first excited level ({ex['energy_keV']} keV), "
              f"so the weak decay can feed only the {nm(*sib)} ground state.")
            w("")

    # 5 radiation
    w("## 5. Emitted radiation")
    w("")
    if not rads:
        w("— (decay_rads not fetched for this nuclide)")
    else:
        r0 = next((r[0] for r in rads.values() if r), {})
        w(f"Source: IAEA LiveChart `decay_rads` (ENSDF decay data set, cut-off {r0.get('ensdf_publication_cut-off', '?')}, "
          f"{r0.get('ensdf_authors', '?').replace('  ', ' ')}), extraction date {r0.get('Extraction_date', '?')}. "
          f"Files: " + ", ".join(f"[`{t}`](../cards/data/reference/iaea-decay_rads-{A}{el.lower()}-{t}.csv)" for t in rads) + ".")
        w("")
        w("| Radiation | Energy (keV) | Intensity (% per decay) | Tag, source |")
        w("|---|---|---|---|")
        for r in bp:
            pos = "energy_ec" in r
            w(f"| {'β⁺' if pos else 'β⁻'} (mean) | {pm(r['mean_energy'], r['unc_me'])} | {pm(r['intensity_beta'], r['unc_ib'])} | evaluated, ENSDF decay_rads |")
            if pos and g["q_ec_keV"]:
                ep = float(g["q_ec_keV"]) - float(r["daughter_level_energy"] or 0) - 2 * ME_C2
                w(f"| β⁺ (endpoint) | {ep:.2f} ± {g['q_ec_unc_keV']} | — | computed (ours: arithmetic), Q_EC(AME2020) − E_level − 2mₑc² |")
            nu = r.get("nu_mean_energy") or r.get("anti_nu_mean_energy")
            if nu:
                w(f"| {'ν' if pos else 'ν̄'} (mean, β branch) | {pm(nu, r['unc_ame'])} | {pm(r['intensity_beta'], r['unc_ib'])} | evaluated, ENSDF decay_rads |")
            if pos and r.get("intensity_ec"):
                w(f"| ν (ε branch, monoenergetic) | {pm(r['energy_ec'], r['unc_eec'])} | {pm(r['intensity_ec'], r['unc_ie'])} | evaluated, ENSDF decay_rads |")
        for r in rads.get("g") or []:
            what = "γ± (annihilation)" if r["energy"] == "511" and not r["start_level_energy"] else f"γ {r['start_level_energy']} → {r['end_level_energy']}"
            w(f"| {what} | {pm(r['energy'], r['unc_en'])} | {pm(r['intensity'], r['unc_i'])} | evaluated, ENSDF decay_rads |")
        for r in rads.get("a") or []:
            w(f"| α | {pm(r.get('energy'), r.get('unc_en'))} | {pm(r.get('intensity'), r.get('unc_i'))} | evaluated, ENSDF decay_rads |")
        empty = [t for t, v in rads.items() if v is None]
        if empty:
            w(f"| {', '.join({'e': 'conversion/Auger electrons', 'x': 'X-rays', 'a': 'α', 'g': 'γ', 'bp': 'β⁺', 'bm': 'β⁻'}[t] for t in empty)} | — | none listed (API code 0) | ENSDF decay_rads |")
    w("")

    # 6 levels
    w("## 6. Level scheme (ENSDF adopted levels)")
    w("")
    if L0:
        w(f"ENSDF evaluation cut-off {L0['ensdf_cutoff']} ({L0['ensdf_authors'].replace('  ', ' ')}), via IAEA LiveChart, "
          f"extracted {L0['extraction_date']}. {len(levels)} levels including the ground state; {len(gammas)} γ transitions.")
    w("")
    E = lambda r: float(r["energy_keV"])
    below = [r for r in levels if E(r) < lowest[1]]
    above = [r for r in levels if E(r) >= lowest[1]]
    w(f"### 6.1 Levels below {lowest[0].split(' (')[0]} = {lowest[1]:.1f} keV (γ-decaying)")
    w("")
    w("| # | E (keV) | Jπ | T½ | Theory E (keV) | Theory Jπ |")
    w("|---|---|---|---|---|---|")
    for r in below:
        w(f"| {r['level_idx']} | {pm(r['energy_keV'], r['energy_unc_keV'])} | {r['jp'] or '—'} | {ensdf_hl(r['half_life_raw'])} | slot | slot |")
    w("")
    w("### 6.2 γ transitions")
    w("")
    w("Iγ is relative within each initial level (ENSDF). B values in Weisskopf units.")
    w("")
    w("| Initial E (keV), Jπ | Eγ (keV) | Iγ (rel.) | Final E (keV), Jπ | Mult. | B (W.u.) | Theory B |")
    w("|---|---|---|---|---|---|---|")
    for r in sorted(gammas, key=lambda r: (int(r["start_level_idx"]), int(r["gamma_idx"]))):
        if r["end_card_id"]:
            fin = f"{r['end_level_energy_keV']} {r['end_level_jp']}"
        else:
            e_f = float(r["start_level_energy_keV"]) - float(r["energy_keV"])
            c = min(levels, key=lambda l: abs(E(l) - e_f))
            fin = (f"≈ {c['energy_keV']} {c['jp']} (by energy, ours; API gives no final level)" if abs(E(c) - e_f) <= 15
                   else "? (API gives no final level)")
        bw = "; ".join(f"{k[2:-3].upper()} {r[k]}" for k in ("b_e1_wu", "b_m1_wu", "b_e2_wu", "b_m2_wu") if r[k])
        w(f"| {r['start_level_energy_keV']} {r['start_level_jp']} | {pm(r['energy_keV'], r['energy_unc_keV'])} | "
          f"{pm(r['relative_intensity'], r['relative_intensity_unc'])} | {fin} | {r['multipolarity'] or '—'} | {bw or '—'} | slot |")
    w("")
    w(f"### 6.3 Levels at or above {lowest[0].split(' (')[0]} (particle-unbound)")
    w("")
    w("| # | E (keV) | Jπ | T | T½ or Γ | Decay (ENSDF) | Theory E, Jπ, Γ |")
    w("|---|---|---|---|---|---|---|")
    for r in above:
        w(f"| {r['level_idx']} | {pm(r['energy_keV'], r['energy_unc_keV'])} | {r['jp'] or '—'} | {r['isospin'] or '—'} | "
          f"{ensdf_hl(r['half_life_raw'])} | {lvl_modes(r['decay_modes'])} | slot |")
    w("")

    # 7 intermediate states
    w("## 7. Intermediate states the standard tables omit")
    w("")
    w("**THEORY SLOT, empty.** States the theory predicts (e.g. cluster or hinge configurations) that ENSDF does "
      "not list, each with E, Jπ, structure, decay channel and the nearest ENSDF level, if any.")
    w("")
    gaps = [r for r in levels[1:] if not r["energy_unc_keV"] or not r["jp"] or "tentative" in r["jp_flags"]
            or "parity_only" in r["jp_flags"]]
    w(f"Measured side: ENSDF levels whose record is incomplete ({len(gaps)} of {len(levels) - 1} excited levels), "
      "where a theory assignment would be informative:")
    w("")
    w("| # | E (keV) | Missing |")
    w("|---|---|---|")
    for r in gaps:
        miss = [m for m, c in (("energy uncertainty", not r["energy_unc_keV"]), ("Jπ", not r["jp"]),
                               ("firm Jπ (tentative)", "tentative" in r["jp_flags"]), ("J (parity only)", "parity_only" in r["jp_flags"]),
                               ("decay data", not r["decay_modes"] and not r["half_life_raw"])) if c]
        w(f"| {r['level_idx']} | {pm(r['energy_keV'], r['energy_unc_keV'])} | {', '.join(miss)} |")
    w("")

    # 8 comparison
    w("## 8. Measured vs theory vs conventional")
    w("")
    w("| Quantity | Measured (evaluated) | Theory (" + (note.get("run", "run").split(" (")[0]) + ") | Δ | Conventional comparator |")
    w("|---|---|---|---|---|")
    w(f"| Mass excess (keV) | {pm(g['mass_excess_keV'], g['mass_excess_unc_keV'])} | slot | slot | §8.1 |")
    w(f"| B/A (keV) | {pm(g['binding_energy_per_nucleon_keV'], g['binding_energy_per_nucleon_unc_keV'])} | slot | slot | — |")
    w(f"| Jπ (g.s.) | {g['spin_parity']} | slot | slot | not yet cited |")
    w(f"| T½ (s) | {g['half_life_s']} ± {g['half_life_unc_s']} (NUBASE2020); {L0.get('half_life_s', '—')} ± {L0.get('half_life_unc_s', '')} (ENSDF) | slot | slot | not yet cited |")
    for r in bp:
        if r.get("log_ft"):
            w(f"| log ft | {pm(r['log_ft'], r['unc_lf'])} | slot | slot | not yet cited |")
        if r.get("intensity_ec"):
            w(f"| ε / (ε+β⁺) (%) | {pm(r['intensity_ec'], r['unc_ie'])} | slot | slot | not yet cited |")
    for k, lab in (("s_p", "S_p (keV)"), ("q_alpha", "S_α (keV)"), ("s_n", "S_n (keV)")):
        v = [t for t in thr if t[3] == k]
        if v:
            w(f"| {lab} | {v[0][1]:.4f} ± {v[0][2]} | slot | slot | — |")
    w(f"| μ (μN) | {pm(L0.get('magnetic_moment_mu_N'), L0.get('magnetic_moment_unc'))} | slot | slot | not yet cited |")
    w(f"| Q (b) | {pm(L0.get('quadrupole_moment_b'), L0.get('quadrupole_moment_unc'))} | slot | slot | not yet cited |")
    w(f"| r_ch (fm) | {pm(g['charge_radius_fm'], g['charge_radius_unc_fm']) if g['charge_radius_fm'] else '— (not measured)'} | slot | — | — |")
    for r in below[1:]:
        w(f"| E({r['jp'] or '?'}) (keV) | {pm(r['energy_keV'], r['energy_unc_keV'])} | slot | slot | not yet cited |")
    w("")
    w("### 8.1 Conventional mass-model comparators")
    w("")
    mods = [r for r in rd(CARDS / "data/measured/properties-models.csv.gz") if r["card_id"] == cid and r["property"] == "mass_excess"]
    if mods:
        w("Tag: conventional. Source and caveats: [models README](../cards/data/models/README.md). "
          + ("These rows carry `odd_entry_provenance_unverified`: odd-A entries whose source paper could not be identified. "
             if any("odd_entry_provenance_unverified" in r["flags"] for r in mods) else ""))
        w("")
        w("| Model | Mass excess (keV) | Model − AME2020 (keV) |")
        w("|---|---|---|")
        for r in mods:
            w(f"| {r['model']} | {r['value']} | {float(r['value']) - float(g['mass_excess_keV']):+.1f} |")
    else:
        w("— (no conventional mass-model value on file for this nuclide)")
    w("")
    w("A cited shell-model comparator for levels, T½, log ft and moments is not yet on file"
      + (" (candidate: S. Cohen and D. Kurath, Nucl. Phys. 73 (1965) 1)." if A <= 16 else "."))
    w("")

    # 9 what the run must supply
    w("## 9. What the theory run must supply")
    w("")
    w("Each number with its provenance: upstream commit, script and function, grid/box convergence, and whether any "
      f"parameter was fitted to A = {A} data (then the tag is computed-then-tuned).")
    w("")
    w("| # | Quantity | Fills |")
    w("|---|---|---|")
    items = [
        (f"Ground-state energy of {name}" + (f" and of {nm(*sib)}" if ds else "") + " (absolute, MeV)", "§8 mass excess, B/A; Q_EC"),
        ("Ground-state Jπ", "§8"),
        (f"E and Jπ of every state below {lowest[0].split(' (')[0]} ({len(below) - 1} measured excited levels)", "§6.1, §8"),
        ("E, Jπ, total width and α/p/n/γ partial widths of states above threshold", "§6.3"),
        ("Block positions and orientations of the ground state (and of excited configurations)", "§1 picture"),
        ("Weak-decay matrix element (B(GT) or log ft), T½, and the ε/β⁺ split if the theory predicts it", "§4.2, §8"),
        ("B(M1), B(E2) for the γ transitions in §6.2", "§6.2"),
        ("μ, spectroscopic Q, charge radius", "§2, §8"),
        ("Intermediate states not in ENSDF: E, Jπ, structure, decay channel", "§7"),
    ]
    for i, (q, f) in enumerate(items, 1):
        w(f"| {i} | {q} | {f} |")
    w("")

    # 10 data notes
    w("## 10. Data notes")
    w("")
    notes = list(note.get("extra", []))
    if L0.get("half_life_s") and g["half_life_s"]:
        a, ua, b, ub = float(g["half_life_s"]), float(g["half_life_unc_s"]), float(L0["half_life_s"]), float(L0["half_life_unc_s"])
        z = abs(a - b) / math.hypot(ua, ub)
        if z > 1:
            notes.append(f"**Half-life: two evaluations disagree by {z:.1f}σ.** NUBASE2020 {g['half_life_raw']} vs ENSDF "
                         f"{ensdf_hl(L0['half_life_raw'])} (ENSDF cut-off {L0['ensdf_cutoff']}). NUBASE2020 is the later evaluation.")
    nb = nubase_modes(g["decay_modes_raw"])
    for r in bp:
        if r.get("intensity_ec") and nb and nb[0][0] == "B+":
            notes.append(f"**Branching notation.** NUBASE2020 writes `{g['decay_modes_raw']}` (its B+ includes ε); ENSDF splits "
                         f"β⁺ {r['intensity_beta']} % / ε {r['intensity_ec']} %.")
        if r.get("energy_ec") and r.get("q") and float(r["energy_ec"]) > float(r["q"]):
            notes.append(f"**ε neutrino energy above Q.** decay_rads gives E(ν, ε) = {r['energy_ec']} ± {r['unc_eec']} keV, "
                         f"above Q = {r['q']} keV; consistent within its uncertainty.")
    nolink = [r for r in gammas if not r["end_card_id"]]
    if nolink:
        notes.append(f"**{len(nolink)} γ rows have no final level in the API** (flag `end_level_unknown`). §6.2 shows the "
                     "level that matches by energy within 15 keV; that match is ours, not ENSDF's.")
    nounc = [r for r in below if r["level_idx"] != "0" and not r["energy_unc_keV"]]
    for r in nounc:
        ng = sum(1 for x in gammas if x["start_card_id"] == r["card_id"])
        notes.append(f"**Level {r['energy_keV']} keV {r['jp']}** has no energy uncertainty, no lifetime and {ng} γ rows, "
                     "though it lies below the lowest particle threshold.")
    if not g["charge_radius_fm"]:
        notes.append("**No measured charge radius.**")
    for i, s in enumerate(notes, 1):
        w(f"{i}. {s}")
    w("")

    # 11 sources
    w("## 11. Sources")
    w("")
    w("- AME2020: W.J. Huang et al., Chin. Phys. C 45, 030002 (2021); M. Wang et al., Chin. Phys. C 45, 030003 (2021). "
      "Via [`nuclides.csv`](../cards/data/measured/nuclides.csv).")
    w("- NUBASE2020: F.G. Kondev et al., Chin. Phys. C 45, 030001 (2021). Via the same file.")
    w("- ENSDF adopted levels and gammas via the IAEA LiveChart API: [ENSDF data README](../cards/data/ensdf/README.md).")
    if rads:
        w("- ENSDF decay radiation via IAEA LiveChart `decay_rads`: `https://nds.iaea.org/relnsd/v1/data?fields=decay_rads"
          f"&nuclides={A}{el.lower()}&rad_types=<type>`.")
    w(f"- Conventional mass models: [models README](../cards/data/models/README.md).")
    return "\n".join(o) + "\n"


if __name__ == "__main__":
    sys.stdout.write(main(int(sys.argv[1]), int(sys.argv[2])))
