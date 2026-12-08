"""Export the two validation mixtures by executing the pinned M04 main() blocks."""
import argparse
import json
from pathlib import Path
import socket
import time
from textwrap import dedent

import numpy as np

from m05final_common import ROOT, peak_rss_mib
from trinucleon_ff_locv import F_M04, PIN, SHA_M04, complex_data, export_config, export_hw, ff


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    args = parser.parse_args()
    start = time.monotonic()
    path = Path(ROOT)/"repos/asymmetric-tensor/Nuclear Geometry"/F_M04
    m04 = ff.load(path,"m04",SHA_M04)
    lines,scope = path.read_text().splitlines(keepends=True),vars(m04).copy()
    for a,b in ((1713,1725),(1764,1766),(1913,1913),(1996,2078),(2145,2194)):
        exec(compile("\n"*(a-1)+dedent("".join(lines[a-1:b])),str(path),"exec"),scope)
    out = {"pin":PIN,"sha256":SHA_M04,"states":{}}
    for name,key,mats,z in (("6Li","cfgs6",scope["o6_gs"][0],3),
                            ("12C","cfgs12",scope["m12"][2][0],6)):
        e,r,_,ilam,hw = export_hw(m04.solve_hw_spectrum,mats,z,z)
        # The relevant source overlap includes angular integration factors;
        # full-space normalized observables always divide by their own norm.
        c = hw["c_st"]
        np.testing.assert_allclose(c.conj() @ mats[0] @ c,1,atol=1e-8)
        out["states"][name] = {"configs":[export_config(cfg) for cfg in scope[key]],
                               "c":complex_data(c),"state_load":max(0,ilam/z),
                               "energy_MeV":e,"radius_fm":r,"source_modes":len(c)}
    out.update(wall_s=time.monotonic()-start,peak_rss_MiB=peak_rss_mib(),host=socket.gethostname())
    args.out.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
