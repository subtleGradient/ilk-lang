# Frozen v2 search: compact and tetrahedron-growth seeds

**Why change it?** The [v1 replay](alpha-shape-gen-replay.md) found a prolate
²⁸Si minimum 4.248 MeV below the common, flatter basin. Only one of the first
ten compact-FCC starts reached it. Inspection of that exposed solution showed
two triplets on opposite sides of a central site. This **motivated our v2
seed family** and makes ²⁸Si a development test. No forecast nucleus has been
generated, timed, evaluated, or looked up. Keep all [v1 rules](alpha-shape-gen-search-rule.md)
and receipts as v1. Never mix starts from the two methods in a confirmation.

## What changes

- Seed indices mod 4: `0 vertex`, `1 compact`, `2 vertex`, `3 mixed`. The
  compact cloud uses the original random FCC generator with index `10000+i`;
  no v1 coordinate set or discovered minimum is a v2 start.
- For the other families start with a unit-edge regular tetrahedron. Grow a
  purely geometric cloud to exactly the requested count. At each hull vertex,
  use the outward centre-to-vertex ray as axis and a random dihedral angle
  around it. Place the opposite triplet of a regular tetrahedron beyond the
  shared vertex. Truncate the final triplet if fewer than three sites remain.
  In the mixed family also enumerate two-site tetrahedral caps on every
  unit-length hull edge and one-site caps on every unit equilateral hull
  triangle. Use all caps fitting the remaining space, sampling uniformly
  among those whose new sites clear every existing site by ≥0.75 edge.
  If none qualifies, take the maximum-clearance candidate. Edge caps face
  outward, normal to the edge; face caps use the outward face normal.
- Centred geometric seed, edge \(2b\) with \(b=1.43\) fm, random overall
  scale uniform 0.9–1.1, independent Cartesian jitter with standard deviation
  \(0.08b\), random rigid rotation. RNG for tetrahedral growth is keyed
  `[205, n, i]`. Only the final count goes to M05: no lower-count energy,
  experimental radius, fitted same-nucleus minimum or tournament candidate
  is needed to grow the seed. The [geometric implementation](../machines/alpha_shape_gen_v2.py)
  fixes cap ordering and sampling details.
- Start BFGS at Euler order **10**, dropping v1's order-6 descent: for ³⁶Ar
  seed zero the order-6 fit was 19 MeV below its converged energy. Then use
  14, 20, 28, 40, 48, 56, with the same unmodified M05 objective, free
  coordinates, scale, local convergence checks and subsequent tight checks
  up to order 64 as in v1. The seed geometry imposes **no** constraint on
  the fit.

## Confirmation and acceptance

- Preserve v1's eight initial starts, blocks of four, `4*n` cap, 0.002 MeV
  Euler check and 0.01 MeV same-basin tolerance, pair-distance and radius
  tests, and four starts after the first best-basin member. Require at least
  **three independently generated starts from at least two seed families**.
  Three jitters of the same template family alone do not qualify.
- Apply v2 afresh to the nine exposed cores. For each, show its v2 best,
  next-basin gap and memberships, audit tournament winner, lowest *observed*
  v1 energy and whether that v1 result was confirmed, singleton or absent.
  The model passes this method test only if its confirmed energy is no more
  than **0.01 MeV above each observed v1 basin** (equivalently, the lowest).
  Explicitly report absent v1 comparisons. In particular v2 must reproduce
  or beat the ²⁸Si −245.422 MeV basin with independent confirmation.
- Record **per-count v2 host, starts, search wall time, cost per start, fine
  check time and peak memory**. Do not substitute v1 timings. A failed
  numerical or budget stop is unresolved, with an upper bound and observed
  gap if available; no best-found binding energy or radius enters a score.
  If ²⁸Si cannot be confirmed or larger exposed counts are unaffordable,
  report that limitation rather than extrapolating the reach of the search.
  A separate later preregistration must decide affordable forecast counts
  *before* their computation. This is a search rule, not that preregistration.
