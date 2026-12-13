# Independent audit of the stationary periodic pump

## Freeze · AT205

Check [AT205](AMT-NULL-PHASE-STATIC.md) against the
[AT193 law](AMT-NULL-PHASE.md) on the exterior rest slice. Reconstruct
the three tests from the action, including temporal terms, the moving
axis and both signed field invariants. Reject a residual electric term,
an uncontrolled phase multiplier, a missing boost factor or a nonpositive
lower bound. Check global potentials and cutoff errors without assuming
compact support or a bounded lift. Separate finite work at `0<a≤1/4`
from the proposed L² extension through `1/2`; check the kernel and scope
of the conclusion. Exact analytic audit only, no solver admission.

## Verdict · pass at `f877702`

The stationary exclusion holds. In fact finite relative work suffices
even through `a=1/2` **on this stationary slice**. This last refinement
does not extend the general dynamical energy estimate.

### Recover the signed tests

Compatibility makes each rate spatially constant, hence one by the bath.
With [AT181 signs](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction),
`F=−dt∧E−⋆₃b` in spatial form notation. Substituting
`dφ=dt+du−dY/2` gives the interaction density

    T_b = f b·z,       T_E = f E·(∇u × z).

The temporal momenta depend only on stationary derivatives, F and X.
A compact time test of integral one therefore kills all temporal test
derivatives. Varying `A₀`, spatial A and `(φ,χ,σ)` in direction
`(−1/2,0,1/2)` tests respectively E, b and z against their own
efforts after cutoff removal. The last variation preserves X and u
even with a variable multiplier. Subtract the second and third tests
from the first: the integral of `V−B−Z−2T_b` vanishes. No derivative
of f is discarded: it remains inside the divergence in the weak tests.

### Bounds before removing the cutoff

Keep the [full domain](AMT-NULL-PUMP.md#3-all-principal-modes),
including both extra relative speeds bounded by `1/4`. The proof only
needs `|g_i|²<1/10` and `W<1/16` from it. For `v=−g_φ` the ratio
between either Maxwell energy and the other is bounded by
`γ²(1+|v|)²<2` (momentum and directional stress bounded by energy).
Thus `W≤H²` and `H²≤4W`. Write `h=(E,b)`, `W=hᵀMh`; then
`0≤M≤Id`, so `|∇_h W|≤2H`. Also `R=I²+J²≤W²` by the Maxwell
energy-momentum identity in the axis frame. Hence `C≤1/225`.

For `a≤1/4` the cited AT193 lower bound suffices. Independently, in
the [translation energy](AMT-NULL-CLOCK.md) the unit rates cancel
all clock Legendre terms against the common charge, including the
axis reaction. With L rest-subtracted, the AT193 relative density is
`V−L−T_b`: the electric interaction cancels against its own Legendre
term. Direct differentiation gives

    V−L = Σ |g_i|²/(1+√(1+2|g_i|²)) + H²/2
          + (2I|E|²+2J²−R)/t₀ + C E·W_E.

Since `W/t₀≤1/15`, the field coefficient is at least
`1/2−2/15−1/15−2/225 > 0.29`. Thus for `G²=Σ|g_i|²`,

    H_rel ≥ 0.47 G² + 0.29 H² − √2 a G H.

This controls both squares even at `1/2` since `0.47·0.29>1/8`.
No assumption about separate convergence of unsubtracted charges
is needed when work means the integral of this relative density.

Static closure on ℝ³ supplies `E=∇A₀`, `b=−curl A`; in Coulomb
gauge `Â=−i k×b̂/|k|²`, so `∇A` is L². Homogeneous Sobolev gives
L⁶ representatives for these potentials and Y modulo constants.
All three spatial efforts are L²: smooth metric terms vanish at rest
with bounded derivatives here, and every interaction effort contains
a field or gradient times bounded factors. On the annulus `r<|x|<2r`
each error is bounded by the product of the L⁶ test tail, L² effort
tail and scale-independent L³ cutoff-gradient norm. The main products
are L¹. Neither a constant shift of X nor an amplitude test of X enters.

### Remaining sign and kernel

Under opposite logarithmic scalings of E and b, `δI=H²`, `δJ=0`.
Under z scaling alone, `δg_φ=−z/2`, `δg_σ=z/2`. Consequently

    V−B−Z = (1+2I/t₀)H² + z·(p_σ−p_φ)/2
             + C [(E,−b)·∇_h W + z·W_gφ/2].

The first bracketed contraction costs at most `2H²`. For the second,
`δv=z/2` has rapidity norm squared
`γ²|δv|²+γ⁴(v·δv)²≤γ⁴|δv|²`. Twice the rest momentum times this
norm bounds the energy change by `2W(10/9)/√10<H²` for nonzero
field. The clock Jacobian along the gradient segment has radial
eigenvalue `(1+2|g|²)^(−3/2)` and larger or equal transverse ones.
Thus the two diagonal coefficients are at least `13/15−3/225>0.85`
and `1/(2·1.2^(3/2))>0.38`. The cross loss `2aH|z|` cannot exhaust
them (`0.85·0.38>1/4`).

Zero integral forces F and z to vanish. Only now can each clock be
tested separately: the same cutoff yields `∫g_i·p_i=0`, forcing
every gradient to vanish. Constant offsets survive. This concerns
smooth whole-space solutions stationary relative to the bath, including
joint changes of observer. It says nothing about drift, oscillation,
defects, external support or continuation beyond the regular domain.
