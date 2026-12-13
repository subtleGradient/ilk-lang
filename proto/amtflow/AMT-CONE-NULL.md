# Is the limiting stress a covariant distribution of null rays?

## Freeze AT142

Extend [AT141](AMT-CONE-ANGLES.md) to the symmetric current
under spacetime dilation about launch. Include the vertex,
allow only the earlier pressure and trace assumptions, and
test the angular first moment for an integrable momentum
remainder after solenoidal subtraction. Compare joint boosts
on common spacetime domains and distinguish tilted slices,
full skew convergence and physical existence. Analytic only.

## Result · the limiting symmetric stress is a measure of outgoing light rays

For the [AT141](AMT-CONE-ANGLES.md) class, both indices
of the symmetric current converge under joint spacetime
dilation. An integrable launch momentum modulo a solenoidal
part fixes the first angular moment. A joint boost transports
the limit with the usual single Doppler weight on energy
per angular measure. The result is about stress at large
scales; no microscopic null material velocity is assumed.

### 1. Retain the vertex in the limit

Put the launch event at the origin by translation, extend
the current by zero to negative times for testing, and define

    ⟨S_L,ψ⟩=L⁻¹ ∫_{t≥0} S(t,x) ψ(t/L,x/L) dx dt.

This is `L³ S(Lt,Lx)` as a density. Componentwise against
continuous compact spacetime tests the claim is

    lim ⟨S_L,ψ⟩ = ∫_{S²} ∫₀^∞ k⊗k ψ(s,sω) ds dν(ω),
    k=(1,ω).

The 00 entry follows from [AT141](AMT-CONE-ANGLES.md)
at every fixed scaled time s positive, with dominated
convergence using the [AT140 mass](AMT-CONE-SHELL.md).
There is no atom at time zero. On `|x|≤KL` the pressure
cost `L⁻¹∫p` tends to zero: write it as the integral of
`1_{|x|≤KL} |x|/L` against the finite measure
`(p/|x|)dx dt` of [AT137](AMT-CONE-LAUNCH.md).
The multiplier is bounded by K and tends pointwise to zero.
In particular all components, bounded by a constant times
`ρ+p`, have vanishing limiting cost on `0≤t≤εL` as
ε decreases to zero.

On `εL≤t≤KL`, `|x|≤KL`, put `y=x/(t+b)` as in AT141.
Here y is bounded for fixed ε. The integral of `D/l`
over this region tends to zero as a tail, so `L⁻¹∫D→0`.
The [mixed estimate](AMT-CONE-ANGLES.md#1-the-full-spacetime-angular-error-is-integrable)
gives `L⁻¹∫|m−ρ y|→0` by Cauchy–Schwarz. Moreover
`U S Uᵀ` for `U=[−y,I₃]` is positive semidefinite
with trace at most `(1+|y|²)D`. Expanding this product
and using the mixed estimate gives
`L⁻¹∫|S_sp−ρ y⊗y|→0`. On the scaled region y tends
uniformly to the scaled spatial coordinate divided by
scaled time, which is ω on the limiting rays. Removing
the small initial interval proves the full formula.

### 2. The launch determines a moment even though the skew need not converge

Suppose `j₀=J⁰ⁱ(0)` after subtraction of a distributionally
solenoidal measure is a finite vector measure with integral
P. This extra condition concerns all components, not just
the [radial trace](AMT-CONE-SHELL-REVIEW.md). Test the
launch law with the gradient of `L ψ(t/L,x/L)`. The bulk
term is `⟨S_L,∂²ψ⟩`. The initial gradient pairing tends to

    −E₀ ∂tψ(0,0)−P·∇ψ(0,0).

The subtracted part pairs to zero before the limit. But
on each ray the Hessian contraction is the second
derivative of `ψ(s,sω)`. Integrating once gives minus
the directional derivative at launch. Hence

    ∫ ω dν(ω)=P,      |P|≤E₀.

Equality for nonzero mass forces ν to be a single ray
by strict equality in the unit-vector average. A purely
solenoidal launch momentum gives zero angular mean, not
necessarily isotropy. In particular this calculation
does not replace the initial momentum by the opposite
mixed slot or require a limiting measure for A, the skew.

### 3. Joint boosts and slice interpretation

For a fixed proper orthochronous Lorentz transformation Λ
write `Λk=D_Λ(ω)(1,ω′)` with `D_Λ>0`. Dilation about
the event commutes with Λ. Transforming both stress indices
contributes `D_Λ²`, while `ds′=D_Λ ds` removes one
power in the measure. Thus

    ν′ = (ω↦ω′)_* [D_Λ(ω) ν].

This is a pushforward of measures; no solid-angle Jacobian
is to be added unless converting to a density. Its total
energy and first angular moment form the transformed
four-vector `Λ(E₀,∫ω dν)`.

The transformed launch plane is tilted. Spacetime weak
convergence alone does not justify evaluating on a slice.
For compact **interior** slice tests there is an additional
argument. Take a fixed scaled boosted time `s′>0` and
a compact smooth spatial test supported where the inverse
boost lies strictly after launch throughout a small time
interval about s′. There the transformed scaled S obeys
the homogeneous double divergence. Define `A_L,B_L,C_L`
by the [AT138 test](AMT-CONE-PEAKS.md#1-a-peak-costs-spacetime-energy-even-when-the-skew-is-large)
in those coordinates. Symmetric positivity bounds the
absolute integrals of B and C by constants times the
integral of the Euclidean component trace on the same
compact cylinder. Applying the temporal averaging identity
with half-width h bounds the difference of `A_L(s′)`
from its symmetric time average by

    2∫_{s′−h}^{s′+h}|B_L| + h∫_{s′−h}^{s′+h}|C_L|.

For fixed h the average converges by spacetime convergence:
the limiting trace has no atoms on time planes. The same
fact bounds the limsup of the right side by `O(h)` using
a fixed larger compact spatial cutoff. Let h tend to zero.
This proves convergence on these weak interior slices,
including tests around the whole scaled light sphere, where
the inverse boost has positive time uniformly. It does not
control distant parts of a tilted slice crossing the launch
or assert global tightness there without further hypotheses.

Pressure vanishing under dilation is not a pointwise
equation of state. No selection of a specific ν, proof of
finite packet width, or existence of a solution of all PP
channels follows. Analytic deduction after `cfaaf5d`.
