# F2 · competing maxima veto

After [F1 failed](FIELDS-F1.md), keep **all** [F1 conditions and bounds](FIELDS-F1-FREEZE.md),
including separation, distributions, shifts, schedule, and sample count.
Fresh seed from first 16 hex digits of this new commit. No F1 reranking.
Freeze [reader](shatter/fields_f2.py) and [scorer](shatter/fields_f2_check.py)
here; call the frozen F1 generator and base reader.

One change: on every nominally compact single knot require exactly one
positive local maximum against the 26 periodic neighbours (ties count
separately). Otherwise mark branch ambiguity and veto both proposals.
The peak check is at knots only. It detects competing lobes, not actual
empty cells between them. The two proposals are recorded before the new
veto. Preserve failure counts separately from correct coverage.

Justification: each planted compact lobe is strictly decreasing in an
ellipsoidal norm with axis ratio <1.1. Even with unit cells, the nearest
grid point to its centre lies within √3/2. The other centre is six units
away; neither this point nor its neighbours can hit the other lobe
(6 − √3/2 − √3 > 2.85). The highest sample of each lobe has Euclidean
distance at most 1.1√3/2 from its centre, still leaving that margin.
Thus both maxima survive even when sampled tails touch. A plateau or
noisy multi-peak single object could be censored. No claim for general
positive fields or unresolved between-knot lobes.
