# Planted 3D detector checks

**Instrument checks only.** These are manufactured geometries, with no simulation, launch selection, fitted thresholds or physical verdict. Reproduce from the repo root:

```sh
tools/ilk-remote --lane amt-zoo --no-merge tosh -- nice -n 10 proto/amtflow/shatter/zoo3_check
```

The [runner](shatter/zoo3_check) builds the existing periodic flood in scratch space and runs [the checks](shatter/zoo3_check.py) single-threaded. It emits one JSON receipt per case. Each scratch `run.json` and receipt carries `kind=planted`, `synthetic=true`, the generator, case, grid and run ID. Regenerate arrays on demand; no stored field history.

## Receipts · 2026-12-12 · tosh

All 15 passed at 96³ (NumPy 2.5.5, SciPy 1.18.1). `True` means void. Both face and 26-neighbour connectivity in [the periodic flood](shatter/srvoid3_near.cpp) gave the listed counts and winding exclusions. Every mask had cubical Euler characteristic zero on the periodic grid, including the empty set and the full three-torus.

| Kind | Case | Void cells | Components | Checked result |
|---|---|---:|---:|---|
| planted | `empty` | 0 | 0 | No void |
| planted | `full` | 884736 | 1 | Entire box winds; none enclosed |
| planted | `hollow` | 10752 | 1 | Winds in z; circulation 2π at radii 1 and 2; core velocity refused |
| planted | `wrap-x` | 1152 | 1 | Winds in x |
| planted | `wrap-y` | 1152 | 1 | Winds in y |
| planted | `wrap-z` | 1152 | 1 | Winds in z |
| planted | `ring` | 976 | 1 | Determinant 1 |
| planted | `seam-ring` | 976 | 1 | Identical to ring rolled half a box on all axes; no winding |
| planted | `unlinked` | 1952 | 2 | Determinants 1, 1; linking 0 |
| planted | `hopf` | 1952 | 2 | Determinants 1, 1; linking −1 |
| planted | `trefoil+` | 2416 | 1 | Determinant 3; writhe +3.517828 |
| planted | `trefoil-` | 2416 | 1 | Determinant 3; writhe −3.517828 |
| planted | `figure-eight` | 3236 | 1 | Determinant 5 |
| planted | `twisted-unknot` | 1970 | 1 | Determinant 1 despite writhe +0.909328 |
| planted | `replacement` | 976, 976, 0, 976, 976 | 1, 1, 0, 1, 1 | Overlap tracks `[0,1]`, `[3]`, `[4]` |

## What the checks measure

[Fixture(case, n=96)](shatter/zoo3.py) supplies `recipe`, `frames`, `mask(frame)` and `curves(frame)`. Masks sample cell centres in `[0,12)³` in xyz order. For a closed curve, each void tube is the union of radius-¼ capsules about 384 straight segments, including the closing edge. `curves` returns unwrapped vertices without a repeated endpoint. The trefoils are mirrored T(2,3) curves, the twisted unknot T(2,1). The figure-eight uses cylindrical coordinates `(1.5 + 0.75 cos 2t, 3t, 0.75 sin 4t)`. Winding cylinders have no fictitious Euclidean closing segment. Only `hollow` supplies `velocity(xy)`, the local field `(−y,x,0)/r²` about the box centre on `0.75 ≤ r < 6`.

[Topology readings](topo.py) use the supplied polygons, with vertex containment checked against the raster. Writhe distinguishes these reflected embeddings; determinant and writhe alone do not classify arbitrary knots. [Overlap tracking](shatter/srvoid3_score.py) sees the same ring twice, an empty frame, the identical ring again, then a disjoint ring of equal volume. Omitting the empty frame would erase the evidence of closure. Blind extraction, cadence limits and error rates remain [detector work](../../.tasks/task-shatter-detect.md).

The [input-map builder](shatter/zoo3_map.py) refused all 15 receipts. It checks both the row and a separately loaded recipe, requiring matching run IDs, `kind=evidence` and explicit `synthetic=false`. A schema-only positive control passed; a mixed batch, missing labels, a synthetic row and a relabelled row bound to a planted recipe failed. This checks the provenance boundary in [the collider plan](COLLIDER-PLAN.md#1-no-planted-shapes). The [old scheduler](../../.tasks/task-shatter-razor-map.md) is retired; a future [freeze](../../.tasks/task-shatter-freeze.md) still needs to enforce this boundary in the actual campaign.
