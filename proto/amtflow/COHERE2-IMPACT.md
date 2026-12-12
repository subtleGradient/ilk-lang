# COHERE2 second freeze — finite offset impacts

2026-12-12, after the [shear protocol](COHERE2.md): 8 runs, max sampled d
0.64526, no possible vacuum frames. No impacts seen. Hypothesis: unlike
parallel shear, opposing finite jets can unload their trailing faces
faster than neighbours refill them, with offset supplying angular momentum.

Keep all material, grid, book, duration, sampling and scoring choices.
Change only initial velocity. Each jet is a translating rectangular block
of the same medium as the surroundings, initially touching the other
along part of x=16. Left: 6≤x<16, |y−(16−s)|<5, vx=+U.
Right: 16≤x<26, |y−(16+s)|<5, vx=−U. Zero velocity elsewhere, vy=0.
No geometrical boundary in the material, density change or core. Test
s=2.5, U=1.6 and 2.6, with s=0 head-on controls at both speeds and
the earlier rest and straight controls. The discontinuity is initial
data for the parcel ODE, not a continuum entropy solution. Speeds
are exploratory and exceed c. No parameter search after this block.
