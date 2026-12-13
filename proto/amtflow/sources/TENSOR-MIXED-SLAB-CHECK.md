# Independent check: what a mixed slab can certify

Binyamin subtracts [quadratic slip and rotation costs from the ambient reserve](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L156).
The [rest matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L180-L203)
therefore records slip linearly in skew entries but its cost in reciprocal
diagonals. In [defect-free weak vacuum](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873)
he differentiates raised skew divergence and uses lower cyclic closure
and solenoidality to obtain a transverse wave. That wave does not advance
the diagonals: [conservation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435)
acts on [stress relative to vacuum](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L246)
with a [connection containing contortion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798).
Applying the connection to unsubtracted strain would introduce a spurious
zeroth-order operand. Given smooth neighboring tensor samples in one
background chart, derive the coefficient tests below; reserve observations
for comparison. See [tensor guide](wiki/tensor.md).

**Verdict.** [e32245d](TENSOR-MIXED-ORDER.md) and
[0dbe9c0](TENSOR-MIXED-SLAB.md) pass as conditional coefficient
calculations. The sharp exponent concerns the scalar deficit with free
end data. Neither that exponent nor the existence construction transfers
automatically to all tensor entries.

## Signs from components

Use `t=x⁰`, fixed scales (including derivative bounds), constant material
parameters and a regular expansion about unloaded rest. With the
[projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176),
`q=αs²=1−ε²D+…`, `uⁱ=O(ε)`, the symmetric difference is
`(1/q−1)η+(1/q−q)uu=ε²D J+…`, `J=diag(1,1,1,1)`.
Read `F,B` as first and second skew coefficients. With `e_i=−F_0i`,
`F_ij=−ε_ijk b_k`, [raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
gives `F^01=e₁`, `F^21=b₃`. Thus divergence gives `e_t=−curl b`;
the `023` cycle gives `−b₁,t+∂₂e₃−∂₃e₂=0`, hence `b_t=curl e`.
Require **both** zero divergences (time conservation row and spatial
cycle). These are indexed signs; compare the [printed induction convention](TENSOR-INDUCTION.md).
If the [load lock](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218)
applies, `D≥S=|e|²/a`, `a=α³`: one inverse α from the cost, two
from recovering slip. First-order boosts of first skew affect only
higher coefficients. Slack need not be realizable by other loads.

Set `Z=F_ab F^ab/4=(|b|²−|e|²)/2`. Since `η:J=2`, the
[extended stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235-L246)
adds `Hη`, `H=8C₁(D+Z)/Pc` at order two. The linear branch takes
`H=0` explicitly. In the [divergence slots](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
the first connection `G` contributes `g_l F^lb`, `g_l=G^a_al`,
and `G^b_al F^al=½(∂^b F_al)F^al=∂^b Z` by the
[full torsion gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798).
The symmetric metric connection starts at order two and multiplies
stress starting at one. Either `G^λ_(ab)=0` for all slots or first-order metric
compatibility (`G^a_la=0`) kills the trace via `∂^a F_al=0`.
Do not require both: fully alternating lowered `G` would make `∂F`
fully alternating, hence zero by closure. The [Lean wedge definition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603-L4623)
uses a [coordinate derivative](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1167-L1176);
it alone cannot establish the mixed time sign.

With trace zero set `U=D−Z−H`, `V=D+Z+H`. The rows are
`∂ᵢBⁱ⁰=−U_t`, `∂ₜB⁰ⁱ+∂ⱼBʲⁱ=−∂ᵢV`. Thus `U_tt+ΔV=0`
and zero net flux fixes `∫U`, not just its second derivative.
Otherwise add `∂_b(g_l F^lb)` to the scalar left side. For null
skew and `D(t−x)` the `H` terms cancel, leaving `2D″=0`.
Below take **zero trace, H=0, 0<a<1**.

## Sharp scalar tail on ℝ³

Let `L>0`, `p=π/L`, with smooth nonzero free skew supported in a
common ball on `[0,L]`. Assume decay uniform in time and sufficient
integrability for differentiating the moments used.

**Lower bound.** Rechecking the [compact test](../AMT-RECOIL-SLAB.md):
the curl equations give `W_t=div(e×b)` for `W=(e²+b²)/2` and
`(e×b)_t=div(W Id−eeᵀ−bbᵀ)` by the two divergence constraints.
Adding this conserved tensor to `diag(U,V,V,V)` leaves zero double
divergence. Its new time, mixed-normal and normal slots are

```text
R=D+|e|²,   m=−n·(e×b),   P=D−(n·e)²+|b_perp|²
P ≥ (1−a)R/(1+a)+|b_perp|²,    m² ≤ a R P.
```

If `D` also had common compact support, test with a spatially cut off
`exp(k n·x) f(t)` on any interior subinterval of length `π/ω`,
`f=sin^j(ω(t−t₀))` extended by zero. For `a<δ<1` and integer
`j>max(2,1/(1−a/δ))` the Hessian contraction divided by the exponential is

```text
R f″+2km f′+k²P f ≥ R(f″−(a/δ)f′²/f)+(1−δ)k²P f
f″−(a/δ)f′²/f = jω²f [(j(1−a/δ)−1)cot²(ω(t−t₀))−1].
```

The quotient tends to zero at the ends. Taking
`(1−δ)k²>jω²(1+a)/(1−a)` forces `P=0` by integration.
Two nonparallel normals eliminate even purely longitudinal `b`.
Thus the nonnegative exterior harmonic `D` is nontrivial, hence
positive in the connected open exterior. For the angular mean `w`
of `∫D sin(pt) dt`, two integrations give
`(r w)″−p²r w=−pr mean[D(0)+D(L)]≤0`.
Comparison with `w(R)R exp(−p(r−R))/r` for `w` outside any
enclosing radius `R` follows from decay and the minimum principle.
Consequently `∫r² exp(kr) w dr` diverges even at `k=p`, excluding
a **uniform** weighted mass, not asserting divergence on the end faces.

**Upper bound.** Choose smooth compact nonnegative faces with equal
`∫(D−Z)` (add the required mass difference to one face). Lift by
linear interpolation and solve `(∂tt+Δ)D=Z_tt−ΔZ`; the remaining
forcing is spatially compact. Each sine mode `j≥1` inverts with
`−exp(−jp r)/(4πr)`. Beyond support radius `R`, bounded modal source
norms give a geometric sum `O(exp(−p(r−R))/(r−R))` at infinity.
Integration gives affine `∫U`, constant by the faces. Add the harmonic
extension of equal compact bumps positive on a closed ball enclosing
the sources: it has strictly positive minimum there across both faces
and the interior. Scale to dominate `S−D` there; exterior comparison
then ensures nonnegativity. This proves existence for every `0≤k<p`.
For fixed faces decay and the maximum principle give uniqueness.

**Decay qualification.** `Bⁱ⁰=−∂ᵢΔ⁻¹U_t`, `Bⁱʲ=0` solves both
rows since `Δ⁻¹U_tt=−V` modulo spatial constants. It is a witness
only for divergence. Zero mass of `U_t` removes the monopole, but
`∫x U_t` can leave an `r⁻³` dipole field, not absolutely integrable.
If integrability includes `B`, also match `∫x U` on the faces:
`(∫x U)″=−∫x ΔV=0`. Choose positive face masses with the required
difference and translate their bumps to set the first moments; the
equal harmonic addition preserves matching. Then `B=O(r⁻⁴)` by
Newton kernel expansion. No exponential estimate for `B` follows.

## Three slices versus Cauchy data

On a spatial torus use normalized Fourier coefficients. For `q≠0`,
`Û″−|q|²Û=2|q|²Ẑ`. When `Z=0`, the two exponentials give
`D̂₊+D̂₋=2C D̂₀`, `C=cosh(|q|h)`. For translating `S(x−nt)`
the same sum for `S` is `2cos(q·n h) Ŝ₀`. Subtracting and bounding
each slack coefficient by its nonnegative mean `M−⟨S⟩`, `M=⟨D⟩`,
gives exactly

```text
2(C−cos(q·n h)) |Ŝ₀| ≤ 2(1+C)(M−⟨S⟩).
```

For `h>0` even a full-period shift cannot hide a nonzero mode of
**squared** slip. This is necessary, not sufficient; translation
alone does not imply a free null skew. Exact continuum modes matter.

The slab solves an elliptic two-face problem. For example on a `2π`
torus with `F=0`, `D=1+exp(−Nh)cos(Nx)cosh(Nt)` stays positive
through `0≤t≤h`; its initial perturbation tends to zero in every
fixed derivative norm with zero initial rate, yet reaches amplitude
at least `1/2` at `h`. Even the divergence witness is periodic.
Thus there is no stable smooth Cauchy update from these tests. On
the **entire time line** with periodic space and `Z=0`, positivity
and constant mean bound each mode by `M`, killing both exponentials;
only constant `D≥sup S` survives. On a future half-line the decaying
branch can remain. Neither statement decides global nonlinear
evolution or licenses using future samples to advance the medium.
