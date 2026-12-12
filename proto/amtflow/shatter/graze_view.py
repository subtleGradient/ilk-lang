"""Terminal close-up of the saved subthreshold event; '#' means wholly empty."""
from pathlib import Path
import time

import numpy as np

with np.load(Path(__file__).with_name("graze.npz")) as data:
    x, y, t = data["centre_time"]
    for k in sorted(int(key[4:]) for key in data if key.startswith("zoom")):
        mask = np.unpackbits(data[f"zoom{k}"], axis=1)
        count = mask.reshape(32, 8, 64, 4).sum(axis=(1, 3))
        shade = np.array(list(" .:o#"))[np.digitize(count, [1, 8, 16, 32])]
        print(f"\033[2J\033[Ht={k/8:.3f}  8x8 around ({x:.3f}, {y:.3f})  # fully empty")
        print("\n".join(map("".join, shade[::-1])), flush=True)
        time.sleep(.18)
