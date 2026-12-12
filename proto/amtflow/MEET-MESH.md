# MEET mesh challenge — freeze before launch

Development instrument only. [Work order](../../.tasks/task-shatter-mesh.md),
[parent measurement](MEET-RESULTS.md), [law and gates](MEET.md).
Baseline tree `1aab784c`; no holdout or physical promotion. Test the
all-six, first-release-only branch. No amplitude search, further breaks,
contact model or replacement seeds.

## Fixed input

Use the exact [MEET gradient](shatter/meet.py) on the unit cube, extended
by zero outside (both envelope and gradient vanish on the boundary).
For each seed fix **one** multiplier: nominal speed divided by the
original n=4 lumped-mass norm, including its pins. This reproduces the
original discrete kick; *do not* renormalize on other meshes. Use the
actual launch kinetic energy in each conservation test. Report its
variation, including a common midpoint quadrature check (32³, 64³).
Also look at the nested grid points i/16, i/32, i/64 for a speed
counterexample, independent of mesh dynamics. A single ≥1 suffices;
the sampled maximum is only a lower bound. No rescaling on failure.

## Cases

Density one, zero strain and memory, rest then one kick. h=1/n.
Pinned exterior. Unless noted dt=.0005. Stop as in MEET (speed ≥1,
relative energy error ≥.001, invalid state, or failed positive opening).

* Primary: 12102 at .2 through .070. Secondary: same seed at the
  already published .15 through .090 (old all-six onset .083).
  Compare n=4,6,8 at identical dt, plus dt/2 at n=4 and 8. Include
  the published dt/4 n=4 .2 repeat. Rotate the lattice 90° about
  the cube z axis through its center at n=4,8, holding box and
  physical field fixed. This changes the body diagonal. At n=4
  also use cyclic xyz permutation as an equivalent-lattice check.
* For both amplitudes at n=4 add one resting layer on all sides
  (box [−.25,1.25]³), first aligned, then displace the entire
  lattice and supports +h/2 in x relative to the unchanged kick.
  Compare aligned vs unpadded for support sensitivity, then shifted
  vs aligned for phase sensitivity; the latter also moves the wall.
  Check pin speed/displacement and mass on every run.
* Undriven at n=4,6,8 and padded n=4, and weak 12102 .1 at n=4,6,8
  through .070. Replay each previously rejected 12101/3/4 at .2
  through .070 or failure at n=4,8. Run a separate tied history for
  **every** release through the same target. No hit by a short
  horizon says nothing about t=.25.

## Readouts and decision

* Record launch and full-step gates, first eligibility (uncertainty
  one dt), minimum pressure, weakest triggering tension, signed
  normal jumps, missing volume against the fixed box, and work.
  Compare at .065/.070 (secondary .085/.090), including intact
  zeros; no extrapolation across stops. Integrate relative nodal
  force `(m0 F1 − m1 F0)/(m0+m1)` against change of tip separation
  by endpoint trapezoids from release. Check against the change
  in reduced-mass kinetic energy, report discrepancy. This work
  includes sliding; it is **not** fracture cost. Tied relative work
  is exactly zero. A multi-center or non-simple split needs a new
  geometry audit; do not pick a favorite tip.
* Check volume with independent common-rim geometry. On the same
  states also integrate the projected rim-normal thickness by
  midpoint raster at pitches 1/64, 1/128, 1/256 in the rim plane,
  and sample every .001 vs .005 on the absolute clock. Report first
  detected positive volume and matched-time differences; neither
  detector feeds the solver. Compare to the unbinned measurement.
* Reject robustness for a change of admissibility, opening/no opening
  or sign on the same input. Require positive work and gap at the
  target for both historical positives. For a numerical survivor
  require onset differences ≤.001 and target volume and work within
  10% of the finer (or aligned) value across the last mesh pair,
  step halves, rotations, phase and support checks. Same 10% target
  tolerance for finest raster vs geometry and work vs kinetic check.
  Require mass and pin errors, rest peak speed, tied missing volume
  and geometric closure errors ≤1e−11 absolute. These are engineering
  discrimination thresholds, not continuum error bounds. Report
  actual differences, including failures. Missing comparisons are
  unresolved. A failed gate blocks evidence pending repair and a
  new freeze; it cannot refute a physical fracture law.
