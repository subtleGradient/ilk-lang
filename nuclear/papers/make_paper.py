#!/usr/bin/env python3
"""Write the measured half of per-nuclide papers (see template.md) from the card data files.

Usage, from the repo root:
  python3 -I nuclear/papers/make_paper.py Z N      one paper on stdout
  python3 -I nuclear/papers/make_paper.py --all    every nuc-Z-N.md, c11.md, index.md, data-notes.csv
Check: python3 -I nuclear/papers/make_paper.py 6 5 | diff - nuclear/papers/c11.md

Stdlib only. Reads (paths relative to nuclear/):
  cards/data/measured/nuclides.csv          AME2020 + NUBASE2020, one row per state
  cards/data/ensdf/levels.csv.gz            ENSDF adopted levels (IAEA LiveChart)
  cards/data/ensdf/gammas.csv.gz            ENSDF adopted gammas (IAEA LiveChart)
  cards/data/measured/properties-models.csv.gz   conventional mass-model comparators
  cards/data/raw/decay_rads/                decay radiation cache (fetch_decay_rads.py; gitignored)
  cards/data/reference/iaea-decay_rads-*    tracked radiation files, for nuclides whose notes say so
  cards/viz/catalog.js                      architecture configurations, if any
  papers/notes.json                         sourced per-nuclide statements that are in no data file
Theory and comparator cells are filled by theory_wiring.py from results files and tables as committed at HEAD;
every other theory cell is an empty slot. This file computes no theory.
"""
import csv, functools, gzip, json, math, re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python3 -I drops the script's directory
import theory_wiring as tw
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "cards/build"))
import ensure

NUC = Path(__file__).resolve().parents[1]
CARDS = NUC / "cards"
ME_C2 = 510.99895000  # keV, CODATA 2018
SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
# NUBASE2020 mode -> (dZ, dN, label). dZ None: no single daughter.
MODE = {"B-": (1, -1, "β⁻"), "B+": (-1, 1, "β⁺"), "EC": (-1, 1, "ε"), "EC+B+": (-1, 1, "ε+β⁺"), "e+": (-1, 1, "e⁺"),
        "2B-": (2, -2, "2β⁻"), "2B+": (-2, 2, "2β⁺"),
        "p": (-1, 0, "p"), "2p": (-2, 0, "2p"), "3p": (-3, 0, "3p"), "n": (0, -1, "n"), "2n": (0, -2, "2n"),
        "3n": (0, -3, "3n"), "A": (-2, -2, "α"), "IT": (0, 0, "γ (IT)"),
        "B+p": (-2, 1, "β⁺p"), "B+2p": (-3, 1, "β⁺2p"), "B+3p": (-4, 1, "β⁺3p"), "B+A": (-3, -1, "β⁺α"),
        "B+pA": (-4, -1, "β⁺pα"), "B-n": (1, -2, "β⁻n"), "B-2n": (1, -3, "β⁻2n"), "B-3n": (1, -4, "β⁻3n"),
        "B-4n": (1, -5, "β⁻4n"), "B-A": (-1, -3, "β⁻α"), "B-p": (0, -1, "β⁻p"), "B-d": (0, -2, "β⁻d"),
        "B-t": (0, -3, "β⁻t"), "SF": (None, None, "SF"), "B+SF": (None, None, "β⁺SF"), "B-SF": (None, None, "β⁻SF")}
for _z, _a, _el in ((6, 12, "C"), (6, 14, "C"), (8, 18, "O"), (8, 20, "O"), (9, 23, "F"), (10, 20, "Ne"), (10, 22, "Ne"),
                    (10, 24, "Ne"), (10, 25, "Ne"), (10, 26, "Ne"), (12, 28, "Mg"), (12, 30, "Mg"), (14, 32, "Si"),
                    (14, 34, "Si")):
    MODE[f"{_a}{_el}"] = (-_z, -(_a - _z), str(_a).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")) + _el + " cluster")
LVLMODE = {"A": "α", "P": "p", "N": "n", "IT": "γ", "3HE": "³He", "EC+B+": "ε+β⁺", "B+": "β⁺",
           "B-": "β⁻", "EC": "ε"}

BLOCKS = ((2, 2, "α"), (1, 1, "d"), (1, 2, "t"), (2, 1, "h (helion)"))  # generic boundary blocks
RAD = {"e": "conversion/Auger electrons", "x": "X-rays", "a": "α", "g": "γ", "bp": "β⁺", "bm": "β⁻"}
TYPES = ("bp", "bm", "a", "g", "e", "x")
URL = "https://nds.iaea.org/relnsd/v1/data?fields=decay_rads"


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


def daughters_of(z, n, mode):
    """Daughter (Z, N) list for one NUBASE mode; '24Ne+26Ne' gives two."""
    out = []
    for m in ([mode] if mode in MODE else mode.split("+")):
        d = MODE.get(m)
        if d and d[0] is not None and m != "IT" and z + d[0] >= 0 and n + d[1] >= 0:
            out.append((z + d[0], n + d[1]))
    return out


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


@functools.cache
def data():
    ensure.tables()  # properties-models.csv.gz is git-ignored
    nuc = {r["card_id"]: r for r in rd(CARDS / "data/measured/nuclides.csv") if re.fullmatch(r"nuc-\d+-\d+", r["card_id"])}
    levels, gammas, mods, feeders = {}, {}, {}, {}
    for r in rd(CARDS / "data/ensdf/levels.csv.gz"):
        levels.setdefault(r["gs_card_id"], []).append(r)
    for v in levels.values():
        v.sort(key=lambda r: int(r["level_idx"]))
    for r in rd(CARDS / "data/ensdf/gammas.csv.gz"):
        gammas.setdefault(r["gs_card_id"], []).append(r)
    for r in rd(CARDS / "data/measured/properties-models.csv.gz"):
        if r["property"] == "mass_excess":
            mods.setdefault(r["card_id"], []).append(r)
    for k, r in nuc.items():
        for m, v in nubase_modes(r["decay_modes_raw"]):
            for d in daughters_of(int(r["Z"]), int(r["N"]), m):
                feeders.setdefault(d, []).append((k, r, m, v))
    notes = json.loads((NUC / "papers/notes.json").read_text(encoding="utf-8"))
    cat = (CARDS / "viz/catalog.js").read_text(encoding="utf-8")
    dossiers = {p.stem for p in (CARDS / "dossiers").glob("*.md")}
    return nuc, levels, gammas, mods, feeders, notes, cat, dossiers


def read_rads(path):
    """One decay_rads response. None for the API's bare `0` (no data). The β⁻ header repeats
    `unc_me` (mean and max energy); the second one is renamed `unc_max`."""
    text = path.read_text(encoding="utf-8").strip()
    if "," not in text:
        return None
    rows = list(csv.reader(text.splitlines()))
    head = rows[0]
    if "max_energy" in head:
        head[head.index("max_energy") + 1] = "unc_max"
    return [dict(zip(head, r)) for r in rows[1:] if r]


def load_rads(Z, N, el, from_reference):
    """Radiation of the ground-state parent only. Returns (rads, isomer-parent rows dropped, rows dropped
    because ENSDF puts the parent at an unknown energy offset, X)."""
    rads, dropped, unplaced = {}, 0, 0
    for t in TYPES:
        p = (CARDS / "data/reference" / f"iaea-decay_rads-{Z + N}{el.lower()}-{t}.csv" if from_reference
             else CARDS / "data/raw/decay_rads" / f"nuc-{Z}-{N}-{t}.csv")
        if not p.exists():
            continue
        rows = read_rads(p)
        if rows is not None:
            keep = [r for r in rows if num(r.get("p_energy")) == 0 and not r.get("p_energy_shift")
                    and (r.get("p_z"), r.get("p_n")) == (str(Z), str(N))]
            offset = sum(not r.get("p_energy") or bool(r.get("p_energy_shift")) for r in rows)
            unplaced += offset
            dropped += len(rows) - len(keep) - offset
            rows = keep or None
        rads[t] = rows
    return rads, dropped, unplaced


def link(cid, rel="../cards/dossiers"):
    return f"[`{cid}`]({rel}/{cid}.md)" if cid in data()[7] else f"`{cid}` (no dossier yet)"


def main(Z, N, flags=None, fill=None):
    """The paper text. `flags` collects (kind, detail) data conflicts, `fill` counts wired values, if given."""
    A = Z + N
    nuc, all_levels, all_gammas, all_mods, all_feeders, all_notes, cat, _ = data()
    flags = [] if flags is None else flags
    cid = f"nuc-{Z}-{N}"
    g = nuc[cid]
    el = g["element"]
    nm = lambda z, n: f"{sup(z + n)}{nuc[f'nuc-{z}-{n}']['element']}" if f"nuc-{z}-{n}" in nuc else f"(Z={z}, N={n})"
    me = lambda z, n: (float(nuc[f"nuc-{z}-{n}"]["mass_excess_keV"]), float(nuc[f"nuc-{z}-{n}"]["mass_excess_unc_keV"]))
    est = lambda *zn: any(nuc.get(f"nuc-{z}-{n}", {}).get("mass_excess_label") == "conventional" for z, n in zn)
    mass_tag = lambda *zn: "estimated from systematics (AME2020 `#`), **not a measurement**" if est(*zn) else "evaluated, AME2020"
    name = nm(Z, N)
    note = all_notes.get(cid, {})
    th = tw.build(nuc, all_levels).get(cid) or tw.Card()
    used = []  # source keys in order of first use; §8.2 lists them
    fill = {} if fill is None else fill

    def ref(source, where):
        """'tag [S#]' for one wired value, and count it."""
        if source not in used:
            used.append(source)
        tag = tw.SRC[source][0]
        fill[where, tag, source] = fill.get((where, tag, source), 0) + 1
        return f"{tag} [S{used.index(source) + 1}]"

    def cells(items, where):
        return "; ".join(f"{v} · {ref(s, where)}" for v, s in items) or "slot"
    levels = all_levels.get(cid, [])
    gammas = all_gammas.get(cid, [])
    L0 = levels[0] if levels and levels[0]["level_idx"] == "0" else {}
    stable = g["half_life_raw"].startswith("stbl")  # includes `stbl >9.9Zy` (observationally stable)
    unobserved = g["existence"] == "estimated_only"
    rads, dropped, unplaced = load_rads(Z, N, el, note.get("rads_from_reference"))
    modes = nubase_modes(g["decay_modes_raw"])
    o = []
    w = o.append

    # thresholds
    thr = []
    for key, lab, sign, other in (("s_n", "S_n (n + " + nm(Z, N - 1) + ")", 1, (Z, N - 1)),
                                  ("s_p", "S_p (p + " + nm(Z - 1, N) + ")", 1, (Z - 1, N)),
                                  ("q_alpha", "S_α (α + " + nm(Z - 2, N - 2) + ")", -1, (Z - 2, N - 2)),
                                  ("s_2n", "S_2n", 1, (Z, N - 2)), ("s_2p", "S_2p", 1, (Z - 2, N))):
        if g[f"{key}_keV"]:
            thr.append((lab, sign * float(g[f"{key}_keV"]), g[f"{key}_unc_keV"], key, other))
    lowest = min((t for t in thr if t[3] in ("s_n", "s_p", "q_alpha")), key=lambda t: t[1], default=None)
    low_name = lowest[0].split(" (")[0] if lowest else None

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
    if unobserved:
        w(f"> **{name} has never been observed** (NUBASE2020). Every mass, half-life and spin below is an estimate "
          "from systematics, not a measurement.")
        w("")
    w("> **Filled theory and comparator cells come only from committed results files** and carry a tag and an `[S#]` "
      "key; §8.2 gives code, pin, results file and verdict. Replays and our variants are not predictions. Every "
      "`slot` is empty on purpose and waits for " + note.get("run", "Binyamin's run for this nuclide") + ".")
    w("")

    # 1 architecture
    w("## 1. Architecture")
    w("")
    w(f"Proposed block content: **{note.get('arch', '— (not yet proposed)')}**" +
      (f", per {note['arch_src']}." if note.get("arch_src") else "."))
    w("")
    vid = sorted(set(re.findall(r'"id":"(' + str(A) + el + r'[^"]*)"', cat)))
    w(f"**Picture: THEORY SLOT, empty.** The 3D viewer ([`viz/`](../cards/viz/README.md)) has "
      + (f"configurations {', '.join(f'`{v}`' for v in vid)}." if vid else
         f"no A = {A} {name} configuration. The run must supply block positions and orientations so one can be drawn."))
    w("")

    for v, s in th.arch:
        w(f"- {v} · {ref(s, '§1 architecture')}")
    if th.arch:
        w("")

    def vcell(z, n):
        v = f"{z + n}{nuc[f'nuc-{z}-{n}']['element']}"
        return f"`{v}`" if '"id":"' + v + '"' in cat else "—"

    if note.get("blocks"):
        w("Boundary blocks this nuclide references:")
        w("")
        w("| Block | Nuclide | Card | Viewer id | Mass excess (keV) | Tag, source |")
        w("|---|---|---|---|---|---|")
        for z, n, lab in note["blocks"]:
            b = nuc[f"nuc-{z}-{n}"]
            w(f"| {lab} | {nm(z, n)} | {link(f'nuc-{z}-{n}')} | {vcell(z, n)} | "
              f"{pm(b['mass_excess_keV'], b['mass_excess_unc_keV'])} | evaluated, AME2020 |")
        w("")
        # use each listed block once, then repeat them in order until Z and N are used up
        zz, nn, use = Z, N, []
        for z, n, _ in note["blocks"] * 4:
            if zz >= z and nn >= n:
                use.append((z, n)); zz -= z; nn -= n
            if (zz, nn) == (0, 0):
                break
        use.sort(key=lambda b: [tuple(x[:2]) for x in note["blocks"]].index(b))
        if (zz, nn) == (0, 0):
            tot = sum(me(z, n)[0] for z, n in use) - me(Z, N)[0]
            unc = math.sqrt(sum(me(z, n)[1] ** 2 for z, n in use) + me(Z, N)[1] ** 2)
            lab = " + ".join(nm(z, n) for z, n in use)
            w(f"Breakup threshold into the proposed blocks, {lab}: **{tot:.2f} ± {unc:.2f} keV** "
              f"(computed (ours: arithmetic), Σ ME(blocks) − ME({name}), AME2020).")
            w("")
    else:
        w("Generic boundary blocks (α, d, t, h). These are references, **not** a proposed block content. "
          "Removal energy = ME(block) + ME(residual) − ME(" + name + ") (computed (ours: arithmetic)).")
        w("")
        w("| Block | Nuclide | Card | Viewer id | Mass excess (keV) | Residual | Removal energy (keV) | Tag, source |")
        w("|---|---|---|---|---|---|---|---|")
        for z, n, lab in BLOCKS:
            b = nuc[f"nuc-{z}-{n}"]
            res, sep = "—", "—"
            rz, rn = Z - z, N - n
            if f"nuc-{rz}-{rn}" in nuc:
                res = f"{nm(rz, rn)} {link(f'nuc-{rz}-{rn}')}"
                unc = math.sqrt(me(z, n)[1] ** 2 + me(rz, rn)[1] ** 2 + me(Z, N)[1] ** 2)
                sep = f"{me(z, n)[0] + me(rz, rn)[0] - me(Z, N)[0]:.2f} ± {unc:.2f}"
                if est((rz, rn), (Z, N)):
                    sep += " (from estimated masses)"
            w(f"| {lab} | {nm(z, n)} | {link(f'nuc-{z}-{n}')} | {vcell(z, n)} | "
              f"{pm(b['mass_excess_keV'], b['mass_excess_unc_keV'])} | {res} | {sep} | AME2020 |")
        w("")

    # 2 ground state
    w("## 2. Ground state")
    w("")
    w("| Quantity | Value | Tag, source |")
    w("|---|---|---|")
    jp_sys = "jp_systematics" in g["spin_parity_flags"] or unobserved
    w(f"| Jπ | {g['spin_parity'] or '—'} | " + ("NUBASE2020 estimate from systematics" if jp_sys and g["spin_parity"]
                                               else "evaluated, NUBASE2020") + " |")
    if L0.get("jp") and L0["jp"] != g["spin_parity"]:
        w(f"| Jπ | {L0['jp']} | evaluated, ENSDF ({L0['ensdf_cutoff']}) |")
    w(f"| Isospin T | {L0.get('isospin') or '—'} | evaluated, ENSDF |")
    w(f"| Mass excess | {pm(g['mass_excess_keV'], g['mass_excess_unc_keV'], 'keV')} | {mass_tag((Z, N))} |")
    w(f"| Atomic mass | {pm(g['atomic_mass_micro_u'], g['atomic_mass_unc_micro_u'], 'µu')} | {mass_tag((Z, N))} |")
    w(f"| B/A | {pm(g['binding_energy_per_nucleon_keV'], g['binding_energy_per_nucleon_unc_keV'], 'keV')} | {mass_tag((Z, N))} |")
    w(f"| μ | {pm(L0.get('magnetic_moment_mu_N'), L0.get('magnetic_moment_unc'), 'μN')} | evaluated, ENSDF via LiveChart (N.J. Stone tables) |")
    w(f"| Q (spectroscopic) | {pm(L0.get('quadrupole_moment_b'), L0.get('quadrupole_moment_unc'), 'b')} | evaluated, ENSDF via LiveChart (N.J. Stone tables) |")
    w(f"| Charge radius | {pm(g['charge_radius_fm'], g['charge_radius_unc_fm'], 'fm') if g['charge_radius_fm'] else '— (not measured)'} | Angeli & Marinova 2013 |")
    w(f"| Natural abundance | {pm(g['natural_abundance_pct'], g['natural_abundance_unc_pct'], '%') if g['natural_abundance_pct'] else '— (not in nature)' if not stable else '—'} | NUBASE2020 |")
    w(f"| Discovery | {g['discovery_year'] or '—'} | NUBASE2020 |")
    w("")

    # 3 thresholds
    w("## 3. Thresholds and Q values")
    w("")
    w("| Channel | Energy (keV) | Tag, source |")
    w("|---|---|---|")
    for lab, v, u, key, other in thr:
        src = mass_tag((Z, N), other) + (" (−Q_α)" if key == "q_alpha" else "")
        w(f"| {lab} | {v:.4f} ± {u} | {src} |")
    for key, lab, other in (("q_ec", "Q_EC (→ " + nm(Z - 1, N + 1) + ")", (Z - 1, N + 1)),
                            ("q_beta_minus", "Q_β⁻ (→ " + nm(Z + 1, N - 1) + ")", (Z + 1, N - 1))):
        if g[f"{key}_keV"] and float(g[f"{key}_keV"]) > 0:
            w(f"| {lab} | {g[f'{key}_keV']} ± {g[f'{key}_unc_keV']} | {mass_tag((Z, N), other)} |")
    w("")
    if not lowest:
        w("No n, p or α separation energy is on file.")
    elif lowest[1] <= 0:
        w(f"Lowest particle threshold: **{low_name} = {lowest[1]:.1f} keV**, which is not positive: the ground state "
          "itself is energetically open to particle emission.")
    else:
        two = [t for t in thr if t[3] in ("s_2n", "s_2p") and t[1] < lowest[1]]
        w(f"Lowest particle threshold: **{low_name} = {lowest[1]:.1f} keV**. " + (
            "§6 splits the level scheme there, but " + ", ".join(f"{t[0]} = {t[1]:.1f} keV" for t in two)
            + " lies lower, so two-nucleon emission opens first and levels below the split are not all γ-only."
            if two else "Levels below it can decay only by γ (or weak decay)."))
    w("")

    # 4 parents, daughters, decay modes
    w("## 4. Decay: parents, modes, daughters")
    w("")
    w("### 4.1 Parents")
    w("")
    feeders = all_feeders.get((Z, N), [])
    if feeders:
        w("| Parent state | T½ (NUBASE2020) | Mode | Branch (%) |")
        w("|---|---|---|---|")
        for k, r, m, v in feeders:
            w(f"| {nm(int(r['Z']), int(r['N']))} {link(k)} | {r['half_life_raw'] or '—'} | {MODE.get(m, (0, 0, m))[2]} | {v or '—'} |")
        if any("?" in f[3] for f in feeders):
            w("")
            w("`?` marks a mode NUBASE2020 lists as energetically possible but not observed.")
        w("")
        w("The isobaric neighbours:")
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
        goes = ", ".join(f"{MODE.get(m, (0, 0, m))[2]} → " + (" + ".join(nm(*d) for d in daughters_of(z, n, m)) or "(no single daughter)")
                         for m, _ in ms) or ("stable" if r["half_life_raw"].startswith("stbl") else "—")
        feeds = "yes" if any((Z, N) in daughters_of(z, n, m) for m, _ in ms) else "no"
        w(f"| {nm(z, n)} | {link(k)} | {r['spin_parity'] or '—'} | {r['half_life_raw'] or '—'} | "
          f"{'; '.join(f'{m}={v}' if v else m for m, v in ms) or '—'} | {goes} | {feeds} |")
    w("")
    w("### 4.2 Half-life and branching per mode")
    w("")
    w("| Quantity | Value | Tag, source |")
    w("|---|---|---|")
    hl_sys = g["half_life_label"] == "conventional" or unobserved
    hl_tag = "NUBASE2020 estimate from systematics, **not a measurement**" if hl_sys else "evaluated, NUBASE2020"
    if stable:
        limit = g["half_life_raw"][4:].strip()
        w(f"| T½ | stable{f' (no decay seen; limit {limit})' if limit else ''} | {hl_tag} |")
    elif not g["half_life_raw"] and g["half_life_limit"]:
        w(f"| T½ | limit {g['half_life_limit']} s | {hl_tag} |")
    else:
        w(f"| T½ | {g['half_life_raw'] or '—'} = {pm(g['half_life_s'], g['half_life_unc_s'], 's')} | {hl_tag} |")
    ensdf_tag = f"evaluated, ENSDF ({L0.get('ensdf_cutoff')}, {L0.get('ensdf_authors', '').replace('  ', ' ')})"
    if L0.get("half_life_raw"):
        shown = ("stable" if L0["half_life_raw"].upper() == "STABLE" else
                 ensdf_hl(L0["half_life_raw"]) + (f" = {pm(L0['half_life_s'], L0['half_life_unc_s'], 's')}" if L0["half_life_s"] else ""))
        quantity = "Γ (width)" if re.search(r"\d\S* [kM]?eV\b", L0["half_life_raw"]) else "T½"
        w(f"| {quantity} | {shown} | {ensdf_tag} |")
    w(f"| Modes | {'; '.join(f'{m}={v}' if v else m for m, v in modes) or '—'} | evaluated, NUBASE2020 |")
    if L0.get("decay_modes"):
        lost = " (**the API dropped a limit operator** on at least one branch; do not use as values)" if "livechart_operator_lost" in L0["decay_flags"] else ""
        w(f"| Modes | {L0['decay_modes']} | evaluated, ENSDF{lost} |")
    bp = (rads.get("bp") or []) + (rads.get("bm") or [])
    few = len(bp) <= 2
    hl_s = num(L0.get("half_life_s")) or None
    hl_u = num(L0.get("half_life_unc_s")) or 0.0
    for r in bp if few else []:
        for key, uk, lab in (("intensity_beta", "unc_ib", "β⁺" if "energy_ec" in r else "β⁻"), ("intensity_ec", "unc_ie", "ε")):
            if r.get(key):
                w(f"| Branch {lab} → {nm(int(r['d_z']), int(r['d_n']))} level {r['daughter_level_energy']} keV | "
                  f"{pm(r[key], r[uk])} % | evaluated, ENSDF via LiveChart decay_rads |")
                b, bu = (num(r[key]) or 0) / 100, (num(r[uk]) or 0) / 100
                if hl_s and b > 0:
                    t = hl_s / b
                    tu = t * math.hypot(hl_u / hl_s, bu / b)
                    if tu > 0:
                        d = 1 - math.floor(math.log10(tu))  # two significant digits of the uncertainty
                        val = f"{round(t, d):.{max(d, 0)}f} ± {round(tu, d):.{max(d, 0)}f} s" if t < 1e7 else f"{t:.4g} ± {tu:.2g} s"
                    else:
                        val = f"{t:.4g} s"
                    w(f"| Partial T½({lab}) | {val} | computed (ours: arithmetic), ENSDF T½ / branch |")
        if r.get("log_ft"):
            kind = "allowed" if r["transition_type"] == "A" else r["transition_type"] or "type not given"
            w(f"| log ft (→ level {r['daughter_level_energy']} keV) | {pm(r['log_ft'], r['unc_lf'])} ({kind}) | evaluated, ENSDF via LiveChart decay_rads |")
    w("")
    if not few:
        w(f"Weak-decay branches of the ground state, {len(bp)} daughter levels (evaluated, ENSDF via LiveChart decay_rads; "
          "intensities in % per parent decay):")
        w("")
        w("| Daughter, level (keV) | Mode | I_β (%) | I_ε (%) | log ft | Type |")
        w("|---|---|---|---|---|---|")
        for r in bp:
            w(f"| {nm(int(r['d_z']), int(r['d_n']))} {r['daughter_level_energy'] or '?'} | {'ε/β⁺' if 'energy_ec' in r else 'β⁻'} | "
              f"{pm(r['intensity_beta'], r['unc_ib'])} | {pm(r.get('intensity_ec'), r.get('unc_ie'))} | "
              f"{pm(r['log_ft'], r['unc_lf'])} | {r['transition_type'] or '—'} |")
        w("")
    w("### 4.3 Daughters")
    w("")
    dau = {}
    for m, v in modes:
        for d in daughters_of(Z, N, m):
            if f"nuc-{d[0]}-{d[1]}" in nuc:
                dau.setdefault(d, []).append(MODE.get(m, (0, 0, m))[2] + (f" {v}" if v else ""))
    sib = tuple(note["sibling"]) if note.get("sibling") else next(iter(dau), None)
    if note.get("sibling") and sib not in dau:
        dau = {sib: [], **dau}
    first_excited = lambda d: next((r for r in all_levels.get(f"nuc-{d[0]}-{d[1]}", []) if r["level_idx"] == "1" and r["energy_keV"]), None)
    if dau:
        w(f"| Daughter | Card | Jπ | T½ | First excited level | Tag, source |")
        w("|---|---|---|---|---|---|")
        for d, ms in dau.items():
            ds = nuc[f"nuc-{d[0]}-{d[1]}"]
            ex = first_excited(d)
            label = nm(*d) + (f" ({', '.join(ms)} %)" if len(dau) > 1 else "")
            w(f"| {label} | {link(f'nuc-{d[0]}-{d[1]}')} | {ds['spin_parity'] or '—'} | {ds['half_life_raw'] or '—'} | "
              f"{pm(ex['energy_keV'], ex['energy_unc_keV'], 'keV') + ' ' + ex['jp'] if ex else '—'} | evaluated, NUBASE2020; ENSDF |")
    else:
        w("Stable: no daughter." if stable else "No single daughter follows from the NUBASE2020 modes on file.")
    if any(MODE.get(m, (0,))[0] is None for m, _ in modes):
        w("")
        w("Spontaneous fission has no single daughter and is not tabulated.")
    w("")
    if len(dau) == 1 and sib == (Z - 1, N + 1) and (ex := first_excited(sib)) and num(g["q_ec_keV"]) and float(g["q_ec_keV"]) > 0:
        if float(ex["energy_keV"]) > float(g["q_ec_keV"]):
            w(f"Q_EC = {g['q_ec_keV']} keV is below the daughter's first excited level ({ex['energy_keV']} keV), "
              f"so the weak decay can feed only the {nm(*sib)} ground state.")
            w("")

    # 5 radiation
    w("## 5. Emitted radiation")
    w("")
    empty = [t for t, v in rads.items() if v is None]
    if stable:
        w("— (stable: no decay radiation)")
    elif not rads:
        w("— (decay_rads not fetched for this nuclide)")
    elif len(empty) == len(rads):
        w(f"ENSDF decay_rads lists **no radiation of the ground-state decay** (types asked: {', '.join(RAD[t] for t in rads)}). "
          f"Request: `{URL}&nuclides={A}{el.lower()}&rad_types=<type>`; responses in the "
          "[manifest](../cards/data/decay_rads_manifest.csv).")
    else:
        r0 = next(r[0] for r in rads.values() if r)
        if note.get("rads_from_reference"):
            files = "Files: " + ", ".join(f"[`{t}`](../cards/data/reference/iaea-decay_rads-{A}{el.lower()}-{t}.csv)" for t in rads) + "."
        else:
            files = (f"Types fetched: {', '.join(f'`{t}`' for t in rads)}; URL, fetch time and sha256 per file in the "
                     "[manifest](../cards/data/decay_rads_manifest.csv).")
        w(f"Source: IAEA LiveChart `decay_rads` (ENSDF decay data set, cut-off {r0.get('ensdf_publication_cut-off', '?')}, "
          f"{r0.get('ensdf_authors', '?').replace('  ', ' ')}), extraction date {r0.get('Extraction_date', '?')}. {files}")
        w("")
        w("| Radiation | Energy (keV) | Intensity (% per decay) | Tag, source |")
        w("|---|---|---|---|")
        for r in bp if few else []:
            pos = "energy_ec" in r
            if r["mean_energy"] or r["intensity_beta"]:
                w(f"| {'β⁺' if pos else 'β⁻'} (mean) | {pm(r['mean_energy'], r['unc_me'])} | {pm(r['intensity_beta'], r['unc_ib'])} | evaluated, ENSDF decay_rads |")
            lev = num(r["daughter_level_energy"] or 0)
            if pos and num(r["intensity_beta"]) and g["q_ec_keV"] and lev is not None:
                ep = float(g["q_ec_keV"]) - lev - 2 * ME_C2
                if ep > 0:
                    w(f"| β⁺ (endpoint) | {ep:.2f} ± {g['q_ec_unc_keV']} | — | computed (ours: arithmetic), Q_EC(AME2020) − E_level − 2mₑc² |")
            if not pos and r.get("max_energy"):
                w(f"| β⁻ (endpoint) | {pm(r['max_energy'], r.get('unc_max'))} | — | evaluated, ENSDF decay_rads |")
            nu = r.get("nu_mean_energy") or r.get("anti_nu_mean_energy")
            if nu:
                w(f"| {'ν' if pos else 'ν̄'} (mean, β branch) | {pm(nu, r['unc_ame'])} | {pm(r['intensity_beta'], r['unc_ib'])} | evaluated, ENSDF decay_rads |")
            if pos and r.get("intensity_ec"):
                w(f"| ν (ε branch, monoenergetic) | {pm(r['energy_ec'], r['unc_eec'])} | {pm(r['intensity_ec'], r['unc_ie'])} | evaluated, ENSDF decay_rads |")
        if not few:
            for r in bp:
                pos = "energy_ec" in r
                if num(r["intensity_beta"]):
                    end = f", endpoint {r['max_energy']}" if r.get("max_energy") else ""
                    w(f"| {'β⁺' if pos else 'β⁻'} (mean{end}), to level {r['daughter_level_energy'] or '?'} | "
                      f"{pm(r['mean_energy'], r['unc_me'])} | {pm(r['intensity_beta'], r['unc_ib'])} | evaluated, ENSDF decay_rads |")
        xlines = {r["energy"] for r in rads.get("x") or []}
        for r in rads.get("g") or []:
            what = "γ (no levels given; same energy as an X line)" if not r["start_level_energy"] and r["energy"] in xlines else "γ± (annihilation)" if r["energy"] == "511" and not r["start_level_energy"] else f"γ {r['start_level_energy'] or '?'} → {r['end_level_energy'] or '?'}"
            w(f"| {what} | {pm(r['energy'], r['unc_en'])} | {pm(r['intensity'], r['unc_i'])} | evaluated, ENSDF decay_rads |")
        for r in rads.get("a") or []:
            to = f" → {nm(int(r['d_z']), int(r['d_n']))} {r['daughter_level_energy']}" if r.get("daughter_level_energy") else ""
            w(f"| α{to} | {pm(r.get('energy'), r.get('unc_en'))} | {pm(r.get('intensity'), r.get('unc_i'))} | evaluated, ENSDF decay_rads |")
        for t, lab in (("e", "e⁻"), ("x", "X")):
            rows = rads.get(t) or []
            for r in sorted(rows, key=lambda r: -(num(r["intensity"]) or 0))[:10]:
                w(f"| {lab} ({r['type']} {r['shell']}) | {pm(r['energy'], r['unc_en'])} | {pm(r['intensity'], r['unc_i'])} | evaluated, ENSDF decay_rads |")
        if empty:
            w(f"| {', '.join(RAD[t] for t in empty)} | — | none listed (API code 0) | ENSDF decay_rads |")
        cut = [f"{RAD[t]}: {len(rads[t])}" for t in ("e", "x") if len(rads.get(t) or []) > 10]
        if cut:
            w("")
            w(f"Electron and X-ray rows show the 10 most intense lines of each type; lines on file: {'; '.join(cut)}.")
    if dropped:
        w("")
        w(f"{dropped} rows of the response belong to an isomer parent (`p_energy` ≠ 0) and are left out.")
    if unplaced:
        w("")
        w(f"{unplaced} rows belong to a parent state at an unknown energy offset (X). ENSDF does not say whether it is the "
          "ground state, so they are left out.")
    w("")

    # 6 levels
    w("## 6. Level scheme (ENSDF adopted levels)")
    w("")
    if L0:
        w(f"ENSDF evaluation cut-off {L0['ensdf_cutoff']} ({L0['ensdf_authors'].replace('  ', ' ')}), via IAEA LiveChart, "
          f"extracted {L0['extraction_date']}. {len(levels)} levels including the ground state; {len(gammas)} γ transitions.")
    w("")
    E = lambda r: float(r["energy_keV"])
    placed = [r for r in levels if r["energy_keV"]]
    offset = [r for r in levels if not r["energy_keV"]]
    split = lowest[1] if lowest else math.inf
    below = [r for r in placed if E(r) < split]
    above = [r for r in placed if E(r) >= split]
    if not levels:
        w("— (no ENSDF adopted levels on file)")
        w("")
    w(f"### 6.1 Levels below {low_name} = {lowest[1]:.1f} keV" + ("" if any(t[3] in ("s_2n", "s_2p") and t[1] < lowest[1] for t in thr) or lowest[1] <= 0 else " (γ-decaying)") if lowest else "### 6.1 Levels (no particle threshold on file)")
    w("")
    w("| # | E (keV) | Jπ | T½ | Theory E (keV) | Theory Jπ |")
    w("|---|---|---|---|---|---|")
    for r in below:
        w(f"| {r['level_idx']} | {pm(r['energy_keV'], r['energy_unc_keV'])} | {r['jp'] or '—'} | {ensdf_hl(r['half_life_raw'])} | "
          f"{cells(th.levels.get(r['level_idx'], {"e": [], "jp": []})['e'], '§6 levels')} | {cells(th.levels.get(r['level_idx'], {"e": [], "jp": []})['jp'], '§6 levels')} |")
    w("")
    w("### 6.2 γ transitions")
    w("")
    w("Iγ is relative within each initial level (ENSDF). B values in Weisskopf units.")
    w("")
    w("| Initial E (keV), Jπ | Eγ (keV) | Iγ (rel.) | Final E (keV), Jπ | Mult. | B (W.u.) | Theory B |")
    w("|---|---|---|---|---|---|---|")
    for r in sorted(gammas, key=lambda r: (int(r["start_level_idx"]), int(r["gamma_idx"]))):
        if r["end_card_id"]:
            fin = f"{r['end_level_energy_keV'] or '(offset)'} {r['end_level_jp']}"
        else:
            fin = "? (API gives no final level)"
            if r["start_level_energy_keV"] and r["energy_keV"] and placed:
                e_f = float(r["start_level_energy_keV"]) - float(r["energy_keV"])
                c = min(placed, key=lambda l: abs(E(l) - e_f))
                if abs(E(c) - e_f) <= 15:
                    fin = f"≈ {c['energy_keV']} {c['jp']} (by energy, ours; API gives no final level)"
        bw = "; ".join(f"{k[2:-3].upper()} {r[k]}" for k in ("b_e1_wu", "b_m1_wu", "b_e2_wu", "b_m2_wu") if r[k])
        w(f"| {r['start_level_energy_keV'] or '(offset)'} {r['start_level_jp']} | {pm(r['energy_keV'], r['energy_unc_keV'])} | "
          f"{pm(r['relative_intensity'], r['relative_intensity_unc'])} | {fin} | {r['multipolarity'] or '—'} | {bw or '—'} | "
          f"{cells(th.gammas.get((r['start_level_idx'], r['end_level_idx']), []), '§6 γ')} |")
    w("")
    w(f"### 6.3 Levels at or above {low_name} (particle-unbound)" if lowest else "### 6.3 Particle-unbound levels")
    w("")
    both = lambda r: th.levels.get(r['level_idx'], {"e": [], "jp": []})
    w("| # | E (keV) | Jπ | T | T½ or Γ | Decay (ENSDF) | Theory E, Jπ, Γ |")
    w("|---|---|---|---|---|---|---|")
    for r in above:
        w(f"| {r['level_idx']} | {pm(r['energy_keV'], r['energy_unc_keV'])} | {r['jp'] or '—'} | {r['isospin'] or '—'} | "
          f"{ensdf_hl(r['half_life_raw'])} | {lvl_modes(r['decay_modes'])} | "
          f"{cells(both(r)['e'] + both(r)['jp'], '§6 levels')} |")
    w("")
    if offset:
        w("### 6.4 Levels on an unknown energy offset")
        w("")
        w("ENSDF gives these as X + E with X not measured, so they are not placed against the thresholds.")
        w("")
        w("| # | X + E (keV) | Jπ | T½ | Theory E, Jπ |")
        w("|---|---|---|---|---|")
        for r in offset:
            w(f"| {r['level_idx']} | {r['energy_shift'] or '?'} + {r['energy_offset_keV'] or '?'} | {r['jp'] or '—'} | {ensdf_hl(r['half_life_raw'])} | {cells(both(r)['e'] + both(r)['jp'], '§6 levels')} |")
        w("")

    # 7 intermediate states
    w("## 7. Intermediate states the standard tables omit")
    w("")
    w("**THEORY SLOT, empty.** States the theory predicts (e.g. cluster or hinge configurations) that ENSDF does "
      "not list, each with E, Jπ, structure, decay channel and the nearest ENSDF level, if any.")
    w("")
    gaps = [r for r in levels[1:] if r["energy_keV"] and (not r["energy_unc_keV"] or not r["jp"] or "tentative" in r["jp_flags"]
            or "parity_only" in r["jp_flags"])]
    w(f"Measured side: ENSDF levels whose record is incomplete ({len(gaps)} of {max(len(placed) - 1, 0)} excited levels), "
      "where a theory assignment would be informative:")
    w("")
    MISS = ("energy uncertainty", "Jπ", "firm Jπ (tentative)", "J (parity only)", "decay data")
    missing = lambda r: [m for m, c in zip(MISS, (not r["energy_unc_keV"], not r["jp"], "tentative" in r["jp_flags"],
                                                  "parity_only" in r["jp_flags"], not r["decay_modes"] and not r["half_life_raw"])) if c]
    if len(gaps) <= 60:
        w("| # | E (keV) | Missing |")
        w("|---|---|---|")
        for r in gaps:
            w(f"| {r['level_idx']} | {pm(r['energy_keV'], r['energy_unc_keV'])} | {', '.join(missing(r))} |")
    else:
        w("Too many to list again; counts by missing item (the levels are in §6):")
        w("")
        w("| Missing | Levels |")
        w("|---|---|")
        for m in MISS:
            w(f"| {m} | {sum(m in missing(r) for r in gaps)} |")
    w("")

    # 8 comparison
    w("## 8. Measured vs theory vs conventional")
    w("")
    w("Δ = model − measured in the row's unit unless marked (×ratio, dex, %); the conventional Δ follows its value. "
      "Each filled cell ends with its tag and source key (§8.2). Energies of levels are in keV. "
      f"`{tw.WHELD}`: this card (or an endpoint of the contrast) is in the gap-loop lockbox, so no residual is shown. "
      "`†`: a numerical gate failed.")
    w("")
    w("| Quantity | Measured (evaluated, unless noted) | Theory | Δ theory | Conventional comparator (Δ) |")
    w("|---|---|---|---|---|")
    meas = lambda v: "— (not measured; systematics estimate in §2)" if est((Z, N)) else v
    base = []  # (row key, label, measured, blank comparator cell)
    row = lambda key, label, measured, blank="—": base.append((key, label, measured, blank))
    row("me", "Mass excess (keV)", meas(pm(g['mass_excess_keV'], g['mass_excess_unc_keV'])), "§8.1")
    row("ba", "B/A (keV)", meas(pm(g['binding_energy_per_nucleon_keV'], g['binding_energy_per_nucleon_unc_keV'])))
    row("jp", "Jπ (g.s.)", '— (not measured)' if jp_sys else g['spin_parity'] or '—', "not yet cited")
    nubase_t = ("stable" if stable else "— (not measured)" if hl_sys or not g["half_life_s"]
                else f"{pm(g['half_life_s'], g['half_life_unc_s'])} (NUBASE2020)")
    ensdf_t = f"; {pm(L0['half_life_s'], L0['half_life_unc_s'])} (ENSDF)" if L0.get("half_life_s") else ""
    row("t12", "T½ (s)", nubase_t + ensdf_t, "not yet cited")
    for r in bp if few else []:
        if r.get("log_ft"):
            row("logft", "log ft", pm(r['log_ft'], r['unc_lf']), "not yet cited")
        if r.get("intensity_ec"):
            row("ec", "ε / (ε+β⁺) (%)", pm(r['intensity_ec'], r['unc_ie']), "not yet cited")
    if not few:
        row("branches", "β/ε branches and log ft", "§4.2", "not yet cited")
    for k, key, lab in (("s_p", "sp", "S_p (keV)"), ("q_alpha", "sa", "S_α (keV)"), ("s_n", "sn", "S_n (keV)")):
        v = [t for t in thr if t[3] == k]
        if v:
            row(key, lab, "— (not measured; estimate in §3)" if est((Z, N), v[0][4]) else f"{v[0][1]:.4f} ± {v[0][2]}")
    row("mu", "μ (μN)", pm(L0.get('magnetic_moment_mu_N'), L0.get('magnetic_moment_unc')), "not yet cited")
    row("q", "Q (b)", pm(L0.get('quadrupole_moment_b'), L0.get('quadrupole_moment_unc')), "not yet cited")
    row("rch", "r_ch (fm)", pm(g['charge_radius_fm'], g['charge_radius_unc_fm']) if g['charge_radius_fm'] else '— (not measured)')
    excited = [r for r in below if r["level_idx"] != "0"]
    for r in excited[:12]:
        row(f"E:{r['level_idx']}", f"E({r['jp'] or '?'}) (keV)", pm(r['energy_keV'], r['energy_unc_keV']), "not yet cited")
    standard = len(base)
    # rows that exist only because something was computed for them
    shown = {b[0] for b in base}
    by_idx = {r["level_idx"]: r for r in levels}
    for key, extra in th.rows.items():
        if key in shown:
            continue
        if key.startswith("E:"):
            r = by_idx[key[2:]]
            row(key, f"E({r['jp'] or '?'}), level {key[2:]} (keV)", pm(r['energy_keV'], r['energy_unc_keV']))
        else:
            row(key, extra["label"], extra["measured"] or "—")
    seen = set()
    for n, (key, lab, measured, blank) in enumerate(base):
        slot = "slot" if n < standard else "—"  # only the paper's own rows wait for a theory value
        extra = th.rows.get(key, {"th": [], "cv": []}) if key not in seen else {"th": [], "cv": []}
        seen.add(key)
        for i in range(max(1, len(extra["th"]), len(extra["cv"]))):
            t = d = slot if not extra["th"] else "″"
            c = blank if not extra["cv"] else "″"
            if i < len(extra["th"]):
                v, d, s = extra["th"][i]
                t = f"{v} · {ref(s, '§8 theory')}"
            if i < len(extra["cv"]):
                v, dc, s = extra["cv"][i]
                bare = dc.startswith(("×", "agrees", "differs", "**", tw.WHELD, "absent"))
                dc = "" if dc == "—" else f" ({dc})" if bare else f" (Δ {dc})"
                c = f"{v}{dc} · {ref(s, '§8 conventional')}"
            w(f"| {lab if not i else '″'} | {measured if not i else '″'} | {t} | {d} | {c} |")
    if len(excited) > 12:
        w(f"| E of {len(excited) - 12} further levels (keV) | §6.1 | slot | slot | not yet cited |")
    w("")
    w("### 8.1 Conventional mass-model comparators")
    w("")
    mods = all_mods.get(cid, [])
    if mods:
        w("Tag: conventional. Source and caveats: [models README](../cards/data/models/README.md). "
          + ("These rows carry `odd_entry_provenance_unverified`: odd-A entries whose source paper could not be identified. "
             if any("odd_entry_provenance_unverified" in r["flags"] for r in mods) else "")
          + ("The AME2020 value here is itself a systematics estimate, so the differences are not model errors." if est((Z, N)) else ""))
        w("")
        w("| Model | Mass excess (keV) | Model − AME2020 (keV) |")
        w("|---|---|---|")
        for r in mods:
            d = tw.WHELD if cid in tw.sealed() else f"{float(r['value']) - float(g['mass_excess_keV']):+.1f}"
            w(f"| {r['model']} | {r['value']} | {d} |")
            fill["§8.1 mass models", "conventional", "mass-model"] = fill.get(("§8.1 mass models", "conventional", "mass-model"), 0) + 1
    else:
        w("— (no conventional mass-model value on file for this nuclide)")
    w("")
    w("A cited shell-model comparator for levels, T½, log ft and moments is not yet on file"
      + (" (candidate: S. Cohen and D. Kurath, Nucl. Phys. 73 (1965) 1)." if 6 <= A <= 16 else "."))
    w("")

    w("### 8.2 Sources of the filled cells")
    w("")
    if used:
        w("| Key | Tag | Calculation or model | Pin | Results file | Verdict |")
        w("|---|---|---|---|---|---|")
        for i, s in enumerate(used, 1):
            w(f"| S{i} | " + " | ".join(tw.SRC[s]) + " |")
    else:
        w("— (nothing computed or conventional is wired into this paper)")
    w("")

    # 9 what the run must supply
    w("## 9. What the theory run must supply")
    w("")
    w("Each number with its provenance: upstream commit, script and function, grid/box convergence, and whether any "
      f"parameter was fitted to A = {A} data (then the tag is computed-then-tuned).")
    w("")
    w("| # | Quantity | Fills |")
    w("|---|---|---|")
    weak = any(m.startswith(("B", "EC", "e+", "2B")) for m, _ in modes)
    nbelow = sum(r["level_idx"] != "0" for r in below)
    items = [
        (f"Ground-state energy of {name}" + (f" and of {nm(*sib)}" if sib and dau else "") + " (absolute, MeV)",
         "§8 mass excess, B/A" + ("; Q_EC" if num(g["q_ec_keV"]) and float(g["q_ec_keV"]) > 0 else "; Q values" if dau else "")),
        ("Ground-state Jπ", "§8"),
        (f"E and Jπ of every state below {low_name or 'threshold'} ({nbelow} measured excited levels)", "§6.1, §8"),
        ("E, Jπ, total width and α/p/n/γ partial widths of states above threshold", "§6.3"),
        ("Block positions and orientations of the ground state (and of excited configurations)", "§1 picture"),
        (("Weak-decay matrix element (B(GT) or log ft), T½, and the ε/β⁺ split if the theory predicts it" if weak else
          "Stability against every decay channel" if stable else "T½ and partial widths of the ground-state decay modes"), "§4.2, §8"),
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
    ua, ub = num(g["half_life_unc_s"]), num(L0.get("half_life_unc_s"))
    ta, tb = num(g["half_life_s"]), num(L0.get("half_life_s"))
    if ta and tb and (ua or ub) and not (hl_sys or g["half_life_op"] or stable):
        z = abs(ta - tb) / math.hypot(ua or 0, ub or 0)
        if z > 1:
            year = re.search(r"\d{4}", L0["ensdf_cutoff"] or "")
            later = ("NUBASE2020 is the later evaluation." if year and int(year.group()) <= 2020
                     else "The ENSDF cut-off is later than NUBASE2020.")
            notes.append(f"**Half-life: two evaluations disagree by {z:.1f}σ.** NUBASE2020 {g['half_life_raw']} vs ENSDF "
                         f"{ensdf_hl(L0['half_life_raw'])} (ENSDF cut-off {L0['ensdf_cutoff']}). {later}")
            flags.append(("half_life_gt3sigma" if z > 3 else "half_life_1to3sigma",
                          f"{z:.1f} sigma; NUBASE2020 {g['half_life_raw']}; ENSDF {L0['half_life_raw']} ({L0['ensdf_cutoff']})"))
    el_stable = L0.get("half_life_raw", "").upper() == "STABLE"
    if L0.get("half_life_raw") and stable != el_stable:
        notes.append(f"**Stability differs between evaluations.** NUBASE2020: {g['half_life_raw'] or 'no value'}; ENSDF: {L0['half_life_raw']}.")
        flags.append(("stability_differs", f"NUBASE2020 {g['half_life_raw'] or 'none'}; ENSDF {L0['half_life_raw']}"))
    bare = lambda j: re.sub(r"[()\[\]#* ]", "", j or "")
    if L0.get("jp") and g["spin_parity"] and not jp_sys and bare(L0["jp"]) != bare(g["spin_parity"]):
        notes.append(f"**Ground-state Jπ differs.** NUBASE2020 {g['spin_parity']}, ENSDF {L0['jp']} (cut-off {L0['ensdf_cutoff']}).")
        flags.append(("jp_differs", f"NUBASE2020 {g['spin_parity']}; ENSDF {L0['jp']} ({L0['ensdf_cutoff']})"))
    if bare(L0.get("jp")) == "0+" and (L0.get("magnetic_moment_mu_N") or L0.get("quadrupole_moment_b")):
        notes.append("**A moment is listed for a spin-0 ground state**, where it must vanish; treat it as misassigned.")
        flags.append(("moment_on_spin0", L0["jp"]))
    if "livechart_operator_lost" in L0.get("decay_flags", ""):
        flags.append(("api_branch_operator_lost", L0["decay_modes"]))
    nb = nubase_modes(g["decay_modes_raw"])
    for r in bp if few else []:
        if r.get("intensity_ec") and r.get("intensity_beta") and nb and nb[0][0] == "B+":
            notes.append(f"**Branching notation.** NUBASE2020 writes `{g['decay_modes_raw']}` (its B+ includes ε); ENSDF splits "
                         f"β⁺ {r['intensity_beta']} % / ε {r['intensity_ec']} %.")
        eec, q = num(r.get("energy_ec")), num(r.get("q"))
        if eec and q and eec > q and num(r.get("daughter_level_energy")) == 0:
            ok = eec - q <= math.hypot(num(r.get("unc_eec")) or 0, num(r.get("unc_q")) or 0)
            ok = ok or eec - q <= (num(r.get("unc_eec")) or 0)
            notes.append(f"**ε neutrino energy above Q.** decay_rads gives E(ν, ε) = {pm(r['energy_ec'], r['unc_eec'])} keV, "
                         f"above Q = {r['q']} keV; " + ("consistent within its uncertainty." if ok else "outside its stated uncertainty."))
    if dropped:
        flags.append(("isomer_rows_dropped", str(dropped)))
    if unplaced:
        flags.append(("radiation_parent_at_unknown_offset", str(unplaced)))
    xlines = {r["energy"] for r in rads.get("x") or []}
    dup = sum(not r["start_level_energy"] and r["energy"] in xlines for r in rads.get("g") or [])
    if dup:
        notes.append(f"**{dup} rows of the γ response carry no levels and repeat X-line energies** (§5). Do not count them twice.")
        flags.append(("xray_lines_in_gamma_response", str(dup)))
    parent_t = next((num(r.get("half_life_sec")) for v in rads.values() if v for r in v), None)
    if parent_t and ta and not (hl_sys or stable) and not 2 / 3 < parent_t / ta < 1.5:
        notes.append(f"**The radiation parent's half-life ({parent_t:.4g} s) is not NUBASE2020's ground-state value ({ta:.4g} s).** "
                     "The two sources may disagree on which state is the ground state; check before using §4.2 and §5.")
        flags.append(("radiation_parent_halflife_mismatch", f"decay_rads {parent_t:.4g} s; NUBASE2020 {ta:.4g} s"))
    if rads and not stable and len(empty) == len(rads) and not unobserved:
        flags.append(("no_ground_state_radiation", g["decay_modes_raw"]))
    if unobserved and any(rads.values()):
        notes.append("**decay_rads has rows although NUBASE2020 lists the nuclide as never observed.**")
        flags.append(("radiation_for_unobserved", ""))
    nolink = [r for r in gammas if not r["end_card_id"]]
    if nolink:
        notes.append(f"**{len(nolink)} γ rows have no final level in the API** (flag `end_level_unknown`). §6.2 shows the "
                     "level that matches by energy within 15 keV; that match is ours, not ENSDF's.")
        flags.append(("gamma_no_final_level", str(len(nolink))))
    nounc = [r for r in below if r["level_idx"] != "0" and not r["energy_unc_keV"]] if lowest else []
    if len(nounc) > 3:
        notes.append(f"**{len(nounc)} levels below the lowest particle threshold have no energy uncertainty** (§6.1, §7).")
    for r in nounc if len(nounc) <= 3 else []:
        ng = sum(1 for x in gammas if x["start_card_id"] == r["card_id"])
        what = "energy uncertainty" + ("" if r["half_life_raw"] else ", no lifetime")
        notes.append(f"**Level {r['energy_keV']} keV {r['jp']}** has no {what} and {ng} γ rows, "
                     "though it lies below the lowest particle threshold.")
    if not g["charge_radius_fm"]:
        notes.append("**No measured charge radius.**")
    if est((Z, N)):
        notes.append("**The AME2020 mass is a systematics estimate**, not a measurement.")
    if not levels:
        notes.append("**No ENSDF adopted levels on file.**")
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
    if rads and not stable:
        w("- ENSDF decay radiation via IAEA LiveChart `decay_rads`: `https://nds.iaea.org/relnsd/v1/data?fields=decay_rads"
          f"&nuclides={A}{el.lower()}&rad_types=<type>`.")
    w(f"- Conventional mass models: [models README](../cards/data/models/README.md).")
    return re.sub(r"\]\((?=[+-]\))", "]\\\\(", "\n".join(o)) + "\n"


def paper_stats(Z, N):
    cid = f"nuc-{Z}-{N}"
    nuc, levels, gammas, *_ = data()
    note = data()[5].get(cid, {})
    rads = load_rads(Z, N, nuc[cid]["element"], note.get("rads_from_reference"))[0]
    return len(levels.get(cid, [])), len(gammas.get(cid, [])), [t for t, v in rads.items() if v], rads


def write_all():
    out = NUC / "papers"
    nuc, levels, gammas, mods, _, notes_by, *_ = data()
    order = sorted(nuc.values(), key=lambda r: (int(r["Z"]), int(r["N"])))
    conflicts, cover, rows, total = [], {}, [], 0

    fills, papers_with = {}, {}

    def count(k, yes=True):
        cover[k] = cover.get(k, 0) + bool(yes)

    for g in order:
        Z, N, cid = int(g["Z"]), int(g["N"]), g["card_id"]
        flags = []
        fill = {}
        text = main(Z, N, flags, fill)
        for k, v in fill.items():
            fills[k] = fills.get(k, 0) + v
        for tag in {k[1] for k in fill}:
            papers_with[tag] = papers_with.get(tag, 0) + 1
        (out / f"{cid}.md").write_text(text, encoding="utf-8")
        if notes_by.get(cid, {}).get("alias"):
            (out / notes_by[cid]["alias"]).write_text(text, encoding="utf-8")
        total += len(text.encode())
        conflicts += [(cid, k, d) for k, d in flags]
        nl, ng, with_rows, rads = paper_stats(Z, N)
        stable = g["half_life_raw"].startswith("stbl")
        count("papers (every NUBASE2020 ground state)")
        count("observed", g["existence"] == "observed")
        count("never observed (all values are estimates)", g["existence"] != "observed")
        count("stable (NUBASE2020)", stable)
        count("AME2020 mass measured", g["mass_excess_label"] == "measured")
        count("AME2020 mass estimated from systematics", g["mass_excess_label"] != "measured")
        count("measured half-life value or stable", stable or (g["half_life_label"] == "measured" and g["half_life_s"]))
        count("with ENSDF levels", nl)
        count("with excited levels", nl > 1)
        count("with ENSDF γ transitions", ng)
        count("with magnetic or quadrupole moment (ground state)", nl and (levels[cid][0]["magnetic_moment_mu_N"] or levels[cid][0]["quadrupole_moment_b"]))
        count("with measured charge radius", g["charge_radius_fm"])
        count("with a conventional mass-model value", cid in mods)
        count("radioactive, decay_rads requested", not stable and rads)
        count("radioactive, with ground-state radiation rows", with_rows)
        for t in TYPES:
            count(f"  decay_rads `{t}` ({RAD[t]}) with rows", t in with_rows)
        name = f"{sup(Z + N)}{g['element']}"
        hl = "stable" if stable else g["half_life_raw"] or (f"limit {g['half_life_limit']} s" if g["half_life_limit"] else "—")
        if g["half_life_label"] == "conventional" and not stable:
            hl += " (est.)"
        rows.append((Z, g["element"], f"| [{name}]({cid}.md) | {N} | {Z + N} | {g['spin_parity'] or '—'} | {hl} | {nl} | {ng} | "
                    f"{' '.join(with_rows) or '—'} |{' never observed' if g['existence'] != 'observed' else ''}"))

    with open(out / "data-notes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["card_id", "kind", "detail"])
        w.writerows(conflicts)
    kinds = {}
    for _, k, _d in conflicts:
        kinds[k] = kinds.get(k, 0) + 1

    o = ["# Per-nuclide papers: index", "",
         "Generated by [make_paper.py](make_paper.py) (do not hand-edit; regenerate). Measured data, plus theory and comparator "
         "values from committed results ([fill counts](theory-fill.md)); other theory cells are empty slots. See the [README](README.md) and the [spot check](spot-check.md).", "",
         "## Coverage", "", "| What | Nuclides |", "|---|---|"]
    o += [f"| {k.strip()} | {v} |" for k, v in cover.items()]
    o += ["", "## Data notes", "",
          "Differences between sources and API defects found while generating; they are data notes, not theory edge cases. "
          "One row each in [data-notes.csv](data-notes.csv).", "", "| Kind | Nuclides |", "|---|---|"]
    o += [f"| `{k}` | {v} |" for k, v in sorted(kinds.items())]
    o += ["", "## Nuclides", "", "By Z: " + " · ".join(f"[{z}](#z--{z})" for z in sorted({r[0] for r in rows})), ""]
    last = None
    for z, el, row in rows:
        if z != last:
            o += [""] if last is not None else []
            o += [f"### Z = {z}", "", "| Nuclide | N | A | Jπ (NUBASE2020) | T½ (NUBASE2020) | Levels | γ | Radiation types |",
                  "|---|---|---|---|---|---|---|---|"]
            last = z
        o.append(row.rsplit("|", 1)[0] + "|")
    (out / "index.md").write_text("\n".join(o) + "\n", encoding="utf-8")
    write_fill(out, fills, papers_with)
    print(f"{len(order)} papers, {total / 1e6:.1f} MB; {len(conflicts)} data notes")
    for k, v in list(cover.items()) + sorted(kinds.items()):
        print(f"{v:6d}  {k}")


def write_fill(out, fills, papers_with):
    places = ["§1 architecture", "§6 levels", "§6 γ", "§8 theory", "§8 conventional", "§8.1 mass models"]
    tags = ["computed", "computed-then-tuned", "conventional"]
    o = ["# Slot fill counts", "", "Written by [make_paper.py](make_paper.py) `--all` (do not hand-edit). A count is one "
         "tagged value printed in one place; a value shown in both §6 and §8 counts twice. [c11.md](c11.md) is a copy of "
         "nuc-6-5 and is not counted again.", "", "## By tag", "", "| Tag | Papers with at least one | Values |", "|---|---|---|"]
    o += [f"| {t} | {papers_with.get(t, 0)} | {sum(v for k, v in fills.items() if k[1] == t)} |" for t in tags]
    o += ["", "## By place", "", "| Place | " + " | ".join(tags) + " |", "|---|---|---|---|"]
    o += [f"| {p} | " + " | ".join(str(sum(v for k, v in fills.items() if k[:2] == (p, t))) for t in tags) + " |" for p in places]
    o += ["", "## By source", "", "| Source id | Tag | Results file | Values |", "|---|---|---|---|"]
    for sid in sorted({k[2] for k in fills}):
        tag, _, _, path, _ = tw.SRC.get(sid, ("conventional", "", "", "[models README](../cards/data/models/README.md)", ""))
        o.append(f"| `{sid}` | {tag} | {path} | {sum(v for k, v in fills.items() if k[2] == sid)} |")
    o += ["", "Heavy-anchor lockbox rows (⁵⁶Ni, ⁶⁶Ni, ⁶⁸Ni, ¹⁰⁰Sn and the contrasts using them) show predictions with `SEALED`."]
    (out / "theory-fill.md").write_text("\n".join(o) + "\n", encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:] == ["--all"]:
        write_all()
    else:
        sys.stdout.write(main(int(sys.argv[1]), int(sys.argv[2])))
