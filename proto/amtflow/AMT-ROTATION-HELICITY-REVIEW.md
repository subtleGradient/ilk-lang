# Independent review of the separated-slip helicity test

## Analytic freeze

Audit [AT67](AMT-ROTATION-HELICITY.md) (freeze `2941914`, draft
blob `b8e3f37`) on oriented bath slices in whole space. Reject the
witness if the initial constraints fail, either isolated packet
generates the claimed signal, the signed cross term can be confined
to initially overlapping translations, or a smooth global single-pair
velocity can reproduce the final curl. Check both masses, translation
and induction signs, and the factor of two. Require a fixed-time
error smaller than the quadratic signal in the full nonlinear
[AT64](AMT-ROTATION-MASS.md) domain. Mathematical falsifier only;
no physical admission or campaign.

## Verdict · passes for the two comparison laws

### Initial data and isolated controls

Each slip is a compact curl, so `p=div d=0` exactly; `b=curl r=0`
and the initial rotation admits a constant pair. Taking
`|ε| ‖f+h(·−z)‖∞ < √(α³/3)` puts the entire slice strictly inside
AT64's positive domain. For the A packet, `∇ψ×A` is azimuthal,
its curl meridional, and its potential `ψ A` axial. Both helicity
densities vanish with this potential. Replacing it by an inverse
curl differing by a gradient leaves the integral unchanged by
solenoidality and compact support. Likewise for B; disjoint supports
remove the initial cross terms in the compact gauges.

In fact an isolated packet stays nonhelical **exactly** while smooth.
In cylindrical coordinates about its axis, take axisymmetric azimuthal
`d,r`, meridional `b`, and `p=0`. Multiplication by `g=1−a|X|²`
preserves these directions. Curl exchanges the two vector classes,
and `div(g r)=0`. Thus the AT64 equations preserve this sector:
equivalently, uniqueness preserves axial symmetry and reflection in
a meridian followed by overall field negation (`b` transforms as an
axial vector). Smoothness extends the conclusion across the axis.
Hence `r·b=0` separately, also for the linear laws. Until the two
support cones meet, their disjoint sum solves the local nonlinear law.

These are admissible comparison data, not a source evolution. In
particular, if one requires `d·r=0` throughout, initially
`∂t(d·r)=g|d|²` in AT64, nonzero wherever slip is present. Even
adding a gradient to the lift rate cannot cancel its spatial integral
against the compact solenoidal slip. This stronger condition would
reject the identification immediately. The review does not impose
`p=0` during the nonlinear collision or infer onset from rest.

### Independent translation calculation

At fixed time define `K(z)=∫U(x)U(x−z) dx`. In `curl G` the term
`grad(B·grad U)` drops against solenoidal F, leaving `−B ΔU`.
Since `B·F=∂n U`, integration by parts yields

    C(z) = −∫ ∂n U(x) ΔU(x−z) dx = −∂n ΔK(z).

Thus C is odd (K is even), zero at coincidence, and reverses under
`z→−z`. The reverse cross integral equals C, not `C(−z)`: moving
curl across the inner product keeps the packet assignments fixed.
This gives `2C`. Reversing only B flips the signal; changing the
[paired induction convention](AMT-ROTATION-INERTIA.md) flips both
r and b and preserves it.

Testing `−∂n ΔK` against `exp(s n·z)` gives `+s³ M₊ M₋`.
Compact propagation justifies all integrations and factorization.
For `κ=√(s²−μ²)`, both moments solve `M″=κ²M` with zero value
and slope at least `m=∫ψ>0` (average the weights to cosh).
Since `s−κ=μ²/(s+κ)`, at fixed `T>R` the weighted integral is
at least `m² s exp(2Ts)/16` for all sufficiently large s, for
either mass. If C had no positive values beyond `2R`, the upper
bound `exp(2Rs) ‖C‖₁` would contradict this. Smoothness gives an
open positive set and oddness a negative one. This establishes
existence separately, without assuming positivity of the massive
wave kernel or selecting a translation by varying ε.

### Nonlinear sign margin

Fix T and a witnessing z. Write `Y=εX₁` for the full linear state
and `J` for the constant oscillator. In AT64 notation,

    X_t = Σ A_j M(X) ∂j X + J g(X)X,
    M(X) = g(X) I − 2a X⊗X.

Bootstrap in a small `H⁴` ball with `3a|X|²≤1/2`, so
`I/2 ≤ M ≤ I`. The energy summing the M-weighted squares of
derivatives through order four obeys `E′≤C E` there: the principal
matrices `M A_j M` are symmetric, first coefficient derivatives
are bounded by Sobolev embedding and the equation for `X_t`, and
the differentiated products obey the Sobolev commutator estimate.
Hence `‖X‖H⁴≤C_T |ε|` by continuation, closing the ball through T
for sufficiently small data. No global lifespan is needed.

There is a shorter difference estimate than differentiating the
solution map. Subtract the **constant** linear operator from both
solutions. `W=X−Y` starts at zero and its linear evolution is
forced by

    Σ A_j (M(X)−I) ∂j X + J (g(X)−1) X.

Its forcing norm in L² is bounded by `C ‖X‖∞² ‖X‖H¹`.
The linear generator is skew in L², so integration gives
`‖W(T)‖₂≤D_T |ε|³`, including b without taking another derivative.
Consequently, for some finite `K_T>0`,

    |∫ r·b − 2ε²C(z)| ≤ ‖W‖₂ (‖b‖₂ + ‖Y_r‖₂) ≤ K_T |ε|⁴.

Taking `0<ε²<|C(z)|/K_T` within the continuation range fixes the
sign. The massless comparison is linear and needs no remainder.

### What the obstruction measures

For any other smooth global velocity u with the same spatial curl,
`∫(u−r)·b = ∫r·curl(u−r)=0` because r is compact. No decay of u
is needed. A [single pair](AMT-TOPOLOGY.md#two-global-constraints-the-tensor-does-not-have)
forces `u·curl u=0` locally, hence globally for charts agreeing on
u with regular limits. Agreement only on b would not suffice for
this argument. The observable is wedge helicity on the transported
bath slice, not conserved total optical helicity, a statement about
arbitrary reslicing, or a test of singular or multiple-pair lifts.
