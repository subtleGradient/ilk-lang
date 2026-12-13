# Which tensor perturbations survive all three operators?

**Source premise.** In Binyamin’s [rest chart](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184)
one compliance fixes both temporal and reciprocal isotropic spatial strain.
The projector also contributes to mixed entries when viewed in one common
frame. The [linear double dual](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380)
measures incompatibility of the whole ordered strain before averaging;
[zero incompatibility](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518)
describes the compatible background, not the yielded defect. With
[linear stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L228-L244)
and the [weak flat reduction](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435),
conservation gives [total first-index divergence](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001).
In [defect-free weak vacuum](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1852-L1873)
he combines spatial skew momentum balance with lower cyclic closure:
the change of rotation feeds back into transverse slip, giving waves at `c`.

**Our control.** Given neighboring tensor samples in common Cartesian
coordinates, freeze a constant isotropic rest background and derive the
Fourier kernel of total divergence, lower skew closure and linear Inc = 0.
Imposing separate skew balance at the outset would prejudge exchange.
Using this combination at nonzero load is a conditional mathematical
extension, not a derivation of loaded dynamics. Compare only afterward
with the vacuum result or an implementation; no observations enter.
See [tensor reading guide](wiki/tensor.md) and [ordered signs](TENSOR-INDUCTION.md).

## Tangent and symbol

Write `a = α_s²`, `0 < a < 1`, `η = diag(−1,1,1,1)`, `x⁰ = ct`.
At `U = diag(−a,1/a,1/a,1/a)` differentiate
`S = η/a + (1/a − a) u⊗u` from the [projector formula](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L176).
Normalization gives `δu₀ = 0` at rest. For `H = δU`, take

```text
q = H₀₀ = −δa,    d = 1/a²,    mᵢ = (H₀ᵢ + Hᵢ₀)/2 = (a − 1/a) δuᵢ,
H₀ᵢ = mᵢ + eᵢ,    Hᵢ₀ = mᵢ − eᵢ,    Hᵢⱼ = d q δᵢⱼ + εᵢⱼₗ bₗ.
```

These ten coordinates allow the whole skew block and a scalar variation;
they are tensor amplitudes, not evidence that every perturbation has a
potential representation. At fixed ambient reserve with all velocity
loads initially zero, the [quadratic load partition](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156)
already forces `q = 0` for smooth velocity variations.

Use `exp i(k·x − w x⁰)`, `p = (−w,k)` lower, `K = |k|`. Drop `i` and
constant stress scale, lower the free divergence index with
[Minkowski signs](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701).
With `A = skew H`, the first-order rows are

```text
Dν = p^μ Hμν:     w q + k·(m − e) = 0,
                  w(m + e) + d q k − k × b = 0.
p ∧ A = 0:        k·b = 0,    w b + k × e = 0.
```

The remaining rows, with `ε⁰¹²³ = +1`, are

```text
J^μν = −4 Inc(H)^μν = ε^μαγρ ε^νβδσ ηρσ pα pβ Hγδ = 0.
```

For any nonzero covector, closure implies `A = p ∧ r` (contract with
any vector pairing to one with `p`). Each term then repeats `p` in one
epsilon, so `J(A) = 0` even on the null cone. No division by `p²`.
For the symmetric part rotate a right-handed basis so `n = k/K` is axis
3 when `K > 0`; let `L` denote that axis, `T` its orthogonal plane.
The full symmetric output in order `0,T,L` is

```text
       [ 2K² d q        −K² m_Tᵀ       2Kw d q  ]
J(S) = [ −K² m_T         F I₂          −Kw m_T  ]
       [ 2Kw d q        −Kw m_Tᵀ       2w² d q  ]
F = K² q + 2Kw m_L + (2w² − K²) d q.
```

For example `00` sums the two transverse diagonals times `K²`;
`11` gets `H₀₀ K² + (H₀₃ + H₃₀)Kw + H₃₃ w²` from contracted
index 2 and `H₂₂(w² − K²)` from indices 3 and 0. The time contraction
has negative weight. `0T` selects the opposite ordered mixed entry
with coefficient `−K²` on the symmetric block. Both contractions with
`p` vanish, fixing the longitudinal rows and columns for `K > 0`.

## Kernel and constraints (our derivation)

For `K > 0`, `J⁰⁰`, `J⁰ᵀ`, then `F` force **`q = 0`, `m_T = 0`,
`w m_L = 0`**. Divergence and closure give `e_L = m_L`, `b_L = 0`.
The remaining equations are `w e_T = k × b_T`, `w b_T = −k × e_T`.
Thus `(w² − K²)e_T = 0`, and likewise for `b_T`. Equivalently at fixed
spatial frequency the longitudinal amplitude is constant in time and
the transverse pairs oscillate. There is no extra linearly growing
longitudinal solution: the constraint on `m_L` is first order.

| Covector | All free amplitudes (unlisted entries zero) | Dimension |
|---|---|---:|
| `K > 0`, `w = ±K` | arbitrary `e_T`, `b = −k × e_T / w` | 2 per sign |
| `K > 0`, `w = 0` | `m = e = λ n` | 1 |
| `K > 0`, other `w` | none | 0 |
| `K = 0`, `w ≠ 0` | arbitrary `m`, `e = −m` | 3 |
| `K = w = 0` | all constant tangent entries | 10 |

For the purely temporal row `Jⁱʲ = 2w² d q δᵢⱼ`; closure fixes `b = 0`
and divergence fixes `q = 0`, `m + e = 0`. In time-domain language
the spatial mean of `q`, `b` and `m + e` is constant, while the mean
of `m − e` can vary arbitrarily. On a periodic domain these equations
alone therefore do not determine the full time derivative. A fixed mean
or exclusion of spatially uniform perturbations changes that question.

**Exchange.** The propagating characteristics have physical speeds `±c`
and are purely skew. The zero-speed branch has only `H₀ᵢ = 2λ nᵢ`:
the individual lower time divergences `+Kλ` and `−Kλ` cancel. The
purely temporal branch has only `Hᵢ₀ = 2mᵢ`: spatial divergences with
free index `i` cancel as `w mᵢ + w eᵢ = 0`. Thus separate conservation
does not follow globally. Neither cancellation gives a propagating
conversion mechanism or a rate law for energy transfer. If one also
requires [solenoidal slip](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L169-L176)
at constant nonzero coupling and zero background skew, `k·e = 0`
removes the static branch but leaves the spatial mean ambiguity.
Separate spatial skew divergence would remove the time-varying mean.

## Exact flat rest is a different tangent

At `a = 1`, `m = 0` for every finite smooth boost variation. Indeed the
[shear-free baseline example](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L435)
has cubic mixed momentum. Continuing the loaded **coordinate** `m` as
free through this point would require a singular inverse. With `d = 1`
and `m = 0` both cancellation branches disappear; only the transverse
null modes survive away from the origin. The origin admits six constant
skew entries plus a scalar only if independent compliance variation is
allowed; [fixed ambient and smooth initially zero loads](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L156)
give six. This counts tensor directions, not invisible parameter changes.

**Frozen algebraic test** ([results on cake](../report/cm-front3/SYMBOL.md#signed-oblique-and-fixed-ambient-follow-up)). Assemble the four divergence,
four cycle and sixteen ordered epsilon rows directly for `a = 1/2`,
`k = (2,3,6)` and `w = 7, −7, 0, 5`. Expect ranks `8,8,9,10`;
at `k = 0`, `w = 1,0` expect `7,0`. Check signed null vectors too:
use `e = (3,−2,0)` on both cones, and swap the two ordered mixed
entries of the static vector to obtain a failing divergence control.
Repeat at flat rest deleting the three boost columns and fixing `q = 0`:
expect ranks `4,4,6,6; 6,0`. These are operator checks only.
