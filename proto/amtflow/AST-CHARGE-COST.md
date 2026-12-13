# How much work and compression would binding require?

## Freeze Q3 · necessary bounds, not acceptance thresholds

Test the [bounded C3 coupling](AST-CUBIC.md) with the [Q1 potential](AST-CHARGE.md)
on its stated smooth material domain. Start from neutral rest. Predict
a strictly positive energy and charge threshold for beating free
massive radiation, and a separate nonzero floor for standing cycles
whether bound or not. Include lab energy of the interaction, label
subtraction, recoil and R1 heat. Bound finite-time transfer by the
actual signed mechanical work budget and density history. Distinguish
global charge, local capture with radiation, and construction at rest
versus moving profiles. No fits or campaign.

## Q3 result · producing some charge is much easier than binding

Use the fixed η lab frame, `c=1`. Set `a_c=3g²/(16λ)`,
`ω₀=√(M²−a_c)>0`. All numbers are in the proposed model's normalized
units. These are **lower bounds**, not predictions of a particle mass.

### 1. A charge gap from the free-radiation comparison

For the doublet U write `N=∫|U|²`, `A=∫|∇U|²`, scalar energy E
including V but not the material interaction, and `q=|Q_int|`.
Use the three-dimensional Sobolev inequality
`‖U‖₆≤S‖∇U‖₂`, `S=(2/π)^(2/3)/√3` (sharp Euclidean constant,
apply to the modulus). The [fixed-charge projection](AST-CHARGE-REVIEW.md)
and `2V≥ω₀²|U|²` imply for nonzero U

    E ≥ (A+ω₀²N+q²/N)/2 ≥ ω₀ √(AN+q²).

If `E<Mq`, subtract the mass and time-derivative terms, whose sum
is at least Mq. The attractive term must then pay for the gradient:

    A < (g/2)∫|U|⁴ ≤ (g/2) S³ √N A^(3/2).

Consequently `AN>4/(g²S⁶)` and

    q > q_min = 2ω₀/(g S³ √a_c),       E > M q_min.

For Q1's `M=g=1,λ=8` this gives `q_min=12√2 π² √(125/128)`.
This is a threshold for **strict energetic binding** by that comparison,
not for any nonzero field. Together with the [large-charge upper
construction](AST-CHARGE-GAIN.md#does-this-also-affect-the-scalar-minimizers)
and strict decrease of energy per charge once binding begins, it places
the onset of binding at a finite positive charge. It need not be sharp.

For any Q1 rest rotor with the two integral identities, including a
nonminimizing one, `g∫F⁴=4aN` and `A≤3aN`, `0<a<a_c`. Hence

    4aN ≤ g S³ √N (3aN)^(3/2),
    q=|ω|N ≥ 4ω₀/(3√3 g S³ √a_c),        E ≥ ω₀ q.

This weaker floor does not assume strict binding. A boost of the
isolated field on the resting branch retains q and costs Γ times
its rest energy. Apply the binding comparison in the rest frame;
`E_lab<Mq` is not required of a moving bound object.

### 2. Does the interaction hide negative energy?

For bounded C3 use the [SC-1 relative energy](SC1-LIMIT.md#2-close-the-global-budgets-from-initial-data)
with lab label density `sΓ`, `n=sΓ−1`, spatial four-velocity u,
and initial chemical potential `m+1`. The additional lab material
energy density is exactly `H+s H_s |u|²`, since `Γ²=1+|u|²`.
The coefficient subtracted per label is unchanged. Put
`X=n²+s²|u|²`; then `δ²≤2X` by `δ=n−s(Γ−1)`. For `|δ|<1/12`,

    |H| ≤ (17/576) δ²,           |H_s|/s ≤ 13/1584,
    R_material ≥ [1/2−2α−34/576−13/1584] X ≥ (2/5) X.

The discarded heat, elastic and mass terms are nonnegative. In
particular `∫δ²≤5∫R_material`. This is a proof about relative energy,
not an assumption of dominant energy for a subtracted background.
For compact forcing, no incoming energy and vanishing flux at infinity,
let `W(t)=∫₀ᵗ∫ f⁰` be cumulative signed work. Conservation gives

    W(t)=E(t)+∫R_material(t) ≥ E(t) ≥ 0.

The time component is the mechanical power `v·f_sp`, not the force
magnitude. Extraction reduces W. No independent heat source or charge
injection is permitted here.

### 3. Time and compression must also be available

Write `d(t)=sup_x |δ(t,x)|` and `W_*=sup_{0≤t≤T} W(t)`. For `W_*>0`
the exact field exchange, the two cosine derivatives in C3 and the
material bound give

    |E′| = |∫∂tU·∂_U H|
         ≤ √(2E) d² √(1/9+d²/16) ‖δ‖₂
         ≤ √10 d² √(1/9+d²/16) √[E(W_*−E)].

Starting with zero scalar data, it follows that

    arcsin √[E(T)/W_*] ≤ √(5/2) ∫₀ᵀ d(t)² √(1/9+d(t)²/16) dt.

Integrate on interior energy levels and pass to the endpoints by
continuity, or stop at the first attainment of the target level.
No division by zero or artificial energy floor is needed. Zero peak
work forces identically zero fields. This is a bound even on
nonmonotone conversion and includes compression after drive release.

For a target rest energy `E_b` replace E(T) on the left by `Γ E_b`
only if a separated moving component with at least that much lab
scalar energy has actually been justified, or as a necessary condition
for such a target. Require `W(T)≥Γ E_b` independently. For example
with `W_*=2Γ E_b` the right side must reach at least `π/4`.
An arbitrarily small charged pulse need not approach this condition.
For asymptotic capture apply the bound along slices with a proved
energy lower limit. Total charge can cancel between components or
continue changing; do not use the global charge as the charge of
a tracked core. The estimates cannot establish efficient transfer,
exclude arbitrarily long forcing, or select a mass. Analytic result
after `1b2ffd5`.
