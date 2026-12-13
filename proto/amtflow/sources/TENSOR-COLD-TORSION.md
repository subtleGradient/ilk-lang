# Can torsion defeat a cold spacetime-ball estimate?

**Source reading.** Binyamin uses a [Minkowski-normalized frame and its
spatial projector](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
to turn remaining pressure into reciprocal rest diagonals. On the
[linear stress branch](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235)
the baseline is subtracted **before** taking the [full covariant divergence
of total raised stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425).
The grid is the medium, so identifying skew distortion with plastic
distortion makes its [covariant gradient the torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798).
Replacing that gradient by its fully alternating part would discard
torsion even for a closed first variation. Nor does the [connection
split](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1784)
always identify symmetric connection with Levi-Civita. See the
[tensor guide](wiki/tensor.md).

**Our result.** The raw density divergence need not be bounded by the
deficit. A corrected flux gives the ball obstruction under either of two
extra sets of hypotheses below. Given only common-chart spacetime tensor
samples and neighbors, derive the split, deficit, derivatives, connection
and flux; compare against the algebraic controls below. No new state or
evolution law. Observations are reserved for independent comparison.

## Exact terms and signs

Use `x⁰=ct`, constant `Pc`, `η=diag(−1,1,1,1)`. Extend the [action's
background raising](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673)
to stress. Write `q=α_s²`, `d=1−q`, `0<q≤1`, `ρ=√(−det S)=1/q`,
`M=(S−η)` raised twice, `Π=M+A` with both indices up. Thus in the
rest chart `M=diag(d,d/q,d/q,d/q)`. Assume bounded boosts to that chart,
so `M` is comparable to `d` times the Euclidean identity by congruence
near `q=1`. No choice of frame at `S=η` is needed to compute `M`.

Use [derivative-first slots](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1825)
and the [v6.1 divergence formula](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4520-L4533)
on **Π**. Take either [affine completion and either derivative lift](TENSOR-AFFINE-DOMAIN.md):
`Γ=C(S)+K`, `T^b_al=H^br ∇_r A_al`, `H=η⁻¹` or `S⁻¹`.
Here `C` is Levi-Civita. Let `τ_l=T^a_al`; then `K^a_al=k τ_l` with
`k=1/2` for half-torsion and `k=1` for metric compatibility, since
the latter gives `K^a_la=0`. Only `C^a_al=∂_l log ρ` is absorbed by ρ.
Total conservation gives exactly

```text
R^b := ρ⁻¹ ∂_a(ρ Π^ab)
     = −Γ^b_(al) M^al − k τ_l M^lb
       − k τ_l A^lb − ½ T^b_al A^al.
```

With bounded connection the first line of terms costs `O(d)`. The
last two are the potential escapes. Put `I=A_al A^al`, `j^b=∂_a A^ab`,
`V_l^b=η_lh A^hb`. Expanding both covariant slots gives

```text
τ_l = H^ar (∂_r A_al − Γ^p_ra A_pl − Γ^p_rl A_ap)
½ T^b_al A^al = ¼ H^br ∂_r I − H^br Γ^p_ra A_pl A^al.
```

Thus even a vanishing flat skew divergence does not generally remove the
last term in `R`. The [Lean wedge derivative](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4603-L4606)
does not implement these full covariant slots.

## First mixed order

At fixed scales take `A=εF+ε²B+…`, `d=ε²D+…`, `uⁱ=O(ε)` about
unloaded rest, with differentiated expansions. Then `M=ε²D Id+…`,
`ρ=1+ε²D+…`, `C=O(ε²)` and `T^b_al=ε∂^b F_al+…` for either lift.
Writing `j_F^b=∂_a F^ab`, `I_F=F_al F^al`, conservation reads

```text
ε:    j_F^b = 0
ε²:   ∂_a B^ab + ∂_b D = −k (j_F)_l F^lb − ¼ ∂^b I_F.
```

This recovers [the mixed-order calculation](TENSOR-MIXED-ORDER.md#connection-and-residual)
on its linear branch. **All four** first-order components follow here
from total conservation; the [weak transverse argument](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1873)
uses spatial divergence and lower cyclic closure. No separate nonlinear
skew conservation follows. The gradient on the right is Lorentz-raised:
`(+∂₀I_F,−∇I_F)/4`, whereas the deficit contributes `+∂₀D` on the left.
The [signed invariant](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
is twice rotation squared minus twice slip squared in tensor units.

* Cyclic closure alone does not make the trace product a gradient.
  For `F=df∧dz`, `f=x²y`, `j_F^z=2y` is the only nonzero component.
  Lowering the output, `(j_F)_l F^lb` gives `−2y df`, whose exterior
  derivative is nonzero off `xy=0`. This fails the first conservation row.
* Even with both first-order conditions, take `s=x⁰−x`, `r=x⁰+x`,
  `F=(f(s)ds+g(r)dr)∧dy`. The two phase covectors are null and orthogonal
  to `dy`, so `j_F=0`, and `dF=0` by construction. Yet `I_F/4=−2fg`.
  With `f=g` the smooth function `exp(−1/s)` for positive argument and
  zero otherwise, at `x=0`, `x⁰>0`, the time component on the right is
  `−4f²/(x⁰)²`: differentiate `−2fg` with respect to `x⁰` on
  the diagonal. The first transcription omitted the minus sign; the
  magnitude is not uniformly `O(f²+g²)` near zero. This tests
  first-order hypotheses, **not** solvability of the second row for a
  prescribed `D`. Fixed-scale amplitude order is not a pointwise bound.

## A corrected flux at finite amplitude

Work locally near `U=η` with `C¹` samples, bounded first derivatives and bounded Γ
(available on the [regular affine branch](TENSOR-AFFINE-DOMAIN.md#sufficient-test-and-proof)).
Assume uniformly `|A|²≤C₀ d` in component norm. This is **extra**:
the [rest load lock](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218)
charges rotation with a length ratio that [can vanish](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1271).
Then `H−η⁻¹=O(d)`, `τ_l=j_l+O(√d)`, and the exact formulas imply

```text
R^b = −k j^l V_l^b − ¼ ∂^b I + O(d).
```

For the **raw** estimate, `|∂A|≤C√d` suffices directly. Alternatively
if `|∂M|≤C√d`, the exact `R=O(√d)` and the density product rule give
`j=O(√d)`, so the raw estimate is equivalent to `|∂I|=O(d)`.

For the **corrected** estimate neither derivative bound is needed.
Since `R=O(√d)` and `∂ log ρ` is bounded,
`j^l=−∂_a M^al+O(√d)` by total conservation. Hence

```text
j^l V_l^b = −ρ⁻¹ ∂_a(ρ M^al V_l^b) + O(d).
```

There are two ways to absorb the remaining gradient. Define
`Q^ab=A^al η^br A_rl` and `Z_arl=∂_a A_rl+∂_r A_la+∂_l A_ar`.
Contracting the cyclic sum with `A^al` gives the exact identity

```text
∂_a Q^ab = −j^l V_l^b + ¼ ∂^b I + ½ η^br A^al Z_arl.
```

Choose `θ=0` or `1` and form the test flux

```text
P^ab = Π^ab + (1−θ) η^ab I/4 + θ Q^ab − (k+θ) M^al V_l^b.
ρ⁻¹ ∂_a(ρ P^ab) = (θ/2) η^br A^al Z_arl + O(d).
```

Indeed differentiating ρ on any correction costs `O(d)` and
`M ∂V=O(d)`. The final product in `P` is only `O(d^{3/2})` in value.
Either alternative gives `∂_a(ρ P^ab)=O(ρd)` and a symmetric part of
`P` uniformly comparable to `d Id`:

1. **Invariant margin (`θ=0`).** Require `|I|/4≤(1−δ)d`, `δ>0`.
   In rest coordinates the corrected diagonal before the small product
   is `(d−I/4,d/q+I/4,d/q+I/4,d/q+I/4)`. No cyclic condition needed.
2. **Cyclic control (`θ=1`).** Require `A^al Z_arl=O(d)` (in particular
   exact closure works), and rest slip `|e|²≤(1−δ)d`, `e_i=A_0i`.
   The latter follows from the [slip charge](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218)
   if applicable with fixed `0<α<1`. For a rest covector `n`,
   `n_a Q^ab n_b` is the Minkowski square of `n_a A^al`; its negative
   contribution is just `−(n_space·e)²`. Thus `M+Q≥δ d Id`, even
   for rotation large relative to slip. First-order closure alone does
   not supply the uniform finite-amplitude cyclic bound.

Bounded boosts transfer these inequalities to the common chart; shrink
the neighborhood to absorb the small product. For a Euclidean spacetime
ball of radius `r` centered at `p`, put `m(r)=∫_ball ρd`. Test the
divergence with `X_b=(x−p)_b` **Euclidean**, so `X=r n` on the sphere.
The skew part drops from both radial flux and Euclidean trace. Thus

```text
c r m′(r) ≤ ∫_sphere ρ n_a P^ab X_b
          = ∫_ball [ρ tr_E P + X_b ∂_a(ρ P^ab)] ≤ C(1+r)m(r).
```

Starting at any positive radius with `m=0`, integration forces `m=0`
out to every larger ball in the neighborhood. Continuity and the skew
bound then give `U=η`. A flat open patch cannot border nonflat samples
where these uniform hypotheses persist: center a ball inside the patch
close enough to cover the putative boundary point.

**At quadratic order alone**, both conservation rows and `dF=0` give
`∂_a(B^ab + D Id^ab + Q(F)^ab)=0` exactly by the cyclic identity.
The same ball argument with density one, `|F|²≤C₀D` and
`Σ_i F_0i²≤(1−δ)D` propagates `D=F=0` from an open patch. It does
not determine `B` there. This is a constraint on leading coefficients,
independent of the finite-amplitude cyclic assumption.

## Exact control without cyclic closure

For the projector, linear total stress and either affine completion/lift
alone, take rest `S=diag(−q,1/q,1/q,1/q)` and only `A_12=f(x⁰)` plus
its skew mate. Then `j=0` exactly. Rotations in the 12 plane and reflection
of axis 3 preserve the samples, hence the unique connection gives zero
spatial divergence. The time equation near `(d,f)=(0,0)` has the form

```text
0 = a(d,f) d′ + b(d,f) f′,
a = 1 + O(|d|+|f|),       b = −f + O(|d|+f²).
```

Indeed the affine system is linear in first derivatives with analytic
coefficients and invertible at rest. The partial time term is `d′`;
both trace and symmetric-connection products in this column carry `M`.
The remaining contraction is `f T^0_12`, with `T^0_12=−f′` at zero
strain, fixing the sign. Solve `dh/df=−b(h,f)/a(h,f)`, `h(0)=0`.
Local analytic existence gives `h=f²/2+O(f³)`. Thus `d=h(f)` satisfies
the exact subsystem for any sufficiently small smooth profile, including
`f=0` on `x⁰≤0`, `f=exp(−1/x⁰)` just to the right. Here
`R⁰=d′/q`, so `R⁰/d ∼ 2/(x⁰)²`. The invariant margin fails at leading
order (`I/4=f²/2`), and `Z_012=f′` violates cyclic control.

This counterexample concerns the stated subsystem only. It neither
realizes a Clebsch load history nor satisfies the weak cyclic equation.
It isolates why full stress conservation and even exact partial skew
divergence cannot by themselves justify the raw ball estimate.

The [slice test](TENSOR-COLD-SLICE.md) and [two-flux test](TENSOR-COLD-COMBINED.md)
remove the uniform skew-square hypothesis under different conditions.
