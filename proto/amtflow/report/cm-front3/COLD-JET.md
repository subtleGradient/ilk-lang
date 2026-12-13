# What survives differentiation at unloaded rest?

Binyamin builds symmetric strain from [normalized motion and its spatial
projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177).
In the [shear-free Minkowski example](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449)
the motion itself spends the reserve: `α_g=1`, `q=α_s²=γ⁻²=1−|W|²`,
`W=v/c`. The isotropic pressure starts at quadratic order, but cancellation
between the two projector terms delays signed momentum to cubic order.
Use the [stress deviation](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L228-L235)
with both indices raised by `η=diag(−1,1,1,1)`. The inverse in the
[Levi-Civita formula](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788)
belongs to the connection. Reading it as the raised strain in stress
would reverse the quadratic diagonal deviations. See the
[tensor guide](../../sources/wiki/tensor.md).

## Frozen before calculation

Our exact local algebra control uses `x⁰=ct`, zero skew, constant `Pc`,
and `W(0)=0` in one common chart. Given synthetic **lower tensor**
directional Taylor coefficients through degree three, derive the gradient
of divergence of `T/Pc` at zero, with partial and Levi-Civita derivatives
separately. Recover each signed column from the directional quadratic
coefficient of `q` inferred from the tensor and cubic coefficient of
`S^0i`. Only the fixture maker and comparison know `W=Jx`.

Predictions (our deductions, not additional evolution laws):

* Both divergences vanish at zero. In both cases the derivative with row
  `a` and column `ν` is `+2(JᵀJ)_{aν}`, **including** the time column.
  A vanishing connection at zero need not have vanishing derivative:
  `∂a Γ^λ_00 = −(JᵀJ)_{aλ}` for all four `λ`.
* Reversing `J` preserves the quadratic data and reverses the mixed cubic
  data and all recovered columns. Zero columns give zero in both orders
  and must be identified without division. A nonzero cubic with a zero
  quadratic is inconsistent.
* Test the zero matrix, all 12 coordinate matrices and all 66 sums of
  two distinct ones, then both signs of the oblique matrix below. Require
  exact equality throughout. The predicted oblique result fixes mixed
  signs independently of the runtime Gram comparison.

```text
      [ 1 −2  3  1 ]                  [ 14 −1 −5 −2 ]
6 J = [−2  1  1  3 ]      18 ∂div =   [ −1  6 −7  2 ]
      [ 3  1 −2  1 ]                  [ −5 −7 14  4 ]
                                      [ −2  2  4 11 ]
```

## Derivation and scope

Write `r=|W|²`, `n=(−1,W)` with the time index down. Substitution into
the projector gives `S=η/q+(q⁻²−1)nnᵀ`. Thus `S₀₀=−1+r+O(r²)`,
`Sᵢⱼ=(1+r)δᵢⱼ+O(r²)`, and `S₀ᵢ=−2r Wᵢ+O(|W|⁵)`. Two time-index
raises preserve the sign of the energy deviation; one reverses the
mixed entry. To second order `T^{μν}/Pc = r δ^{μν}` with the **ordinary
identity**, not η. Since `W(0)=0`, the Hessian of `r` at zero is
`2JᵀJ` even for smooth nonlinear `W`; terms containing its second
derivatives multiply `W(0)`.

The [checker](../../shatter/amt_cold_jet_check.py) instead multiplies
the two projector terms as rational Taylor series. It polarizes the
quadratics on coordinate rays and their pair sums, then contracts the
full lower Hessian with both raising signs. For LC it differentiates both
`Γ^μ_μρ T^{ρν}` and `Γ^ν_μρ T^{μρ}` by the product rule. `S(0)=η` and
`∂S(0)=0`, so `Γ(0)=0`; `∂Γ` can be nonzero but multiplies `T(0)=0`.
This explains equality at this order without assuming a flat neighborhood.
Each resulting entry is homogeneous quadratic in the 12 entries of `J`.
The 12 basis evaluations fix the square coefficients, and subtracting
them from each pair evaluation fixes all 66 cross coefficients.

For a column `j` along one coordinate ray, let brackets denote ordinary
Taylor coefficients (derivatives divided by factorials). Here only,
`q₂=−[S₀₀]₂=−|j|²` and `mᵢ=−[S₀ᵢ]₃=−2q₂ jᵢ`. The reader takes
`j=m/(−2q₂)` for nonzero load and checks its squared norm. With `q₂=0`
the norm forces `j=0` and `m` must vanish. The quadratic alone cannot
distinguish the two signs. This extraction does not identify `−S₀₀`
with the exact moving-frame reserve beyond the required order.

**Consequence:** if this smooth, tied, skew-free field obeys zero
divergence in an open neighborhood, every diagonal `2|j|²` must vanish,
so `J=0`. Zero divergence at the single point imposes no such test.
This is a necessary local condition, not an evolution rule, a result for
independent loading or skew, or evidence from a physical run.

## Receipt

The prefix through the oblique matrix was frozen as Git blob
`7715cfb626e42cfe3a9061dd8a7e60d260be14db` before calculation.
[PP source pin](../../sources/TEX.md#pp): blob
`03763aebdefad695680bbf4619936bdbfe4d0572`. Checker blob
`2e54cf7da17f4fef1a98c2a30936180fa2762640`. Run from the repository root:

```sh
tools/ilk-remote --lane cm-cold-jet --no-merge --rm tosh -- \
  nice -n 5 prlimit --cpu=30 --as=268435456 -- \
  python3 -B proto/amtflow/shatter/amt_cold_jet_check.py
```

**Passed on tosh** (nice +10 total, 30 CPU seconds, 256 MiB address
space): 81/81 jets matched both divergence gradients and `∂a Γ^λ_00`
exactly. Both oblique signs gave the matrix above and opposite mixed
cubics. All 324 columns matched, 140 nonzero and 184 zero. The inconsistent
zero-load input was rejected. The isolated lane was removed.
