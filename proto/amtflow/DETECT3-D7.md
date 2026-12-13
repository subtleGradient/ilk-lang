# D7 · projected edges cross; do the moving segments touch?

**All 155 projected crossing intervals were clear in 3D on the discrete
chords.** Under a uniform coordinate envelope of `2⁻⁵³`, the only lost
coverage was immediately after release. For any positive uniform envelope
a delayed opening is indistinguishable there. This is local geometry on an
existing diagnostic replay, not physical evidence.

## Moving projection without a fixed overlay

Unlike [D6](DETECT3-D6.md), the [predicate](shatter/detect3_d7.py) takes
four independently moving endpoints `a,b,c,d`, a view axis or a 3D query,
and a path contract. No tetrahedral completion or fixed screen position.

1. Form projected oriented areas `abc, abd, cda, cdb`. Strict opposite
   signs in both pairs certify a proper crossing. Strict like signs in
   either pair exclude it. Other cases may be unresolved. In 3D a strict
   sign of `det(b−a,c−a,d−a)` certifies noncoplanarity and hence disjoint
   segments. A zero determinant alone cannot certify collision.
2. On affine chords use exact rational Bernstein controls of degree two
   or three. The middle quadratic control is the mean of the two determinants
   mixing initial and final edge vectors. The [D4 cubic](shatter/detect3_d4.py)
   applies without a volume factor. Strict bounds follow by convexity;
   on a left-open interval the first control may equal the bound if the
   final control is strict and the others satisfy the non-strict bound.
   Bisect inconclusive nets by de Casteljau through depth ten, retaining
   uncertain leaves. No tolerance-based equality.
3. If **each coordinate at every time** is within `e` of its chord, a
   difference coordinate changes by at most `2e`. Nominal differences
   have magnitude at most one in the unit cube. Expand each determinant
   product: the perturbation is bounded by `n! ((1+2e)^n−1)` for `n=2,3`.
   Require the sign beyond this bound. This covers nonaffine paths inside
   the tube. Without a tube or declared path, abstain.

## Replay audit

The [driver](shatter/detect3_d7_check.py) regenerated the existing
[RECORD3](RECORD3.md) MEET control, required the published tosh recipe and
[D4 checkpoint](DETECT3-D4.md) digests and matched all eight later saved
states exactly. Release at step 249 splits one center into two traces.
Material groups yield five vertices, nine distinct edges and twelve
unordered edge pairs with disjoint endpoint IDs. Six pairs have coincident
tip coordinates at release. Exclude that instant only; test through step
280, including every later drift boundary.

[Freeze](DETECT3-D7-FREEZE.md) `58d42f8`, implementation `47da3c7`,
2026-12-12, tosh, exit 0. [Receipts and unresolved brackets](shatter/detect3_d7.jsonl)
SHA-256 `b7275541d4722b9590cbfe0701de0d6751420940e0a2af30b0dc660896179ecf`.

| Whole drift queries | Exact chords | Uniform tube `e=2⁻⁵³` |
|---|---:|---:|
| 3D separated / 372 | 372 | 366 |
| 3D unresolved | 0 | 6 |
| Proper projected crossing / 1,116 | 155 | 152 |
| Crossing also certified separate in 3D | 155 | 152 |
| Projected crossing excluded | 961 | 946 |
| Projected unresolved | 0 | 18 |

Counts are paired edge–drift queries, not independent encounters. Exact
crossings by dropped axis `x,y,z` were 31, 93, 31. **No projected crossing
began or ended inside an exact replay drift.** The edges move but the
crossing status persists. All uncertain leaves were on the six initially
coincident pairs over the first `1/1024` of drift 249, including all three
views. This bracket is a resolution limit, not a measured contact duration.
No exact endpoint or midpoint check contradicted a certified leaf.

Moving controls exercised projection entry and exit at ¼ and ¾, and a
transverse contact at ½ with proper projected crossing on both sides. The
filter bracketed these roots without declaring a collision. Offsets `±2⁻⁵⁵`
gave opposite exact 3D signs and two tube abstentions. A collapsed projected
segment did not produce a false proper crossing.

```sh
tools/ilk-remote --lane amt-d7 --no-merge tosh -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/detect3_d7_check.py
```

## Why the remaining ambiguity cannot be sampled away

**Representation.** Binary64 values define the first column's exact chords.
If real unit-cube endpoints were rounded once to nearest, `2⁻⁵³` conservatively
bounds each coordinate error and hence the error of their linear interpolation.
The second column admits **all** paths within that tube, a larger class than
interpolations of rounded endpoints. It is not a bound on accumulated
arithmetic, discretization or physical motion.

**Uniform-tube obstruction.** Write `X(s)` for the first drift of the entire
mesh, normalized to `0≤s≤1`. Choose `0<δ<min(e,1/2)`. Replace `s` by zero
through `δ`, by `2(s−δ)` up to `2δ`, then by `s`. Each coordinate changes
by at most `δ` because its endpoint difference is at most one. This repeats
only valid configurations, keeps the same released ties and endpoints,
yet the two tips stay coincident for a positive time. The exact chord
separates immediately. Thus no arbitrarily small **uniform** tube alone
can settle immediate separation. The delayed path does not obey the exact
chord convention and makes no claim to satisfy an evolution law.

**Stop here for this replay.** The predicate can veto edge contact on a
certified interval. It cannot construct general overlay incidence at a view
change or distinguish sliding from rebonding. Further projection sweeps of
this fan will not supply those observations. Resume when an admissible law
provides one-sided opening bounds or defined trajectories and contact
continuation, plus a replay containing changing feature incidence. Then
combine edge and vertex–face certificates with the complement partition.
[Surface detection](../../.tasks/task-shatter-detect.md) remains open;
the [MEET causality failure](MEET-CAUSAL.md) stands.

**Draft for Binyamin, unsent.** Projected crossings in this calculation
were spatially separate along its discrete drifts. Even tiny positional
uncertainty permits delayed opening unless the motion is specified. Which
one-sided condition determines when released surfaces start to separate?
