# Independent check of orthogonal velocity recovery

## Analytic freeze · AT106

Check [AT106](AMT-WEDGE-ORTHOGONAL.md) §§1–3 using the
[AT104 transport convention](AMT-WEDGE-TRANSPORT.md) and
[AT105 measured norm](AMT-WEDGE-LOAD.md). Work locally with smooth
data, a fixed nonzero projected wedge and metric span exactly two
on each kernel leaf. Use exact identities only.

* Derive the directions without choosing an eigenvector normalization.
  Test necessity, sufficiency and coordinate dependence of factorization.
* Try to recover the signed primitive from squared speeds, including
  at zeros. Look for branch switches, offset ambiguity and what survives
  with only a bound.
* Recompute the moving example's volume factor, determinant, metric
  rank and both load outcomes. Exhibit an ordinary pair for the
  nonseparable control. A second admissible primitive for identical
  resolved data or a failed normalization would defeat the relevant claim.

This tests spacetime kinematics only; no evolution or physical run.

## Verdict · passes locally

Reviewed the AT106 text with Git blob `a7eb920536f4`. The rank is
the dimension of the span of **samples on a leaf**, not the rank
of an individual metric or a requirement on its first derivative.

### Directions and area

On the quotient cotangent plane the symmetric products annihilated
by every sampled G form a line (three unknowns, two constraints).
In a smooth frame whitening one positive sample, a generator is
a nonzero traceless symmetric matrix. Its determinant is strictly
negative. Its quadratic polynomial therefore factors into two distinct
real linear factors, unique as unordered lines. These give precisely
the covectors whose symmetric product contracts to zero with all G.
The simple factors vary smoothly locally. Straightening their kernels
separately gives independent coordinate differentials da, db.

Both potential differentials kill `ker F` since their wedge is F.
Neither can vanish, so their assignment to the lines is locally
constant. Thus `f` must be a signed product of one-variable derivatives.
Conversely, integrating `∂a∂b log|f|=0` over each subrectangle gives

    f(a,b) f(a₀,b₀) = f(a,b₀) f(a₀,b).

The sign is fixed by continuity. Take `P′=f(a,b₀)` and
`Q′=f(a₀,b)/f(a₀,b₀)` and integrate. Then `(P,Q)` and `(Q,−P)`
both work. Separate coordinate changes multiply f by a product
of Jacobians and swapping axes reverses its sign; neither changes
the test. Dividing any two factorizations shows the derivative
ratios are reciprocal constants. Translation of β drops out and
rescaling cancels in `λ dβ`, leaving only the stated offset.

### A signed reconstruction without square roots

Use `r=P(a), s=Q(b)` so `F=dr∧ds`. In these coordinates the only
possibilities for A are `h ds` or `k dr`. The primitive equation
`dA=F` requires `∂r h=1` or `∂s k=−1`, respectively.
For an orthogonal pair the factorization above further requires
`h−r` or `k+s` constant. Write `Gss=G(ds,ds)` and similarly for r.
For the corresponding branch, first require the normalized speed
to descend to the quotient. Then necessarily

    h =  ½ ∂r(m/Gss),        k = −½ ∂s(m/Grr).

Check the constant and substitute back into the squared norm on
every leaf. These checks are sufficient by the explicit pairs above.
At positive m both branches cannot descend and fit: their ratio
would fix `Grr/Gss` along the leaf, collapsing the span to one.

At a zero the whole leaf has m zero. On the quotient the first
branch has zero curve `r=−c` and normalized speed `(r+c)²` with
normal second derivative two; the other branch exchanges the axes.
It is the signed coefficient, **not m**, that has a simple zero.
The derivative formula continues through it. Switching axes there
would break continuity of the nonvanishing potential differentials.
An open zero region forces `A=0` and hence `F=0`. With only an
upper bound, e.g. `m≤4 Gss` on `|r|<1`, every `|c|≤1` passes
that inequality. This says nothing about realizing the spare load.

### Independent moving control

Put `C=c₀`, `w=1/p` and `B=Γ f`. The given u has norm −1.
For `b_mag=B ∂z`, choose `V=∂t/Γ`; then `θ(V)=1` and
`i_b_mag i_V ε=(B/Γ) dx∧dy`. This is closed because f depends
only on x,y. To check uniqueness, write

    Γ² = U + H + W,
    U=(1+C²)p²,   H=1+2C²,   W=C²w².

Differentiation gives `Γ′=(U−W)/Γ`, hence
`Γ³(Γ″−Γ)=4UW−H²=−1`. In the value, first and second z-derivative
rows of `θ=(Γ,−p,−C(p+w))`, subtract row one from row three.
The remaining minor is `−2C`, giving determinant `2C/Γ³`.
With `J=B` and `∂s_flow=B∂z`, the rows for `θ/J` acquire determinant
factor `B⁻³ B³=1` by triangularity. Thus the transport solution
is unique even for nonconstant f.

Since `u(a)=p` and `u(b)=Cw`, the projected cross term is
`−C+pCw=0`. The diagonal entries `1+p²` and `1+C²+C²w²`
increase and decrease strictly, respectively; their product is Γ²,
also checking the projected area magnitude `Γ f`.

* `f=1`: take `r=a,s=b`. For `m=a² g_b`, reconstruction gives
  `h=a`, including at zero. For `m=4 g_b` it gives `h=0`,
  failing substitution. In both cases the other branch fails on
  positive leaves by the varying ratio.
* `f=exp(ab)`: `λ=a, β=∫₀ᵇ exp(aτ) dτ` is smooth even at `a=0`
  and produces F. The log mixed derivative is one, so no orthogonal
  pair exists. Constant positive scaling preserves the obstruction
  and scales squared speeds quadratically, as claimed.
