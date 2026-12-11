#!/usr/bin/env python3
"""one test still: python look.py CACHE TAG T OUT.png [tilt turn dist lo hi W H]"""
import sys, time
import numpy as np
from PIL import Image
import engine as E
cache, tag, t, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
o = [float(x) for x in sys.argv[5:]] + [None] * 9
tilt, turn, dist = o[0] if o[0] is not None else 25, o[1] or 0, o[2] or 4.2
W, H = int(o[5] or 1280), int(o[6] or 720)
r = E.Run(cache, tag)
weak = r.meta["amplitude"] == "A2"
lo, hi = o[3] or (0.06 if weak else 1.2), o[4] or (4.0 if weak else 80)
T0 = time.time(); at = r.follow(t); f = r.at(t, at, 1.35 if r.box < 5 else 2.2); T1 = time.time()
cam = E.Cam(at, E.frame(r.axis, tilt, turn), dist)
hue = E.PROTON if tag[0] == "p" else E.NEUTRON
A, B = (E.ramp(E.NEUTRON), E.ramp(E.PROTON)) if r.dye is not None else (E.ramp(hue), None)
img, pk = E.volume(f, cam, W, H, A, B, lutM=E.medium_ramp() if r.s is not None else E.NO_MEDIUM, lo=lo, hi=hi, smax=0.5); T2 = time.time()
E.trails(img, r, f, pk, cam, t, groups=(0, 1) if weak else (0, 1, 2, 3), length=1.0 if weak else 0.35); T3 = time.time()
p = E.finish(img, 1); T4 = time.time()
Image.fromarray((p * 255).astype(np.uint8)).save(out)
print(out, "fields %.2f march %.2f trails %.2f finish %.2f s" % (T1 - T0, T2 - T1, T3 - T2, T4 - T3), "s max", None if f["s"] is None else f["s"].max())
