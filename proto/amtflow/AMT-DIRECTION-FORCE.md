# Can a smooth gradient force generate the first curl without prescribing motion?

## Freeze AT56

In [the AT54 directional equations](AMT-DIRECTION-LOCAL.md) start
at cold rest throughout the past. Apply only a compact potential
spatial force per bath volume with zero net impulse and torque.
Do not specify the resulting displacement. Test whether the
[AT53 first curl](AMT-REFERENCE-DIRECTION.md) survives mechanical
reaction. Derive signed right jets as controls; require a smooth
turn-on with a quantitative transfer of the observable and check
whether any gauge energy remains after the force ends. No campaign.

## Result · a signed post-force field from rest with zero net force and torque

The directional comparison admits a smooth compact force that
generates a field without prescribing velocity, incoming radiation
or any initial skew data. Two ordered force pulses of duration
scale λ give a central magnetic signal of order `λ¹¹`. This is
a local formation mechanism for a **field**, not for a particle.
It is a manufactured drive, not a random collision experiment.

### 1. An independent forcing protocol

Use the [AT54 law](AMT-DIRECTION-LOCAL.md) on the flat baseline
with `c=1`, either mass, `κ≠0`, finite τ and cold data. Take
smooth compact potentials equal near zero to

    φ=ε x²,      ψ=β x³ y,      a=grad φ,     c₂=grad ψ,

where ε and β are fixed signed nonzero constants. Choose
nonnegative nonzero smooth bumps f,g supported strictly inside
`(0,1)` with the whole f support before the g support. Use slow
index `s=t/λ` (a rescaled time, not density), `0<λ≪1`. Prescribe
the **force** in the bath, zero outside the pulse:

    force_sp=(m+1)[f′(s) a+g′(s) c₂],    force⁰=v·force_sp.

Primes are derivatives of the fixed bump functions. This is
smooth from an entire cold past. Integration by parts in space
gives zero net spatial force and zero torque about any origin at
each instant, not merely after cancellation between pulses. The
power is determined by the actual motion; zero net impulse does
not imply zero work. The unforced comparison starts immediately
after the last support. No support force is applied to enforce
a desired motion.

### 2. Expansion with a fixed observation interval

On `0≤s≤2` the symmetric system of AT54 has the form
`∂s U=λ[Σ A_i(U)∂i U+F(U,s,x)]` in smooth state coordinates.
Here the source includes both relaxation and the specified force;
the inverse time matrix is smooth near reference. The spatial
Sobolev norms of the prescribed profiles are fixed, even though
their bath time derivatives need not be uniformly bounded.
For small λ, symmetric energy estimates on this fixed interval
keep the solution within `O(λ)` of rest at any chosen finite
Sobolev order with smooth compact data. One can compute successive
coefficients by integration from zero: the prefactor λ puts only
previous orders on the right. A polynomial through degree j has
residual `O(λ^(j+1))` in any fixed spatial Sobolev norm with
enough derivatives taken initially. Subtract and apply the
symmetric difference estimate with bounded derivatives of the
polynomial and smooth coefficients to get that same remainder
for the solution. In particular all expansions below can retain
two additional spatial derivatives, uniformly in s. No late-time
small-amplitude approximation is used.

At the reference the pressure-inclusive inertia is `m+1`.
Consequently

    v=λ u₁+O(λ²),     u₁=f a+g c₂,
    F(s)=∫₀ˢ f,      G(s)=∫₀ˢ g,      ξ=F a+G c₂.

As a right-jet check in bath time, a one-sided force with
`f(s)=s`, `g(s)=s²` near zero and λ one instead gives
`v=t a+t² c₂+O(t³)`: the initial velocity vanishes, stress
has no first time derivative, and the momentum-velocity relation
has no pure quadratic term in v at isotropic rest. The smooth
protocol does **not** infer its signal from these jets, which all
vanish for a flat start.

The lab displacement is `λ² ξ+O(λ³)`. With the full rest boost
stretch and proper density as in [AT47](AMT-ENTROPY-COMMUTATOR.md),

    P=dev(2 sym ∇ξ+u₁⊗u₁),        H=−div ξ−|u₁|²/2,
    A=I+λ² P+O(λ³),                n−1=λ² H+O(λ³),
    B−A=−λ³ P̄/τ+O(λ⁴),            P̄(s)=∫₀ˢ P(r) dr.

The last line uses the common kinematic rate and the first
relaxation derivative `−(B−I)/τ`. The Γ conversion differs
from one at order two. Shape production changes specific entropy
only at order five. For a direct bootstrap in the coefficient
recursion, A and B first differ from identity at order two,
so the polarization starts no earlier than order eight and
there are no lower field coefficients from homogeneous data.
Their forces cannot change the displayed orders. Reaction is
included in the subsequent remainders.

### 3. Noncommutation at the first surviving order

The directional moment M commutes with A and has linear
coefficient `1/5` on trace-free increments. Thus

    J_dir=λ⁹ J₉+O(λ¹⁰),
    J₉=−κ H² ax[P,P̄]/(5τ).

Let `F̄=∫₀ˢ F`, `Ḡ=∫₀ˢ G`, and `Δ=G F̄−F Ḡ`.
Writing ρ for distance to zero, in the polynomial patch

    P₁₁−P₂₂=4ε F+O(ρ²),     P₁₂=6β G x²+O(ρ⁴),
    H=−2ε F+O(ρ²),
    J₉=j(s)x² ẑ+O(ρ⁴),      j=96κ ε³ β F² Δ/(5τ).

For example the boost dyad from the first pulse contributes only
diagonal order two there; it cannot change the leading commutator.
The ordering fixes the sign:

    Δ(s)=∫₀ˢ∫₀ˢ f(r)g(q)(q−r) dr dq.

It is zero before the second pulse and strictly positive after
both, including the whole free observation interval. This is
an ordering test, not a postselected observation phase.

### 4. Measurable field after release

Use lab curl orientation `d_t=−curl H_lab`, `b_t=curl E_lab`.
The linear polarization contributes `−J_dir×v` to displacement
at first boost order, while the departure of L from identity
is `O(λ⁴)`. Hence with `I₉(s)=∫₀ˢ J₉`,

    d_lab=−λ¹⁰ curl I₉+O(λ¹¹),
    E_lab=λ¹⁰(−curl I₉+J₉×u₁)+O(λ¹¹),
    b_lab=λ¹¹∫₀ˢ curl(−curl I₉+J₉×u₁) dr+O(λ¹²).

The product `J₉×u₁` has zero curl at the origin. Therefore

    b_lab(λs,0)=2 λ¹¹ ẑ ∫₀ˢ (s−r) j(r) dr+O(λ¹²).

In particular at s two the integral is nonzero. For sufficiently
small λ the error is less than half the magnitude of the leading
term by the fixed-interval estimate. At s two `u₁=0` everywhere,
so the boost correction to b is only `O(λ¹²)`. The sign reverses
with either spatial profile or κ. Omitting either bump kills the
displayed coefficient. A joint boost transforms the fields, force,
clock and observation event, not the parameter λ separately.

Even the interaction term need not cancel the positive field
energy at readout. At s two on the x axis near zero, let
`I=∫₀² j`, `D=∫₀²(2−r)j(r)dr`. In the material rest frame
the coefficient of `λ²⁰` in `W=(d·L d+b·L b)/2+J_dir·b` is

    [2 I²+2 j(2) D] x² + O(x⁴).

Indeed the electric displacement coefficient is `2 I x ŷ+O(x³)`
and the magnetic coefficient `2 D ẑ+O(x²)`. The sign is
strictly positive at a fixed sufficiently small nonzero x and
on a small open ball there, for all sufficiently small λ.
This is a **local** rest energy contribution, not positivity
of W on all states or the total radiated energy. The symmetric
current pays the energy from the imposed work and subsequent
internal exchange. The force has been zero for at least λ at
the observation event.

The construction shows generation without preassigned velocity
or net torque. It does not make the [PP velocity-sum obstruction](AMT-ENTROPY-VELOCITY.md)
disappear: the linear free spectrum is unchanged, and the actual
forced v need not remain potential. It does not establish physical
admission, long survival, or generic formation. Analytic deduction
after `c38109f`.
