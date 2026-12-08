"""Build allowed β−/β+ phase-space tables from AME2020 and ENSDF endpoints."""
import argparse
from functools import lru_cache
from hashlib import sha256
import math
from pathlib import Path
import re
import urllib.request
import zipfile
from io import BytesIO

import numpy as np

from common import HERE, measured_properties, measured_value, observed_branch, write_csv

ME_KEV = 510.99895069  # CODATA 2022
HBARC_KEV_FM = 197326.9804
ALPHA = 1 / 137.035999177
FERMI_SOURCE = "Hayen-et-al-2018-eq6"
ENSDF_SOURCE = "ENSDF-201201"
ENSDF_BASE = "https://www.nndc.bnl.gov/ensdfarchivals/distributions/dist20/"
ENSDF_PINS = {
    "099": "08ceb382620db8dff52ae1a9362243f6d75fc92eb85ea10c40e19c6715b42134",
    "199": "e9de1acbd1bcdab309f731b5271bc136891296acd3d5d3dfe4df939b9cfd365b",
    "300": "b87a08b80ff3e0eebee2f15fcaf7f6c051736c5eea38ea5bc3b3014c1ce152ea",
}
# Lanczos approximation with g=7, for Re(z) >= 1/2.
LANCZOS = (
    0.99999999999980993, 676.5203681218851, -1259.1392167224028,
    771.32342877765313, -176.61502916214059, 12.507343278686905,
    -0.13857109526572012, 9.984369578019572e-6, 1.5056327351493116e-7,
)
ELEMENTS = ("n h he li be b c n o f ne na mg al si p s cl ar k ca sc ti v cr mn fe co ni cu "
            "zn ga ge as se br kr rb sr y zr nb mo tc ru rh pd ag cd in sn sb te i xe cs ba la "
            "ce pr nd pm sm eu gd tb dy ho er tm yb lu hf ta w re os ir pt au hg tl pb bi po "
            "at rn fr ra ac th pa u np pu am cm bk cf es fm md no lr rf db sg bh hs mt ds rg "
            "cn nh fl mc lv ts og").split()
NUCLIDE = re.compile(r"(\d{1,3})([A-Z]{1,2})$")
DATASET = re.compile(r"^\s*\d{1,3}[A-Z]{1,2}\s+(B-|B\+|EC)(?:[234]?[NPADT])? DECAY\b")
NUBASE_MODES = {
    "-": ("B-", "B-n", "B-2n", "B-3n", "B-4n", "B-p", "B-A", "B-d", "B-t", "B-SF"),
    "+": ("B+", "e+", "EC+B+", "B+p", "B+2p", "B+3p", "B+A", "B+pA", "B+SF"),
}


@lru_cache
def quadrature(order):
    x, w = np.polynomial.legendre.leggauss(order)
    return (x + 1) / 2, w / 2


def allowed_f(endpoint_keV, daughter_z, mass_number, decay, order=96):
    """Continuum f for a kinetic endpoint; decay is '-' for electron, '+' for positron."""
    if decay not in ("-", "+"):
        raise ValueError("decay must be '-' or '+'")
    if endpoint_keV <= 0:
        return 0.0
    nodes, weights = quadrature(order)
    q = endpoint_keV / ME_KEV
    # Square substitution removes the square-root threshold at the lower endpoint.
    fractions = nodes ** 2
    kinetic = q * fractions
    w = 1 + kinetic
    p = np.sqrt(kinetic * (kinetic + 2))
    az = ALPHA * daughter_z * (1 if decay == "-" else -1)
    gamma = math.sqrt(1 - az * az)
    radius = 1.2 * mass_number ** (1 / 3) * ME_KEV / HBARC_KEV_FM
    eta = az * w / p
    arg = gamma + 1j * eta
    series = LANCZOS[0] + sum(c / (arg + index - 1)
                              for index, c in enumerate(LANCZOS[1:], 1))
    t = arg + 6.5
    # Combine exp(πη) and |Γ| analytically to avoid cancellation at p → 0.
    phase = 2 * np.abs(eta) * np.arctan2(t.real, np.abs(eta))
    if az < 0:
        phase += 2 * math.pi * eta
    log_gamma2_coulomb = (
        math.log(2 * math.pi) + (2 * gamma - 1) * np.log(np.abs(t)) + phase
        - 2 * t.real + 2 * np.log(np.abs(series))
    )
    log_fermi = (math.log(4) + (2 * gamma - 2) * np.log(2 * p * radius)
                 + log_gamma2_coulomb - 2 * math.lgamma(2 * gamma + 1))
    return float(2 * q * np.dot(weights, nodes * np.exp(log_fermi) * p * w * (q * (1 - fractions)) ** 2))


def f_columns(endpoint, z, a, decay, endpoint_unc=None):
    f = allowed_f(endpoint, z, a, decay)
    lo = hi = ""
    if endpoint_unc is not None:
        lo = f"{allowed_f(endpoint - endpoint_unc, z, a, decay):.9g}"
        hi = f"{allowed_f(endpoint + endpoint_unc, z, a, decay):.9g}"
    return f"{f:.9g}", f"{math.log10(f):.8f}" if f > 0 else "", lo, hi, FERMI_SOURCE


def ground_rows():
    modes = {sign: tuple(f"branch[{mode}]" for mode in entries)
             for sign, entries in NUBASE_MODES.items()}
    props = measured_properties(
        {"q_beta_minus", "q_ec"}.union(*(set(values) for values in modes.values()))
    )
    for card_id, ground in props.items():
        elements = card_id.split("-")
        if len(elements) != 3:
            continue
        z, n = map(int, elements[1:])
        for sign, qkey, dz in (("-", "q_beta_minus", z + 1), ("+", "q_ec", z - 1)):
            q = ground.get(qkey)
            tags = [name[7:-1] for name in modes[sign] if observed_branch(ground.get(name))]
            if not tags or not measured_value(q):
                continue
            endpoint = float(q["value"]) - (2 * ME_KEV if sign == "+" else 0)
            if endpoint <= 0:
                continue
            unc = float(q["unc"]) if q["unc"] else None
            yield (card_id, z, n, f"nuc-{dz}-{z+n-dz}", f"B{sign}", ";".join(tags), q["value"],
                   q["unc"], f"{endpoint:.8f}", q["source_id"], "nubase2020",
                   *f_columns(endpoint, dz, z + n, sign, unc))


def ensdf_files(archive_dir):
    for limit, digest in ENSDF_PINS.items():
        filename = f"ensdf_201201_{limit}.zip"
        if archive_dir is None:
            with urllib.request.urlopen(ENSDF_BASE + filename, timeout=30) as response:
                data = response.read()
        else:
            data = (archive_dir / filename).read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"SHA-256 mismatch for {filename}")
        with zipfile.ZipFile(BytesIO(data)) as archive:
            for name in sorted(archive.namelist()):
                if re.fullmatch(r"ensdf\.\d{3}", name):
                    yield name, archive.read(name).decode("ascii", errors="replace")


def number(token):
    """ENSDF numeric field; limits and band offsets deliberately stay unresolved."""
    try:
        value = float(token)
    except ValueError:
        return None
    return value if math.isfinite(value) else None


def uncertainty(value, digits):
    if not digits.isdigit() or number(value) is None:
        return None
    scale = re.fullmatch(r"[+-]?\d*(?:\.(\d*))?(?:[Ee]([+-]?\d+))?", value)
    if scale is None:
        return None
    return int(digits) * 10.0 ** (int(scale[2] or 0) - len(scale[1] or ""))


def card(nucid):
    nuclide = NUCLIDE.fullmatch(nucid.strip())
    if nuclide is None:
        return None
    a, element = int(nuclide[1]), nuclide[2].lower()
    if element == "nn" or (a, element) == (1, "n"):
        z = 0
    elif element in ELEMENTS[1:]:
        z = ELEMENTS.index(element, 1)
    else:
        return None
    if z > a:
        return None
    return f"nuc-{z}-{a-z}", a, z


def datasets(text):
    records = []
    start = 0
    for line_no, line in enumerate(text.splitlines(), 1):
        if line.strip():
            if not records:
                start = line_no
            records.append(line.ljust(80))
        elif records:
            yield start, records
            records = []
    if records:
        yield start, records


def ensdf_rows(archive_dir):
    for filename, text in ensdf_files(archive_dir):
        for start, records in datasets(text):
            header = records[0]
            dsid = header[9:39].strip()
            mode = DATASET.match(dsid)
            if header[5:9].strip() or mode is None:
                continue
            sign = "-" if mode[1] == "B-" else "+"
            parents = [line for line in records if line[5:9] == "  P "]
            if len(parents) != 1:
                continue
            parent = parents[0]
            parent_id, daughter_id = card(parent[:5]), card(header[:5])
            if parent_id is None or daughter_id is None:
                continue
            pid, a, z = parent_id
            did, da, dz = daughter_id
            if (da, dz) != (a, z + (1 if sign == "-" else -1)):
                continue  # β-delayed particles ending in a different nucleus.
            ep, q = parent[9:19].strip(), parent[64:74].strip()
            q_unc = uncertainty(q, parent[74:76].strip())
            parent_ex, q_value = number(ep), number(q)
            level = None
            for line_no, line in enumerate(records, start):
                if line[5:9] == "  L ":
                    level = line
                    continue
                if line[5:9] != ("  B " if sign == "-" else "  E "):
                    continue
                intensity = line[21:29].strip()
                logft, logft_unc = line[41:49].strip(), line[49:55].strip()
                ib = number(intensity)
                if ib is None or ib <= 0 or line[29:31].strip() in {"LT", "LE"} or line[79] == "S":
                    continue  # E records with EC only and upper limits are not observed β+.
                lev = level[9:19].strip() if level is not None else ""
                level_ex = number(lev)
                # B and E endpoint fields correspond to kinetic β− or available EC energy.
                reported = line[9:19].strip()
                energy = number(reported)
                e_unc = uncertainty(reported, line[19:21].strip())
                endpoint_source = "ENSDF-reported"
                if energy is None and None not in (q_value, parent_ex, level_ex):
                    energy = q_value + parent_ex - level_ex
                    endpoint_source = "ENSDF-Q-plus-parent-minus-daughter"
                    errors = (q_unc, uncertainty(ep, parent[19:21].strip()),
                              uncertainty(lev, level[19:21].strip()))
                    # Exact zero ground-state energy needs no reported uncertainty.
                    e_unc = (math.hypot(*(error or 0 for error in errors))
                             if errors[0] is not None
                             and (errors[1] is not None or parent_ex == 0)
                             and (errors[2] is not None or level_ex == 0) else None)
                if energy is None:
                    continue
                endpoint = energy - (2 * ME_KEV if sign == "+" else 0)
                if endpoint <= 0:
                    continue
                yield (pid, did, a, z, dz, f"B{sign}", ep, lev, f"{endpoint:.8f}",
                       f"{e_unc:.8g}" if e_unc is not None else "", endpoint_source,
                       intensity, line[29:31].strip(), logft, logft_unc,
                       line[77:79].strip(), line[79].strip(),
                       dsid, header[65:74].strip(), header[74:80].strip(),
                       f"{filename}:{line_no}", ENSDF_SOURCE,
                       *f_columns(endpoint, dz, a, sign, e_unc))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ensdf-dir", type=Path, help="read pinned ZIP files from disk instead of downloading")
    args = parser.parse_args()
    phase = "f log10_f f_endpoint_minus_unc f_endpoint_plus_unc phase_space_source"
    branches = list(ensdf_rows(args.ensdf_dir))
    write_csv(
        HERE / "beta_ground_endpoints.csv",
        "parent_id Z N daughter_id decay nubase_observed_modes q_atomic_keV q_unc_keV "
        f"endpoint_keV q_source mode_source {phase}",
        sorted(ground_rows(), key=lambda row: (row[1], row[2], row[4])),
    )
    write_csv(
        HERE / "beta_branches.csv.gz",
        "parent_id daughter_id A parent_Z daughter_Z decay parent_excitation_keV daughter_excitation_keV "
        "endpoint_keV endpoint_unc_keV endpoint_source ensdf_ib_as_printed ensdf_ib_unc_as_printed "
        "ensdf_logft ensdf_logft_unc_as_printed ensdf_forbiddenness ensdf_quality_flag dataset nsc_reference "
        f"evaluation_date source_record decay_source {phase}",
        branches,
    )


if __name__ == "__main__":
    main()
