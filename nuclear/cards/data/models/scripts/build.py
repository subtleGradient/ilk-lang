"""Turn the published model tables in ../raw/ into long-format card CSVs.

Usage: python3 -I scripts/build.py            (from nuclear/cards/data/models/)

Writes <model>.csv (schema.md section 3 header) and sources.csv next to this
directory. Every row is label=conventional, source_id=model:<NAME>. The raw files are
checked against raw/manifest.csv before parsing. See ../README.md for conventions.
"""
import csv
import gzip
import hashlib
import io
import zipfile
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
RAW = HERE / "raw"
HEADER = ["card_id", "property", "value", "unc", "unit", "label", "source_id", "note_id", "flags"]

# AME2020 (Wang et al., CPC 45 030003) mass excesses of 1H and n, keV
D_H = Decimal("7288.971064")
D_N = Decimal("8071.31806")


def e_el(z):
    """Total electron binding energy of a neutral atom minus Z hydrogen ionisations, keV.
    Lunney, Pearson, Thibault, RMP 75 (2003) 1021, eq. (A4); the Z*13.6057 eV term makes
    the correction exactly zero for hydrogen-like bookkeeping against M(1H)."""
    return (14.4381 * z ** 2.39 + 1.55468e-6 * z ** 5.35) / 1000.0 - z * 0.0136057


# ---------------------------------------------------------------- raw access
MANIFEST = {r["file"]: r for r in csv.DictReader(open(RAW / "manifest.csv"))}


def raw_bytes(name):
    path = RAW / name
    data = path.read_bytes()
    if MANIFEST[name]["gzipped"] == "yes":
        data = gzip.decompress(data)
    sha = hashlib.sha256(data).hexdigest()
    if sha != MANIFEST[name]["sha256"]:
        raise SystemExit(f"sha256 mismatch for {name}")
    return data


def raw_text(name):
    return raw_bytes(name).decode("latin-1")


def zip_member(name):
    z = zipfile.ZipFile(io.BytesIO(raw_bytes(name)))
    (member,) = z.namelist()
    return z.read(member).decode("latin-1")


# ---------------------------------------------------------------- formatting
def mev_to_kev(s):
    """Exact decimal MeV string -> keV string, keeping the printed precision."""
    d = Decimal(s.replace("+", "")) * 1000
    return format(abs(d) if d == 0 else d, "f")


def card(z, n):
    return f"nuc-{z}-{n}"


def ba_from_mass_excess(z, n, delta_kev):
    """AME-convention binding energy per nucleon (keV) from an atomic mass excess (keV)."""
    a = z + n
    return (z * D_H + n * D_N - Decimal(str(delta_kev))) / a


def half_spin(x):
    f = Fraction(abs(float(x))).limit_denominator(2)
    return f"{f.numerator}/{f.denominator}" if f.denominator == 2 else str(f.numerator)


class Out:
    def __init__(self, source_id):
        self.source_id = source_id
        self.rows = []

    def add(self, z, n, prop, value, unit, flags=(), unc="", note_id=""):
        self.rows.append([card(z, n), prop, value, unc, unit, "conventional", self.source_id,
                          note_id, ";".join(f for f in flags if f)])

    def mass(self, z, n, delta_kev_str, flags=()):
        """mass_excess plus AME-convention binding_energy_per_nucleon from it."""
        self.add(z, n, "mass_excess", delta_kev_str, "keV", flags)
        if z + n >= 2:
            ba = ba_from_mass_excess(z, n, delta_kev_str)
            self.add(z, n, "binding_energy_per_nucleon", f"{ba:.3f}", "keV",
                     flags)

    def write(self, stem):
        self.rows.sort(key=lambda r: (int(r[0].split("-")[1]), int(r[0].split("-")[2]), r[1]))
        with open(HERE / f"{stem}.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(HEADER)
            w.writerows(self.rows)
        return len(self.rows)


# ---------------------------------------------------------------- FRDM(2012)
def frdm2012():
    """Möller, Sierk, Ichikawa, Sagawa, ADNDT 109-110 (2016) 1, supplement tabmas2012.dat.
    Columns (fixed width 3*I5 then 16*F10): Z N A eps2 eps3 eps4 eps6 beta2 beta3 beta4 beta6
    E_s+p E_mic E_bind M_th M_exp(AME2003) sigma_exp E_mic^FL M_th^FL, MeV."""
    frdm, frldm = Out("model:FRDM2012"), Out("model:FRLDM2012")
    names = ["eps2", "eps3", "eps4", "eps6", "beta2", "beta3", "beta4", "beta6",
             "Esp", "Emic", "Ebind", "Mth", "Mexp", "sexp", "EmicFL", "MthFL"]
    text = zip_member("frdm2012-supplement-mmc1.zip")
    for line in text.splitlines():
        if not line.strip():
            continue
        z, n, a = int(line[0:5]), int(line[5:10]), int(line[10:15])
        assert z + n == a, line
        f = {k: line[15 + 10 * i: 25 + 10 * i].strip() for i, k in enumerate(names)}
        fit = ["exp_in_fit_base"] if f["Mexp"] else []
        frdm.mass(z, n, mev_to_kev(f["Mth"]), fit)
        for k in ["eps2", "eps3", "eps4", "eps6"]:
            frdm.add(z, n, f"deformation_epsilon{k[3:]}", f[k], "1")
        for k in ["beta2", "beta3", "beta4", "beta6"]:
            frdm.add(z, n, f"deformation_beta{k[4:]}", f[k], "1")
        frdm.add(z, n, "shell_plus_pairing_correction", mev_to_kev(f["Esp"]), "keV")
        frdm.add(z, n, "microscopic_energy", mev_to_kev(f["Emic"]), "keV")
        frldm.mass(z, n, mev_to_kev(f["MthFL"]), fit)
        # consistency: tabulated E_bind equals Z*D_H + N*D_n - M_th (AME2003-era constants)
        eb = z * 7.28897 + n * 8.07132 - float(f["Mth"])
        assert abs(eb - float(f["Ebind"])) < 0.02, (z, n, eb, f["Ebind"])
    return {"frdm2012": frdm, "frldm2012": frldm}


def frdm2012_decay():
    """Möller, Mumpower, Kawano, Myers, ADNDT 125 (2019) 1 supplementary files.
    Formats from the paper's Appendix B (OSTI 1460654)."""
    out = Out("model:FRDM2012-QRPA-HF")
    # beta-minus half-lives (GT + phenomenological ff), format (I5,I4,F20.5): Z N T(s)
    for line in zip_member("frdm2012-decay-mmc5-tbminus.zip").splitlines():
        if line.strip():
            z, n, t = line.split()
            if float(t) < 9.9e11:  # 999999995904 (1e12 in single precision) is a no-value sentinel
                out.add(int(z), int(n), "partial_half_life[B-]", t, "s")
    # EC/beta+ half-lives (GT only), (I5,I5,F20.5): Z A T(s)
    for line in zip_member("frdm2012-decay-mmc4-tec.zip").splitlines():
        if line.strip():
            z, a, t = line.split()
            out.add(int(z), int(a) - int(z), "partial_half_life[B+/EC]", t, "s")
    # alpha: (3I5,2E20.10) Z N A Q(MeV) log10T T(s)
    for line in zip_member("frdm2012-decay-mmc6-alpha.zip").splitlines():
        if not line.strip():
            continue
        z, n, a, q, lt, t = line.split()
        z, n = int(z), int(n)
        out.add(z, n, "q_alpha", mev_to_kev(q), "keV")
        if float(q) > 0 and float(lt) < 29:  # 1e30 s is the file's "no decay" sentinel
            out.add(z, n, "partial_half_life[A]", f"{float(t):.6g}", "s")
    # delayed neutrons (BeoH 3.5.0 QRPA+HF)
    pn = zip_member("frdm2012-decay-mmc3-pn.zip").splitlines()
    start = next(i for i, l in enumerate(pn) if l.startswith("====")) + 1
    for line in pn[start:]:
        p = line.split()
        if not p:
            continue
        z, n = int(p[0]), int(p[1])
        q_src = ["q_from_ame2012"] if p[16] == "1" else ["q_from_frdm2012"]
        for j in range(11):
            v = Decimal(p[3 + j])
            if 1 <= j <= 3 or (j > 3 and v != 0):  # P0n = 100% - sum, omitted
                out.add(z, n, f"beta_delayed_neutron_probability[P{j}n]", format(v * 100, "f"),
                        "%", q_src)
        out.add(z, n, "beta_delayed_neutron_mean_energy", mev_to_kev(p[14]), "keV", q_src)
        out.add(z, n, "beta_delayed_neutron_multiplicity", p[15], "1", q_src)
    # pairing gaps (Lipkin-Nogami Delta + lambda2 shift), (I5,F8.3,I5,F8.3,I5): Z Dp N Dn A
    for line in zip_member("frdm2012-decay-mmc2-pairing.zip").splitlines():
        if line.strip():
            z, dp, n, dn, a = line.split()
            out.add(int(z), int(n), "pairing_gap_p[LN]", mev_to_kev(dp), "keV")
            out.add(int(z), int(n), "pairing_gap_n[LN]", mev_to_kev(dn), "keV")
    # spins: (I5,F7.1,I5,F7.1,I6,F10.1,F10.1,F10.2,F10.2)
    # Z Omega_p(def) N Omega_n(def) A Omega_p(sph) Omega_n(sph) eps2 eps3; sign = parity.
    for line in zip_member("frdm2012-decay-mmc1-spins.zip").splitlines():
        p = line.split()
        if not p:
            continue
        z, opd, n, ond, a, ops, ons, e2, e3 = p
        z, n = int(z), int(n)
        if z % 2 == 0 and n % 2 == 0:
            out.add(z, n, "spin_parity", "0+", "")
            continue
        if z % 2 == 1 and n % 2 == 1:
            continue  # only the two odd-particle Omegas are given; no total J
        deformed = abs(float(e2)) >= 0.15  # the paper's own rule for comparing with experiment
        om = float(opd if z % 2 else ond) if deformed else float(ops if z % 2 else ons)
        if om == 0:
            continue
        flags = ["deformed_assignment" if deformed else "spherical_assignment"]
        if deformed and float(e3) > 0:
            flags.append("parity_not_good_quantum_number")
        out.add(z, n, "spin_parity", half_spin(om) + ("-" if om < 0 else "+"), "", flags)
    return {"frdm2012-decay": out}


# ---------------------------------------------------------------- BRUSLIB
_AME = None


def ame2020_measured():
    """(Z, N) of AME2020 non-extrapolated masses, from the atlas copy of mass_1.mas20."""
    global _AME
    if _AME is None:
        gs = HERE.parents[2] / "atlas" / "ground-states.csv"
        _AME = {(int(r["Z"]), int(r["A"]) - int(r["Z"])) for r in csv.DictReader(open(gs))
                if r["mass_kind"] == "evaluated_non_extrapolated"}
    return _AME


def hfb24():
    """Goriely, Chamel, Pearson PRC 88 (2013) 024308 (BSk24 -> HFB-24), BRUSLIB hfb24-dat.
    Z A bet2 bet4 Rch Edef Sn Sp Qbet Mcal Mexp-Mcal Jexp Jth Pexp Pth; MeV, fm."""
    out = Out("model:HFB-24")
    for line in raw_text("bruslib-hfb24-dat.gz").splitlines():
        p = line.split()
        if len(p) != 15 or not p[0].isdigit():
            continue
        z, a = int(p[0]), int(p[1])
        n = a - z
        bet2, bet4, rch, edef, sn, sp, qb, mcal, dexp, jexp, jth, pexp, pth = p[2:]
        fit = ["exp_in_fit_base"] if dexp != "999.99" else []
        out.mass(z, n, mev_to_kev(mcal), fit)
        out.add(z, n, "deformation_beta2", bet2, "1")
        out.add(z, n, "deformation_beta4", bet4, "1")
        out.add(z, n, "charge_radius", rch, "fm")
        out.add(z, n, "deformation_energy", mev_to_kev(edef), "keV")
        for key, v in (("s_n", sn), ("s_p", sp), ("q_beta_minus", qb)):
            if v != "999.99":
                out.add(z, n, key, mev_to_kev(v), "keV")
        out.add(z, n, "spin_parity", half_spin(jth) + ("+" if pth == "1" else "-"), "")
    return {"hfb24": out}


def bskg3():
    """Grams, Ryssens, Scamps, Goriely, Chamel, EPJA 59 (2023) 270; BRUSLIB bskg03-dat.
    Columns documented at astro.ulb.ac.be/pmwiki/Brusslib/BSkG3; 99.99/999.99 = no value."""
    out = Out("model:BSkG3")
    cols = ["Z", "A", "bet2", "bet4", "Rch", "gamma", "Sn", "Sp", "Qbet", "Mcal", "dexp",
            "Jexp", "Jth", "Pexp", "Pth", "beta20", "beta22", "beta30", "beta32", "S2n", "S2p",
            "d3n", "d3p", "d5n", "d5p", "r4", "I1", "I2", "I3"]
    skipped_b4 = 0
    for line in raw_text("bruslib-bskg03-dat.gz").splitlines():
        if line.startswith("#") or not line.strip():
            continue
        f = dict(zip(cols, line.split()))
        z, a = int(f["Z"]), int(f["A"])
        n = a - z
        # the table's Mexp column also lists AME2020 '#' (systematics) values; the fit used
        # only the 2457 measured masses with Z,N >= 8, so mark from AME2020 itself.
        fit = ["exp_in_fit_base"] if (z, n) in ame2020_measured() and z >= 8 and n >= 8 else []
        out.mass(z, n, mev_to_kev(f["Mcal"]), fit)
        out.add(z, n, "deformation_beta2", f["bet2"], "1")
        if abs(float(f["bet4"])) <= 1:
            out.add(z, n, "deformation_beta4", f["bet4"], "1")
        else:
            skipped_b4 += 1
        out.add(z, n, "deformation_gamma", f["gamma"], "deg")
        for k in ["beta30", "beta32"]:  # beta20/beta22 are beta2 and gamma again; octupole only if nonzero
            if float(f[k]) != 0:
                out.add(z, n, f"deformation_{k}", f[k].replace("+", ""), "1")
        out.add(z, n, "charge_radius", f["Rch"], "fm")
        out.add(z, n, "charge_radius_r4", f["r4"], "fm")
        for key, k in (("s_n", "Sn"), ("s_p", "Sp"), ("q_beta_minus", "Qbet"), ("s_2n", "S2n"),
                       ("s_2p", "S2p")):
            if f[k].lstrip("+") not in ("999.99", "99.99"):
                out.add(z, n, key, mev_to_kev(f[k]), "keV")
        out.add(z, n, "spin_parity", half_spin(f["Jth"]) + ("+" if f["Pth"] == "+1" else "-"), "")
    print("BSkG3: dropped", skipped_b4, "beta4 values with |beta4|>1 (table artefact)")
    return {"bskg3": out}


# ---------------------------------------------------------------- Wang et al.
def ws4():
    """Wang, Liu, Wu, Meng, PLB 734 (2014) 215. WS4.txt: A Z beta2 beta4 beta6 Esh Edef Eexp
    Eth Mexp Mth (MeV); Eexp = 0 means no AME2012 datum. WS4_RBF.txt: A Z WS4 WS4+RBF."""
    ws, rbf = Out("model:WS4"), Out("model:WS4+RBF")
    for line in raw_text("imqmd-WS4.txt.gz").splitlines():
        p = line.split()
        if len(p) != 11 or not p[0].isdigit():
            continue
        a, z = int(p[0]), int(p[1])
        n = a - z
        b2, b4, b6, esh, edef, eexp, eth, mexp, mth = p[2:]
        fit = ["exp_in_fit_base"] if float(eexp) != 0 else []
        ws.mass(z, n, mev_to_kev(mth), fit)
        for k, v in (("2", b2), ("4", b4), ("6", b6)):
            ws.add(z, n, f"deformation_beta{k}", v, "1")
        ws.add(z, n, "shell_correction", mev_to_kev(esh), "keV")
        ws.add(z, n, "deformation_energy", mev_to_kev(edef), "keV")
    for line in raw_text("imqmd-WS4_RBF.txt.gz").splitlines():
        p = line.split()
        if len(p) != 4 or not p[0].isdigit():
            continue
        a, z = int(p[0]), int(p[1])
        rbf.mass(z, a - z, mev_to_kev(p[3]))
    return {"ws4": ws, "ws4-rbf": rbf}


def dz28():
    """Duflo & Zuker 28-parameter formula (PRC 52 (1995) R23), tabulated with the RBF+GK
    correction by Wang & Liu, PRC 84 (2011) 051303(R): A, Z, B(DZ28), B(DZ28+RBF) in MeV.
    B is the AME-convention (atomic) binding energy; mass excess = Z*D_H + N*D_n - B."""
    dz, rbf = Out("model:DZ28"), Out("model:DZ28+RBF")
    for line in raw_text("imqmd-DZ28_RBF.txt.gz").splitlines():
        p = [x for x in line.replace(",", " ").split()]
        if len(p) != 4 or not p[0].isdigit():
            continue
        a, z = int(p[0]), int(p[1])
        n = a - z
        for o, b in ((dz, p[2]), (rbf, p[3])):
            delta = z * D_H + n * D_N - Decimal(b) * 1000
            o.mass(z, n, format(delta, "f"))
    return {"dz28": dz, "dz28-rbf": rbf}


def ws_rch():
    """Wang & Li, PRC 88 (2013) 011301(R): A Z rch(fm) from the WS* radius formula."""
    out = Out("model:WS*-rch")
    for line in raw_text("imqmd-WS_rch.txt.gz").splitlines():
        p = line.split()
        if len(p) != 3 or not p[0].isdigit():
            continue
        a, z = int(p[0]), int(p[1])
        out.add(z, a - z, "charge_radius", p[2], "fm")
    return {"ws-rch": out}


# ---------------------------------------------------------------- Mass Explorer / BMEX
BMEX = {
    # stem: (source_id, raw name)
    "massexplorer-skms": ("model:SkM*", "SKMS"),
    "massexplorer-skp": ("model:SkP", "SKP"),
    "massexplorer-sly4": ("model:SLy4", "SLY4"),
    "massexplorer-svmin": ("model:SV-min", "SV"),
    "massexplorer-unedf0": ("model:UNEDF0", "UNEDF0"),
    "massexplorer-unedf1": ("model:UNEDF1", "UNEDF1"),
    "massexplorer-unedf2": ("model:UNEDF2", "UNEDF2"),
    "massexplorer-d1m": ("model:D1M-HFB-meanfield", "D1M"),
    "massexplorer-bcpm": ("model:BCPM-HFB-meanfield", "BCPM"),
    "massexplorer-nl3star": ("model:NL3*", "NL3S"),
    "massexplorer-ddme2": ("model:DD-ME2", "ME2"),
    "massexplorer-ddmedelta": ("model:DD-MEdelta", "MEdelta"),
    "massexplorer-ddpc1": ("model:DD-PC1", "PC1"),
}


def massexplorer():
    """BMEX (successor of MassExplorer) model_csvs. BE = nuclear binding energy (MeV, positive);
    ChRad/MRad*/RMSrad* in fm; QDB2t total beta2; NSkin = r_n - r_p (fm)."""
    res = {}
    for stem, (sid, name) in BMEX.items():
        out = Out(sid)
        for r in csv.DictReader(io.StringIO(raw_text(f"bmex-{name}.csv.gz"))):
            if not r.get("BE"):
                continue
            z, n = int(float(r["Z"])), int(float(r["N"]))
            if z + n < 2:
                continue
            bnuc = Decimal(r["BE"]) * 1000
            odd = ["odd_entry_provenance_unverified"] if (z % 2 or n % 2) else []
            out.add(z, n, "nuclear_binding_energy", format(bnuc, "f"), "keV", odd)
            delta = z * D_H + n * D_N - bnuc - Decimal(f"{e_el(z):.3f}")
            out.mass(z, n, f"{delta:.3f}", odd)
            if r.get("ChRad"):
                out.add(z, n, "charge_radius", r["ChRad"], "fm")
            if r.get("QDB2t"):
                out.add(z, n, "deformation_beta2", r["QDB2t"], "1")
            for key, col in (("rms_point_proton_radius", "RMSradP"), ("rms_point_neutron_radius", "RMSradN"),
                             ("rms_point_proton_radius", "MRadP"), ("rms_point_neutron_radius", "MRadN"),
                             ("neutron_skin", "NSkin")):
                if r.get(col):
                    out.add(z, n, key, r[col], "fm")
        res[stem] = out
    return res


SOURCES = [
    ("model:FRDM2012", "P. Möller, A.J. Sierk, T. Ichikawa, H. Sagawa, At. Data Nucl. Data Tables 109-110 (2016) 1, doi:10.1016/j.adt.2015.10.002; supplement tabmas2012.dat",
     "https://ars.els-cdn.com/content/image/1-s2.0-S0092640X1600005X-mmc1.zip", "FRDM(2012)", "frdm2012-supplement-mmc1.zip"),
    ("model:FRLDM2012", "same paper as model:FRDM2012, FRLDM(2012) columns (macroscopic model suited to fission)",
     "https://ars.els-cdn.com/content/image/1-s2.0-S0092640X1600005X-mmc1.zip", "FRLDM(2012)", "frdm2012-supplement-mmc1.zip"),
    ("model:FRDM2012-QRPA-HF", "P. Möller, M.R. Mumpower, T. Kawano, W.D. Myers, At. Data Nucl. Data Tables 125 (2019) 1, doi:10.1016/j.adt.2018.03.003; supplementary files mmc1-mmc6",
     "https://ars.els-cdn.com/content/image/1-s2.0-S0092640X18300263-mmc{1-6}.zip", "FRDM(2012)+QRPA+HF (BeoH 3.5.0)", "frdm2012-decay-mmc5-tbminus.zip"),
    ("model:HFB-24", "S. Goriely, N. Chamel, J.M. Pearson, Phys. Rev. C 88 (2013) 024308 (BSk24); BRUSLIB table hfb24-dat",
     "https://www.astro.ulb.ac.be/bruslib/nucdata/hfb24-dat", "HFB-24", "bruslib-hfb24-dat.gz"),
    ("model:BSkG3", "G. Grams, W. Ryssens, G. Scamps, S. Goriely, N. Chamel, Eur. Phys. J. A 59 (2023) 270; BRUSLIB table bskg03-dat",
     "https://www.astro.ulb.ac.be/bruslib/nucdata/bskg03-dat", "BSkG3", "bruslib-bskg03-dat.gz"),
    ("model:WS4", "N. Wang, M. Liu, X. Wu, J. Meng, Phys. Lett. B 734 (2014) 215; table WS4.txt",
     "http://www.imqmd.com/mass/WS4.txt", "WS4 (2014-06-03)", "imqmd-WS4.txt.gz"),
    ("model:WS4+RBF", "N. Wang, M. Liu, X. Wu, J. Meng, Phys. Lett. B 734 (2014) 215; table WS4_RBF.txt (WS4 plus radial-basis-function correction fitted to AME2012)",
     "http://www.imqmd.com/mass/WS4_RBF.txt", "WS4+RBF", "imqmd-WS4_RBF.txt.gz"),
    ("model:DZ28", "J. Duflo, A.P. Zuker, Phys. Rev. C 52 (1995) R23 (28-parameter formula); table from N. Wang, M. Liu, Phys. Rev. C 84 (2011) 051303(R), DZ28_RBF.txt column B(DZ28)",
     "http://www.imqmd.com/mass/DZ28_RBF.txt", "DZ28 (table dated 2026-6-22)", "imqmd-DZ28_RBF.txt.gz"),
    ("model:DZ28+RBF", "N. Wang, M. Liu, Phys. Rev. C 84 (2011) 051303(R); DZ28_RBF.txt column B(DZ28+RBF) (local RBF + Garvey-Kelson correction fitted to measured masses)",
     "http://www.imqmd.com/mass/DZ28_RBF.txt", "DZ28+RBF", "imqmd-DZ28_RBF.txt.gz"),
    ("model:WS*-rch", "N. Wang, T. Li, Phys. Rev. C 88 (2013) 011301(R); table WS_rch.txt (four-parameter charge-radius formula using WS* deformations and shell corrections)",
     "http://www.imqmd.com/mass/WS_rch.txt", "WS* radius formula (2013-05-05)", "imqmd-WS_rch.txt.gz"),
]
BMEX_CIT = {
    "SKMS": "SkM* (Bartel et al., Nucl. Phys. A 386 (1982) 79)",
    "SKP": "SkP (Dobaczewski, Flocard, Treiner, Nucl. Phys. A 422 (1984) 103)",
    "SLY4": "SLy4 (Chabanat et al., Nucl. Phys. A 635 (1998) 231)",
    "SV": "SV-min (Klüpfel et al., Phys. Rev. C 79 (2009) 034310)",
    "UNEDF0": "UNEDF0 (Kortelainen et al., Phys. Rev. C 82 (2010) 024313)",
    "UNEDF1": "UNEDF1 (Kortelainen et al., Phys. Rev. C 85 (2012) 024304)",
    "UNEDF2": "UNEDF2 (Kortelainen et al., Phys. Rev. C 89 (2014) 054314)",
    "D1M": "Gogny D1M (Goriely et al., Phys. Rev. Lett. 102 (2009) 242501) HFB energies as served by BMEX; no beyond-mean-field correlation energy (see README)",
    "BCPM": "BCPM (Baldo, Robledo, Schuck, Viñas, Phys. Rev. C 87 (2013) 064305) HFB energies as served by BMEX (see README)",
    "NL3S": "NL3* (Lalazissis et al., Phys. Lett. B 671 (2009) 36); table of Agbemava et al., Phys. Rev. C 89 (2014) 054320",
    "ME2": "DD-ME2 (Lalazissis et al., Phys. Rev. C 71 (2005) 024312); table of Agbemava et al., Phys. Rev. C 89 (2014) 054320",
    "MEdelta": "DD-MEdelta (Roca-Maza et al., Phys. Rev. C 84 (2011) 054309); table of Agbemava et al., Phys. Rev. C 89 (2014) 054320",
    "PC1": "DD-PC1 (Nikšić, Vretenar, Ring, Phys. Rev. C 78 (2008) 034318); table of Agbemava et al., Phys. Rev. C 89 (2014) 054320",
}


def write_sources():
    rows = []
    for sid, cit, url, ed, raw in SOURCES:
        m = MANIFEST[raw]
        rows.append([sid, cit, url, ed, m["retrieved_utc"][:10], m["sha256"], f"raw/{raw}"])
    for stem, (sid, name) in BMEX.items():
        m = MANIFEST[f"bmex-{name}.csv.gz"]
        rows.append([sid, BMEX_CIT[name] + "; Skyrme tables: Erler et al., Nature 486 (2012) 509 (MassExplorer)" if name in ("SKMS", "SKP", "SLY4", "SV", "UNEDF0", "UNEDF1") else BMEX_CIT[name],
                     m["url"], "massexplorer/bmex-db@e13ecb2", m["retrieved_utc"][:10], m["sha256"],
                     f"raw/bmex-{name}.csv.gz"])
    with open(HERE / "sources.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["source_id", "citation", "url", "edition", "retrieved", "sha256", "notes"])
        w.writerows(rows)


def main():
    outs = {}
    for fn in (frdm2012, frdm2012_decay, hfb24, bskg3, ws4, dz28, ws_rch, massexplorer):
        outs.update(fn())
    for stem, out in outs.items():
        print(f"{stem}.csv", out.write(stem), "rows")
    write_sources()


if __name__ == "__main__":
    main()
