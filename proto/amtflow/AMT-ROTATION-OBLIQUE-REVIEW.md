# Independent audit of the oblique deposit

## Freeze · AT101

Target: [AT101](AMT-ROTATION-OBLIQUE.md), draft blob `b4879a1`,
with the [AT98 launch](AMT-ROTATION-DEPOSIT.md). Analytic only,
conditional on smooth local evolution of this candidate.

Reconstruct the momentum, shape and entropy jets including proper
time and moving spatial derivatives. Check constraint propagation
and induction orders. Evaluate the two signed products directly at
the origin in a boosted tetrad; cross-check the electric product by
invariance. Reject either coefficient for a missing same-order term,
wrong sign or power, failure of planar cancellation or failure of
oddness under reversal of the second drive. Test the single-pair
claim separately on a lab slice, in the rest plane and in spacetime.
Use exact coefficients with remainders one time power higher.

## Verdict · pass for the AT98 candidate

The frozen blob landed in `62c6f44`. Both rest products are nonzero
on a common open set. Their opposite signs come from different time
weights in the electric and potential rows. This is a local deduction
for the added entropy coupling, not physical admission.

### Material jet

Write `P=p e_z` with signed constant p in the interior. Both compact
gradient forces integrate to zero force and torque by parts; the
orthogonal four-force supplies lab power `v·f_space`. In the
[material stress](AMT-ENTROPY-CURRENT.md), spatial stress differs
from reference by `O(t²)` since density and shape have zero initial
rate and the velocity contribution is quadratic. Momentum density is
`(m+1)v+O(t³)`; the initially zero field has zero first rate and
quadratic stress, and the interaction has no explicit stress. Thus
total momentum balance gives `v=t A+t² P+O(t³)`.

Take canonical boost legs `e_j=(Γv_j, e_j^lab+Γ²v_j v/(Γ+1))`.
In `L_ij=e_i·∂_{e_j}u` the derivative of Γ multiplying `(1,v)`
drops out by orthogonality. Spatial boost corrections multiply
`O(t)` gradients. Hence

    L=t(∇A+A⊗A)+t² M+O(t³),     M=2P⊗A+A⊗P.

For `B=I+t² S+t³ H+O(t⁴)`, advection and time dilation first
affect the rate at order three; tetrad rotation commutes with I
and vanishes at launch. The projected shape law gives

    S=dev(∇A+A⊗A),     3H=M+Mᵀ−S/τ,     S:H=−(S:S)/(3τ).

Here M is off block and traceless. Since `μ=α+O(t²)` and
`Θ_eff=m+1+O(t²)`, the proper production is

    Q/Θ_eff=5C t⁴(1−2t/(3τ))+O(t⁶),    C=α(S:S)/(10τ(m+1)).

In `∂t(Γh)+div(Γh v)` both corrections to `∂t h` start at order
six. Thus `h=C t⁵+D t⁶+O(t⁷)` with **`D=−5C/(9τ)`** throughout
the patch. In particular neither coefficient depends on p or z.
At the origin `S=diag(1,1,−2)/3`, `∂yyy φ=1`, and `∂y(A⊗A)`
is off diagonal. Hence `C=c=α/[15τ(m+1)]`, `∇C=c e_y`, `T=pc`.

### Constraint and lab signs

Use [AT65](AMT-ROTATION-RECOIL.md) with `K=−d_ext R`. The field
residual has zero divergence because `div j=−k Q/Θ_eff` cancels
`k div(h u)`. Its remaining normal part `λu` therefore transports
zero initial λ. Compatibility gives `b_L=curl r_L`. The source
starts at order four in the scalar rate, so smooth recursion gives
`R,K=O(t⁵)` including spatial derivatives. The axis-independent
quadratic action leaves cubic constitutive errors, at worst order
fourteen after a time derivative. Suppress lab subscripts here:

    w=−k Γh−div E+O(t¹⁵),          r_t=∇w+E,
    E_t=−curl b−r+k Γh v+O(t¹⁴),  b_t=curl E.

First `r,E=O(t⁶)`, then `E=O(t⁷)` and `b=O(t⁸)`. Thus through
degree six `w=−k h`; through seven `r=−k∇(C t⁶/6+D t⁷/7)`.
Putting this back gives `E_t=k(U t⁶+V t⁷)+O(t⁸)` with AT101's
U,V. Integrating twice gives curl weights `1/56,1/72`. In
particular the p-dependent lab entries are `E_z=kpc t⁸/8+O(t⁹)`
and `b_x=kpc t⁹/72+O(t¹⁰)`, while `b_z=−kc t⁸/56+O(t⁹)`.

### Direct rest check at the origin

Evaluating R and K on the boost legs gives `r=r_L+v w_L+O(t⁸)`,
`b=b_L+v×E_L+O(t¹⁰)` and `E=E_L+O(t⁹)`; `g−1=O(t¹⁰)`.
Divide each row by `kc`. Entries are first coefficients, with
the indicated power of t and errors at least one power higher:

                x                      y                     z
    r          −t⁶                    −t⁶/6                 −p t⁷
    d           t⁷/7                   t⁷/42                 p t⁸/8
    b           p t⁹(1/72−1/42)        p t⁹(1/7−1/8)         t⁸(1/42−1/56)

The x and y magnetic corrections use both `P×U` and `A×V`.
The dot products divided by `(kc)²` are therefore

    r·b: p t¹⁵(5/504−1/336−1/168) + O(t¹⁶) =  p t¹⁵/1008 + O(t¹⁶),
    d·b: p t¹⁶(−5/3528+1/2352+1/1344) + O(t¹⁷) = −p t¹⁶/4032 + O(t¹⁷).

Independently the lab `E·b` coefficient is `p(1/504−1/448)` in
these units. Its invariance follows from `K∧K`, confirming the
second sign. Continuity preserves both signs locally for p nonzero
and sufficiently small positive time. Reflection in a local plane
of constant z reverses p and both pseudoscalars; at p zero uniqueness
forces exact cancellation while the domain of dependence stays in
the planar patch. Reversing k leaves both leading products unchanged.

### Which pair is excluded?

Nonzero `K∧K` rules out a simple spacetime K, including one obtained
from `R=λ d_ext β` even with an added exact term. Independently
`r·b≠0` excludes the simultaneous rest assignments `r=λ Dβ` and
`b=Dλ×Dβ`. Projecting R alone does not give the latter identity:
`R=r♭−w u♭`, so the spatial restriction of `d_ext R` includes
`−w d_ext u♭` besides the derivative of the spatial one-form.
There need not even be rest slices. On a fixed lab slice the
corresponding test is `r_L·b_L`; its terms through degree fifteen
vanish here (`∇C` and `∇D` are parallel and orthogonal to `∇C×P`).
That cancellation decides neither higher orders nor existence of
a lab pair. No general exclusion of other potential choices follows.
