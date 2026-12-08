"""Read frozen radius receipts and exercise the empirical checkpoint (no refitting for deployment)."""

import argparse
import json
from statistics import median
from time import perf_counter

import numpy as np

from benchmark import FINAL, HERE, REPORT, checked, digest, load_winner, read_rows
from models import fit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--radius-only", required=True, action="store_true")
    parser.add_argument("--empirical-not-amt", required=True, action="store_true",
                        help="acknowledge the empirical chart is not an M05 prediction")
    parser.parse_args()
    physics = json.loads((HERE/"amt_receipt.json").read_text())
    rows = physics["rows"]
    fresh = [r for r in rows if r["core"] in physics["held_out"] and r["factor"] != 1]
    if not fresh:
        raise ValueError("no non-nominal held-aside geometries in M05 receipt")
    print(f"M05 radius operator · upstream {physics['pin']} · {physics['host']}")
    print("Fixed geometries only; these scale perturbations are not new nuclides.")
    print("core  factor  preview    projected  upstream   |preview−ref|  |projected−ref|   preview / projected / upstream (ms)")
    for r in fresh:
        p,q,t = [r[k+"_fm"] for k in ("preview","projected","reference")]
        times = " / ".join(f"{1000*r[k+'_s']:.3f}" for k in ("preview","projected","reference"))
        print(f"{r['core']:5} {r['factor']:5.2f}   {p:.6f}   {q:.6f}   {t:.6f}"
              f"   {abs(p-t):.6f}        {abs(q-t):.2g}          {times}")
        if abs(q-t) >= 1e-8:
            raise ValueError("projection does not reproduce upstream")

    report = json.loads(REPORT.read_text())
    final = json.loads(FINAL.read_text())
    if final["validation_sha256"] != digest(REPORT):
        raise ValueError("final receipt does not match validation")
    start = perf_counter()
    winner, state = load_winner()
    load_ms = 1000*(perf_counter()-start)
    print("\nMeasurements · nominal geometries with eligible nonnegative-fold measurements only")
    print("core   measured   preview−meas  upstream−meas  projected−meas  empirical OOF−meas (fm)")
    dev = read_rows()
    for r in rows:
        if r["factor"] != 1:
            continue
        core = r["core"]
        mass = int("".join(c for c in core if c.isdigit()))
        matches = dev[(dev[:,0]==mass//2)&(dev[:,1]==mass//2)]
        if not len(matches):
            print(f"{core:6} unavailable in permitted comparison")
            continue
        z,n,y,f = matches[0]
        held = checked(winner, fit(winner,dev[dev[:,3]!=f]), np.array([z]),np.array([n]))[0]
        print(f"{core:6} {y:.6f}    {r['preview_fm']-y:+.6f}      {r['reference_fm']-y:+.6f}"
              f"       {r['projected_fm']-y:+.6f}        {held-y:+.6f}")
    print("\nEmpirical charge-radius comparator only; not AMT. CPU stages (time in ms, error in fm):")
    print("candidate      fit     chart inference   CV RMSE   CV MAE")
    for k,v in report["results"].items():
        print(f"{k:14} {v['fit_ms']:7.3f}  {v['chart_inference_ms']:12.3f}"
              f"    {v['rmse_fm']:.5f}   {v['mae_fm']:.5f}")
    z,n = np.repeat(np.arange(1,119),185), np.tile(np.arange(185),118)
    times = []
    for _ in range(5):
        start = perf_counter()
        chart = state["grid"][z-1,n]
        times.append(1000*(perf_counter()-start))
    np.testing.assert_allclose(chart[::100], checked(winner,state,z[::100],n[::100]), atol=1e-11)
    print(f"{winner}: verified checkpoint load {load_ms:.3f} ms; {len(z):,} cached values"
          f" {median(times):.3f} ms (warm median). Grid membership does not establish existence.")
    print(f"Final dev-only assessment: {final['n']} radii, {final['elements']} elements;"
          f" RMSE {final['rmse_fm']:.5f} fm, MAE {final['mae_fm']:.5f} fm.")


if __name__ == "__main__":
    main()
