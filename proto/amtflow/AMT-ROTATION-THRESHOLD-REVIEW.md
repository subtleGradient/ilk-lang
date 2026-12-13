# Is transverse recoil the worst sixth-order loss?

## Independent freeze · AT66

Audit [AT66](AMT-ROTATION-THRESHOLD.md), draft blob
`7cbd0c866a05b743c36560510a696838be081200`, in the
[AT65 action](AMT-ROTATION-RECOIL.md) with constant conversion N,
fixed radial coefficients and an open material neighbourhood.
Reject on a wrong auxiliary or boost sign, a missed longitudinal
or mixed polarization at either graph sign, nonuniform control of
near-saturating sequences, or a sharpness probe lost to Gauss, curl
or label compatibility. Check equality separately by varying density
and compare the exact shear speed with the graph loss. Analytic only;
no [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass, with a strict endpoint

The infimum is `2Na²/(m+1−α)`. The longitudinal material gap is
smaller, but the auxiliary square removes its leading coupling on
every potentially dangerous sequence. Equality fails on compatible
isotropic patches of slightly lower density, irrespective of the
eighth-order remainder. This tests a local two-load signal bound,
not onset, optical equality or a source-derived choice of response.

### Signs and orders

Let `t=ρ²`, `S=E²+w²`, `A=b²+r²`. The inverse `t(g)` exists
since `g′(0)=−a`. With `V′=−t(g)/2`, the unscaled action gives

    2ℒ_g=t(g)−S/g²−A,       ℒ_gg=S/g³+t′(g)/2 → −1/(2a).

The Legendre transform in E,w has momenta `d,−p` and value
`gt/2+V`; its t derivative is `g/2`. Thus the inverse construction
has the required sign. Eliminating g adds `N J²/(−ℒ_gg)` to
the graph, where J varies ℒ_g at fixed g. With fixed inertial
increments and `h=1/g−g`, the boost changes both S and A by
`2K`, `K=b·(v×E)+w v·r`. Consequently

    J=−(E·e+w z)/g²−b·δb−r·δr+h′(g) K,
    mixed entry = N h [δb·(v×E)+b·(v×e)+z v·r+w v·δr].

This entry occurs **twice** in the quadratic form. In particular
the z term is positive before choosing a graph sign. Both spatial
increments have the same sign σ because the principal kinematics
are `b_t=curl E`, `r_t=grad w` up to lower order. The field's
fixed-g axis dependence is `h S/2` modulo axis invariants; two
material derivatives therefore cost `O(ρ⁴)` on bounded graphs.
No derivative of the target speed q enters the frozen Hessian.

### Full limit at possible failure

At `B=I` the [material symbol](AMT-ENTROPY-SYMBOL.md#1-full-rest-symbol)
gives inertia `M=mn+n²` and stiffnesses `αn²,(1+4α/3)n²`.
Write `M_T,M_L` for the two inertia minus stiffness gaps at n one.
They are positive. The [stationary shift](AMT-DIRECTION-LOCAL.md#3-absorb-stationary-gradients-and-bound-the-cone)
leaves the graph with zero parameter increment; the null correction
vanishes on its rank-one label gradient. Hence the material block
stays uniformly coercive as material and field approach reference
at independent rates. At zero field the only field cost is `N e_l²`.

For `c>c_*`, normalize a hypothetical negative sequence by
`|e|²+z²=1` (pure mechanics cannot fail). The fixed-g field cost is

    N [(q−g)(q+g)/(g q²) + g e_l²/q²].

For small ρ this controls `b²+p²+ρ⁶+e_l²` from below by a positive
multiple. Absorb the mixed term `O(ρ³)|v|` into half the material
gap at cost `O(ρ⁶)`. Thus `v,b,p,e_l,J` are each `O(ρ³)`.
Along a subsequence denote their limits after division by ρ³ by
`U,β,π,L,j`, and those of `d/ρ,r/ρ` by `D,R`. Keep σ fixed and
reuse l,e,z for their limits. Then

    D²+R²=1,    e_l=0,    D·e+σ R_l z=0.

The last condition follows from `J/ρ→0`, not from imposing Gauss.
Since `h/ρ²→2a`, the mixed contraction after scaling contains

    σ(l×e)·(U×D)+z U·R
      = U_l(σ D·e+z R_l)+U_perp·W,    W=−σ D_l e+z R_perp.

Thus the entire graph divided by ρ⁶ tends to

    M_T |U_perp+2Na W/M_T|² + M_L U_l²
      + N [2c+2a(β²+π²)+L²+2a j²] − 4N²a² |W|²/M_T.

In particular no uncontrolled signed residual survives the limit.
The triangle and scalar Cauchy inequalities give
`|W|²≤(D_l²+|R_perp|²)(|e|²+z²)≤1`. This contradicts negativity
for either sign. The argument bounds the full extension, so Gauss
restriction cannot weaken sufficiency.

### Attainment and the open endpoint

Set `d=ρ l`, `b=r=p=0`, `E₀=gρ`. For a unit transverse direction
take electric and velocity amplitudes X,V along it. Then `J=0`,
`|W|=1` for unit X, and the boosted S increases to second order
by `E₀² V²` (the induced magnetic increment is `v×E`). In the
order V,X the graph at trial speed s is exactly

    [ M+N h E₀²−αn²/s²    −σ N h E₀/s     ]
    [ −σ N h E₀/s          N(1/g−g/s²)    ].

The electric displacement increment is transverse `e/g`, with
zero charge variation; the longitudinal electric row decouples.
Axial symmetry separates shear from the scalar and compression.
The magnetic increment is transverse and supplied by a potential
of inverse wave number order; the label gradient is `σ v⊗l/s`.
Thus this is a physical principal block, not an unconstrained
negative direction. At zero field its unit speed root is simple
within this block. Setting the determinant to zero gives

    s²−g² = N g h² E₀²/(M+N h E₀²−αn²/s²),
    s−q = [2Na²/(mn+(1−α)n²)−c] ρ⁶ + O(ρ⁸).

Reversing σ leaves this unchanged; suppressing recoil returns g.
The bracket is positive below threshold at n one. At equality
choose fixed n just below one before shrinking ρ: the denominator
is strictly increasing there. This excludes every open neighbourhood
without deciding the higher-order comparison on the n one slice.

For explicit initial data use labels `x+(n^(1/3)−1)χ(x)x` at rest
with χ one on a ball and compactly supported. This is a small
gradient perturbation with positive determinant and isotropic core.
At reference specific entropy the core has density n. Inside it
take `d=curl[χ₁(x) ρ(l×x)/2]` with a smaller plateau cutoff χ₁.
Set R and b zero and prescribe the spatial potential rate by E.
Then `div d=p=0` globally and the spatial curl constraint holds.
These are compatible release states, not stationary solutions or
evidence of creation from a field-free start.
