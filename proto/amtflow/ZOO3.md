# Planted 3D fixtures and input custody

**Instrument checks only.** These are manufactured geometries, with no simulation, launch selection, fitted thresholds or physical verdict. Reproduce from the repo root:

```sh
tools/ilk-remote --lane amt-custody --no-merge tosh -- nice -n 15 proto/amtflow/shatter/zoo3_check
```

The [runner](shatter/zoo3_check) builds the existing periodic flood in scratch space and runs [the checks](shatter/zoo3_check.py) single-threaded. It sends the [custody tests](shatter/zoo3_provenance_check.py) to stderr and emits one JSON receipt per case on stdout. Each scratch `run.json` and receipt carries `kind=planted`, `synthetic=true`, the generator, case, grid and run ID. Regenerate arrays on demand; no stored field history.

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

**Geometric limits.** These are fixture checks, not a blind detector test.
Vertex containment, component counts, winding and Euler characteristic
do not prove that a raster tube is embedded, has sufficient clearance or
is isotopic to its spine. There is no independent segment-intersection or
projection-degeneracy certificate. The determinant routine picks the
fewest crossings of eight projections, filters small denominators and
rounds a floating determinant; the solid-angle routine clips inverse-sine
arguments. Neither is certified for near-contact or singular inputs.
No grid/cadence convergence or false-positive rate follows from this table.

## Admission boundary · corrected after `7458a6d`

The old [input-map builder](shatter/zoo3_map.py) refused all 15 original
rows but **accepted joint relabelling** of a row and its recipe. A missing
generator, `sim` or `ZOO3` evaded the exact `zoo3` exclusion. The old
schema-only positive control is withdrawn. Two editable labels cannot
authenticate a launch.

`build_input_map(recipes, rows, ledger=raw, contents=by_run)` now checks:

1. Every submitted row, its separately keyed recipe and its ledger entry
   agree on `run_id` (`e3:` followed by 64 lowercase hex digits), generator
   exactly `E3/v1`, `kind=evidence` and `synthetic=false`. No planted ID,
   missing generator, case folding or aliases. A bad member fails the batch.
2. `raw` is canonical JSON **bytes** for `e3-custody/1` with `freeze`
   (protocol SHA-256) and `runs` (unique IDs). Its whole-file SHA-256 must
   already be pinned in `_TRUSTED_LEDGERS` by an independent custodian.
   There is no caller-supplied trust root. A custodian must preserve the
   original launch receipt and recipe binding, then finalize with hashes of
   the actual run content and ordered row batch, not endorse submitted labels.
3. Each entry binds `recipe_sha256`, `content_sha256`, `rows_sha256` and
   the original `launch`. Use [RECORD3 canonical JSON and SHA-256](shatter/record3.py):
   rehash the whole recipe except its own `sha256`, including `freeze` and
   `drive`. Hash the exact nonempty `by_run[run_id]` bytes and canonical
   list of all submitted rows for that run, in order. Each row also carries
   `recipe_sha256` and `content_sha256`. The returned rows are detached
   JSON copies. A consumer must use the same immutable input bytes.
4. The [E3 launch](ENSEMBLE3.md) must be ready, break-enabled, `main`,
   match `drive` and its regenerated physical mode digest, and have an
   independently issued `fresh` seed outside block zero. Neither a valid
   checksum nor a development launch grants evidence status.

**Closed today.** There are no trusted campaign ledger pins and E3 has
issued only development seeds. The binding test uses [retired development
bytes](shatter/ensemble3_tosh.jsonl), never a positive evidence record.
Fault injection checks that even an erroneously pinned, fully relabelled
and rehashed block-zero attack fails. The other checks cover all 15
fixtures × five generator substitutions, renamed IDs, mixed batches,
missing custody, duplicate entries, altered recipes, swapped bytes,
omitted/reordered/replayed rows and mismatched launch details.

Recheck on tosh, 2026-12-12: all five custody tests passed, including
75 joint relabel attempts. All 15 fixture receipts above reproduced with
`map=refused`.

Only the fixture checks call this boundary. No live detector, scheduler
or evidence consumer is integrated; the store and replay viewer now enforce
[pinned custody for diagnostic controls](../../.tasks/task-shatter-custody.md)
(never evidence). The [freeze](../../.tasks/task-shatter-freeze.md)
must establish the independent custodian, actual payload format, fresh
issuance and end-to-end consumer enforcement before admission. No physical
run or evidence claim.

**Draft for Binyamin.** We checked manufactured holes and prescribed
curves so that later measurements can be tested against known inputs.
We expected to keep these examples out of physical results. We found
that changing two labels could bypass our filter and added an independent
record check. This was our bookkeeping error. No medium was evolved and
there is no theory discrepancy to resolve.
