# Independent audit of the radiation lift

## Analytic freeze · AT8

Target: [AT8](AMT-RADIATION-LIFT.md), Git blob
`8313a2b30e5b258f7970fc1904cd5eae90ada575`. Test the universal
late-slice lower bound for a fixed nonzero smooth compact free pair
in the [AT7](AMT-COMPACT-LIFT.md) inertial bath. Require a positive
packet-dependent constant multiplying **t² in squared spatial norm**,
independent of the lift and valid at every sufficiently late lifted
slice. Exact analysis only; no fitted thresholds or runs.

Reject if the radiation limit loses a derivative, misses a support
component or admits a nonradiating pair; if zeros, sign, angular
variation, cutoff derivatives, a boundary term or unbounded rates
invalidate the pairing; or if the estimate needs extra gauge, energy
or chart assumptions. Independently test the rate and load corollaries,
zero data, curl sign and the slip-relaxed control including its axis.
Check which orthogonality assumptions the proof spends. Separate
necessary conditions from existence and [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes at `69a9c38`

The lower bound already holds on one fixed patch in outgoing
coordinates. The rate corollary can be strengthened for a lift
throughout the interval. Neither result guarantees even one such lift.

### Reconstruct the radiation, including its norm

Use scaled bath time and three open spatial dimensions, with the
initial slice and tetrad transformed together. For the stated signs,
`ė=−curl b`, `ḃ=curl e`. Both divergence constraints propagate and
remove the gradient term in `−curl curl`, giving unit-speed waves.
Both initial rates are compact in the same ball as the fields. The
local identity `∂t (|e|²+|b|²)/2 = div(e×b)` conserves the integral W
by finite support. In particular the outward flux is **−e×b**.

For one component with initial data `(f,g)` define
`Ph(s,n)=∫_{z⊥n} h(z+sn) d²z`. The candidate profile is

    F = (Pg − ∂s Pf)/(4π).

Indeed for `u=1/ρ`, `s=ρ−t`, the near sheet of the Kirchhoff sphere
has axial coordinate and rescaled surface weight

    a = s + u|z|²/(1−su+H),   ρ dS/t = d²z/H,
    H = √((1−su)²−u²|z|²).

For `|s|≤R+1`, `|z|≤R` and sufficiently small u both denominators
are uniformly positive; the other sheet lies beyond the ball.
Rotate the fixed integration disk in smooth local frames on a finite
cover of the sphere. The integral for `ρ K_t h` is smooth up to
`u=0` with bounded derivatives of each fixed order. Applying
`∂t|x=−∂s` before Taylor expansion proves the formula and uniform
`O(ρ⁻²)` field error with s and angular derivatives; at fixed s,
`∂ρ=−u²∂u` improves the error by one power. No moving edge term:
the data are smooth through the support boundary. For `t>R` the
sphere misses the data on both sides of `|s|≤R` outside the shell,
also for the differentiated mean.

At fixed time `∇=n(∂ρ|s+∂s)+ρ⁻¹∇S²` on scalar components. Comparing
leading terms yields `n·E_s=n·B_s=0`, `B_s=−n×E_s`. Smooth compact
s support kills all integration constants. Thus `E×B=−n|B|²`,
consistent with the flux, and the exact normalization check is

    W = lim_{t→∞} ∫ (|ρe|²+|ρb|²)/2 ds dΩ = ∫ |B|² ds dΩ.

The integrals are over the fixed shell coordinates. A nonzero pair
therefore has a regular interior patch. No uniform lower bound over
all angles, all s or all packets follows.

### Independent local test with a fixed polarization

Choose a constant unit vector a pointing along B at one nonzero
point. Shrink to a patch with `a·B≥m>0`; choose any nonnegative
nonzero smooth bump φ compactly supported there. Write `P_t` for
the spatial image of its closed support. On this set
`ρ² e×b=−n|B|²+O(t⁻¹)` uniformly. Normalization is Lipschitz away
from zero, so both exact orthogonalities force
`|n×r|≤C|r|/t`, including at r zeros. No sign choice for r is needed.

Use `Y=a φ/ρ`, extended by zero near the origin. At fixed t,

    curl Y = (n φ_s/ρ + (∇S²φ − n φ)/ρ²) × a,
    ∫ b·Y dx = ∫ φ a·B ds dΩ + O(t⁻¹).

The leading dot product with r costs `|n×r|/ρ`; the rest costs
`O(|r|/ρ²)`. Even the cutoff transition lies inside the regular
patch. The same computation componentwise gives AT8's test with
`φ a` replaced by `ζ B`. Curl is formally self-adjoint here:
`div(r×Y)=Y·curl r−r·curl Y`. Thus for all sufficiently late slices,

    0 < (m/2)∫φ ds dΩ ≤ ∫ r·curl Y dx
      ≤ C t⁻² |P_t|^{1/2} ‖r‖_{L²(P_t)} ≤ C′ t⁻¹ ‖r‖_{L²(P_t)}.

This needs only local square integrability, almost-everywhere
orthogonality and distributional `curl r=b` on a neighborhood of
the test. Large oscillations, arbitrary potential rates and exterior
tails cannot change it. A hidden sheet current inside the patch
would change the curl hypothesis. The test avoids the full-shell
projection in the freeze: there is no need to estimate alignment
at radiation nodes or differentiate r. Reversing both evolution
signs reverses B relative to E and the flux sign convention, leaving
the magnitude argument intact.

### What growth costs

For the [instantaneous ledger](AMT-PACKET-STRESS.md) with fixed
positive α and nonnegative other squares, `D≥|r|²/α³`. Hence even
its patch integral must grow at least quadratically. W contains no
such term. This is a signed-amplitude coefficient test on bath
slices, not a Lorentz scalar energy estimate, a uniform expansion
at fixed finite amplitude, or an exchange law.

For a smooth history on all of space through time T, induction
gives `ṙ=e+∇χ` by simple connectivity. With T-orthogonality
`r·e=0`, the absolute derivative of `|r|` is bounded by `|∇χ|`
almost everywhere, also on its zero set by absolute continuity.
For initially compact r choose late `t_j=t_*+jL≤T` with fixed
`L>2R`, j starting at zero, so all `P_{t_j}` miss the initial
support and are pairwise disjoint. Keep each spatial set fixed
through the time integration. Then

    c t_j ≤ ‖r(t_j)‖_{L²(P_{t_j})}
          ≤ ∫₀ᵀ ‖∇χ(τ)‖_{L²(P_{t_j})} dτ,
    c (Σ_j t_j²)^{1/2} ≤ ∫₀ᵀ ‖∇χ(τ)‖₂ dτ.

The second line uses the Euclidean triangle inequality and
disjointness, as in [AT7](AMT-COMPACT-LIFT.md#2-a-lower-bound-on-what-cannot-be-discarded).
The times in the last half alone give **Ω(T^{3/2})**, strengthening
the single-slice linear bound. This requires a history, unlike the
curl test. It bounds neither instantaneous dissipation nor a
pointwise rate at every late time.

### Controls and limits

* Spatial `r=l∇β` gives `r·b=0` by the triple product. The
  [strong slip reading](AMT-LIFT-RATE-REVIEW.md#what-the-sources-constrain)
  supplies `r·e=0` separately. Neither gradient orthogonality nor
  `e·b=0` supplies that second condition. Dropping either r constraint
  loses the normal-line inference; this alone does not prove existence
  when only `r·b=0` is dropped.
* For the relaxed control choose `r(0)=ṙ(0)=f(d,z) θ̂` with a nonzero
  smooth compact bump at cylindrical distance `d>0` away from the
  axis, and solve the vector wave equation. Divergence stays zero.
  Uniqueness preserves rotation equivariance and `r(Sx)=−Sr(x)`
  for meridian reflections S. Thus r is azimuthal off axis and
  vanishes on axis by smooth symmetry. Its curl is meridional;
  `e=ṙ` and `b=curl r` solve both signed equations since
  `Δr=−curl curl r`. Initially `r·e=f²`, violating precisely the
  slip test among the two dot products. Locally `β=θ`, `l=d r_θ`
  even gives orthogonal gradients off axis. The smooth vector wave
  has no axial defect; the angle is not a global smooth potential.
  Its uniform `O(ρ⁻¹)` shell bound and finite-time smooth compact
  evolution bound `‖r‖₂` for all future times.
* For `e=b=0`, even `r=0` passes with no growth; W positivity is
  indispensable. Without both divergence constraints, compact
  stationary gradient fields can evade the radiation argument
  (e.g. `e=∇f`, `b=r=0` if slip divergence is relaxed).
  No conclusion here for driven waves, altered cones, noncompact
  data, or global continuation of a nonlinear medium.
