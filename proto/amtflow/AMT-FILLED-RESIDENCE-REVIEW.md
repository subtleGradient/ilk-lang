# Independent audit of AT289

## Freeze

Review [AT289](AMT-FILLED-RESIDENCE.md) (working blob
`a5b9e325cf1f5e79b94ea0c6c156628384549329`) analytically as an OURS
comparison. Reconstruct the translation and correction signs from the
action, check the moving background and field norms, budget every
nonlinear error against the stated threshold, and close the finite slab
including scalar representatives, endpoints and annulus. Require the
claimed observer and duration powers without spatial moments or derivative
smallness. Flag any extra hypothesis or failed inequality. No physical
admission or run.

## Verdict · pass at `9ad761d`

The frozen blob matches that commit. The bound concerns **bath work on
bath slices** in a translating ball. It holds for each fixed sublight
velocity with the stated velocity-dependent smallness. I found no sign,
absorption or tail defect.

### Translation and scalar signs

In [AT287 §1](AMT-FILLED-OVERLAP.md#1-a-common-scalar-load-and-a-reciprocal-action)
subtract `1/2 + ∂tψ₁`. The remainder after the free waves and Maxwell is
`N=2Q²`: every rest entry vanishes at cold and depends smoothly on the
bath slots near zero. Thus N vanishes through degree three. The resulting
energy `a·π + E·D − ℓ` equals full energy minus full φ charge plus `1/2`.
Use unit scalar rates in the quadratic energy, **not** the factor three
of [AT236](AMT-NULL-TWO-VIRIAL.md).

With the stated curls, `∂τ(−D×b)=(curl H)×b−D×curl E`.
Its l component is
`b·∇H_l+D·∇E_l−b·∂l H−D·∂l E`. The scalar contribution is
`Σ[(div j_i)g_il−π_i ∂l a_i]`. By both Gauss laws and gradient
compatibility the sum is minus the divergence of

    T = (ℓ+b·H)I − Σ j_i⊗g_i − b⊗H − D⊗E.

No stress symmetry is needed. Subtracting `wψ·(π,j)` leaves a derivative
term `−∇w·(ψ·j)`; subtracting `|ψ|²∇w/2` in the flux cancels its free
part since `j_free=−g`, leaving **minus** half the Laplacian times
`|ψ|²`. Indeed `w′/r=−w/(2s²)` gives the stated Laplacian even at zero
by continuity.

For `M=∇A` the eigenvalues are `(d,w,w)`. The scalar rate coefficient
is `tr M/2−w=d/2`; a scalar gradient along eigenvalue λ gets `λ−d/2`.
Each Maxwell slot gets `tr M/2−λ`. Since `w/2≤d≤w`, the free lower
bound is `w(|Y|²/4+|ψ|²/(8s²))`.

### Observer and error budget

In detector coordinates `dt=γ(dτ+v·dy)` with aligned axes. The subtracted
linear rate becomes `γ(∂τ−v·∇y)ψ₁`; boosting ψ as a scalar retains this
subtraction. The boost singular values are `B,1,1,1/B`. Pairwise products
on two-forms give the same extremes in the six independent slots. Thus
for `X=P Y`, both P and its inverse have norm B. Taylor along `tX`,
`0≤t≤1`, on a bath ball gives, with `U=KB⁴`,

    |N(PY)| ≤ U|Y|⁴/24,   |Pᵀ DN(PY)| ≤ U|Y|³/6.

The stress error divided by `U|Y|⁴` is bounded by
`√3(1/24+1/6)+3/6 < 1` (isotropic term and three products, grouping
both scalars by Cauchy–Schwarz). Even using AT289's looser 4, contraction
costs `4√3` in units of `U w |Y|⁴`; the scalar contraction adds `1/6`.
The residual gradient term costs at most
`U w |Y|² (|Y|²+|ψ|²/s²)/12` by Young's inequality. Hence 10 suffices.
Since `10 U |Y|²≤10 K B⁶ sup|X|²≤1/16`, both free coefficients retain
at least `1/16`. This also bounds the constitutive slots by `C|Y|`.

### Slab and tails

The bath energy flux is bounded by `c_* e` for a finite chart constant.
Even if only initial finite work is assumed, integrate over a ball
shrinking at `c_*` from radius `M+c_*Δt` to M. Its work cannot increase.
Let M grow and apply the reverse-time argument to get conservation and
local boundedness. A single initial choice of L⁶ representatives suffices:
integrated rates are L² over space on finite time intervals, and no
nonzero constant belongs to `L⁶+L²`.

On each bath slice `r²=|z_⊥|²+γ²|z_∥|²`. Translated Hardy therefore
controls `∫|ψ|²/s²≤16W`. With `|A|≤√s`, the mixed current term obeys
`w|ψ||Y|≤√s (|Y|²+|ψ|²/s²)/2`. Thus on `r≤2L` the integrated detector
current norm is at most `C√L B²W`. Bath end normals cost another B.
The moving cutoff contributes only `∇y cutoff·J_sp` by invariance of the
pairing, including its bath time derivative. No tilted-slice data enter.
Consequently for ball work `W_R(t)` and `L≥γR`,

    ∫ W_R(t) dt / (TW)
      ≤ C B² √(γR) [B³ √L/T + B²/√L].

At `L=γT` the coefficient of `√(R/T)` is bounded by
`C(B⁵γ+B⁴)`, as claimed after changing C. At rest this reduces to a
universal constant. No limiting moment, pointwise decay, or uniform
near-light estimate follows.
