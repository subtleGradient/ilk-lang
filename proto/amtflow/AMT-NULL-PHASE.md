# Can periodic phase coupling keep emission without losing the energy floor?

## Freeze AT193

After [AT192](AMT-NULL-GROUND.md) take an OURS periodic
function of `X=χ−(σ+φ)/2` as the two-form coupling
coefficient and `Y=σ−φ` as the other difference.
Keep the same cold slope κ, matched clock action and
closed gauge field. Derive conserved charges, causal
principal part, integrated work at arbitrary spatial
scale and the fate of [AT188](AMT-NULL-TILT.md) on
uniform tilt. Check leading emission, exact cost in
symmetry and state, and the distinction between
bounded energy and a ground-state proof. Analytic only.

## Result · weak emission survives, the uniform-tilt instability does not

This changed comparison has a positive fixed-charge
relative energy over the full tested clock domain, with
no size restriction on the support. It still emits at
second order from the compact mechanical drive. But its
linearized dynamics on uniform relative tilt have a
positive conserved norm, ruling out the growing band
of the constant pump. The price is a physical relative
phase and a changed symmetry.

### 1. Periodic action and exact balances

Keep the [AT181 metric-dependent action](AMT-NULL-PUMP.md)
and replace only the metric-independent term by **OURS**

    −∫ f(X) F∧dφ∧dY,     X=χ−(σ+φ)/2,      Y=σ−φ,
    f(X)=a sin(κ X/a),     0<a≤1/4,    κ≠0.

This is a new periodic law on the whole real phase,
not numerical clipping of the former law. The interval
for a is a sufficient work bound, not a fit. The
derivative of the target-space two-form coefficient
is `f′(X) dφ∧dχ∧dσ`. Thus the exact source equations
in [AT181 §2](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
replace κ by `f′(X)` everywhere, with no derivative on
the principal variables. In particular the variable
coefficient gauge current is identically conserved by
`dX∧dφ∧dχ∧dσ=0`. The angular and energy exchange
identities hold pointwise with that same coefficient.
The principal cone is unchanged; X can be evolved by
its rate if not using the scalar potentials. Its value
modulo the period is now needed locally. Constant shifts
preserving X remain symmetries; generic shifts of X do
not. Simultaneous parity and exchange of φ and σ would
also have to exchange the distinguished optical axis,
so no such extra symmetry is presumed.

Two independent unbroken shifts are the common shift
and `δφ=0, δχ=1/2, δσ=1`. Their conserved currents
are obtained by differentiating the full Lagrangian
with respect to the gradients in these directions.
In [AT181 notation](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
the common current is `Σ j_i−K`, `ι_K d⁴x=f(X)F∧dY`.
The second is `j_χ/2+j_σ+K′` with
`ι_K′ d⁴x=f(X)F∧dφ`: indeed
`d(f F∧dφ)=−f′ F∧dφ∧dX` and
`S_χ/2+S_σ` has four-form `F∧dφ∧dX`.
There is no need for three independent improved charges
as in [AT192](AMT-NULL-GROUND.md). Subtracting the
common current and the rest constant from energy gives

    H_rel=H_tan−f(X) b_lab·∇Y.

Here lab means the uniform exterior rest chart. The
gradient of Y is a difference of two clock gradients,
not the norm of one clock. All balances are for smooth
data with compact perturbations, or sufficient decay for
the stated integrals and fluxes.

### 2. Bound the metric-dependent work even with large common boosts

Use `s_i=√Y_i` for the three proper clock rates,
`g_i=∇φ_i`, and `γ_i` for their laboratory Lorentz
factors. Let `G²=Σ|g_i|²`, `W_lab=(|E_lab|²+|b_lab|²)/2`.
Use the domain of [AT181 §3](AMT-NULL-PUMP.md#3-all-principal-modes),
in particular `0.9<s_i²<1.1`, `W<1/16`. There is no
bound on the boost of all three together relative to
the exterior. Each pure-clock tangent energy is exactly

    h_i(s_i,1) + 2P′(s_i²) |g_i|² [1−1/(s_i(γ_i+1))],
    h_i(s,1)=(s−1)2sP′(s²)−P(s²)+P(1).

This follows from `|g_i|²=s_i²(γ_i²−1)`. The bracketed
coefficient including `2P′` exceeds 0.43, and
`h_i(s,1)≥(s−1)²` since the derivative of `2sP′(s²)`
is `2P′/c_s²>2` in this interval.

For the field part work in the first clock's tetrad
with [AT175 notation](AMT-NULL-CLOCK.md#1-a-scalar-medium-with-explicit-energy-and-reaction),
`t=1−W`, `P_vec=E×b`, and `A,B,C` as in AT174.
The full field stress including the axis reaction minus
`(A−C)` times ordinary Maxwell stress has entries

    C [ t+2W+I,     −2 P_vec,     (I−t) I₃−2 E⊗E ].

These follow by inserting D,H in the rest stress, not
by transforming the gauge energy alone. The extra shift
current from this coupling has zero rest density and
spatial norm `2C |P_vec|/s₁`. For first-clock boost
magnitude v and factor γ, the laboratory field tangent
energy is therefore at least

    (A−C) W_lab + C γ² [ t(1−v²)+2W
       −(1+v²)W−4vW−4v²W−2vW/(γ s₁) ].

For `v≤1/4` the bracket is positive by `t≥15/16`
and `W≤1/16`. Otherwise it is at least `−13W`.
Since `C≤1/225` and `|g₁|²≥0.9 γ²/16` in this
second case, the loss is less than `0.065 |g₁|²`.
Also `A−C≥13/15−1/225>0.8`. Combining,

    H_tan ≥ Σ(s_i−1)² + 0.35 G² + 0.8 W_lab.

Finally `|f b_lab·∇Y|≤2a √W_lab G≤a(W_lab+G²)`.
Thus `H_rel` dominates the same expression with
coefficients 0.10 and 0.55 instead of 0.35 and 0.8.
At fixed common charge the integrated difference is
the actual translation energy difference, nonnegative
with equality only at zero field and uniform clock
gradients. This is a ground-state bound **in the
specified domain**. Uniform constant phase offsets
can be energetically degenerate. It is neither a proof
of global continuation nor a bound outside the domain.

### 3. What survives near rest

At equal initial clock values the pump slope is κ.
The [AT181 rate release](AMT-NULL-PUMP.md#4-exact-release-from-coincident-clock-slices)
has the same cubic-in-time electric onset. On each
fixed observation window `X=O(δ)` and
`|f′(X)−κ|≤|κ|³ X²/(2a²)`. Thus the quadratic
Maxwell source and [AT182 detector](AMT-NULL-RADIATION.md)
with its `O_detector(|δ|³)` field error are unchanged.
This does not transfer the infinite-time scattering
estimate without controlling differentiated phases.
For a different uniform phase offset the leading
amplitude instead uses the actual slope there and can
vanish. That is a new falsifiable dependency.

### 4. What fails on uniform tilt

Take [AT188's background](AMT-NULL-TILT.md) with
`X=g x`, `Y=0`, `F=0`. It is still an exact solution.
In its linearized coupled subsystem write y for the
variation of Y. The former coefficient μ becomes
`∂x f(g x)`, since the background three-form vanishes.
The free common and χ perturbations remain decoupled.
For compact perturbations the coupled energy

    ∫ [ (|E|²+|b|²)/2 + (3 y_t²+|∇y|²)/4
          − f(g x) b·∇y ] dx

is exactly conserved. Integrating by parts turns the
interaction into `∫ (∂x f) y b_x`, using `div b=0`;
the [AT188 cancellation](AMT-NULL-TILT.md#1-linearize-a-genuine-background)
is unchanged because the coefficient is time independent.
The bounded form is uniformly positive by Young's
inequality for `a≤1/4`. The argument also works on
period cells with compatible periodic data or with
Hermitian products for a common real Bloch phase.
Consequently there are no growing finite-energy or
real-quasimomentum exponential modes in that subsystem.
A constant-slope estimate near one phase cannot be
extended across an unstable wavelength for free.

The comparison therefore trades the broad-tilt amplifier
for a fixed-charge energy floor while retaining a weak
mechanical emitter. It does not recover the PP velocity
ledger, eliminate independent labels or establish a
particle. The complete apparatus is jointly boosted;
none of the energy estimates reset the moving clocks.
Analytic deduction after `95337e3`.
