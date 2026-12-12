# MEMVOID-CHECK — frozen before new runs

2026-12-12. Check [MEMVOID](MEMVOID.md) `818c81a`, not a new law.
ρ̄=.46, radial U=.55, launch radius 4 fixed, memory on, through t=144.
Use L=12 at both original resolutions and clocks; also repeat original
shift at coarse resolution and U=.30 unshifted at both resolutions
as initially slower controls. No changes to force, density or clock.

1. At every **full step**, including t=0, record maximum Euclidean
   parcel speed in the fixed lattice frame, argmax, count ≥c=1 and
   first such step. Also check both sides of each impulse. A single
   crossing rejects speed admissibility, including at launch. Continue
   only as a diagnostic of the unconstrained parcel equations (regular
   at c). No claim about continuous-time bounds between steps.
2. Every ⅛ time unit, reapply the original possible/witness enclosure
   and mutual unique overlap links; record first witness pixel, first
   qualifying track, splits/misses via resets, final track start and
   minimum consecutive intersection-over-union. For a robust geometric
   result require the same track from 96 through 144, area max/min ≤1.5,
   first vs last four-unit means within 15% (first/last 32 samples),
   and late mean area within 20% of matching unperturbed run. Report
   any loss of continuity from first detection. Retain the original
   ≤10% terminal kinetic test separately. Require ≤.002 energy error
   relative to initial energy and ≤1e−8 momentum error after work and
   impulse, no initial vacuum. Compare baseline half-unit hashes to
   the frozen trajectories where available.
3. From the same U=.55 unshifted history at each resolution launch
   independent ± kicks at t=96, no feedback or wall targeting:
   δu=±.01[sin(2πy/L+.37)−parcel mean], δv=0. Book work
   Σm(uδu+δu²/2) and impulse. Require identical pre-kick state and
   matching hole at the kick, plus both signs and zero control to
   pass the geometric gates at both resolutions. Test is void if
   no enclosure exists at kick time.
4. Compare L=16 at the coarse physical spacing and dt, same launch
   and density, unshifted and unforced after launch. Also test its
   rest state (reject if any witness or >1% kinetic plus loss).
   Compare mean late witness area and total empty-pixel area to L=12,
   both absolute and normalized by box area. Fixed area predicts ratio
   1, fixed free fraction 16²/12². Report which is closer in absolute
   ratio and whether shape gates pass. Two sizes cannot prove scaling.
5. Archive all summaries. For replay choose an unforced L=12 event
   by speed pass first among terminal geometric passes, then longest
   terminal track, then finer grid. If none pass geometry, take longest
   terminal track as a miss. Preserve exact masks at detector cadence,
   full-step speed series, sampled parcel states and recipe for replay.
