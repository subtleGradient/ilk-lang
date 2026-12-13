# Cubic coupling: what does the shear loss buy?

**Correction after independent review.** The original unweighted
`L³` estimate below is retained as a failed prediction. Replace its
`√B₀` term by `B₀^(2/5)` for `B₀≤1`, as proved by the
[counterexample and repair](AST-CUBIC-TRACK-REVIEW.md#L66).
The charge, compensation and orbital estimates do not use that rate.

**Analytic freeze · 2026-12-12 · `b355230f93f8e177befb3ade18b7ec378de287c4`.**
OURS. Use [Q1](AST-CHARGE.md), its strict potential inequalities,
flat `η=(−+++)`, `c=1`, both masses, `α=1/137`, fixed positive proper
τ and [R1](SC1-RELAX.md) unchanged except for replacing the two cold
couplings by

    H=φδ³/3+ψδ⁴/4,   δ=s−1,   A=H_U=(δ³/3,δ⁴/4).

Test absolute charge drift and the stronger unweighted spacetime cubic
on smooth localized solutions in the bath frame on R³. No drive, no
boundary flux, no physical admission or campaign. This is a new law,
not a deduction from the [sources](RELATIVITY.md).

**Result.** There is a time-independent conditional orbital estimate.
The charge bound needs no low-frequency localization beyond energy.
For the unweighted cubic, an additional initial `L^p`, `1≤p<9/5`,
suffices. Neither follows by identifying heat production with density
loss. The proof uses a bounded compensator and, only for the unweighted
claim, low-frequency evolution. It does not close high regularity.

## Statement

Take a binding charge q and the entire minimizing set S of the
[fixed-charge audit](AST-CHARGE-REVIEW.md). Write E for canonical
scalar energy, Q for scalar charge, I for the scalar infimum. Let
`Γ=(1−|v|²)^(-1/2)`, `n=sΓ`, `P` the spatial label Jacobian and

    L=n^(2/3) P⁻¹ γ⁻¹ P⁻ᵀ,   Z=dev L,
    a=n−1,   j=T_material^{0i},   X=(a,j,Z),   w=m+1.

L has determinant one; near I its trace is a smooth function of Z
with no linear variation. Use compatible, intact smooth solutions on
`[0,T]`. Assume throughout, for sufficiently small ε depending on q
and the law,

    ‖(δ,v,Z)‖_{W^{1,∞}} + ‖∇Z‖₃ + ‖χ‖∞ + ‖δU‖∞ ≤ ε,    χ≥0.

For the unweighted result also assume `‖∇Z‖₂+‖∇Z‖₆+‖∇v‖₆≤ε`.
No scalar Lipschitz bound
is required. These are continuation hypotheses, not estimates inferred
from small energy. Put

    B₀=|E(0)−I(q)|+|Q(0)−q|+‖X(0)‖₂²+∫nχ(0),
    d²=‖Z‖₂²+‖Λ(a,j)‖₂²,    Λ(k)=|k|/√(1+|k|²).

Here and below initial data are on the near-rest branch (in particular
`‖δ,v‖₂` small initially; see the coercivity argument below). For
`B₀≪ε²`, constants independent of T,

    sup_t (‖X‖₂²+∫nχ+|E−I(q)|) + ∫₀ᵀ d² dt ≤ C B₀,
    ∫₀ᵀ |Q′| dt ≤ C ε B₀,
    ‖δ‖_{L³([0,T]×R³)} ≤ C_p (‖X(0)‖_p + √B₀)     (REJECTED rate; see correction).

Consequently the scalar energy-space distance to S tends uniformly
to zero with B₀ by compactness in the audit. This controls neither
which minimizer nor phase nor center. The estimates apply on every
such interval, including arbitrarily long ones if the hypotheses persist.

## Exact balances and the static mode

`□U=V_U+A`; add `sH_s−H` to the rest mean stress and H to rest
energy. The material divergence is `−A·∂^νU`, opposite the canonical
stress divergence. Thus

    Q′=∫(ψδ³/3−φδ⁴/4),   E′=−∫A·U_t,
    (nχ)_t+div(nχv)=R=μ tr[(dev Y)²]/(2τ).

Unit density, zero velocity and relaxed memory still allow every
source-free scalar solution and arbitrary static χ. Now `H_ss=0`
there: even the modulus pump is absent. At zero heat the material
tangent has `c_T²=α/w`, `c_L²=(1+4α/3)/w<1` and canonical light
fronts. Static heat changes inertia, not pressure. A dissipative
estimate including χ itself in the time integral is false. No claim
about large-state cones follows; the assumed small `δU` keeps the
change in cold bulk curvature `2δφ+3δ²ψ` small.

Subtract the bath and conserved label mass:

    M=∫[T_material^{00}−(m+1/2)−w a],       E+M=constant.

Bootstrap `‖δ,v,Z‖₂≤ε`, `∫nχ≤ε²`, and bounded scalar energy near
I(q). Positivity of V controls `‖U‖_{H¹}+‖U_t‖₂`. For coercivity
one must take care: this alone does **not** bound `δU` pointwise.
Hence the separate constitutive domain condition `‖δU‖∞≤ε`.
It is automatic for a uniformly bounded profile with sufficiently
small compression, not for an arbitrary energy-space tube.
Then `M ≍ ‖δ,v,Z‖₂²+∫nχ ≍ ‖X‖₂²+∫nχ`: the cold quadratic terms
are `δ²/2+w|v|²/2+α|Z|²/4`, heat contributes `sχΓ²`, and H and
its boosted pressure correction are bounded by `Cε(δ²+|v|²)`.
Indeed the rest strain B of R1 differs from L by `O(|v|²)` in
rotation-free boosted axes (the spatial label Jacobian changes by
the longitudinal Lorentz factor). In particular

    ‖Z‖₂² ≤ C∫R + C‖v²‖₂².

Here `v²` denotes size squared. Heat is retained, so `∫₀ᵀ∫R≤∫nχ(T)`.

## Compensation without differentiating a scalar coefficient

Use the exact equations in constant tangent plus residual form,
`D₀=dev sym ∇`:

    a_t=−div(j/w)+div F,       j_t=−∇a+α div Z+div G+f,
    Z_t=2D₀(j/w)−Z/τ+D₀ J+N,  f=−A·∇U.

Here `F=j/w−nv`, `J=2(v−j/w)` and G is minus the spatial flux
remainder. The following details specify the bounds, including how
to avoid any assumption on heat derivatives. Write
`b=‖Λ(δ,v)‖₂+‖Z‖₂`. For a smooth cutoff to `|k|≲1`, low parts of
`δ,v` have `L⁶` norm `≤Cb` by homogeneous Sobolev, high parts have
`L²` norm `≤Cb`; both have `L²,L∞` norms `O(ε)`. Thus any quadratic
product of `δ,v,Z` has `L²` and `L^{3/2}` norms `≤Cεb` (pair a
low factor with `L³,L²` respectively, a high one with `L∞,L⁶`).
The same holds with one factor χ since `‖χ‖₁+‖χ‖∞≲ε`.
The boosted stress formula gives

    |j−wv|+|F|+|J|+|G| ≲ (|δ|+|v|+|Z|)²+χ|v|+|U|δ².

For the last term use `‖U‖₆≲1` and `‖δ‖₆²≲εb`: for the high part h,
`‖h‖∞≲ε^{3/5} b^{2/5}` by the Lipschitz ball estimate, hence
`‖h‖₆≲ε^{2/5} b^{3/5}`. Interpolate with L² for `‖δ‖₄²≲εb`
(for low frequencies use L³ times L⁶ in the product; for high use
L² times L∞). Thus the flux bounds hold in both norms, and
`b≍d` by absorbing `a−δ=O(v²)` and `j−wv`. Also

    ‖f‖₁+‖f‖_{6/5} ≲ ‖∇U‖₂ (‖δ‖₆³+‖δ‖₉³) ≲ ε² d.

Indeed for high h, `‖h‖₉³≤‖h‖₂^{2/3}‖h‖∞^{7/3}`; low L⁹
follows by Bernstein. This is where scalar gradients enter, not
as an imposed static body force.

To see the memory remainder, `∂t+v·∇` sends `P⁻¹` to `∇v P⁻¹`
and n to `−n div v`. Hence the stretching part for L is
`∇v L+L∇vᵀ−(2/3)L div v`. The algebraic R1 part after taking dev
is `−Z/τ+O(|Z|²+|v|²)` by smoothness, the rest linearization and
even dependence on v. Thus N consists additionally of `−v·∇Z`
and `O(|Z||∇v|)`. Its L² norm is `O(εd)` using low v in L⁶
and `∇Z` in L³, high v in L². Under the extra gradient hypotheses
N is also `O(εd)` in `L^{3/2}`: use low v with
`∇Z` in L², high v and Z with gradients in L⁶.

Let `K=∇(1−Δ)⁻¹`, `K₀=dev sym K` on vectors. Differentiate

    C₁=⟨j,K a⟩,      C₂=−⟨Z,K₀ j⟩.

The pressure gives `−‖Λa‖₂²` in C₁′, continuity costs at most
`w⁻¹‖Λj‖₂²`; shear costs `C‖Z‖₂‖Λa‖₂`. In C₂′ stretching gives
at most `−w⁻¹‖Λj‖₂²` since `|dev sym(k⊗j)|²≥|k|²|j|²/2`.
Other linear terms cost `C‖Z‖₂ d`. Every residual costs `Cεd²`:
move flux derivatives onto K, and use `‖KX‖₆≲d` for f.
Taking a sufficiently large fixed multiple of C₂ plus C₁, then
Young's inequality, yields

    ∫₀ᵀ d² ≤ C(‖X(0)‖₂²+‖X(T)‖₂²+∫₀ᵀ∫R)

after absorbing `‖v²‖₂²≤Cε²d²`. This is a two-endpoint estimate,
not a pointwise density bound by shear.

For charge, low l satisfies `∫|U||l|³≤‖U‖₃‖l‖₆²‖l‖₃`,
high h satisfies `∫|U||h|³≤‖U‖₆‖h‖₂^{5/3}‖h‖∞^{4/3}`.
Both are `O(εd²)`. Thus `|Q−q|≤B₀+Cε∫d²`. For Q close to q,
correct the scalar velocity by `i(q−Q)U/‖U‖₂²` as in the audit;
the denominator stays bounded below by charge and bounded energy.
Hence `E≥I(q)−C|Q−q|`. Conservation gives
`M(T)≤CB₀+Cε∫d²`, closing by absorption and continuity on every
prefix. This avoids needing absolute time integrability of scalar
work from just `U_t∈L²_x`. No rate of variational compactness is used.

## The extra low-frequency step

Pure spatial interpolation would be wrong: `δ_R=εR^{-3/2}g(x/R)`
for smooth compact nonzero g has cubic integral of order
`ε³R^{-3/2}` versus `‖Λδ_R‖₂²=O(ε²R^{-2})`. Even zero mean works.
Holding it for `R²` time defeats the abstract energy/dissipation
norms, **not** the PDE. Localization with no quantitative size
must not be silently treated as a uniform L¹ bound.

For the constant tangent semigroup at small frequency r, the norm is
`≤C exp(−cr²t)`, and input solely in Z gains a factor r plus a
fast `C exp(−ct)` term. Indeed the tangent energy
`(a²+|j|²/w)/2+α|Z|²/4` dissipates `α|Z|²/(2τ)`; add a small
multiple of the preceding compensator frequency by frequency.
The spectral projection onto the slow cluster differs by `O(r)`
from projection onto `(a,j)` by the resolvent identity on a fixed
circle separating 0 from `−1/τ`; the fast cluster decays uniformly
by the same contour formula. Choose the low cutoff inside this gap.

Hausdorff–Young on both sides and Hölder in k now give low
`L^p_x→L³_x` decay `(1+t)^{−(3/2)(1/p−1/3)}` for `1≤p≤2`;
each flux derivative or memory input adds `1/2` to the exponent
(fast terms harmless). Initial data therefore give the stated
`L³_tL³_x` bound. Fluxes and N in `L²_t L^{3/2}_x` and f in
`L²_t L¹_x` all give exponent 1, sufficient by time convolution
with `L^{6/5}_t` into `L³_t`. This controls low a. High a and
`δ−a` cost at most `Cε∫d²` in cubed spacetime norm by L∞ and
the L² estimates above. No endpoint optimality is asserted.

**Remaining obstruction.** The compensated norm loses high derivatives;
it cannot propagate the assumed smooth tube, control concentration
of `δU`, or bound transported heat gradients. A coupled continuation
theorem must do that or remove those hypotheses. Nothing here proves
global smooth stability, convergence to one orbit, a sign of charge
loss, or birth.
