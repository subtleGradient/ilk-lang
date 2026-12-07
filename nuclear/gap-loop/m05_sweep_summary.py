"""Summarise the lap-1 M05 numerical sweep.

    python3 -B nuclear/gap-loop/m05_sweep_summary.py lap1-work/m05-*.txt

Per printout: Sigma_crit lines, Stage 3B gate, and *model-only* values of every Stage 2 core,
Stage 3A row, 3B step and Stage 4 half-life (convergence = model minus the author-setting model;
no measured value is involved). Gaps to measurement come only from ledger.py --split dev --m05.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import ledger  # noqa: E402


def model_values(path):
    st2, st3, st3b, hl = ledger.parse_m05(path)
    txt = open(path).read()
    v = {}
    for k, d in st2.items():
        v[f"S2 {k} E_C3"] = d["E_C3"]
        v[f"S2 {k} E_IE4"] = d["E_IE4"]
        v[f"S2 {k} rE"] = d["rE"]
    for r in st3:
        v[f"S3A {r['sys']} {r['orb']}"] = r["mod"]
    for k, (mod, _) in st3b.items():
        v[f"S3B {k} M/A"] = mod
    for nm, mod, _ in hl:
        v[f"S4 {nm} T1/2"] = mod
    m = re.search(r"Sigma_crit\(B_2n\) = ([\d.]+) vs Sigma_crit\(B_2p\) = ([\d.]+)", txt)
    if m:
        v["Sigma_crit 2n"], v["Sigma_crit 2p"] = float(m.group(1)), float(m.group(2))
    for m in re.finditer(r"Sigma_surf\((2[np])\) = ([\d.]+) .*?E_2[np]\^int = ([+-][\d.]+)", txt):
        v[f"S3B Sigma_surf {m.group(1)}"] = float(m.group(2))
        v[f"S3B E_int {m.group(1)}"] = float(m.group(3))
    m = re.search(r"dE\(-2p, 0f7/2\^-2\) = ([+-][\d.]+) MeV \| Step 2 .*?= ([+-][\d.]+) MeV", txt)
    if m:
        v["S3B step1 dE"], v["S3B step2 dE"] = float(m.group(1)), float(m.group(2))
    meta = [l for l in txt.splitlines() if l.startswith("# {")]
    return v, (json.loads(meta[-1][2:]) if meta else {})


def main(paths):
    base = [p for p in paths if "e4-p22-s18" in p]
    vb, _ = model_values(base[0]) if base else ({}, {})
    out = {}
    for p in paths:
        v, meta = model_values(p)
        d = {k: (round(x - vb[k], 6) if k in vb and k.startswith(("S2", "S3", "Sigma")) else None) for k, x in v.items()}
        dev = subprocess.run([sys.executable, "-B", str(HERE / "ledger.py"), "--split", "dev", "--m05", p],
                             capture_output=True, text=True, check=True).stdout
        m05rows = [l for l in dev.splitlines() if l.startswith("| M05")]
        out[Path(p).name] = dict(meta=meta, model=v, shift_vs_author=d, dev_rows=m05rows)
        print(f"\n### {Path(p).name}  {meta.get('wall_s')} s on {meta.get('host')}")
        for k in sorted(v):
            s = d.get(k)
            if s is not None and abs(s) > 0:
                print(f"  {k:45s} {v[k]:+12.5g}   shift {s:+.4g}")
        for l in m05rows:
            print("  " + l)
    json.dump(out, open(HERE / "lap1-work" / "m05-sweep-summary.json", "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1:])
