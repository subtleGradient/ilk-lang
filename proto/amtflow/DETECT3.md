# DETECT3 / D1a — blind measurements of planted geometry

[Acceptance](DETECT3-FREEZE.md) was committed before testing (`33c2911`, additional challenges `4b4f5f4`). This is an instrument panel, not physical evidence. No provenance label is a launch credential.

```sh
tools/ilk-remote --lane amt-detect --no-merge tosh -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python proto/amtflow/shatter/detect3_check.py
```

The [scorer](shatter/detect3_check.py) prints `planted` JSON lines, including source hashes and a final summary. It returns 1 if a frozen criterion failed. The scorer owns truth and the [fixture builder](shatter/zoo3.py); neither is imported by the instruments. Arrays are generated on demand. No instrument accepts a fixture name, expected shape, prescribed centre, reference curve or identity.

## Failed D1a · 2026-12-12 · tosh, one CPU thread

**The two trackers agree on false continuations.** In particular a ring that disappears and is replaced by an identical ring between samples gives exactly the same sequence of masks as a persistent ring. No mask-only method can distinguish those histories. The [detector task](../../.tasks/task-shatter-detect.md) remains open. The command above completed every panel and exited 1 on `c8d2ca4`. [Raw receipts](shatter/detect3_d1a.jsonl) SHA-256 `b5d0fa7e44535207afc28de5dee9d149d7dbe7387834ba4d897661a3919d33d8`.

### Geometry

Each setting had ten objects in eight positive fields. All were located, with no extras. Across the six settings **10/60 classifications were unresolved** (counted as misses), none misnamed. Of twelve pair tests three had no linking reading; the other nine were correct. These are paired controls, not independent trials.

| Grid | Unresolved, 6 neighbours / 1 cell smoothing | Unresolved, 26 neighbours / 1.5 cells | Seam unit ball volume interval |
|---|---|---|---|
| 64³ | 0 | 7: ring, seam ring, both pairs, twisted unknot | 2.373–6.381 |
| 96³ | 3: seam ring, unlinked pair | 0 | 3.062–5.610 |
| 128³ | 0 | 0 | 3.223–5.346 |

The seam ring and centred ring have equal counts, yet one extraction at 96³ changed under translation. Both trefoil hands and the figure-eight were read correctly at all six settings **on the exact masks**. Volume ranges over the grids: ring 1.582–1.912 per component, trefoils 4.719–4.733 each, figure-eight 6.170–6.348, twisted unknot 3.678–3.855. The figure-eight and twisted unknot have potential sub-cell clearances: these readings cannot certify strand separation. With one face-neighbour layer removed neither retained a resolved witness at 64³. Adding one layer changed the figure-eight tunnel estimate from 1 to 13 at 64³ and 96³, but left it 1 at 128³; the twisted unknot stayed at 1 on expansion. This sensitivity check does not measure smooth-curve clearance.

The signed-clearance path bracketed 4π/3 at every grid and excluded the winding cylinder. No enclosure was admitted on the other nine negative controls per grid: empty, full, hollow, three winding axes, sheet, possible escape, and two rings connected only in the outer set. The last pair was **ambiguous**, not a merger. These checks do not exercise the nearest-parcel or minimum-size event filters in [the older scorer](shatter/srvoid3_score.py).

### Correspondence

Same counts at each grid. Each cell below gives **false continuations / missed true links**. The denominators count adjacent observed frame pairs from five scripted histories, including disappearance and birth. A gap abstention counts as a miss for a true continuation.

| Stride | Nonlinks, true links | Overlap | Centroid | Joint | Joint gaps |
|---|---:|---:|---:|---:|---:|
| 1 | 6, 22 | 2 / 0 | 3 / 0 | 2 / 0 | 0 |
| 2 | 5, 9 | 2 / 0 | 3 / 0 | 0 / 9 | 14 |
| 3 | 4, 5 | 3 / 0 | 4 / 0 | 0 / 5 | 9 |

Both methods linked a one-cell-shifted, partially overlapping replacement and the invisible replacement. Centroid alone also linked the disjoint concentric replacement, the sole method disagreement at each setting. Stride 3 hid the closure at tick 2 so both methods linked the reopening. The joint gap policy censors **everything** at strides 2 and 3. At full cadence the observed empty frame did break the track; seam motion kept correspondence. In the separate slab test all branch identities ended. Overlap and joint correctly labelled split, merge, encounter, two births, two deaths and both censored boundaries. At 64³ centroid missed the transverse encounter and instead added two deaths and two births; at 96³ and 128³ it agreed. The slabs are fixed in cells, so their physical displacement also varies with grid.

### Field checks and uncertainty

* Each grid and setting yielded **0/16 fields with false hits**, two-sided 95% Wilson interval **0–19.36%** per noise model. Sparse Bernoulli masks and independent Gaussian vectors are weak negatives. Shared seeds and repeated thresholds do not narrow this interval; it gives no rate for correlated physical noise.
* At both quadratures and both loop radii, maximum relative circulation error was 0.0441% or less. Background-only subtraction gave zero. One separate fracture region was counted per grid. All twelve combinations of grid, cut and spine graph returned one unknotted vortex tube (alignment 0.927–0.988). Two parcels gave kinetic energy 2, impulse (2,0,0), spin (0,0,2), integrated current (0,0,8) when supplied and unknown without it.

**Next gate:** record independent material-boundary lineage or certify continuous open paths between samples, and mark observationally degenerate exchanges unresolved. Require translation-stable extraction with bounds on strand gaps, fixed-physical-scale event challenges and fresh correlated negatives in a new freeze. The instrument still lacks a validated material clearance source, general vortex-line tracing, time-resolved generation of circulation, fracture association, physical collision attribution and full per-structure energy/current accounting. No persistence decision follows from this panel.

**Note for Binyamin (draft, unsent):** We tested manufactured voxel histories, not a medium law. We expected a closure to end a track. It did when sampled, but both geometric trackers lost that distinction when the closure fell between observations. This is a measurement limit. Which boundary material or continuous quantity in the model should distinguish the same cavity from a new one?

## Domain

* [Geometry](shatter/detect3.py) takes a periodic cubic boolean voxel complex, optionally nested inside a possible set, or centre samples of **1-Lipschitz signed geometric clearance**, positive in void. For clearance, only samples above the cell half-diagonal guarantee whole empty cells; samples at or above its negative are possible. The caller must justify the clearance and error bound. Centre-sampled zoo rasters are treated as exact **voxel sets**, not guaranteed volume of a smooth tube. There is no pressure, density, parcel-support or legacy `holes` scale test in this contract.
* Label face-connected witnesses and 26-connected outer regions, joining fragments at the seams with integer box translations. Inconsistent lifts witness winding. Require a full 2×2×2 witness block, a nonwinding outer component and no competing witness in it. The volume interval is witness to outer count times cell volume. Distinguish unresolved connectivity from an observed death; a caller must censor a time series when the observations are unresolved.
* In a compact lift, estimate tunnel count from cubical Euler characteristic and pockets. For one tunnel without pockets, weight neighbouring voxel edges by step length divided by the product of their wall distances. Find the longest fundamental cycle of a shortest-path tree rooted at maximum clearance, resample it at 144 points, smooth, and require containment and coverage. This is an estimated path through voxels, not a reference filament. Report its length and aspect (length divided by equivalent circular tube radius).
* In 32 seeded projection directions, reject singular views and require at least 16 usable diagrams. The minimum-crossing diagram must show zero or one crossing for an unknot, or an alternating three- or four-crossing word without adjacent repetitions of the same crossing. The three signs must agree for a trefoil hand; four must balance for the figure-eight. Mean signed crossing count only distinguishes writhed from plain **embeddings of an already classified unknot**. Pair linking uses agreement of all valid signed intercomponent crossing sums, divided by two in magnitude, in the nearest image. This small catalogue is not a general knot proof. No determinant, helicity or charge proxy enters it.
* [Field measurements](shatter/detect3_fields.py) use the transverse extent of a z-winding void to place two integration loops. Bilinear interpolation needs all four sampled material cells. Background is supplied separately; residual circulation does not establish its origin. A separate residual-vorticity grid yields compact candidate tubes at a specified magnitude cut; require mean signed tangent alignment of magnitude ≥0.8. A fracture indicator is a separate region input. Selected parcels yield kinetic energy, impulse, orbital angular momentum and spin about mass centre. Charge-current density needs an independent sample and integration volume; otherwise the integrated current is unknown.
* [Tracking](shatter/detect3_track.py) makes two separate candidate graphs from resolved frames on the same grid: voxel intersections and kinematic centroid/volume gates. Each gets its own tracks. Branches terminate identity. Joint correspondence requires a singleton pair in the union, both votes and consecutive ticks. The first and last observation are censored. A many-to-many encounter does not establish physical collision. Neither graph observes ancestry between frames.
