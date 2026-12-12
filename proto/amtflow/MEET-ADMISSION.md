# MEET diagnostic admission v1

**Causal admission fails at rest.** At unit reference density, perturb
`F = diag(1+h,1,1)` with Maxwell memory frozen. In the
[actual response](shatter/material_sample.py), `J F⁻ᵀ₁₁ = 1` along this
path. The pressure term in `P₁₁` contributes 1 to the tangent and the
deviatoric term contributes `4α/3`. Thus the longitudinal characteristic
squared in units of c² is **1.0097298034257118**. A centered difference
of the first Piola stress at `h = ±10⁻⁵` on cake gave **1.0097298034611457**.
Subluminal corner speeds cannot change that verdict. This check is for the
[historical mechanics](MEET.md), not a proposed replacement law.

## What passes the diagnostic

[Validator](shatter/meet_admission.py), schema `meet-diagnostic/1`, against
`1aab784`. The [driver](shatter/meet.py) writes a shared basename, saves
before checking contact, and can exit a tied one-drift run before its next
full-step gates. The [old witness](shatter/meet_witness.py) accepts a net
absolute volume, skips mechanics before release, and loses assertions with
`-O`. Keep the [original results](MEET-RESULTS.md) as historical evidence.

1. `capture(directory, **params)` runs the pinned generator once in a **new**
   directory. `run.json` binds the full returned stop record and NPZ byte
   digest to the source hashes, build and explicit recipe with SHA-256.
   `validate(directory, **params)` takes the expected inputs independently.
   Require canonical JSON and exactly one copy of each expected NPZ member:
   shared connectivity, reference and masses; contiguous frames on the
   historical cadence, including rest, launch, trigger and terminal state.
   No global overrides, mixed layouts, extra channels or bare archives.
   Hashes detect stale pairings, not authorship.
2. Replay from rest using the mesh, kick and constitutive APIs, independently
   assembling the two half kicks, relaxation heat, rate latch and first
   simultaneous all-six tensile decision. Require exactly one eligible parent.
   Compare every saved state by [RECORD3](RECORD3.md) field hash, including
   dtype, shape, both sided positions and velocities, memory, seams and clock.
   Check signed element volumes, parcel speed `<1` and relative energy
   residual including heat `<.001` through the last full step, even between
   saves. Check terminal books, trigger telemetry, parent and full trace where
   present. No cross-build tolerance for a changed state.
3. At **every** replayed open step orient each current subtriangle normal
   away from its own owner 0 opposite vertex. The other owner's centroid can
   cross the plane in overlap. For outward double-area vector `n` and mean
   paired jump `d = x₁ − x₀`, require `n·d/|n| > 0` separately on each of
   the three rim edges. With only the tip split, `Σ n·d/2` is the signed
   volume; require positive missing volume and closure within `10⁻¹²`
   absolute. Check jump telemetry to `10⁻¹²` relative, zero absolute tolerance.
   Require positive midpoint clearance from every tetrahedron and the box.
   The tied branch must retain the intact volume within `10⁻¹²`.

Only a successful `validate` return is a diagnostic pass. It identifies
the receipt by SHA-256 and reports the stop, trigger, parent, per-step
openings and rest tangent. Exceptions refuse admission; keep both files
for diagnosis. A failed or missing check is unresolved, not a physical
negative. The API requires the same single-threaded build. Capture changes
working directory temporarily; use a dedicated process.

## Reproduce

From the repository root, on the compute lane:

```sh
tools/ilk-remote --lane amt-admission --no-merge cake -- nice -n 15 env \
  OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 \
  ilk-python -O proto/amtflow/shatter/meet_admission_check.py
```

For a retained bundle, replace the script and arguments after `-O` with
`proto/amtflow/shatter/meet_admission.py --capture NEW_DIR --seed 12102 --rms .2 --dt .00025 --follow`.
Omit `--capture` to validate the same directory again. Add `--tied` for a
separate tied follow control. Without `--follow` the released path ends
one drift after the trigger.

On cake the new selected run matched the compact historical NPZ in
`amt-meet-minimal` byte for byte. The 17 samples replayed with parent 774
at `.06225`, 31 open steps (250–280) through `.070`, final gap
`1.775454459429504e-5` and midpoint radius `0.0005689948262873626`.
This binds the new capture; it does not supply a missing historical receipt.
All 11 [regression tests](shatter/meet_admission_check.py) passed on cake
with `-O`, including positive net volume with one overlapping edge, a
misleading second centroid, tied terminal failures, changed pre-break state
and ambiguous or stale archives.

## Deliberate limits

* Only the pinned `cube(4)` all-six first hit and matched tied follow are
  supported: development seeds 12101–12104, rms `.1`, `.15` or `.2`,
  dt `.0005`, `.00025` or `.000125`. This input range does not imply that
  every combination was run. Reject `end`, unresolved contact, speed/energy
  stops, multiple releases, and the tied one-drift shortcut: even a good
  `error_after` lacks a saved terminal state. Do not infer a control from a
  different horizon.
* `work=True` is disabled. The driver decides whether to save a trigger
  **before** replacing all-six readiness with the work criterion. That
  criterion mixes pre-relaxation area-weighted traction with accelerations
  from post-half-relaxation forces. A versioned work path needs an explicit
  time convention, the actual trigger state and matching independent replay.
* The historical rest sample alone supplies `q=1`, zero slip and zero
  rotation. Moving `q`, transverse slip and Clebsch rotation are unknown.
  Neither pressure nor material curl fills them. No physical tensor,
  fracture cost, global nonintersection, between-step contact, persistence,
  mesh convergence or species claim follows.
