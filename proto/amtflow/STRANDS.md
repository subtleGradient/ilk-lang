# S1 · what can a voxel mask tell us about a strand?

**A closed voxel body can certify a knotted core even when no centerline
is supplied. The same bits, read only as point samples, cannot.** On the
[D1a](DETECT3.md) masks, exact cubical collapse and crossing arithmetic
recovered all ten requested core signatures at 96³ and 128³. At 64³ three
bodies failed the local topology check. The signatures do not identify
unique knots. These are manufactured geometry results only.

## Two different questions with identical input bytes

**Exact cells.** A true entry includes its entire closed cube of pitch `h`.
Shared faces, edges and corners are part of the set. Work in a common box
cut through vacant slices of the periodic grid. Count a strand only when
the union is a compact piecewise-linear (PL) 3-manifold with boundary and
collapses to a simple polygon in its interior. A mere count of tunnels
would not establish that this polygon is a core.

**Membership at centers.** A finite sample set leaves open balls containing
no sites. In one such ball replace a short straight subarc by a small
trefoil tangle with the same ends, keeping the tube identical outside and
narrow enough to stay embedded inside. Starting from an unknot, this can
change Fox 3-colorability without changing a single bit. With two arcs in
a sample-free ball, switch a crossing of a Hopf diagram to obtain an unlink;
the absolute linking changes from one to zero. Move the two arcs arbitrarily
close before contact, or connect their tubes by a thin bridge. Again no
site changes. Such examples need not be empty rasters: keep sample sites
inside the unchanged portions of both tubes. For any finite set of grids
use a ball avoiding the union of their sites. This gives no universal
positive gap or continuous knot/link guarantee from membership alone.
Extra assumptions such as certified interface error and a lower bound on
feature size would have to rule out these constructions.

## Why the extracted polygon qualifies

The [reader](shatter/strands.py) receives only a periodic mask, pitch and
queue order. It reuses [periodic lifting](shatter/detect3.py) with all 26
neighbours, excludes winding and requires vacant cuts in all three axes.
No smoothing, curve fitting or library of target shapes enters.

1. **Local manifold gate.** At each mixed voxel corner the spherical link
   consists of selected triangles of an octahedron. Their face adjacency
   is the cube graph on the eight surrounding sites. Require the induced
   cubical complexes of both colors to collapse to a point; in particular
   each side is face-connected. Forbid checkerboards on every square of
   sites. Thus the interface on the sphere is a disjoint union of simple
   polygons (no four-way edge pinch). Both sides are connected, so there
   is just one polygon and each side is a disk. This also checks the edge
   links. Fully occupied corners are interior. Failure is an abstention,
   not an assertion that a smooth strand is impossible.
2. **From voxels to the center lattice.** Let `K` contain exactly the lattice
   cells all of whose vertices are selected centers. In the barycentric
   subdivision of the center lattice, the voxel union is the order complex
   of cells with *at least one* selected vertex: a flag beginning at a
   selected center fills part of that center's dual cube, and every such
   chain can be extended down to a selected center. Delete mixed-cell
   barycenters in increasing dimension. At deletion the lower link is the
   subdivided selected subcomplex of that cell. It is collapsible: a point
   on mixed edges, a point or path on mixed squares by the checkerboard
   test, and the explicitly checked complex in mixed cubes. Subdivision
   of a cubical elementary collapse admits a simplicial collapse (peel the
   flags of the free face and its cell). The full link is a join with the
   upper link, hence collapsible too. A vertex with collapsible link can
   be removed by collapsing the cone along that link's collapse, finishing
   with the final edge. This leaves the subdivision of `K`.
3. **From `K` to a core.** Repeatedly delete a free facet and its unique
   maximal coface. Require the entire remainder to be one connected
   degree-two graph, no residual surfaces. Its edges join face-neighbour
   centers and are interior. By the PL regular-neighbourhood characterization
   (compact manifold neighbourhood collapsing onto its interior
   subpolyhedron; Rourke and Sanderson, *Introduction to Piecewise-Linear
   Topology*, ch. 3), the original body is a regular neighbourhood of this
   polygon. This is stronger than a homology generator, which could contain
   an arbitrary local knot. Greedy failure need not imply nonexistence.
4. **Exact diagram.** Project unit lattice edges along an integer direction
   with pairwise coprime coordinates exceeding the lifted spans. A projected
   lattice vertex on an axis edge would force the other two coordinate
   differences to be an integer multiple of the corresponding direction
   pair, hence zero. Distinct parallel lattice lines cannot project onto
   each other either. Only strict interior crossings remain. Compute their
   parameters and heights by integer determinants and rational division;
   reject repeated crossing parameters or coincident heights. With coordinates
   bounded by 256 and direction entries below 600, projected unit increments
   are below 600 in magnitude and projected differences below 615,000;
   the vectorized two-by-two determinants fit signed 64-bit integers.
5. **Limited invariants.** Split arcs at undercrossings. For each prime
   `p=3,5`, solve `2 over − incoming − outgoing = 0 mod p` by elimination.
   Nullity greater than one means a nonconstant Fox coloring. These
   colorings extend uniquely across Reidemeister moves (the reflection
   `x ↦ 2y−x` fixes `y`, is involutive and respects simultaneous reflection).
   A nonconstant result excludes the unknot. Neither prime distinguishes
   mirrors; absence at both primes does not prove an unknot. For pairs use
   half the signed intercomponent crossing sum in absolute value. Nonzero
   linking excludes a split link; zero does not prove splitness.

## Clearance and coverage

Every point of a certified unit core edge has an open L∞ neighbourhood
of radius `h/2` inside the two incident closed voxels. Nonincident unit
lattice edges of a simple cycle are separated by at least `h` in L∞.
These are grid-scale bounds on the **reconstructed polygon**, not a smooth
reach or a bound on the distance between unknown sub-cell surfaces.
For disjoint bodies, the exact periodic L∞ gap is `h(d−1)` where `d` is
the minimum Chebyshev center distance in cells. Expanding both
bodies by one Chebyshev layer can join them exactly when the gap is at
most `2h`. None of the tested pairs met that condition. This test does
not certify topology under arbitrary boundary changes.

| Grid | Core signatures / 10 | Misses | Wrong calls | Links / 2 | Core wall ≥ | Nonincident ≥ | Hopf / unlinked body gaps |
|---|---:|---:|---:|---:|---:|---:|---:|
| 64³ | 7 | 3 | 0 | 2 | .09375 | .1875 | .5625 / 1.125 |
| 96³ | 10 | 0 | 0 | 2 | .0625 | .125 | .5 / 1 |
| 128³ | 10 | 0 | 0 | 2 | .046875 | .09375 | .5625 / .9375 |

Each row holds separately for both initial free-face queue orders and
both original and seeded integer-translated masks. No translation changed
a result. No false calls on the nine negative fields per setting: empty,
full, hollow, three winding controls, ball, edge pinch and corner pinch.
The 64³ misses were both trefoil hands and the twisted unknot, all at the
local gate. At the finer grids both trefoil hands admitted 3 but not 5,
figure-eight admitted 5 but not 3, and the other cores admitted neither.
Absolute links were 1 and 0 as predicted. These are paired known-answer
checks, not independent estimates of error on unseen families.

**Disposition:** pass of the [frozen S1 distinctions](STRANDS-FREEZE.md)
`8d3e1be`, not a retrospective pass of the stronger D1a naming test.
[Scorer](shatter/strands_check.py) `5bd5df7`, tosh, 2026-12-12, exit 0.
[Receipts](shatter/strands_s1.jsonl) SHA-256
`f224c4b1315cabb33f0850cb901995445472011a8b5615e71978ec0804e98738`.

```sh
tools/ilk-remote --lane amt-strands --no-merge tosh -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/strands_check.py
```

**Draft for Binyamin, unsent.** We can distinguish some knotted and linked
voxel bodies without a supplied path. The same point samples can conceal a
different knot. What property of the medium would bound unresolved strand
thickness or separation?
