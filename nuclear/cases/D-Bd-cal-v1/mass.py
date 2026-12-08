"""Evaluated nuclear mass closure. Invoked only by a gated worker."""
from fractions import Fraction as Q
import re
import tomllib
from sources import REFS, REF_SHA, require, sha

NAMES = ("mp_u", "mn_u", "md_u", "u_MeV")


def inputs(batch):
    from evidence import fallback
    fallback(batch)
    raw = REFS.read_bytes()
    require(sha(raw) == REF_SHA, "mass edition mismatch")
    # Decode only authorized tables; the worker never parses EBd.
    tables = {}
    for name in NAMES:
        pattern = rb"(?ms)^\[ref\.codata22\." + name.encode() + rb"\]\n(.*?)(?=^\[ref\.|\Z)"
        match = re.search(pattern, raw)
        require(match is not None, "missing mass table")
        tables[name] = tomllib.loads(match[1].decode())
    return tables


def closure(tables):
    require(set(tables) == set(NAMES), "unexpected mass inputs")
    exact, uncertainty = [], []
    for name in NAMES:
        rec = tables[name]
        require(rec["unit"] == ("MeV" if name=="u_MeV" else "u"), "wrong mass/input dimension")
        exact.append(Q(rec["value"].replace(" ", "")))
        uncertainty.append(Q(rec["uncertainty"].replace(" ", "")))
    require(all(x>0 for x in exact) and all(u>=0 for u in uncertainty), "invalid mass data")
    p,n,d,unit = exact
    # Independent dimension route: expand rest energies in eV one by one,
    # subtract there and only then convert eV -> keV.
    s, q = p+n-d, 1000*unit
    reference = (p*unit*10**6 + n*unit*10**6 - d*unit*10**6)/1000
    require(q*s == reference and s>0, "dimension/closure mismatch")
    fp, fn, fd, fu = map(float, exact)
    b = (fp+fn-fd)*(fu*1000)
    error = abs(Q(b)-reference)
    require(error <= Q(1,10**6), "arithmetic discrepancy >0.001 eV")
    up, un, ud, uu = uncertainty
    margin = 2*(abs(q)*(up+un+ud) + abs(s)*uu*1000) + error
    return dict(B_keV=b, B_hex=b.hex(), exact_keV=str(reference), b_M_keV=str(error),
                margin_without_reference_keV=str(margin),
                counts={"forward": {"add":1, "sub":1, "mul":2}, "setup":{}},
                forward_gas=4, setup_gas=0)
