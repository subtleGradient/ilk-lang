# Independent audit of the standing shell (AT120)

## Freeze

Audit [AT120](AMT-WEDGE-SHELL.md) draft blob `b507641` analytically
on its stated rest slice, with `κ,m>0`, `h≠0` and smooth local
charts. Require all four checks:

1. Transfer rank across magnetic zeros without continuing a chart;
   justify complex evaluation without continuing the flow.
2. Recover the Gram derivatives independently, including the line
   parameter change and the stationary height.
3. Isolate a coefficient of a **finite polynomial** with no possible
   frequency collision. Test orthogonal directions and equal moduli
   with arbitrary phases.
4. Construct the surviving chart and check orientation, normalization,
   regular domain and velocity directly. Rank dependence alone cannot
   certify existence.

Reject the corresponding implication on a counterexample; leave it
unresolved on an unjustified limit or cancellation. Exact identities
only. This tests the separated free family, not physical admission.

## Verdict: all four checks pass

The local iff holds. The obstruction for two or more directions
already appears in one Fourier coefficient at `5p+q`.

### 1. What continues

Write `T=B·∇`, `D=∇B` with components `∂j B_i`. For a line
label a, `T∇a=−Dᵀ∇a`. Applying the product rule twice to a
pair of gradients gives precisely the three forms of
[AT119](AMT-WEDGE-STANDING.md#1-intrinsic-derivative-test).
In an orthogonal chart their restrictions are all diagonal in
the same gradient basis, hence span at most two dimensions.
At regular points `P=|B|²I−BBᵀ` is a nonzero scalar times the
normal projector, so sandwiching with P preserves this rank
test in both directions. The minors are finite trigonometric
polynomials: the reciprocal lattice meets the fixed circle
in finitely many points. Vanishing on an open patch forces
global vanishing on the connected torus, even if the regular
set is disconnected. No labels need extend across a zero.

### 2. Gram matrix and the turning height

Near `s=1, φ≠0`, `B_z=−hκ²sφ≠0`. The horizontal slope
`B_X/B_z=(s′/s)V` gives the inverse label map `y=Φ_{−τ}(X)`.
At fixed X its height derivative is `−(s′/s)V(y)`. For
`M=(∂_y Φ_τ)⁻¹`, put `Q=MMᵀ`, `W=V(y)V(y)ᵀ`. Then

    G=Q+m²(e^(−2τ)−1)W,
    M′=−M A(Φ_τ),   Q′=−2M A(Φ_τ)Mᵀ,
    Q″=M[4A²−2(V·∇)A](Φ_τ)Mᵀ.

Here A is symmetric by the local log-absolute-value Hessian
formula. The independent label gradients give a basis of the
normal plane, so `G,TG,T²G` are the three restrictions in
that basis. On either flank set `a=Tτ=B_z s′/s`. Changing
from `G,G′,G″` to these rows multiplies the determinant by
`a³`: the extra `(Ta)G′` in the last row drops out. Cancel
only on the flank. Smoothness of the displayed function of τ
gives zero determinant in the limit `τ↑0`. Thus with `G(0)=I`
and `F=G′(0), C=G″(0)+2F`,

    F=−2A−2m²W,    C=4A²−2(V·∇)A−4A,
    [F,C]=0,       [R,S]=(R₁₁−R₂₂)S₁₂−R₁₂(S₁₁−S₂₂).

This scalar test also covers either row vanishing.

### 3. A unique coefficient, without a complex limit

`N=φ⁶[F,C]` is homogeneous of degree six in φ and its
derivatives: `φ²F` is quadratic and `φ⁴C` quartic by the
quotient rule. It vanishes on `φ≠0`, hence identically.
Fourier uniqueness makes every coefficient zero, which also
justifies evaluation at complex X with bilinear products and
division only where φ is nonzero.

Order the support by a generic real linear functional with
distinct nonzero values. For multiple lines the first two
frequencies p,q have positive values by reality. They are
nonparallel by equal length. Starting with six copies of p,
the smallest positive loss in projected sum is exactly one
replacement by q. Thus only permutations of that tuple
contribute to `5p+q`, even for a shell with many resonances.

Compute this coefficient formally using just
`φ=φ_p exp(i p·X)(1+u)`, `u=(φ_q/φ_p)exp(i d·X)`,
`d=q−p`, modulo `u²`. Differentiation preserves this
truncation. With `K=κ²`,

    V=i(p+du)/K,   A=−ddᵀu/K,   (V·∇)A=(p·d)ddᵀu/K².

The constant term of C is zero, so neither the linear term
of F nor that of `(1+u)⁶` contributes. In an oriented basis
with `p=(κ,0)` the coefficient in N is exactly

    φ_p⁵ φ_q (2m²/K)(4/K−2p·d/K²) d₁ d₂.

Here `κd₁=p·q−K<0` and `d₂≠0`. For perpendicular vectors
`d=(−κ,±κ)` the multiplier of `φ_p⁵ φ_q` is `∓12m²/K`.
Equal moduli and arbitrary phases cannot null this single
product. This contradicts the continued rank test.

### 4. Direct witness

On one line `φ″=−κ²φ`. In the positive orthonormal frame
`(eξ,eη=Jeξ,ez)`, take `β=η`, `λ=hsφ′`. Then

    ∇λ=h(−κ²sφ eξ+s′φ′ ez),   ∇β=eη,
    ∇λ×∇β=h(−s′φ′ eξ−κ²sφ ez)=B,
    λ∇β=r,   |∇λ|=|B|,   |r|²=λ².

Thus the radius rewrite `λ²|B|²/|∇λ|²` is exact wherever
B is nonzero, including regular zeros of λ. Such a regular
patch exists at a sine maximum with φ nonzero. The transverse
coordinate need only exist locally. Neither a global real
potential nor a radius at zero magnetic amplitude follows.
