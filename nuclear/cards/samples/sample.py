#!/usr/bin/env python3
"""Weighted random sampler over "patterns of stuff" for the nuclear card deck.

Stdlib only, seeded, reproducible. See README.md in this directory for the
weights and why. Usage (from the repo root):

    python3 -B nuclear/cards/samples/sample.py --seed 20261206 --n 16 --strata existence
    python3 -B nuclear/cards/samples/sample.py --seed 20261207 --n 10   # 60/40 mixture

Two strata: 'existence' (least unlikely to exist, with a heavy tail) and
'expensive' (patterns that are costly or hard for conventional theory).

Writes nuclear/cards/samples/draws-<seed>.csv (overwrites; same seed and same
inputs give the same draws). Lines starting with '#' in that file record the
input files and their SHA-256 so a draw can be replayed exactly.

Inputs:
  nuclear/atlas/ground-states.csv      3,558 NUBASE2020/AME2020 ground states (required)
  nuclear/cards/build/raw/nubase_4.mas20.txt   NUBASE2020 raw table (optional; used
      for isomers and isotopic abundances; if absent a small hand list is used
      and the input hash line says so)
"""

import argparse
import csv
import hashlib
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
NUCLEAR = os.path.normpath(os.path.join(HERE, "..", ".."))
GROUND = os.path.join(NUCLEAR, "atlas", "ground-states.csv")
NUBASE = os.path.join(NUCLEAR, "cards", "build", "raw", "nubase_4.mas20.txt")

SYMBOLS = (
    "n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni "
    "Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe "
    "Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg "
    "Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg "
    "Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og"
).split()


def sym(z):
    return SYMBOLS[z] if z < len(SYMBOLS) else "E%d" % z


# ---------------------------------------------------------------- weights
# Top-level category weights (sum need not be 1; normalised at draw time).
CATEGORY_WEIGHTS = {
    "nuclide_known": 0.50,   # a ground state in NUBASE2020
    "nuclide_beyond": 0.12,  # (Z,N) not in NUBASE2020: past a drip line, superheavy, multineutron
    "isomer": 0.08,          # a NUBASE2020 isomer (m, n states)
    "ion": 0.08,             # an element in a charge state (negative ion .. bare nucleus)
    "excited_atom": 0.05,    # Rydberg or metastable neutral atom
    "exotic_atom": 0.07,     # muonic, pionic, kaonic, antiprotonic, leptonic bound systems
    "antimatter": 0.05,      # antinuclei and antiatoms
    "hypernucleus": 0.05,    # nuclei containing a Lambda, Xi or Sigma
    "anion": 0.0,            # hand list of real/unbound atomic anions; 0 by default so old seeds
                             # replay; enable with --anion-weight (round 6)
}

UNIT_S = {
    "ys": 1e-24, "zs": 1e-21, "as": 1e-18, "fs": 1e-15, "ps": 1e-12, "ns": 1e-9,
    "us": 1e-6, "ms": 1e-3, "s": 1.0, "m": 60.0, "h": 3600.0, "d": 86400.0,
    "y": 3.15576e7, "ky": 3.15576e10, "My": 3.15576e13, "Gy": 3.15576e16,
    "Ty": 3.15576e19, "Py": 3.15576e22, "Ey": 3.15576e25, "Zy": 3.15576e28,
    "Yy": 3.15576e31,
}


def lifetime_weight(kind, raw, unit, mass_kind):
    """Existence weight for a known state: longer-lived means less unlikely.

    stable -> 1.0. Finite half-life T -> (log10(T/s) + 9) / 27 clipped to
    [0.05, 1]: 1e18 s -> 1, 1 s -> 0.33, 1 ns -> 0.05 floor. Estimated
    (systematics, '#') masses halve the weight; no value / particle-unstable
    floor at 0.05.
    """
    if kind == "stable":
        w = 1.0
    else:
        try:
            t = float(raw.rstrip("#")) * UNIT_S[unit]
            w = (math.log10(t) + 9.0) / 27.0 if t > 0 else 0.05
        except (ValueError, KeyError):
            w = 0.05
        w = min(1.0, max(0.05, w))
    if mass_kind.startswith("estimated"):
        w *= 0.5
    return w


def read_ground():
    rows = []
    with open(GROUND, newline="") as f:
        for r in csv.DictReader(f):
            z, a = int(r["Z"]), int(r["A"])
            w = lifetime_weight(r["lifetime_kind"], r["lifetime_raw"], r["unit"], r["mass_kind"])
            hl = r["lifetime_raw"] + (" " + r["unit"] if r["unit"] else "")
            rows.append((z, a, w, r["lifetime_kind"], hl.strip(), r["mass_kind"]))
    return rows


def read_nubase():
    """Return (isomers, abundances) from the raw NUBASE2020 file, or None."""
    if not os.path.exists(NUBASE):
        return None
    isomers, abund = [], {}
    with open(NUBASE) as f:
        for line in f:
            if line.startswith("#") or len(line) < 20:
                continue
            a = int(line[0:3]); zi = line[4:8]; z = int(zi[:3]); i = int(zi[3])
            s = line[16:17]
            hl = line[69:78].strip(); unit = line[78:80].strip()
            br = line[119:].strip()
            if i == 0:
                for part in br.split(";"):
                    if part.startswith("IS="):
                        try:
                            abund[(z, a)] = float(part[3:].split()[0])
                        except ValueError:
                            pass
            elif s in ("m", "n") and z > 0:
                if hl.startswith("stbl"):
                    w = 1.0
                else:
                    w = lifetime_weight("finite", hl, unit, "")
                exc = line[42:54].strip()
                # NUBASE2020 keeps 16 rows flagged "non-exist" (retracted
                # isomers, e.g. 84As-m). They stay in the list (so recorded
                # seeds replay unchanged) and are rejected at draw time.
                if "non-exist" in line:
                    exc = "non-exist"
                isomers.append((z, a, "m%d" % i, w,
                                (hl + " " + unit).strip(), exc))
    return isomers, abund


FALLBACK_ISOMERS = [  # (Z, A, tag, weight, half-life, excitation keV) -- hand list if NUBASE raw absent
    (73, 180, "m1", 1.0, "stbl", "77"), (72, 178, "m2", 0.6, "31 y", "2446"),
    (90, 229, "m1", 0.3, "~7 us (neutral)", "8.3 eV"), (43, 99, "m1", 0.5, "6 h", "142.7"),
    (95, 242, "m1", 0.8, "141 y", "48.6"),
]

# Non-nuclide catalogue. (card id, label, weight, status) ; weight 1.0 =
# observed and well characterised; 0.6 = observed but disputed or barely;
# 0.3 = predicted, searched for, not observed; 0.15 = speculative.
EXOTIC_ATOMS = [
    ("exotic-positronium-ortho", "ortho-positronium (e+ e-, triplet)", 1.0, "observed"),
    ("exotic-positronium-para", "para-positronium (e+ e-, singlet)", 1.0, "observed"),
    ("exotic-muonium", "muonium (mu+ e-)", 1.0, "observed"),
    ("exotic-true-muonium", "true muonium (mu+ mu-)", 0.3, "predicted, searched"),
    ("exotic-muonic-nuc-1-0", "muonic hydrogen (p mu-)", 1.0, "observed"),
    ("exotic-muonic-nuc-1-1", "muonic deuterium (d mu-)", 1.0, "observed"),
    ("exotic-muonic-nuc-2-1-ion", "muonic helium-3 ion (3He mu-)+", 1.0, "observed"),
    ("exotic-muonic-nuc-2-2-ion", "muonic helium-4 ion (4He mu-)+", 1.0, "observed"),
    ("exotic-muonic-nuc-2-2-atom", "muonic helium atom (4He mu- e-)", 0.6, "observed (2021 HFS)"),
    ("exotic-muonic-nuc-82-126", "muonic lead-208", 1.0, "observed"),
    ("exotic-pionic-nuc-1-0", "pionic hydrogen (p pi-)", 1.0, "observed"),
    ("exotic-kaonic-nuc-1-0", "kaonic hydrogen (p K-)", 1.0, "observed"),
    ("exotic-kaonic-nuc-2-2", "kaonic helium-4", 1.0, "observed"),
    ("exotic-antiprotonic-helium", "antiprotonic helium (He++ pbar e-)", 1.0, "observed"),
    ("exotic-protonium", "protonium (p pbar)", 0.6, "observed (formed in traps/LEAR)"),
    ("exotic-pionium", "pionium (pi+ pi-)", 0.6, "observed (DIRAC)"),
    ("exotic-ps2", "dipositronium molecule Ps2", 0.6, "observed 2007"),
    ("exotic-ps-minus", "positronium negative ion Ps-", 1.0, "observed"),
    ("exotic-psh", "positronium hydride PsH", 0.6, "observed 1992"),
    ("exotic-dtmu", "muonic molecular ion d t mu (muon-catalysed fusion)", 1.0, "observed"),
    ("exotic-sigma-hyperonic-atom", "Sigma-minus hyperonic atom", 0.6, "observed (X-rays)"),
    ("exotic-tauonium", "tauonium (tau+ tau-)", 0.15, "proposed"),
]

ANTIMATTER = [
    ("anti-hydrogen", "antihydrogen (pbar e+)", 1.0, "observed, trapped"),
    ("anti-nuc-1-1", "antideuteron", 1.0, "observed 1965"),
    ("anti-nuc-1-2", "antitriton", 1.0, "observed"),
    ("anti-nuc-2-1", "antihelium-3", 1.0, "observed 1970"),
    ("anti-nuc-2-2", "antihelium-4 (anti-alpha)", 0.6, "observed 2011 (18 events)"),
    ("anti-lambda-nuc-1-1", "antihypertriton", 0.6, "observed 2010"),
    ("anti-lambda-nuc-1-2", "antihyperhydrogen-4", 0.6, "observed 2024"),
    ("anti-deuterium", "antideuterium atom", 0.3, "not yet made"),
    ("anti-hydrogen-molecular-ion", "antihydrogen molecular ion Hbar2-", 0.3, "proposed"),
    ("anti-hydrogen-positive-ion", "antihydrogen positive ion Hbar+ (pbar e+ e+)", 0.3, "GBAR target"),
    ("anti-nuc-3-3", "antilithium-6", 0.15, "never observed"),
    ("anti-nuc-6-6", "anticarbon-12", 0.15, "never observed"),
]

# Atomic negative ions (round 6). (card id, label, weight, status). Weight 1.0 = bound
# ground-state anion with a measured electron affinity; 0.6 = metastable only; 0.3 = no bound
# anion (EA < 0, estimated). EA values are on the dossiers with sources (Wikipedia
# "Electron affinity (data page)" and the primary papers it cites).
ANIONS = [
    ("ion-1-0-qm1", "H- (hydride)", 1.0, "bound, EA 0.754195(19) eV"),
    ("ion-3-4-qm1", "Li-", 1.0, "bound, EA 0.618049(22) eV"),
    ("ion-6-6-qm1", "C-", 1.0, "bound, EA 1.2621226(11) eV"),
    ("ion-8-8-qm1", "O-", 1.0, "bound, EA 1.46111297(9) eV"),
    ("ion-9-10-qm1", "F-", 1.0, "bound, EA 3.4011898(24) eV"),
    ("ion-11-12-qm1", "Na-", 1.0, "bound, EA 0.547926(25) eV"),
    ("ion-17-18-qm1", "Cl-", 1.0, "bound, EA 3.612725(28) eV"),
    ("ion-19-20-qm1", "K-", 1.0, "bound, EA 0.501459(13) eV"),
    ("ion-20-20-qm1", "Ca- (alkaline-earth anion, 4p-bound)", 1.0, "bound, EA 0.02455(10) eV"),
    ("ion-38-50-qm1", "Sr-", 1.0, "bound, EA 0.05206(6) eV"),
    ("ion-56-82-qm1", "Ba-", 1.0, "bound, EA 0.14462(6) eV"),
    ("ion-55-78-qm1", "Cs-", 1.0, "bound, EA 0.4715983(38) eV"),
    ("ion-53-74-qm1", "I-", 1.0, "bound, EA 3.0590465(37) eV"),
    ("ion-78-117-qm1", "Pt-", 1.0, "bound, EA 2.12510(5) eV"),
    ("ion-79-118-qm1", "Au- (auride)", 1.0, "bound, EA 2.308610(25) eV"),
    ("ion-2-2-qm1-4p", "He- 1s2s2p 4P (metastable)", 0.6, "metastable only; no bound ground state"),
    ("ion-2-2-qm1", "He- ground (does not exist)", 0.3, "unbound, EA est. -0.5(2) eV"),
    ("ion-4-5-qm1", "Be- ground (does not exist)", 0.3, "unbound, EA est. -0.5(2) eV"),
    ("ion-7-7-qm1", "N- (does not exist)", 0.3, "unbound, EA -0.07 eV"),
    ("ion-10-10-qm1", "Ne- (does not exist)", 0.3, "unbound, EA est. -1.2(2) eV"),
    ("ion-12-12-qm1", "Mg- (does not exist)", 0.3, "unbound, EA est. -0.4(2) eV"),
    ("ion-18-22-qm1", "Ar- (does not exist)", 0.3, "unbound, EA est. -1.0(2) eV"),
    ("ion-54-78-qm1", "Xe- (does not exist)", 0.3, "unbound, EA est. -0.8(2) eV"),
    ("ion-80-122-qm1", "Hg- (does not exist)", 0.3, "unbound, EA est. -0.5(2) eV"),
]

# Hypernucleus ids follow schema.md: exotic-<hyperons>-nuc-<Z>-<N>, the
# embedded nuc id is the nucleon core (hyperons are named in the prefix). Weights are unchanged from v1 so recorded
# seeds replay; only ids/labels were corrected.
HYPERNUCLEI = [
    ("exotic-lambda-nuc-1-1", "hypertriton (Lambda 3H)", 1.0, "observed 1950s"),
    ("exotic-lambda-nuc-1-2", "Lambda 4H (hyperhydrogen-4)", 1.0, "observed"),
    ("exotic-lambda-nuc-2-2", "Lambda 5He", 1.0, "observed"),
    ("exotic-lambda-nuc-3-3", "Lambda 7Li", 1.0, "observed"),
    ("exotic-lambda-nuc-6-6", "Lambda 13C", 1.0, "observed"),
    ("exotic-lambda-nuc-82-126", "Lambda 209Pb (208Pb core + Lambda)", 0.6, "v1 status said observed; corrected: only Lambda 208Pb (207Pb core) measured"),
    ("exotic-lambda-lambda-nuc-2-2", "Lambda-Lambda 6He (Nagara)", 0.6, "observed 2001"),
    ("exotic-xi-nuc-7-7", "Xi- 15C bound (KISO, from Xi- + 14N)", 0.6, "observed 2015"),
    ("exotic-sigma-nuc-2-1", "Sigma 4He (3 nucleons + Sigma)", 0.6, "observed"),
    ("exotic-lambda-nuc-0-2", "nnLambda (Lambda + 2 neutrons)", 0.3, "claimed 2013, disputed"),
    ("exotic-lambda-nuc-1-4", "Lambda 6H", 0.3, "claimed 2012, disputed"),
    ("exotic-h-dibaryon", "H-dibaryon (uuddss)", 0.15, "searched, not found"),
]

RYDBERG_ELEMENTS = [(1, 0, 1.0), (2, 2, 0.6), (3, 4, 0.6), (11, 12, 0.8), (19, 20, 0.6),
                    (37, 50, 1.5), (55, 78, 1.2), (38, 50, 0.6), (70, 104, 0.4)]
METASTABLE = [
    ("atom-1-0-2s", "hydrogen in the metastable 2S state", 1.0),
    ("atom-2-2-e2", "helium in the metastable 1s2s 3S1 state (NIST ASD level 2)", 1.0),
    ("atom-38-50-e2", "strontium-88 in 5s5p 3P0 (clock state; NIST ASD level 2)", 0.6),
    ("atom-70-101-2f7", "ytterbium-171+ 2F7/2 octupole clock state", 0.6),
]


# ---------------------------------------------------------------- populations
def build_population():
    ground = read_ground()
    nb = read_nubase()
    if nb:
        isomers, abund = nb
    else:
        isomers, abund = FALLBACK_ISOMERS, {}

    pop = {k: [] for k in CATEGORY_WEIGHTS}  # cat -> list of (id, label, w, note)
    known = set()
    amin, amax = {}, {}
    for z, a, w, kind, hl, mk in ground:
        n = a - z
        known.add((z, n))
        amin[z] = min(amin.get(z, a), a); amax[z] = max(amax.get(z, a), a)
        pop["nuclide_known"].append(("nuc-%d-%d" % (z, n), "%d%s" % (a, sym(z)), w,
                                     "%s %s; mass %s" % (kind, hl, mk)))

    # Beyond the chart. Each side of each element: k steps past the last
    # NUBASE2020 entry has weight 1/k^2 (heavy tail on purpose: the user asked
    # for e.g. hydrogen with 100 neutrons). Neutron-rich up to k=120;
    # proton-rich up to N>=0 and k<=40. Z=0 neutron-rich gives multineutrons.
    for z in range(0, 119):
        if z not in amax:
            continue
        for k in range(1, 121):
            a = amax[z] + k
            if (z, a - z) not in known:
                pop["nuclide_beyond"].append(("nuc-%d-%d" % (z, a - z), "%d%s" % (a, sym(z)),
                                              1.0 / k ** 2, "neutron-rich +%d past NUBASE2020" % k))
        for k in range(1, 41):
            a = amin[z] - k
            if a - z < 0 or a < 1:
                break
            if (z, a - z) not in known:
                pop["nuclide_beyond"].append(("nuc-%d-%d" % (z, a - z), "%d%s" % (a, sym(z)),
                                              1.0 / k ** 2, "proton-rich -%d past NUBASE2020" % k))
    # Superheavies Z=119..173: weight per element exp(-(Z-118)/4) (sums ~3.5,
    # comparable to one known element's tail); N spread around N=1.5Z with a
    # Gaussian sigma 6. Z=173 is where the 1s level dives into the Dirac sea.
    for z in range(119, 174):
        wz = math.exp(-(z - 118) / 4.0)
        n0 = int(round(1.5 * z))
        for n in range(n0 - 18, n0 + 19):
            w = wz * math.exp(-0.5 * ((n - n0) / 6.0) ** 2) / (6.0 * math.sqrt(2 * math.pi))
            pop["nuclide_beyond"].append(("nuc-%d-%d" % (z, n), "%d%s" % (z + n, sym(z)),
                                          w * 4.0, "superheavy, unnamed element"))

    for z, a, tag, w, hl, exc in isomers:
        pop["isomer"].append(("nuc-%d-%d-%s" % (z, a - z, tag), "%d%s-%s" % (a, sym(z), tag),
                              w, "isomer E*=%s keV T1/2=%s" % (exc, hl)))

    # Ions: element Z (1..92 weight 1, 93..118 weight 0.3), isotope = most
    # abundant (NUBASE IS) else longest-lived. Charge q from -1 to +Z.
    best = {}
    for z, a, w, kind, hl, mk in ground:
        if z == 0:
            continue
        key = (abund.get((z, a), -1.0), w)
        if z not in best or key > best[z][0]:
            best[z] = (key, a)
    for z, (_, a) in best.items():
        wz = 1.0 if z <= 92 else 0.3
        # charge-state weights: neutral excluded (that is the nuclide card's
        # atom); q=-1 0.15 (negative ion, bound only for some elements),
        # q=-2 0.03 (doubly negative atomic ions: none bound in gas phase),
        # positive q: 1/sqrt(q) shape plus bumps for bare/H-like/He-like.
        qs = {-2: 0.03, -1: 0.15}
        for q in range(1, z + 1):
            qs[q] = 1.0 / math.sqrt(q)
        qs[z] += 0.5
        if z >= 2:
            qs[z - 1] += 0.4
        if z >= 3:
            qs[z - 2] += 0.3
        tot = sum(qs.values())
        for q, wq in qs.items():
            qtag = ("q%d" % q) if q > 0 else ("qm%d" % -q)
            pop["ion"].append(("ion-%d-%d-%s" % (z, a - z, qtag), "%d%s %+d" % (a, sym(z), q),
                               wz * wq / tot, "charge state %+d of %d electrons" % (q, z)))

    # Excited atoms: Rydberg n weighted 1/n^1.5 over 10..2000 (scaled per
    # element), plus a hand list of metastable states.
    norm = sum(n ** -1.5 for n in range(10, 2001))
    for z, n_neu, we in RYDBERG_ELEMENTS:
        for n in range(10, 2001):
            pop["excited_atom"].append(("atom-%d-%d-ryd%d" % (z, n_neu, n),
                                        "%d%s Rydberg n=%d" % (z + n_neu, sym(z), n),
                                        we * n ** -1.5 / norm, "Rydberg"))
    for cid, label, w in METASTABLE:
        pop["excited_atom"].append((cid, label, w, "metastable"))

    for cat, lst in (("exotic_atom", EXOTIC_ATOMS), ("antimatter", ANTIMATTER), ("hypernucleus", HYPERNUCLEI), ("anion", ANIONS)):
        for cid, label, w, status in lst:
            pop[cat].append((cid, label, w, status))
    return pop, bool(nb)


# ---------------------------------------------------------------- stratum 2
# "Expensive for conventional physics": patterns where state-of-the-art
# theory is costly or struggles, so a cheap geometric/continuum theory would
# be most informative. Each subclass gets equal total weight inside the
# stratum; inside a subclass, items keep their existence weight (so the
# stratum is still biased toward things that exist). See README.md.
EXPENSIVE_SUBCLASS_WEIGHTS = {
    "abinitio_heavy": 1.0,   # ab initio beyond light nuclei: known nuclides with A > 40
    "heavy_odd": 1.0,        # Z >= 50, odd-A or odd-odd
    "cluster_state": 1.0,    # alpha-cluster excited states (hand list)
    "halo": 1.0,             # halo / Borromean nuclei (hand list)
    "fission": 1.0,          # actinides and beyond, Z >= 90 (fission barriers, scission)
    "shape_isomer": 1.0,     # shape coexistence + isomers (hand list + NUBASE isomers with E* > 1 MeV)
    "superheavy": 1.0,       # Z >= 104 known, plus Z = 119..126 beyond the chart
    "dripline": 1.0,         # within 2 of the last known isotope on either side, or 1-2 steps past it
    "rprocess": 1.0,         # neutron-rich, T1/2 < 10 s, 26 <= Z <= 82, >= 6 neutrons past heaviest stable
    "exotic_hyper": 1.0,     # exotic atoms and hypernuclei (the hand catalogues above)
}

# Excited-state card ids: nuc-Z-N-L<k>, k = ENSDF adopted level index
# (schema.md section 1; indices looked up in data/ensdf/levels.csv).
CLUSTER_STATES = [
    ("nuc-6-6-L2", "12C Hoyle state 0+2 (7.654 MeV)", 1.0),
    ("nuc-6-6-L4", "12C 2+ at 9.870 MeV (Hoyle-band candidate)", 0.6),
    ("nuc-8-8-L1", "16O first excited 0+ (6.049 MeV)", 1.0),
    ("nuc-8-8-L35", "16O 0+ at 15.097 MeV near 4-alpha threshold", 0.6),
    ("nuc-10-10-L5", "20Ne 1- at 5.788 MeV (alpha+16O K=0- band head)", 0.8),
    ("nuc-4-4", "8Be ground state (2-alpha resonance)", 1.0),
    ("nuc-12-12", "24Mg ground state (alpha / 12C+12C cluster structure)", 0.5),
    ("nuc-4-6", "10Be molecular-orbital states", 0.5),
]
HALO = [("nuc-2-4", 1.0), ("nuc-3-8", 1.0), ("nuc-4-7", 1.0), ("nuc-6-16", 0.8), ("nuc-5-3", 0.8),
        ("nuc-4-10", 0.8), ("nuc-6-13", 0.8), ("nuc-10-21", 0.6), ("nuc-12-25", 0.6),
        ("nuc-9-20", 0.6), ("nuc-2-6", 0.8), ("nuc-10-7", 0.6)]
SHAPE = [("nuc-82-104", 1.0), ("nuc-73-107-m1", 1.0), ("nuc-72-106-m2", 1.0), ("nuc-28-40", 1.0),
         ("nuc-12-20", 1.0), ("nuc-20-20", 0.6), ("nuc-36-36", 0.8), ("nuc-38-60", 0.8),
         ("nuc-80-106", 0.8), ("nuc-62-90", 0.6), ("nuc-90-139-m1", 0.8), ("nuc-95-147-m2", 0.6)]  # last: 242Am fission (shape) isomer, 2.2 MeV, 14 ms, SF


def nz_from_id(cid):
    p = cid.split("-")
    return int(p[1]), int(p[2])


def build_expensive(pop):
    known = {x[0]: x for x in pop["nuclide_known"]}
    lookup = dict(known)
    for c in ("nuclide_beyond", "isomer"):
        for x in pop[c]:
            lookup.setdefault(x[0], x)
    heaviest_stable = {}
    amin, amax = {}, {}
    for cid, label, w, note in pop["nuclide_known"]:
        z, n = nz_from_id(cid)
        amin[z] = min(amin.get(z, z + n), z + n); amax[z] = max(amax.get(z, z + n), z + n)
        if note.startswith("stable"):
            heaviest_stable[z] = max(heaviest_stable.get(z, 0), z + n)
    sub = {k: [] for k in EXPENSIVE_SUBCLASS_WEIGHTS}

    def item(cid, w=None, label=None, note=""):
        x = lookup.get(cid)
        if x:
            return (cid, label or x[1], w if w is not None else x[2], note or x[3])
        return (cid, label or cid, w if w is not None else 0.3, note or "hand-listed")

    for cid, label, w, note in pop["nuclide_known"]:
        z, n = nz_from_id(cid)
        a = z + n
        if a > 40:
            sub["abinitio_heavy"].append((cid, label, w, note))
        if z >= 50 and (a % 2 == 1 or (z % 2 == 1 and n % 2 == 1)):
            sub["heavy_odd"].append((cid, label, w, note))
        if z >= 90:
            sub["fission"].append((cid, label, w, note))
        if z >= 104:
            sub["superheavy"].append((cid, label, w, note))
        # Near a physical drip line, not merely the edge of the known chart:
        # proton side is reached experimentally up to about Z=93, the neutron
        # side only for light elements (taken here as Z <= 12).
        if (1 <= z <= 93 and a - amin[z] < 2) or (1 <= z <= 12 and amax[z] - a < 2):
            sub["dripline"].append((cid, label, w, note))
        hs = heaviest_stable.get(z)
        if 26 <= z <= 82 and hs and a - hs >= 6 and "finite" in note:
            try:
                tval, unit = note.split()[1], note.split()[2].rstrip(";")
                t = float(tval.rstrip("#")) * UNIT_S[unit]
                if t < 10:
                    sub["rprocess"].append((cid, label, w, note))
            except (ValueError, KeyError, IndexError):
                pass
    for cid, label, w, note in pop["nuclide_beyond"]:
        z, n = nz_from_id(cid)
        if 119 <= z <= 126:
            sub["superheavy"].append((cid, label, w, note))
        if (("+1 " in note or "+2 " in note) and z <= 12) or (("-1 " in note or "-2 " in note) and z <= 93):
            sub["dripline"].append((cid, label, w * 0.5, note))
    for cid, label, w in CLUSTER_STATES:
        sub["cluster_state"].append((cid, label, w, "alpha-cluster state (hand list)"))
    for cid, w in HALO:
        sub["halo"].append(item(cid, w=w, note="halo/Borromean (hand list)"))
    for cid, w in SHAPE:
        sub["shape_isomer"].append(item(cid, w=w, note="shape coexistence / isomer (hand list)"))
    for cid, label, w, note in pop["isomer"]:
        try:
            if float(note.split("E*=")[1].split()[0].rstrip("#")) > 1000:
                sub["shape_isomer"].append((cid, label, w * 0.3, note))
        except (ValueError, IndexError):
            pass
    for c in ("exotic_atom", "hypernucleus"):
        sub["exotic_hyper"].extend(pop[c])
    return sub


def expensive_tags(cid, sub_ids):
    return "|".join(k for k, ids in sub_ids.items() if cid in ids)


def weighted_pick(rng, items, wfun):
    tot = sum(wfun(x) for x in items)
    r = rng.random() * tot
    acc = 0.0
    for x in items:
        acc += wfun(x)
        if r < acc:
            return x
    return items[-1]


def sha256(path):
    if not os.path.exists(path):
        return "absent"
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--seed", type=int, default=20261206)
    ap.add_argument("--n", type=int, default=16)
    ap.add_argument("--out", default=None, help="CSV path (default samples/draws-<seed>.csv)")
    ap.add_argument("--strata", default="existence:0.6,expensive:0.4",
                    help="stratum weights; 'existence' alone reproduces the batch-1 draw sequence")
    ap.add_argument("--boost-holes", type=float, default=0.0, metavar="B",
                    help="reweight toward undrawn categories/regions (see coverage.py); 0 = off, replays old seeds")
    ap.add_argument("--anion-weight", type=float, default=0.0, metavar="W",
                    help="existence-stratum weight of the anion hand list (default 0, which replays old seeds)")
    ap.add_argument("--no-repeat", action="store_true",
                    help="give weight 0 to every card id logged by an earlier seed (draws-<seed>.csv with a smaller seed), "
                         "so no card is drawn twice across rounds; other weights unchanged. Default off, which replays old seeds")
    ap.add_argument("--hand-only", action="store_true",
                    help="restrict the shape_isomer subclass to its hand list (drop the NUBASE E* > 1 MeV isomers); default off, which replays old seeds")
    ap.add_argument("--focus", default="", metavar="CAT[,CAT...][:F]",
                    help="multiply the weight of these categories/subclasses by F (default 3); recorded in the log header")
    args = ap.parse_args()
    strata = {}
    for part in args.strata.split(","):
        k, _, v = part.partition(":")
        strata[k] = float(v or 1.0)
    stot = sum(strata.values())

    pop, have_nb = build_population()
    sub = build_expensive(pop)
    if args.hand_only:
        sub["shape_isomer"] = [x for x in sub["shape_isomer"] if "(hand list)" in x[3]]
    sub_ids = {k: {x[0] for x in v} for k, v in sub.items()}
    CW, EW = dict(CATEGORY_WEIGHTS), dict(EXPENSIVE_SUBCLASS_WEIGHTS)
    if args.anion_weight:
        CW["anion"] = args.anion_weight
    if args.boost_holes:
        import coverage  # same directory; computes counts from ../dossiers and draws-*.csv
        pop, sub, CW, EW, _ = coverage.boost(pop, sub, CW, EW, args.boost_holes, before_seed=args.seed)
    if args.focus:
        names, _, fac = args.focus.partition(":")
        fac = float(fac or 3.0)
        for nm in names.split(","):
            if nm in CW:
                CW[nm] *= fac
            elif nm in EW:
                EW[nm] *= fac
            else:
                raise SystemExit("--focus: unknown category/subclass %r" % nm)
    if args.no_repeat:
        # Only earlier seeds' logs count (not dossier files), so this seed replays exactly.
        import coverage
        seen_before = set(coverage.drawn(before_seed=args.seed))
        pop = {c: [(x[0], x[1], 0.0 if x[0] in seen_before else x[2], x[3]) for x in lst] for c, lst in pop.items()}
        sub = {c: [(x[0], x[1], 0.0 if x[0] in seen_before else x[2], x[3]) for x in lst] for c, lst in sub.items()}
    # A fully drawn (boosted to weight 0) category or subclass cannot be picked; this only
    # happens once a hand list is drained, so it never affects older seeds.
    for c in CW:
        if not sum(x[2] for x in pop[c]):
            CW[c] = 0.0
    for c in EW:
        if not sum(x[2] for x in sub[c]):
            EW[c] = 0.0
    cats = list(CW)
    ctot = sum(CW.values())
    etot = sum(EW.values())

    # Exact single-draw probability of each card id under the mixture.
    p_of = {}
    for c in cats:
        t = sum(x[2] for x in pop[c])
        for x in pop[c] if t else ():
            p_of[x[0]] = p_of.get(x[0], 0.0) + strata.get("existence", 0) / stot * CW[c] / ctot * x[2] / t
    for s, lst in sub.items():
        t = sum(x[2] for x in lst)
        for x in lst if t else ():
            p_of[x[0]] = p_of.get(x[0], 0.0) + strata.get("expensive", 0) / stot * EW[s] / etot * x[2] / t

    rng = random.Random(args.seed)
    draws, seen = [], set()
    tries = 0
    while len(draws) < args.n and tries < 100 * args.n:
        tries += 1
        # Only consume a random number for the stratum when there is a choice,
        # so '--strata existence' replays the original batch-1 sequence.
        stratum = list(strata)[0] if len(strata) == 1 else weighted_pick(rng, list(strata), lambda s: strata[s])
        if stratum == "existence":
            cat = weighted_pick(rng, cats, lambda c: CW[c])
            cid, label, w, note = weighted_pick(rng, pop[cat], lambda x: x[2])
        else:
            cat = weighted_pick(rng, list(EW), lambda c: EW[c])
            cid, label, w, note = weighted_pick(rng, sub[cat], lambda x: x[2])
        if cid in seen or "non-exist" in note:  # without replacement; retracted states rejected
            continue
        seen.add(cid)
        draws.append((len(draws) + 1, cid, stratum, cat, label, "%.6g" % w, "%.3g" % p_of[cid],
                      expensive_tags(cid, sub_ids), note))

    out = args.out or os.path.join(HERE, "draws-%d.csv" % args.seed)
    with open(out, "w", newline="") as f:
        f.write("# sampler: nuclear/cards/samples/sample.py --seed %d --n %d --strata %s%s\n" % (args.seed, args.n, args.strata, ((" --boost-holes %g" % args.boost_holes) if args.boost_holes else "") + ((" --focus %s" % args.focus) if args.focus else "") + ((" --anion-weight %g" % args.anion_weight) if args.anion_weight else "") + (" --hand-only" if args.hand_only else "") + (" --no-repeat" if args.no_repeat else "")))
        if args.boost_holes:
            f.write("# boost-holes: counts come from draws-<seed>.csv logs with seed < %d only, so this file replays exactly; see coverage.py\n" % args.seed)
        f.write("# input ground-states.csv sha256=%s\n" % sha256(GROUND))
        f.write("# input nubase_4.mas20.txt sha256=%s%s\n" % (sha256(NUBASE), "" if have_nb else " (fallback isomer list used)"))
        f.write("# p_draw = probability of this card on a single draw under these strata (before de-duplication)\n")
        f.write("# expensive_tags = every 'expensive' subclass the card belongs to, whichever stratum drew it\n")
        wr = csv.writer(f)
        wr.writerow(["draw", "card_id", "stratum", "category", "label", "weight_in_category", "p_draw",
                     "expensive_tags", "note"])
        wr.writerows(draws)
    for d in draws:
        print("%2d  %-24s %-9s %-15s %-34s p=%-9s %s" % (d[0], d[1], d[2], d[3], d[4], d[6], d[7]))
    print("wrote", os.path.relpath(out))
    for c in cats:
        print("# existence/%-15s %7d patterns  total weight %.3f" % (c, len(pop[c]), sum(x[2] for x in pop[c])), file=sys.stderr)
    for c in sub:
        print("# expensive/%-15s %7d patterns  total weight %.3f" % (c, len(sub[c]), sum(x[2] for x in sub[c])), file=sys.stderr)


if __name__ == "__main__":
    main()
