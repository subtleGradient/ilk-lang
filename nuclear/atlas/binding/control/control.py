"""Generate the pinned descriptive Geant4 control. Usage: python3 -B control.py CACHE OUTPUT"""
import csv
import hashlib
import json
import math
import re
import statistics
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from census import lifetime


def require(test, message):
    if not test:
        raise ValueError(message)


def classify(raw):
    token = raw.strip()
    if token in ("", "*"):
        return "unavailable", None
    if re.fullmatch(r"[+-]?[0-9]+#[0-9]*", token):
        return "estimated", float(token.replace("#", "."))
    require(re.fullmatch(r"[+-]?[0-9]+(?:\.[0-9]*)?", token), repr(raw))
    value = float(token)
    require(math.isfinite(value), repr(raw))
    return "non_extrapolated", value


def reference(cache, spec):
    files = {}
    for name, (_, pin) in spec["sources"].items():
        raw = (cache / name).read_bytes()
        require(hashlib.sha256(raw).hexdigest() == pin, name)
        files[name] = raw.decode().splitlines()
    ground = {}
    for line in files["nubase_4.mas20.txt"]:
        if line.startswith("#") or not line.strip() or line[7] != "0":
            continue
        key = int(line[4:7]), int(line[:3])
        require(key not in ground, key)
        t = line[69:78]
        ground[key] = dict(nuclide=line[11:16].strip(), lifetime_kind=lifetime(t.strip()),
                           lifetime_raw=t, unit_raw=line[78:80], lifetime_unc_raw=line[81:88])
    data = {}
    for line in files["mass_1.mas20.txt"][36:]:
        n, z, a = int(line[4:9]), int(line[9:14]), int(line[14:19])
        key = z, a
        require(n + z == a and key not in data, key)
        raw = line[54:67]
        kind, value = classify(raw)
        domain = a >= 2 and 0 < z < a
        status = kind if kind != "non_extrapolated" else ("scored" if domain else "outside_domain")
        data[key] = dict(Z=z, A=a, N=n, **ground[key], binding_raw=raw, binding_unc_raw=line[68:78],
                         binding_kind=kind, in_domain=int(domain), status=status,
                         ame_MeV_per_A=None if value is None else value / 1000)
    require(data.keys() == ground.keys(), "identity sets differ")
    for z, a, token in spec["fixtures_Z_A_binding_token"]:
        require(data[z,a]["binding_raw"].strip() == token, (z,a,token))
    return [data[k] for k in sorted(data)]


def model(a, z, c):
    n = a - z
    pairing = 1 - n % 2 - z % 2
    return (c["volume"] * a - c["surface"] * a**(2/3) - c["asymmetry"] * (a/2-z)**2/a
            - c["coulomb"] * z*z * a**(-1/3) + pairing*c["pairing"]/math.sqrt(a)) / a


def write_csv(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def summary(name, rows):
    counts = Counter(r["status"] for r in rows)
    signed = [r["residual_MeV_per_A"] for r in rows if r["status"] == "scored"]
    absolute = sorted(map(abs, signed))
    n = len(signed)
    return dict(A_band=name, census=len(rows), usable_reference=n+counts["outside_domain"],
                applicable_domain=sum(r["in_domain"] for r in rows), attempts=n, failures=0,
                scored=n, estimated=counts["estimated"], unavailable=counts["unavailable"],
                outside_domain_after_reference=counts["outside_domain"],
                mean_signed=statistics.mean(signed) if n else "NA",
                median_abs=statistics.median(absolute) if n else "NA",
                p90_abs=absolute[(9*n+9)//10-1] if n else "NA")


def chart(path, rows):
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 605">',
           '<title>Geant4 analytic control minus AME2020, MeV/nucleon</title>',
           '<rect width="840" height="605" fill="white"/><g font-family="sans-serif">',
           '<text x="25" y="26" font-size="20">Geant4 analytic control − AME2020 (MeV/nucleon)</text>',
           '<text x="25" y="50">2,548 scored control keys / 3,558 ground states; no upstream predictions shown.</text>']
    def text(x, y, s):
        svg.append(f'<text x="{x}" y="{y}" font-size="13">{s}</text>')
    for n in range(0, 181, 20):
        text(41+4*n, 562, n)
    for z in range(0, 121, 20):
        text(13, 544-4*z, z)
    text(12, 83, "Z")
    text(790, 562, "N")
    colors = ["#2166ac", "#92c5de", "#f4a582", "#b2182b", "#c4c4c4", "#252525"]
    for r in rows:
        v = r["residual_MeV_per_A"]
        if v is None:
            i = 5 if r["status"] == "outside_domain" else 4
        else:
            i = sum(v >= cut for cut in (-0.1, 0, 0.1))
        svg.append(f'<rect x="{42+4*r["N"]}" y="{539-4*r["Z"]}" width="3.8" height="3.8" fill="{colors[i]}"/>')
    for i, label in enumerate(("&lt; −0.1","[−0.1, 0)","[0, 0.1)","≥ 0.1","estimated","outside¹")):
        x = 15 + 114*i
        svg.append(f'<rect x="{x}" y="579" width="12" height="12" fill="{colors[i]}"/>')
        text(x+16, 590, label)
    text(690, 590, "¹ usable, outside domain")
    path.write_text("\n".join(svg + ["</g></svg>", ""]))


def main(cache, output):
    spec = json.loads((HERE/"binding-v1.json").read_text())
    rows = reference(cache, spec)
    bands = spec["bands_min_A"]
    groups = []
    for i, low in enumerate(bands):
        high = bands[i+1]-1 if i+1 < len(bands) else math.inf
        group = [r for r in rows if low <= r["A"] <= high]
        counts = [len(group), sum(r["binding_kind"] == "non_extrapolated" for r in group),
                  sum(r["status"] == "scored" for r in group)]
        require(counts == spec["expected_census_usable_scored"][i], (low, counts))
        groups.append((f"{low}-{high}" if math.isfinite(high) else f"{low}+", group))
    require(sum(r["status"] == "estimated" for r in rows) == 1008, "estimate count")
    for r in rows:
        v = model(r["A"], r["Z"], spec["coefficients"]) if r["status"] == "scored" else None
        r["control_MeV_per_A"] = v
        r["residual_MeV_per_A"] = None if v is None else v - r["ame_MeV_per_A"]
    output.mkdir(parents=True, exist_ok=True)
    write_csv(output/"chart.csv", rows)
    write_csv(output/"summary.csv", [summary(label, group) for label, group in [("all", rows), *groups]])
    chart(output/"chart.svg", rows)


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
