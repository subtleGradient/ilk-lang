# Can fixed relaxation prevent short-wave breakdown?

## Freeze CR4

At fixed positive M, τ, both material masses and fixed bounded C3
law, test the [CR3](AST-CUBIC-STEEPEN.md) crossing mechanism for
compact three-dimensional forces from cold rest. Predict a family
with vanishing total work and material amplitudes, bounded initial
first derivatives after launch, and no common smooth continuation
to a prescribed finite deadline. Use short wavelength, not a
change of the physical law. Require a uniform local launch, full
thermal terms and scalar back-reaction, finite causal domain and
control of constants when the scaled mass tends to zero. No
assumption that the short wave remains tuned; no physical run.

## Result · small work does not guarantee a smooth intact evolution

For every fixed positive deadline H there is a bound on initial
first derivatives, **depending on H and the law**, and a sequence
of compact smooth longitudinal drives from rest with that bound
at release, vanishing absolute work and no smooth admitted evolution
through H. The bound is not small. The mechanism is compressive
characteristic crossing in a planar interior. The claim about the
full compact solution is an upper lifetime or earlier domain exit;
there is no claim that its first failure must occur at the center.

### 1. Keep the physical law fixed

In the far-rest frame choose `k=K/ε`, `λ=1/k`, `X=kx`, `t′=kt`
with K large but fixed before taking ε small. Scale the labels by
k too, so their gradients, proper density `s`, four-velocity and
natural metric do not change units. Use primes for the new time
coordinate only in this paragraph. The material equations divided
by k have precisely the same coefficients and a scaled rate
`ν′=ν/k=ρ ε`, `ρ=ν/K`. The force density divides by k, but
`H_U·∂′U` does **not** acquire another small factor. The wave
equation in these coordinates is

    U_t′t′−Δ_X U=−λ² (V_U+H_U).

Both cones scale together. This is a coordinate and units change,
not a change of constitutive mass or clock law. The dimensionless
carrier has wave number one and is not at CR1 resonance.

### 2. A uniform launch from zero fields

In scaled time use a smooth bump of integral one supported in
`(−h,0)` for fixed small h. The scaled spatial force is the bump
times

    ε w c ∇_X [ζ(λX) cos X₁].

Choose a fixed smooth compact ζ equal to one in a physical ball
of radius `H+2` in the normalized units. In physical variables the
spatial force is the gradient of the corresponding physical scalar
potential; `f⁰=v·f_sp`. Higher physical derivatives of this force
are not uniformly bounded. At scaled unit distance the force and
all fixed-order spatial derivatives are `O_h(ε)` uniformly in K
and ε for `K≥1`. The [compatible local estimate](AST-CUBIC-REGULARITY.md#L105)
on balls enlarged beyond the light horizon of the pulse, with
smoothly truncated data and force, gives a uniform small solution
through release. Local uniqueness patches these balls. Here use
first derivatives of U in scaled coordinates as wave unknowns
and include U itself in the norm; no inverse scaled mass enters.
The scalar source is `O_h(λ² ε³)` in each fixed local Sobolev
norm by the wave equation with zero data and smooth dependence.

Thus the released material amplitudes are `O_h(ε)` and their
physical first derivatives `O_h(K)` uniformly, including shape
and heat. The physical first derivatives of U and of its rate
are bounded too. Per unit physical volume the integrated absolute
power costs `O_h(ε²)` because velocity costs `O_h(ε)` and the
physical force time integral costs `O_h(ε)`. The support has
fixed bounded volume. No negative-work cancellation is needed.
In the planar interior the starting estimates of CR3 apply with
scaled rate `ρ ε`, and scaled scalar data `O_h(λ²ε³)`.

### 3. Uniform crossing estimate for a small rate-to-amplitude ratio

Use scaled variables from now on, suppressing primes. Let C₀ exceed
`π/(|g₊|c)` by a fixed positive margin as in [CR3 §4](AST-CUBIC-STEEPEN.md#4-characteristic-crossing).
Bootstrap amplitude and per-period variation of Y by `K₀ ε` on smooth
prefixes through `T=C₀/ε`. Choose K₀ large first. All errors below
may depend on K₀, C₀, h and fixed coefficients, not on the large
K. Require `K≥1` and `ρ≤1`.

The periodic scaled scalar energy with potential `λ² V` is positive.
Its square root is bounded by `C λ² ε²` by work against the source
`λ² H_U`. Thus `‖∂U‖₂≤Cλ²ε²`, `‖U‖₂≤Cλ ε²` and in one dimension
`‖U‖∞≤Cλ ε²`. This explicit cancellation of one inverse λ matters.
The wave formula with the mass term on the right now gives
`‖∂U‖∞+‖∂U_X‖₁≤C λ² ε` using the same differentiated source
estimate as CR3. In physical units the integrated momentum of
the field **per unit volume averaged over a period** is at most
`C λ² ε⁴`: convert both derivatives back before using the
mean-momentum identity.

The remaining changes to [CR3 §§2–3](AST-CUBIC-STEEPEN.md#2-bounds-that-do-not-require-a-uniform-pointwise-slope)
are as follows. They are needed because `ρ ε` is larger than ε².

* Transport gives `sup |z|+sup ∫Z ≤ Cρ ε` since
  `ν′ T=ρ C₀`. Here `Z=|z_X|` as in CR3. The acoustic trace of Z
  is `≤Cρ`, using `O(1+T)` copies of the initial and injected
  variation per period.
* In the projected derivative estimate the mixed product integrates
  to at most `Cρ P` for total transported acoustic variation and
  source P. Rate times variation costs `Cρ ε`. Field terms cost
  `Cε²` or less using the preceding scaled bounds. Thus

      P ≤ C_initial ε + Cρ P + Cρ ε + Cε².

  Choose ρ sufficiently small after K₀. The near-rest frame inverse
  is fixed, mean p vanishes and mean r is `O(ε²)` from conserved
  total momentum. The cold rest linear coefficient is unchanged
  because the heat contribution to momentum is proportional to
  velocity. This improves both bootstrap bounds.
* In the signed Riemann-coordinate integral the constant multiple
  of `dz` contributes `O(ρ ε)`, and its variable remainder costs
  `O(ε)·O(ρ)`. The algebraic source costs `O(ρ ε)` and field terms
  at most `O(ε²)`. Thus `R₊` varies by `O(ρ ε+ε²)` on its ray.
  The speed expansion has the same error because of z. The opposite
  family still integrates to `O(ε)` using the periodic label
  displacement: `R₋=r+cp+O(ε²)` since the frozen coordinates vanish
  at y zero for every z. In `dξ/dt=r+λ₊p` even the extra speed
  error multiplies p.

The resulting characteristic position at T is

    X(T;x)=x+cT+g₊ T R₊(0,x)+O(ρ+ε).

Choose K large enough that the ρ error is smaller than half the
strict crossing margin, and `C₀/K<H`. Then take ε small. Rays
from `−π/2` and `π/2` would reverse order. Thus the periodic
solution cannot remain smooth through this scaled time, which is
the fixed physical time `C₀/K`.

### 4. Transfer and limits

The cutoff plateau covers the backward light domain of an entire
central period through `C₀/K` for small ε, including the launch.
If the compact solution stayed smooth and in the admitted domain
through H, local uniqueness would agree with the planar solution
there as long as the latter exists. The smooth compact solution
would bound all derivatives on a full period up to any earlier
planar endpoint and allow periodic restart, contradicting crossing.
The planar amplitudes remain small while this argument applies.

This is a fixed-law obstruction to inferring smoothness from a
small work budget and a merely finite initial slope bound. It
does not refute small high-Sobolev continuation: the second
physical derivative scale of the velocity is `K²/ε`. The launch
is not a random ensemble. The first unresolved shock or earlier
exit remains a stop; neither a numerical repair nor a prediction
of post-shock particles follows. Analytic deduction after `9ae2adf`.
