# Which quadratic Hessian emitters can pay the all-slice kinetic cost?

## Freeze AT224

Use [AT223](AMT-NULL-HESSIAN-COST.md) but allow arbitrary
smooth scalar counterterms. At F zero with Maxwell
electric Hessian at S zero assume the first nonboundary
source is homogeneous quadratic in S, including both
orientations. Resolve the necessary directional Schur
identity to leading order for all cuts, its null limit,
and the existence or obstruction of a scalar quartic
primitive. No claim of full nonlinear sufficiency from
the leading jet alone. Analytic only.

## Result · no scalar quartic can pay for a quadratic source

Even allowing the [AT223 counterterm](AMT-NULL-HESSIAN-COST.md),
a first nonboundary F-linear coefficient quadratic in
the clock Hessian is impossible under these hypotheses.
The null test by itself leaves two candidates. Both
fail the symmetry of fourth derivatives of a single
scalar density, already on nearby timelike cuts.

### 1. Rest-frame basis and directional cost

Fix p timelike and use its rest coordinates with
signature `−+++`. At F zero let C(S) denote the
two-form coefficient in the metric pairing with F,
so its slots enter the density as `E·C_E−b·C_b`.
The coefficient of degree one in S is assumed absent
or a boundary of [AT222](AMT-NULL-HESSIAN.md); it
contributes no acceleration-electric mixed row on
any cut. The quadratic Taylor term C₂ has vector
slots, each of the form

    α τ w + β tr(R) w + γ R w,
    τ=S₀₀,      w_i=S₀ᵢ,       R_ij=S_ij.

Indeed two symmetric spatial tensors from the same
R give no vector (R commutes with itself), nor do
two copies of w; scalar times vector and symmetric
matrix times vector give the displayed list. More
explicitly, the traceless symmetric spin-two slot
occurs once, its symmetric square has no spin one,
and its product with spin one has one such component.
The triples of coefficients are independent in the
two slots. No parity symmetry is used.

For a covector `k=(t,u)` set `A=t²−|u|²` and write
`(e,b)=D_S C₂[k⊗k]` in the p frame. Let L₄ be the
degree-four Taylor term of the scalar density at
F zero. At order two in the background S the
directional Schur equality says

    A D²L₄(S)[kk,kk] = |t e ± u×b|² − (u·e)².       (1)

Here `kk=k⊗k`. The sign is fixed by orientation and
the slot convention and will not affect either test.
For example the right side is the Minkowski squared
norm of the contraction of the coefficient two-form
with `k^♯` (using `C₀ᵢ=−e_i,C_ij=−ε_ijk b_k`
gives the plus sign). After dividing by A this is
the electric norm squared seen by the unit normal.
Both Hessian insertions use kk rather than its unit
normalization, multiplying both sides by the same
`A²` relative to the unit test. The electric Hessian
at S zero is identity on every cut by the Maxwell
hypothesis. Its first corrections multiply a mixed
row already linear in S and thus enter only above
order two. Taking the second Taylor coefficient is
exact and does not assume a convergent series.

### 2. The null test

Both sides of (1) are polynomial in k. Equality on
nearby timelike normals extends to all real covectors
after clearing A. Take `t=1`, `u=n` unit. The
right side is `|e_T ± n×b_T|²`, hence zero.
For each slot the transverse derivative at this k is

    (α+β) w_T + γ (R n)_T.

Terms multiplying n itself have dropped out. First
vary w freely at R zero, then vary `(R n)_T` freely
at w zero. On the real transverse plane identity and
quarter turn are linearly independent. Therefore
`β=−α, γ=0` separately for both slots. This argument
does not require electric positivity on a null slice.

We are left with

    C₂=(a T w, b₀ T w),      T=τ−tr R.

In particular a pure trace factor multiplying a
mixed vector passes the null divisibility test.

### 3. Exchange the background and the acceleration direction

Choose `S=ll` for `l=(s,v)`, `B=s²−|v|²>0`. The
linearized two slots are `a z,b₀ z` with

    z=A s v+B t u.

This vector is symmetric in k,l. The cross term of
(1) vanishes. Dividing by A and using
`u×z=A s u×v` gives

    D²L₄(ll)[kk,kk]
      = a² |z|² + (a²+b₀²) A s² |u×v|².

The left side is unchanged by swapping k,l: it is
one half the fourth differential at zero on
`(ll,ll,kk,kk)`. On the right the last coefficient
instead becomes `B t²`. Choose `s=t=1` and nonparallel
spatial vectors of unequal small nonzero lengths.
Both directions are arbitrarily close to the clock
normal but the difference is

    (a²+b₀²)(|v|²−|u|²)|u×v|².

Thus a and b₀ both vanish. There is no quartic
primitive even if it is allowed arbitrary dependence
on the scalar Hessian entries at fixed p. The use
of rank-one backgrounds tests Taylor coefficients
at zero; no large Hessian data are required.

This is a necessary obstruction for a local one-pair
theory with the stipulated Maxwell quadratic response,
open jets and no lower nonboundary source. A surviving
linear derivative shift, non-Maxwell constitutive
Hessian, or a source beginning at higher order needs
a separate argument. It does not exclude additional
irreducible material state. Analytic deduction after
`ceff1ad`.
