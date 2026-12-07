"""Measured single-particle observables for the odd-spins task (ours).

Reads only our card snapshot: AME2020 S_n/S_p and NUBASE J^pi from
nuclear/cards/data/measured/nuclides.csv, and ENSDF level energies from
nuclear/cards/data/ensdf/levels.csv. Nothing is typed in by hand.

Conventions (Schwierz, Wiedenhoever & Volya, arXiv:0709.3525, Eqs. 1-2):
  particle orbital in A0+1:  eps = -S(A0+1) + Ex(lowest level of that J^pi in A0+1)
  hole orbital in A0-1:      eps = -S(A0)   - Ex(lowest level of that J^pi in A0-1)
"Lowest level of a given J^pi" is the textbook single-particle proxy. It ignores
fragmentation and spectroscopic factors, and that is stated wherever it is used.
"""
import csv
import gzip
import io
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
NUC = os.path.join(ROOT, "nuclear", "cards", "data", "measured", "nuclides.csv")
LEV = os.path.join(ROOT, "nuclear", "cards", "data", "ensdf", "levels.csv.gz")  # tracked copy

# (label, card of the odd nucleus, Z0, N0 of the core, species, particle/hole)
SYSTEMS = {
    "17O": ("nuc-8-9", 8, 8, "n", "particle"),
    "17F": ("nuc-9-8", 8, 8, "p", "particle"),
    "15N": ("nuc-7-8", 8, 8, "p", "hole"),
    "15O": ("nuc-8-7", 8, 8, "n", "hole"),
    "41Ca": ("nuc-20-21", 20, 20, "n", "particle"),
    "41Sc": ("nuc-21-20", 20, 20, "p", "particle"),
    "39K": ("nuc-19-20", 20, 20, "p", "hole"),
    "39Ca": ("nuc-20-19", 20, 20, "n", "hole"),
    "57Ni": ("nuc-28-29", 28, 28, "n", "particle"),
    "57Cu": ("nuc-29-28", 28, 28, "p", "particle"),
    "55Co": ("nuc-27-28", 28, 28, "p", "hole"),
    "55Ni": ("nuc-28-27", 28, 28, "n", "hole"),
}

# orbital label -> J^pi string used by ENSDF
ORB_JP = {"0s1/2": "1/2+", "1s1/2": "1/2+", "0p3/2": "3/2-", "0p1/2": "1/2-", "1p3/2": "3/2-",
          "1p1/2": "1/2-", "0d5/2": "5/2+", "0d3/2": "3/2+", "0f7/2": "7/2-", "0f5/2": "5/2-",
          "0g9/2": "9/2+"}


def _nuclides():
    out = {}
    with open(NUC, newline="") as f:
        for r in csv.DictReader(f):
            if r["kind"] == "ground":
                out[r["card_id"]] = r
    return out


def _levels():
    out = {}
    with io.TextIOWrapper(gzip.open(LEV), newline="") as f:
        for r in csv.DictReader(f):
            out.setdefault(r["gs_card_id"], []).append(r)
    return out


def lowest_level_keV(levels, card, jp):
    """Lowest ENSDF level with a firm (non-tentative, single) J^pi equal to jp."""
    best = None
    for r in levels.get(card, []):
        if r["jp"] != jp or "tentative" in r["jp_flags"] or "jp_multiple" in r["jp_flags"]:
            continue
        try:
            e = float(r["energy_keV"])
        except ValueError:
            continue
        if best is None or e < best[0]:
            best = (e, r["energy_unc_keV"], r["ensdf_authors"].strip(), r["ensdf_cutoff"])
    return best


def measured(label, orbitals):
    """Measured gs J^pi, separation energy, and eps for each requested orbital label."""
    nuc, lev = _nuclides(), _levels()
    card, z0, n0, q, kind = SYSTEMS[label]
    core = f"nuc-{z0}-{n0}"
    key = "s_n_keV" if q == "n" else "s_p_keV"
    s_kev = float(nuc[card if kind == "particle" else core][key])
    rec = {"label": label, "card_id": card, "core_card": core, "species": q, "kind": kind,
           "gs_jp": nuc[card]["spin_parity"], "gs_jp_flags": nuc[card]["spin_parity_flags"],
           "S_MeV": s_kev / 1000.0, "S_source": f"AME2020 {key[:3]} of "
           f"{card if kind == 'particle' else core}", "orbitals": {}}
    for orb in orbitals:
        lv = lowest_level_keV(lev, card, ORB_JP[orb])
        if lv is None:
            rec["orbitals"][orb] = None
            continue
        ex = lv[0] / 1000.0
        eps = -rec["S_MeV"] + ex if kind == "particle" else -rec["S_MeV"] - ex
        rec["orbitals"][orb] = {"Ex_MeV": ex, "Ex_unc_keV": lv[1], "eps_MeV": eps,
                                "ensdf": f"{lv[2]} ({lv[3]})"}
    return rec
