# Can the entropy comparison keep a localized mechanical signal?

## Freeze AT40

For [AT36](AMT-ENTROPY-CURRENT.md), seek a positive finite relative
energy controlling anisotropic kinetic stress even at large boosts.
Test dissipation and nonperiodic concentration along arbitrary centers
for global regular solutions. Compare with [R1 recurrence](SC1-RECURRENCE.md)
but do not assume periodicity, a sign of total label excess, spatial
tightness or uniform support radius. Specify regularity and tail costs,
and identify what would have to fail for a survivor. Analytic only.

## Result · conditional uniform decay, even along moving centers

For the unforced [entropy law](AMT-ENTROPY-CURRENT.md), suppose a
global smooth solution takes values in a compact regular subset
of the [loaded domain](AMT-ENTROPY-SYMBOL.md) with uniformly bounded
first spacetime derivatives in a fixed far-bath frame. Assume finite
initial relative energy as defined below. Then

    sup_x (|u−U|+|n−1|+|B−I|) → 0       as t→∞.

Here `U=(1,0,0,0)` and B is expressed in rotation-free rest frames.
The domain includes strictly positive n, bounded rapidity and
positive unimodular shape away from degeneracy. No recurrence or
bound on the travel of the putative lump is required. The result
does not show global smoothness or decay of the *integrated* energy.

### 1. The decreasing quantity is not total energy

In the bath write `u=(Γ,w)` with `|w|²=Γ²−1`. Use the exact
stress-energy current T and entropy current n u, and put

    R=T⁰⁰−(m+1/2)−(m+1)(nΓ−1),
    F_i=Tⁱ⁰−(m+1)n w_i.

Since `div T=0` and `div(nu)=Q/Θ`,

    ∂t R+div F=−(m+1) Q/Θ.

This combination cancels first deviations about the reference
state. The [R1 boost identity](SC1-RECURRENCE.md#4-lab-budgets-without-assuming-label-compensation)
applies algebraically with entropy density n replacing proper
label density and no additive heat:

    R=(nΓ−1)²/2+m n Γ(Γ−1)+n²|w|²/2
       +α n² [Φ+2Φ|w|²−wᵀ(dev B)w].

Use `2Φ=tr B−3`, `λ_max(dev B)≤2 tr B/3` and `tr B≥3`.
The bracket is at least `Φ−2|w|²`. Thus R controls the first
two nonnegative terms, `n²(1/2−2α)|w|²` and `α n² Φ` together,
even before a boost bound. On the compact state range this controls
the squared distance to the reference: Φ is quadratic and positive
on unimodular shape near identity (expand in traceless log B)
and positive away from identity. Also `|F|≤C R` there by smoothness
and cancellation of its only linear term `(m+1)w`. The constant
C is for integration only, not a physical signal speed.

Integrate on balls shrinking at speed C to any terminal ball,
then send its radius to infinity. The lateral term has the correct
sign, and monotone convergence gives

    ∫ R(t) dx + (m+1) ∫₀ᵗ∫ Q/Θ dx dt′ ≤ ∫ R(0) dx.

This avoids separate assumptions on the two possibly infinite
first-order excesses. In particular the entire future spacetime
integral of production is finite and `u−U` is uniformly spatially
square integrable.

### 2. Translate any supposed survivor to the origin

If the conclusion fails, some sequence of events `(t_k,x_k)`,
`t_k→∞`, retains a fixed positive deviation. Translate both
space and time to those events, with no velocity boost. Uniform
Lipschitz bounds and compact state range give a locally uniformly
convergent subsequence on all spacetime with locally weak-star
convergent first derivatives. Products of smooth coefficients with
these derivatives pass to the limit by uniform convergence on
compact sets. Thus the limiting fields solve the equations almost
everywhere, keep the deviation at the origin and retain the uniform
spatial R bound by Fatou at each time.

Every fixed translated spacetime box has production integral
tending to zero by the global future bound. By continuity and
strict positivity away from identity the limit has `B=I` everywhere.
Its projected shape derivative vanishes, so the shape equation
requires

    Σ=dev sym L=0,    L=H(∇u)H

almost everywhere. This is a consequence of maintained zero
production, not an instantaneous inference from a single state.

### 3. Eliminate rotation and expansion without a period

Set `z=u−U`, `θ=∂·u`, `Ω=skew L` in the limit. The
[kinematic divergence](SC1-RECURRENCE.md#3-a-second-divergence-excludes-both-expansion-and-rotation)
is

    ∂μ[z^μ θ−z^ν∂νu^μ]=2θ²/3+|Ω|²−|Σ|².

It holds distributionally for these Lipschitz fields: first
mollify the ordinary derivative identity with right side
`θ²−tr[(∂u)²]` by applying it to smooth approximants, then
pass by strong local L² convergence of derivatives. Evaluate
the right side in the local rest basis only after passing to
the unit timelike limit. The acceleration column does not enter
the trace square.

Use a smooth cutoff φ equal to one on a spacetime box of size L₀
and zero outside twice that box, with derivatives bounded by the
corresponding inverse powers of L₀. Write the current as
`2 z^μ θ−∂ν(z^μ z^ν)` and test with `φ²`. Absorb the mixed
term `4φ θ z·∂φ` using `φ²θ²/3+12(z·∂φ)²`. With Σ zero,

    ∫ φ²(θ²/3+|Ω|²) ≤ C L₀⁻² ∫_{double box} |z|² ≤ C′/L₀.

Here time as well as space was cut off: the uniform spatial
bound costs only one power of L₀. Sending L₀ to infinity gives
`L=0` almost everywhere, hence `∂νu^μ=−(Du^μ)u_ν`.

For clarity a fixed exceptional line cannot be assumed to inherit
an almost-everywhere equation. For each direction d in a countable
dense subset of the spatial unit sphere, restriction to almost
every parallel spatial line at almost every time gives
`|∂d u|≤C|w·d|`. Integrate between any two points of such a line;
continuity extends the integral inequality to every parallel
segment at every time, then to every direction. At any event
choose d perpendicular to w there. Gronwall forces `w·d=0` and
u constant on that entire spatial line. If `u≠U`, the uniform
Lipschitz bound yields infinitely many disjoint balls of fixed
positive deviation along the line, contradicting square integrability.
So u is U everywhere. Spatial momentum now gives `grad(n²/2)=0`;
the energy bound gives `n=1`. This contradicts the retained
deviation at the translated origin.

### 4. Decision

No fixed-radius concentration of the relative energy can persist
in this class, even if the tracked center changes arbitrarily.
An exactly translating or breathing smooth localized profile with
these bounds fails as well. The argument uses a proper entropy
production law, flat baseline derivatives and physical bath
velocities, not an incompressibility hypothesis. A joint observer
change must transform the background and observation slices too.

The proof fails for a nondissipating distorted branch, additional
stress carriers, loss of uniform regularity or a singular transition.
It neither identifies such a transition with matter nor certifies
a weak extension. A search for smooth persistent objects under
this exact isolated comparison has no positive gate. The entropy
law is useful for exchange and support tests; a successor must
change an actual step of the exclusion. Analytic deduction after
`922c701`.
