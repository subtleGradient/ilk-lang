#!/usr/bin/env python3
"""Are two fullrun.py runs bit-identical in every recorded matrix, spectrum, B(E2) result and printout?

    bits.py PREFIX_A PREFIX_B
"""
import json
import sys
from pathlib import Path

import numpy as np

a, b = sys.argv[1:3]
za, zb = np.load(f"{a}.npz"), np.load(f"{b}.npz")
ja, jb = (json.loads(Path(f"{p}.json").read_text()) for p in (a, b))
diff = [k for k in za.files if za[k].tobytes() != zb[k].tobytes()]
text = [Path(f"{p}.txt").read_text().split("Elapsed")[0].split("done...") for p in (a, b)]
print(f"{a} vs {b}: {len(za.files)} matrices, {len(diff)} differ; solves equal {ja['solves'] == jb['solves']}; "
      f"B(E2) equal {ja['be2'] == jb['be2']}; printout equal apart from times "
      f"{text[0][-1] == text[1][-1]}")
