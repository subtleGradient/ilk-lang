# What would the recorded stress require at this sample?

[PP §4](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L246)
subtracts the flat baseline for linear stress, then uses the full
[Lorentzian contraction](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669-L673)
in the near-boundary correction. [§5](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425)
conserves the **total** raised stress. Decaying torsion still leaves
Levi-Civita; the partial reduction needs a further flat approximation.
In [§12](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1798)
the covariant gradient of skew strain produces torsion. Only a special
contortion is half that torsion. The
[weak cyclic condition](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1848-L1859)
is a distinct test, not a formula for the full gradient.

## Frozen checks

Use full AMTGRID1 tensors, indices `(ct,x,y,z)`, center and eight
neighbors. Read signed first derivatives in `m⁻¹`. Compare the four
rows of normalized divergence to independent manufactured predictions,
not observations. Keep partial, Levi-Civita and the four [affine
choices](../../sources/TENSOR-AFFINE-DOMAIN.md) separate. For each
report the linear part and the coefficient of constant `h=2C₁/Pc`
separately; no value or branch activation assumed.

Use `(5,6,7,8)` at `(2,3,2,4)`, `Δct=1/8`, `Δx=1/4`, offsets from
that node. Require maximum absolute error below `2e−14` per component:

1. `U=η`: all zeros, including the contracted cyclic defect. No axis
   required. For `S=η`, `A=f(t+x)(dt+dx)∧dy`, `f(s)=1/8+s/16`,
   all divergences and cyclic terms still vanish by the
   [null-plane calculation](../../sources/TENSOR-COLD-SLICE-CHECK.md#attempt-to-break-continuation).
2. Constant rest symmetry `q=3/4`, only `A₁₂=f(t)`. Expect partial and
   Levi-Civita linear zero, `Z₀₁₂=1/16`, `A^al Z_a0l=−1/64`, invariant
   derivative `∂₀ I₂=1/32`. The partial nonlinear coefficient is
   `−3/128` in the time row. Check full linear values against a separate
   derivation for both lifts and completions.
3. For `S=η`, `A₀₁=1/8+x/16`, expect `∂_a A^a0=1/16`,
   `I₂−4=−1/32`, partial nonlinear time coefficient `−3/512`.
   With the same slope and offset `2⁻³⁰` instead of `1/8`, check
   `I₂−4=−2⁻⁵⁹` **exactly**, avoiding subtraction from four.
4. On a rest profile `q=3/4+t/16` with zero skew, partial linear time
   divergence is `−1/16`; all affine branches reduce to Levi-Civita.
   Check a spatially varying rest profile with `q=3/4+x/16` at strides
   one and two against the exact centered quotient of `1/q`. Require
   error from its limiting derivative to fall by a factor between 3.9
   and 4.1 on halving the stride.

Reject clipped stencils, invalid strides, invalid data on a neighbor
and skew-only recordings. The checks cover a local stencil, not the
whole recording or a physical launch.
