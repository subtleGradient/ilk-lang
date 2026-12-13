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

## First comparison and correction

Frozen in `bcc6b7f`. First run on cake, reader blob
`d89f924341792f9242b38439861923b79242d7e6`, checker
`bdbe2a6c6ef63ecdcd59dbd8e393c7fd300281b2`: four of five groups
passed. The stated time coefficient passed, but the checker also
predicted zero for every spatial coefficient on slip. It stopped on
the x component `−1/32` versus zero before the tiny-offset assertion.

Recompute with `a=A₀₁`, `g=∂₁a`, `Δ=−2a²`. In the differentiated row
`U^10=a` **and** `U^11=1`. Thus the [extension](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235-L246)
gives `∂₁(Δ U^1ν)=(−6a²g,−4ag,0,0)`, not just the time term.
For retest require `s(−3/512,−1/32,0,0)` for both `g=s/16`, `s=±1`,
at `a=1/8`. With reversed **offset** `a=−1/8` instead, only the x
coefficient reverses. Keep the full tensor in this product.

## Stencil sensitivity: predictions before running

For a fixed central tensor, Levi-Civita and each invertible affine
system are linear in the lower tensor derivatives. So are the stress
and cyclic rows, even on the nonlinear stress branch (its amplitude
factor is fixed at the center). For each axis independently take the
forward or backward first difference. Their mean is the centered slope.
Let `R_i` be the output when only axis `i` carries **half the difference**
of the forward and backward slopes. Each component over the 16 stencils
then has range `center ± Σ_i |R_i|`. Different extrema need not occur on
the same stencil. This tests sampling sensitivity, not truncation error.

- With `S=η`, `A₀₁=±1/64` alternating by x index, centered linear
  divergence is zero, but the partial time component has radius `1/8`
  at unit stride. At stride two the radius is zero: even this test
  cannot see samples skipped by the stride.
- All radii vanish on the affine rotation and null records.
- Independently enumerate all 16 stencils using a mixed nonuniform
  recording (nonzero symmetric mixed entries; all six skew entries).
  Compare lower/upper endpoints on every output component of linear
  and nonlinear coefficients and both cyclic tests. Require worst
  absolute discrepancy below `2e−14`. Freeze signs without rounding
  small residuals to zero.

## Reading a recording

On the compute host with NumPy, from the repository root:

```sh
python3 -B proto/amtflow/shatter/amt_cold_residual.py PATH T X Y Z --stride 1
```

The [reader](../../shatter/amt_cold_residual.py) uses zero-based indices
in the [full format](TENSOR.md#recording-contract). It keeps the
symmetric deviation and the skew planes separate through differencing
and [connection recovery](../../shatter/amt_affine.py). A flat symmetric
sample needs no frame. Singular solves stop the comparison. A completed
floating-point solve does not certify conditioning or continuum accuracy.

- `E` is the trace of the raised symmetric deviation plus the sum of the
  six skew squares in this chart. `I2_minus_4` instead uses the signed
  contraction. `dI2` is its lower gradient by the chain rule at the
  center, not a difference of two nearly equal invariant readings.
- `Z` gives four independent ordered lower cyclic sums; `AZ_lower`
  contracts both orders of the skew pairs, with no half factor.
- `balances` lists the partial and Levi-Civita (`LC`) results, then
  `lift-completion` for the four conditional affine choices. The `linear`
  vector is the partial linear vector plus `trace`, `output_sym` and
  `output_skew` in that row. `hyper_coefficient` is the complete coefficient
  of `h`, including the connection acting on the raised baseline in
  `∇(Δ U↑↑)`. See the [source and residual calculation](../../sources/TENSOR-COLD-HYPER.md#what-must-a-measured-imbalance-explain).
- `stencil_radius` mirrors the derivative outputs only. It compares
  slopes at fixed central entries. Combining extrema from separate
  rows gives at most a bound on a sum; their signs are correlated.
  Do not infer an applied force from one stencil or divide by zero `E`.

## Receipt · December 13

The corrected five groups passed on cake (revised prediction blob
`c8b47077ea7cfbfcff5d3ace3f831fc5a08b5a44`, checker
`edb0ec79e3b870d276987d18871535c6f23bf403`, unchanged reader).
The [expanded checker](../../shatter/amt_cold_residual_check.py) passed
**seven groups** on cake. Rotation matched the [independent predictions](COLD-RESIDUAL-CONTROLS.md#center-predictions)
`434abe1`, including the separate products:

| Rotation, time row | Partial | LC | η half | S half | η metric | S metric |
|---|---:|---:|---:|---:|---:|---:|
| Linear divergence / Pc | 0 | 0 | −0.0078125 | −0.010416666666666666 | −0.004109700520833334 | −0.0067138671875 |

The rotation cyclic contraction was `(-1/64,0,0,0)`; the null jet
gave zero on every balance. The spatial error ratio was `4.0052173913`.
Alternation gave zero centered but radius `1/8` at stride one, zero
radius at stride two. For the mixed record (NumPy seed 421), comparing
the endpoints of 132 components against 16 direct one-sided evaluations
gave worst absolute discrepancy `8.660e−15` or less. These are arithmetic
and sampling controls, not evidence for a front.

The existing [four affine tests](../../shatter/amt_affine_check.py) passed
on tosh, including the drift contrast (worst `1.358e−16` or less).
Preprint blob `03763aebdefad695680bbf4619936bdbfe4d0572`, expanded
prediction prefix `a991d5fd921c22687976f3ccf5b65cdf0c66a236`, reader
`84414df519a2055eb0b75ae804f8e8efa5c2839c`, checker
`d25cb2fc3258eb0171c113847371b68ac8c6497b`, affine
`a9d5e55a8e3da88ba91f9ed2f243d3b4e3881cd1`. Isolated lanes removed.

```sh
tools/ilk-remote --lane cm-cold-residual --no-merge --rm cake -- \
  nice -n 10 bash -ec 'ulimit -S -t 30
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
exec ilk-python -B proto/amtflow/shatter/amt_cold_residual_check.py -v'
tools/ilk-remote --lane cm-cold-affine --no-merge --rm tosh -- \
  nice -n 10 timeout 45s prlimit --as=536870912 --cpu=30 \
  env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/amt_affine_check.py -v
```
