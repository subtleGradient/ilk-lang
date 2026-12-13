# Independent review of AT173

## Freeze

Audit [AT173](AMT-REACTION-RESONANCE.md) analytically. Count cubic
work symbols modulo total momentum, then test the full quartic
weight-three remainder by local variations on compact data. Check
the cold degeneracy, both speed shifts, zero production and the
polynomial sign control. An omitted independent term, a surviving
causal sign choice with strict transverse narrowing, or an
unavailable launch defeats the argument. Exact identities only;
no physical run or admission.

## Verdict · passes for the closed pair

Reviewed Git blob `0e3067a`. Work forces `D=−A` in the normalized
variables. A strict transverse slowdown therefore puts the scalar
outside the baseline cone, even allowing a continuous, nondiagonal
positive symmetrizer.

### Cold degeneracy and accessible data

Write `J=∂Q/∂(p,w)` for the correction to the rate, so the speed
matrix is `I−J`. The upper speed bound and symmetrization make
`HJ` symmetric positive semidefinite. At a jet scaled by `±ε`,
divide by positive ε and pass to the limit: both signs of
`H(0) ∂Q₂/∂(p,w)` must be positive semidefinite. Thus Q₂ is
gradient independent. Arbitrary finite jets here are realized by
Taylor polynomials times a smooth compact cutoff equal to one near
the test point, followed by small amplitude scaling.

Translation differentiates every integrated homogeneous work term
to zero. Thus at degree three `Y·Q₂` integrates to zero. Taking
constant vectors times a common nonnegative bump forces pointwise
orthogonality. Parity leaves only `Q₂=g(−zs,s²)`.

### Independent count and null-functional test

Use formal derivative symbols `u,v,r` on the three factors. A total
derivative multiplies by `u+v+r`, so set this sum to zero. For
three identical scalars the only symmetric cubic left is `uvr`.
For two s factors interchange `u,v`: the generators are `u+v=−r`
and `uv`, hence the independent cubics are `r³` and `ruv`.
These give exactly the `c,b,a` terms of AT173, respectively.

Only `δE₂[Q₃]+δE₃[Q₂]` remains at degree four. Under `x↦λx`
each integrated weight k scales as `λ^(k−1)`; take the amplitude
coefficient first for each fixed λ. Hence only gradient cubes
in Q₃ and the counted cubic work can contribute at weight three.

Along Q₂, `ṗ=−g(sw+zp)` and `ẇ=2gsp`. The `b` term from varying
`z_xxx` pairs `s²` with its third derivative and vanishes. This
leaves the integrated density

    L = U s p³ + V s p w² + W z w³ + X z w p² − 2gb z s² z_xxx
    U = A+2ga,   V = B−2ga+6gc,   W = C,   X = D−2ga.

The s Euler derivative must vanish on all jets. Its only `z_xxx`
coefficient is `−4gb zs`, so `gb=0`. Now L is first order. In
its two Euler derivatives the matrix multiplying `(s_xx,z_xx)`
is minus the gradient Hessian of L. Its diagonal entries before
negation are `6Usp+2Xzw` and `2Vsp+6Wzw`. Thus all four
coefficients vanish independently. No mixed divergence can hide
the sign. In particular `g=0` forces `A=D=0`.

### Characteristic check

At the node `s=z=w=0`, `J/p² → diag(3A,D)`. Strict quadratic
transverse narrowing requires `A>0`; then `D=−A` gives distinct
limiting eigenvalues with coordinate eigenvectors. The two speeds
are `1−3Ap²+o(p²)` and `1+Ap²+o(p²)`. Higher orders and changes
of symmetrizer cannot remove the scalar excess. With `g=1`,
`a=−1/2`, `b=c=0`, the proposed `(1,−1,0,−1)` zeros every
coefficient of L and gives those speeds exactly with `A=1`
in the truncation. Reversing a and all four rate coefficients
preserves cancellation but makes the transverse speed exceed one.

This verifies one necessary work identity and a local contradiction
for freely preparable co-propagating data. Additional modes or
quadratic derivative work change the pairings; the broader
[AT172 exception](AMT-REACTION-SYMBOL.md) remains open.
