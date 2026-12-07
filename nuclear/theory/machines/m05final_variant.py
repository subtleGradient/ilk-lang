"""M05-final audit, item 3 follow-through: rerun the author's Stage 3 and Stage 4
(unmodified functions) on cores chosen by the same rule the code states (lowest
E_LOCV4), but with the scale minimised and the O(3) grid converged. Ours.

This is a sensitivity variant, not a corrected M05: architectures, their internal
ratios and every Stage 3/4 literal stay as the author typed them.

Usage: ilk-python m05final_variant.py FINAL_JSON OUT_TXT
FINAL_JSON is m05final_tournament.py `custom` output on converged grids.
"""

import contextlib
import io
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m05final_common import env_info, load_m05  # noqa: E402

CORES = [("16O", 4), ("20Ne", 5), ("24Mg", 6), ("28Si", 7), ("32S", 8), ("36Ar", 9),
         ("40Ca", 10), ("52Fe", 13), ("56Ni", 14)]


def main():
    fin, out_txt = sys.argv[1], sys.argv[2]
    with open(fin) as fh:
        d = json.load(fh)
    m05 = load_m05()
    eng = m05.SuperNucleonEngine(b_core=1.43)
    core_out, lines = {}, []
    for nm, na in CORES:
        rs = [r for r in d["results"] if r["core"] == nm]
        gmax = max(r["grid"][0] for r in rs)
        rs = sorted([r for r in rs if r["grid"][0] == gmax], key=lambda r: r["E_LOCV4"])
        w = rs[0]
        lbl, fn = m05.candidate_architectures(na)[w["arch_i"]]
        m05._TOURNAMENT_WINNERS[na] = m05.prep_su4_cfg(eng, fn(w["sc"]))[0].copy()
        core_out[nm] = (w["E_C3"], w["E_LOCV4"], w["rE"], w["sig_m"])
        lines.append(f"  {nm:5s} {lbl:28s} sc={w['sc']:.3f} grid={gmax}  E_C3={w['E_C3']:+8.2f} "
                     f"E_LOCV4={w['E_LOCV4']:+8.2f} rE={w['rE']:.3f} sig={w['sig_m']:.3f}")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        m05.run_stage3_particle_hole_and_iron_peak(eng, core_out)
        m05.run_stage4_continuum_halflife_mapper(eng, core_out)
    with open(out_txt, "w") as fh:
        fh.write(json.dumps(env_info()) + "\n\nVariant Stage 2 cores (variational scale, converged grid):\n")
        fh.write("\n".join(lines) + "\n" + buf.getvalue())
    print("\n".join(lines))
    print(buf.getvalue())


if __name__ == "__main__":
    main()
