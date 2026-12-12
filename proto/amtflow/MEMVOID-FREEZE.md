# MEMVOID — proposed local cohesion and memory, pre-run freeze

2026-12-12. [DILATE2](DILATE2.md) lost the enclosure and the quiet
reference sheet. Test a finite-range stress split with no bond labels.
Let R and S be the parcel density sums at radii .8 and 1 respectively
using [COHERE2](COHERE2.md)'s normalized compact kernel scaled by radius.
S is the transported mass density. Per unit mass take

    e = exp(.5) − (1.5+ln R)/R + A(R−S)/2 + B(ln R−z)²/2
    z' = (ln R−z)/τ,    dissipation = B(ln R−z)²/τ.

Use the exact negative position gradient at fixed z. No traction
beyond unit range even with memory. Equilibrate z initially. The split
adds a shorter-range repulsion and longer-range attraction, cancelling
identically for uniform continuum density, so relaxed P=.5+ln ρ.
It adds positive leading density-gradient energy (the wider convolution
has larger second moment). Choose A=2/b², b=exp(−.5): each added
pressure has magnitude K=1 at b. This choice and range ratio are
**ours**, not implied by the EOS. Discrete self terms included; test
actual initial mechanical pressure by virial. No negative-pressure cut.

Take unit length c t_r, τ=1, B=4α/(3b), α=1/137.036. Thus extra
instantaneous longitudinal modulus at b is 4αK/3, borrowed from
[SPALL](SPALL.md); here it is added to relaxed K. Scalar log compression
is a proposed longitudinal surrogate, **not** full deviatoric AMT.
Strang split exact fixed-position half relaxations around velocity
Verlet; book actual storage lost in each. No thermostat or gap tether.

## Gates

* Periodic L=12, 36×42 staggered near-triangular parcels with mass
  144ρ̄/(36×42), dt=1/48. Screen to 48 at ρ̄=.46,.50 and U=.55,1.05.
  Use both [DILATE2](DILATE2-FREEZE.md) packets scaled spatially by
  .6; also a compact radial release (outward sign, radius 4, same
  gradient profile U) to test localization separately. No density seed
  or circulation. Rest at both densities. No controls used to tune.
* Score every .5 by the same possible/witness torus detector, pitch
  1/8, half-box exclusion, minimum area π and empty radius 1. Unique
  overlap required. Screen persistence: one track covers last 16,
  area max/min ≤1.5, mean area change first to last eight samples
  ≤15% in magnitude. Spin optional. Rank by persistence, longest
  duration, peak nearest distance, then smaller U and density.
* Extend highest ranked excited recipe to 144 (12 nominal crossings).
  Require same track throughout last 48 with same area gates and
  late kinetic energy ≤10% initial total. Compare (.137,.219) center
  shift, 48×56 with dt=1/72, unexcited, zero-pressure-density b and
  B=0 controls through 144. For pair winner include each single.
  Require original, shift and refinement to pass with late mean areas
  within factor two; report controls separately for attribution.
* Reject if initial vacuum possible, sampled total energy including
  relaxation loss drifts >.2% of initial energy or momentum changes
  >1e−8. Reject tensile attribution if initial virial pressure ≥0,
  or matched rest develops a witness or converts >1% of initial energy
  into kinetic plus loss; check rest at both grids. Nonfinite/stalled
  dynamics stop unresolved. No survival beyond measured times inferred.
