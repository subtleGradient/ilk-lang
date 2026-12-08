"""Apply the original scorer only if both uncorrelated norm controls passed."""
import json

import numpy as np

import corr_variants_score as scorer


def main():
    prefix = "corr-variants-precision"
    controls = {}
    for name in ("6Li", "12C"):
        data = scorer.read(prefix+"-"+name)
        a, b = data["reference_norm"]
        norm = np.array(data["variants"]["identity"]["real"])[:, 0]
        se = scorer.se_mean(norm)
        controls[name] = {"coarse": a, "fine": b, "identity": norm.mean(), "identity_se": se,
                          "pass": bool(abs(a-b) <= .02*b and norm.mean() > 5*se and
                                       abs(norm.mean()-b) <= max(.02*b, 2.365*se))}
    if all(c["pass"] for c in controls.values()):
        scorer.main(prefix)
    else:
        path = scorer.RESULTS / (prefix+"-score.json")
        path.write_text(json.dumps({"verdict": "unresolved", "controls": controls},
                                   indent=2, allow_nan=False)+"\n")


if __name__ == "__main__":
    main()
