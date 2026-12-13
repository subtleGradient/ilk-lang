# Acoustic trains: independent analytic review

## Freeze · target `9c82886`

Review [the train proof](AST-CUBIC-TRAIN.md) for the same intact law,
both masses and finite positive relaxation time. Reject a fixed-slab
inference if the principal energy loses a constant per scaled time,
the acoustic inverse acts on a constraint mode, any nonlinear remainder
escapes the bootstrap, or the focus estimate loses uniformity in its slot.
Test bounded packing by requiring disjoint full causal neighborhoods,
small initial slopes and divergent integrated excess simultaneously.
Check the printed powers before varying them. A shrinking lifespan
does not certify continuation on a common interval. Analytic only;
no [physical admission](../../.tasks/task-shatter-relativity.md) or runs.

## Verdict · after `be13d0e`

**Fixed T: passes on the whole space.** I find no missing long-time
factor or incompatible forcing in the argument at `9c82886`. It uses
the smooth near-rest reduction of [CT4](AST-CUBIC-REGULARITY.md),
not just a dispersion relation. **Common bounded support: yes on
shrinking intervals**, with a change of amplitude. The two conclusions
do not combine into a fixed-T bounded-support proof.

### Which characteristic spaces are used?

Write Q for the normalized perturbation of the label gradient and d
for the normalized label rate. Exactly `Q_r=∇y d`, even in the nonlinear
system. Thus for `ξ=ρ n ≠ 0` every row of Q stays parallel to n. In
`Q=q⊗n` coordinates the rest principal evolution on `(q,d)` is

    q_r=iρ d,    d_r=iρ [c_T² I+(c_L²−c_T²)n⊗n] q

before memory forcing. Both squared speeds are positive; the transverse
projector is `I−n⊗n`, requiring no global polarization frame.
`C M` and `F_E` have zero Q rows. In particular the nonlinear residual
is compatible, not merely small. `A⁻¹` on these inputs costs `C/ρ`;
`A⁻¹C` lands in the same compatible space, including when applied to
`M_r`. No inverse exists on the entire unconstrained gradient block.
The point `ρ=0` needs no prescription in the L² estimates below.

For **variable** coefficients the energy needs a full symbol, not
the preceding restricted inverse. In the [transport-column construction](AST-CHARGE-MECH-EXIT.md#L158)
at speed `s=v·n`, the ansatz `(q⊗n,−s q)` solves the compatibility
rows identically. The remaining matrix at rest has eigenvalues
`α,α,1+4α/3` up to overall sign before division by w. Uniform
invertibility persists by compactness. Subtracting these particular
columns removes the memory/heat block above the diagonal without
dividing by s, even when it meets a stationary curl mode. Pull back
the positive elastic, transport and separate scalar symmetrizers.
This is a symbol argument; no variable Fourier projection is asserted
to preserve exact curls. Near rest all material speeds stay strictly
inside light, and the scalar principal part is the constant wave.

### Long-slab accounting

Use `R=T/h≥1`, `0<T≤T₀` and `N∈[R/3,2R/3]`. Constants here depend on
T₀ and the fixed law, not a lower bound for T. For both applications
`b≍R^(−9/10)` (fixed T permits a fixed prefactor). In particular
`h≤T₀/R`. Write `I=∫p dr` on any prefix and bootstrap `I≤R^(17/20)`
and a fixed large `H¹⁰` bound as in the train.

* The rest Fourier energy commutes with band cutoffs and cancels
  the rest principal evolution exactly. In the high-band correction
  the angular symbol derivatives of the **difference** from rest
  are `O(b‖W‖∞)` and their spatial Lipschitz bounds are `O(bp)`.
  Freezing at band `2^j` costs `O(2^(−j)bp)` in the coefficient,
  offset by one derivative. The same first moment bound controls
  commuting a band multiplier past a coefficient. The time derivative
  costs `O(bp)` since `‖W_r‖∞≲p`. At low frequency use the exact
  rest energy and put the derivative on the output cutoff or the
  coefficient. Together with the stated tame product bound these
  give exponent `C(hR+bI)`, bounded before improving I. A generic
  `exp(CR)` local estimate would not suffice.
* The negative norm argument uses `‖W ∂W‖_{6/5}≤‖W‖₃‖∂W‖₂`
  and likewise for `W²`. Initial `Ḣ⁻¹` is uniform from the two
  potential derivatives. Thus `sup ‖W‖_{Ḣ⁻¹}≲1+bR` and
  `h‖A⁻¹ E‖₂≲h+b`. In `D_v(M+hJA⁻¹E)` the `hJE` cancels;
  advection on the correction uses `v·∇(JA⁻¹E)`, not an inverse
  acting on advected data. This term including h costs `O(hb)`
  in L², as does `hJA⁻¹F_E`. The remaining linear memory term
  costs `O(h‖M‖₂)`. Transport growth `O(bI)` and `hbR≤T₀b`
  give `sup ‖M‖₂≲h+b`, hence `H⁴` size `O(b^(3/5))`.
* Scalar forcing after normalization is at most `O(hb)` in H⁹
  beyond the linear part, giving `O(b)` there from zero data.
  Both `F_E` and memory advection cost `O(bp)` in H⁹, so the
  compatible half-waves of `E+A⁻¹CM` have integrated H⁹ forcing
  `O(T₀+bI)`. The `(4,4)` estimate through two derivatives needs
  only orders `1/2` through `5/2` on each input. Hence

      I ≲ R^(3/4)+R(b^(3/5)+b) ≲ R^(3/4),
      bI = O(R^(−3/20)).

  This closes both bounds, including the outgoing portion. Subtracting
  the full rest linearization costs `O(bI+hbR)` in H⁹; omitting
  memory advection from this subtraction would be unjustified.

At fixed T the longitudinal zero-relaxation acoustic plane is
`z+4δ/3=0`; the stationary eigenvector has `δ=αz`, so there is no
initial stationary component there. At fixed positive ρ the root
error `O_ρ(h²)` accumulates at most `O_ρ(hT₀)` in phase and the
projection error tends to zero independently of the initial phases.
The uniform energy bound times `ρ²|F̂|` dominates the **supremum**
of the Fourier error over slots and times, with H⁴ weight integrable
after squaring. Thus the claimed attenuation and fixed-width scaled
focus window follow. For `T→0` even comparison to the unrelaxed
principal solution costs only an additional `O(hR)=O(T)`.

### Packing test

For `h≪T` the full disturbance fits inside radius `c_L T+h+T<3T`
per center. A cubic lattice of spacing `7T` suffices. With `n≍R`
slots this needs side `O(T R^(1/3))`. Conversely disjoint enclosing
cones of this type in a fixed ball require `n T³≲1` by volume.
Even with fewer slots, `n≲min(T/h,T^(−3))≲h^(−3/4)`. Thus the
printed `b=h^(9/10)` cannot make the slot sum `nb` diverge.
In fact for that amplitude the single-shell bootstrap still works:
`b≲R^(−9/10)` and `h+b≲R^(−9/10)` suffice for the upper bounds.
Take the maximum of the per-shell `W^{1,∞}` norms, bounding the
wave part in time L⁴ by the fourth-power sum and the memory and
scalar parts uniformly. Smooth reconstruction and disjointness give

    ∫₀ᵀ ‖∇δ‖∞ dt ≲ b [n^(1/4) R^(3/4) + R((h+b)^(3/5)+b)].

The first term is `O(b h^(−3/4))` by `nT³≲1`, and the second is
`O(h^(9/10−1+27/50))` for bounded T. Both vanish. This uses the
maximum only after estimating each shell; the transformed wave and
memory multipliers themselves need not preserve support.

Instead take

    T=h^(1/4),    R=h^(−3/4),    b=R^(−9/10)=h^(27/40).

Now `T R^(1/3)=1`. Choose a fixed small multiple of R disjoint
windows in the middle third and the same number of lattice sites.
This bounds the support throughout `[0,T]` in one fixed ball.
The [initial shell formula](AST-CUBIC-REGULARITY.md#1-choose-the-gain-before-choosing-the-physical-scale)
gives initial slopes `O(b/(hN))=O(b/T)=O(h^(17/40))`.
Amplitudes are `O(b)`, `sup ‖∇Z‖₃≲R^(1/3)b→0`, and initial
relative energy is `O(Rh³b²)→0` with zero initial heat. Yet

    ∫₀ᵀ (‖∇δ‖∞−ε)₊ dt ≥ 2an(c b−hε) ≳ R^(1/10) → ∞.

For fixed positive T the same disjoint-cone packing in a bounded
ball allows only boundedly many centers. Continuing the shrinking
examples past their controlled slab would require estimates after
causal overlap. Neither an obstruction to all other geometries nor
smooth existence up to a common positive time follows from packing.
