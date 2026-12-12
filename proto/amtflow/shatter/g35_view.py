"""Terminal playback of saved witness masks, independent of the native solver."""
import sys
import time

import numpy as np


with np.load(sys.argv[1]) as data:
    masks = np.unpackbits(data["masks"], axis=2)
    track = {int(row[0]*8): row for row in data["track"]}
for k, mask in enumerate(masks):
    # Every character counts the 32 certified empty pixels of a 4x8 tile.
    count = mask.reshape(32, 8, 64, 4).sum(axis=(1, 3))
    shade = np.array(list(" .:o#"))[np.digitize(count, [1, 8, 16, 32])]
    text = f"t={k/8:6.3f}  # fully empty; blank no witness"
    if k in track:
        _, area, spin, radius, x, y = track[k]
        text += f"  area={area:.2f} spin={spin:+.3f} R>={radius:.2f}"
    print("\033[2J\033[H" + text + "\n" + "\n".join(map("".join, shade[::-1])), flush=True)
    time.sleep(.075)
