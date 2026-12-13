# Which contraction takes §12 curvature to §4 incompatibility?

**Binyamin’s argument.** To retain shear when mapping strain to curvature,
[PP §4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
applies two alternating symbols to the ordered lower tensor in the weak
limit. Cancellation under [unpolarized macroscopic averaging](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L382-L403)
comes later. In [§12](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
the symmetric metric supplies Levi-Civita; because skew distortion twists
the medium itself, its covariant gradient supplies torsion. He distinguishes
the axial part and makes `K=T/2` conditional on vanishing symmetric
contortion. He then [expands Riemann and partitions a scalar action](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1835).
Reading that scalar as fixing the order of two free Ricci indices would
lose precisely the distinction being tested: a symmetric trace cannot see
a transpose.

**Our result.** With the Ricci order below, the ordinary Einstein tensor
does **not** equal the printed double dual. For the full gradient and a
metric-compatible connection there is an exact linear bridge on arbitrary
smooth perturbations: **`Inc_lower = −Eᵀ/2`**. A common rescaling alone
fails. With `K=T/2` on the full gradient even the kernel can differ for
closed skew inputs. These are conditional operator identities, not a
selection of a nonlinear law.

## Set the order before comparing

Given neighboring lower tensor samples in one Cartesian spacetime chart,
take the first variation `U=η+ε(h+a)+O(ε²)`, `hᵀ=h`, `aᵀ=−a`, by
transpose. Derive all derivatives from the same samples, with commuting
partials. Compare linear coefficients on unrestricted local second
derivatives and then on closed fields; the polynomials below are controls,
not admitted medium states. Observations remain for later comparison.
See [tensor guide](wiki/tensor.md) and [ordered contraction](TENSOR-OPERATOR-BRIDGE.md).

All indices run from 0 to 3, `η=diag(−1,1,1,1)`, `x⁰=ct`. Lower **both**
outputs of [§4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L374-L377)
with η to define `L`; use the same orientation in both symbols. Follow
[§12’s Riemann order](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1821-L1825):
the derivative slot of `Γᵃᵢⱼ` is `i`. Suppress linear-order superscripts:

```text
Ric_ij = R^r_{i r j} = ∂r Γ^r_{j i} − ∂j Γ^r_{r i}
E_ij   = Ric_ij − η_ij η^mn Ric_mn / 2.
```

This tests the [Einstein trace reversal used for symmetric gravity](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L682-L693)
on the **unsymmetrized** Ricci tensor. Using `R^r_{j r i}` transposes
the output; contracting first with last instead of third negates it.
Neither operation exchanges the lower slots inside Γ. Symmetrizing Ricci
destroys any nonzero skew signal. Raising with the perturbed inverse
instead of η makes no linear difference around flat zero curvature.

## Two independent linear calculations

Put `H=trη h`, `p_i=∂^r h_ri`, `D_i=∂^r a_ri`, `□=∂^r∂r` and
`F_rij=∂r a_ij + ∂i a_jr + ∂j a_ri`. Define
`P_ij=∂^r F_rij=□a_ij−∂i D_j+∂j D_i`.
Contracting the final epsilon slots gives minus the three-index
generalized delta after lowering the second epsilon's other slots
(`det η=−1`). Expanding its six permutations gives

```text
4L(h)_ij = □h_ij + ∂i∂j H − ∂i p_j − ∂j p_i
           + η_ij (∂^r p_r − □H)
4L(a)_ij = −P_ij.
```

For skew input the two traces vanish and the two single divergences
have opposite signs. Independently, inserting [PP’s Christoffel formula](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1783-L1784)
gives `2Ric(h)_ij=∂i p_j+∂j p_i−□h_ij−∂i∂j H` with trace of Ricci
`∂^r p_r−□H`. Hence `L(h)=−E(h)/2`. The factor uses the printed `1/4`
and `h=δS`, not half-strain. Ricci alone misses the scalar term.

For skew input the [gradient torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1798)
lowers to `t_rij=∂r a_ij`: connection times skew and the change of
derivative lift are quadratic. Compare [two completions](TENSOR-AFFINE-DOMAIN.md)
and a projection control:

* **Metric compatible** (`∇S=0`). Then `K_rij=−K_jir`. Cycling
  `t_rij=K_rij−K_rji` gives
  `2K_rij=t_rij+t_jri−t_ijr=2∂i a_rj+F_rij`.
  Thus `Γ^r_{ji}=∂j a^r_i+F^r_{ji}/2` in this sector. The pure derivative
  cancels in Riemann, the alternating term has zero trace in Γ, and
  `Ric(a)=E(a)=−P/2`. Consequently `L(a)=+E(a)/2`, the opposite
  relative sign to the symmetric sector. Combining gives `−Eᵀ/2`.
  For `F=0` even the entire linear skew Riemann vanishes.
* **Half of full torsion** (`K_rij=t_rij/2`). Now `Γ^r_{ri}=D_i/2`,
  so `Ric(a)_ij=−(□a_ij+∂j D_i)/2`. Its trace vanishes by
  `∂^i D_i=0`, but its symmetric part need not. For `F=0` this becomes
  `−∂i D_j/2`. Closure alone does not kill it. Imposing both completions
  would require totally alternating `t`; generic gradients fail that
  extra hypothesis.
* **Axial projection only.** Replacing `t` by `t_[rij]=F_rij/3` with
  unit-weight antisymmetrization gives `K=F/6` and `E(a)=−P/6`.
  The closed kernel agrees but the general skew coefficient is too small
  by three after symmetric calibration. This changes the torsion input;
  it is not the full [§12 gradient](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1798).

## Hand checks at the origin

Let `x=x¹`, `z=x³`; include the indicated transpose partner, all other
entries zero. Entries below are lower `(12,21)` pairs.

| Jet | `L` | `E` metric | `E` half | `E` axial only |
|---|---|---|---|---|
| `h₁₂=h₂₁=z²/2` | `(¼,¼)` | `(−½,−½)` | `(−½,−½)` | `(−½,−½)` |
| `a₁₂=−a₂₁=z²/2` | `(−¼,¼)` | `(−½,½)` | `(−½,½)` | `(−⅙,⅙)` |
| `a₁₂=−a₂₁=x²/2` | `(0,0)` | `(0,0)` | `(−½,0)` | `(0,0)` |

In the second row `D=0` but `∂³F₃₁₂=1`; in the third `F=0` but
`D₂=x`. The latter distinguishes the two full-gradient completions even
though the connection itself vanishes at the origin. Testing only closed
waves with **all** `D_i=0` hides the difference. [PP §13.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1852-L1862)
states spatial divergence equations and cyclic closure; the closed control
tests closure alone.

## What would justify a quadratic comparison?

[PP §4](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L377)
explicitly connects the weak limit to §12. The particular completion,
free-index order and scale above are our reconstruction. The v6.1
[Christoffel comparison](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2008-L2031)
assumes two input symmetries and a derivative commutation; the
[Einstein–Cartan partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4669-L4681)
assumes three scalar formulas. Neither establishes this ordered bridge.

**Next test:** establish which nonlinear rank-two contraction is intended.
For the surviving metric candidate, fix the derivative lift and connection
in `∇A`, then expand `−Eᵀ/2` on closed first-order `a` with `δS=0`.
Keep both `∂Γ⁽²⁾` (including the implicit torsion response) and
`Γ⁽¹⁾Γ⁽¹⁾`; a pure derivative at first order does not settle their sum.
Subtract `L` of the second-order tensor coefficient. Test the remaining
symmetric part against the [required second variation](TENSOR-SECOND-VARIATION.md),
starting with its spatial trace-free part. Linear agreement cannot select
between continuations differing by quadratic terms.
