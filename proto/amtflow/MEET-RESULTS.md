# A random impulse opened a measurable gap in the moving mesh

**Engineering result, not AMT evidence.** [Protocol](MEET.md). The new 3D representation can separate initially coincident material points under computed forces. No crack location, shape of a particle, cavity pressure or turning point is specified. The mesh supplies the possible paths. The unvalidated rule gives separation permission at **zero fracture work** and keeps a permanent record of any past rate crossing. The signed tensile branch extends below zero pressure. These are significant changes from the source.

> **Causality notice (2026-12-12).** The law integrated here is rejected as a causal medium at c = 1. Its longitudinal characteristic is √(1 + 4α/3) c ≈ 1.00485 c at the rest state every run starts from, and reaches 1.58 c relative to the material in the selected replay. Every speed below is a parcel speed and certifies nothing about signals. The runs and receipts are kept as diagnostics only. See [MEET-CAUSAL](MEET-CAUSAL.md).

## Forward experiment

[Screen](shatter/receipts/meet.jsonl): 4,224 elements, 672 internal parent faces, fixed exterior. Undriven peak speed 4.89×10⁻¹⁵. None of four .1c rms starts opened by .25. Three of four .2c starts failed the speed gate immediately. The remaining seed 12102 reached the all-six tensile criterion at .0625; its first drift produced missing volume 6.49×10⁻⁸ of the box. The half-step repeat in the original protocol was for seed 12101, not this seed. No rate of occurrence follows from a single valid strong start.

**Selected replay from zero strain**, [six histories](shatter/receipts/meet-follow.jsonl). Hold all but the first break intact for isolation. At t=.070:

| dt | Release | Parent center | Missing volume | Max relative energy error, ppm |
|---|---:|---:|---:|---:|
| .0005 | .06250 | 774 | .0000167480 | 7.875 |
| .00025 | .06225 | 774 | .0000177545 | 1.970 |
| .000125 | .06225 | 774 | .0000177559 | .493 |

All three tied controls retained volume within 2.3×10⁻¹⁶. Peak speed .98678c; this is a full-step parcel check, not a signal-speed bound. Time refinement at fixed mesh does not test lattice dependence. The negative pressure reached about −.394; it is **not** a valid nonnegative q input to the preprint.

## Does the opening depend on the release rule?

[Virtual-work comparison](shatter/receipts/meet-work.jsonl), tosh, same four development seeds. One-step separation only. All eight primary starts stayed below c through their respective observation windows. Times below are the first decision, not a lifetime.

| Seed | Virtual work .1 | Virtual work .15 | All-six .15 |
|---|---:|---:|---:|
| 12101 | none | .0620 | .0880 |
| 12102 | .1015 | .0645 | .0830 |
| 12103 | none | none | not run |
| 12104 | none | .0715 | .0790 |

At .15 the three positive cases each opened under both criteria, not necessarily at the same location. All matched tied controls retained volume to rounding. At .1 the 12102 hit had no counterpart under the stricter rule. At .15 halving dt for 12101 preserved both trigger times but quartered the one-step gap, as expected for separation from equal velocities. Worst relative energy error across the comparison was 10.72 ppm or less. Seed 12103 reached the **highest** peak rate (44.81) at .15 yet never met the virtual-work gate. Rate alone did not predict opening. Every positive history visited negative pressure, and the virtual-work test asks for outward relative acceleration by construction. This is evidence about the implementation, not an independently predicted fracture threshold.

## Reverse checks on the same data

On each of the eight moving samples I separately displaced each tip by ±10⁻⁷ along its outward rim normal, holding the others and the memory fixed. The energy derivative agreed with the stored Cauchy stress integrated against the virtual displacement gradient within 1.49×10⁻¹² absolute. The two outward forces at .070 were .00398 and .00335, both still opening the gap. These are **internal forces on the mesh nodes**, not prescribed surface pressures. No restoring equilibrium was observed in this interval.

* [Geometric reconstruction](shatter/meet_witness.py) reads the moving coordinates without using the solver's trigger, forces or gap estimates. Identify the one duplicated material point and shared rim. The two tips and rim give a volume matching the missing volume to 10⁻¹² absolute. At the midpoint of the tips, for **each** tetrahedron find a separating plane and take the smallest clearance across elements. At t=.070 this admits an empty ball of radius .000569. [All eight sampled geometries](shatter/receipts/meet-witness.json) admit positive radii. These are floating-point checks, not interval proofs. This tests local emptiness, not global absence of overlap or persistence.
* [Time samples](shatter/material_sample.py) store reference geometry, connectivity and mass once. Each frame holds time, positions, velocities, Maxwell memory and seams, plus the seven independent PP components (q, slip and rotation) when known. Reconstruct the metric and its domain from those components. `mechanics` computes F, Cauchy stress, pressure, pressure ratio and rate from the independent material data on read. The pre-kick frame has q=1, zero slip and rotation. [Controlled channel histories](shatter/check_meet.py) passed PP signs, reciprocal diagonal, singular rejection and file round trip. Post-kick physical slip and Clebsch rotation are **unknown**, not zero. No tensor stress feedback yet.
* Next physical comparison: construct independent deformation histories with known Maxwell loading and unloading, compare principal stress and recoverable work to samples at naturally selected faces. Do not fit a threshold to 12102. A real bridge needs a finite fracture-energy law, spatial and orientation refinement, contact and remapping, and independent evidence for the material-to-AMT channel map. A pinned solid mesh with relaxing strain has no demonstrated long-time fluid limit. No literal glass transition, vortex birth or self-binding was tested.

## Replay

Run on a compute host from the shatter directory with NumPy and `OPENBLAS_NUM_THREADS=1`:

```sh
nice -n 15 python check_meet.py
nice -n 15 python meet.py > screen.jsonl
nice -n 15 python meet.py --work > work.jsonl
nice -n 15 python meet.py --follow > follow.jsonl
nice -n 15 python meet_witness.py > witness.json
```

[Driver](shatter/meet.py). `--follow` writes `meet-history.npz`, overwriting the ordinary screen's sample. On cake, all 17 frames of the compact replay (`~/ilk-lanes/amt-meet-minimal/`, 4,711,690 bytes) reproduced the original material fields exactly (`~/ilk-lanes/amt-meet-follow/`, 13,188,582 bytes), including identical geometric and virtual-work audits. `--work` is the distinct virtual-force follow-up. The original screen predates expanded telemetry; the original reported normals are at release, while the replay measures current normals. Compare volume rather than these slightly different projections. `error` for an undriven sample is a placeholder because fractional error relative to zero is undefined.
