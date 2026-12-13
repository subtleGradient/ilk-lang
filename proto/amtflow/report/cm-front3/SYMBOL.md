# Which loaded rest amplitudes survive the joint symbol?

In the [normalized rest construction][chart], one scalar fixes reciprocal
diagonals. The mixed symmetric entries vanish there, but varying the frame
changes them under load. [Linear stress][stress] makes [flat total
conservation][div] a first-index divergence of the raised tensor. The
[weak-field double dual][inc] acts on the whole lower tensor before
averaging; [zero incompatibility][compatible] selects the unbroken branch.
In the [weak-load transverse argument][wave], Binyamin combines a separate
spatial-output skew divergence with lower cyclic closure to obtain a
second-order wave equation. Total conservation alone need not give that
separate divergence: the sectors can cancel. See the [tensor guide](../../sources/wiki/tensor.md).

**Our question:** intersect these linear operators on synthetic continuum
Fourier amplitudes. This is a conditional algebra check, not an assertion
that all the premises apply together at arbitrary load. No evolution,
measured fields, imposed dispersion relation or observational comparison.

## Frozen test and result

[Checker](../../shatter/amt_symbol_check.py) frozen at `896939b` before
execution; preprint blob `03763aebdefad695680bbf4619936bdbfe4d0572`.
Given a constant rest sample with `A=0`, `q=α_s²` in
`{1/3, 2/3, 99/100, 999999/1000000}`, use the [common-frame coordinates](TENSOR.md).
Differentiate the [chart][chart] at fixed background metric:

* `v=(δq,p₁,p₂,p₃,A₀₁,A₀₂,A₀₃,A₂₃,A₃₁,A₁₂)` denotes variations;
  `pᵢ=δS⁰ⁱ`. Lower `δS₀₀=−δq`, `δS₀ᵢ=−pᵢ`, `δSᵢⱼ=−δᵢⱼ δq/q²`.
  Add the ordered lower skew variation. These are tensor-coordinate
  directions, without a test of realizability by underlying potentials.
* At rest `p=(1/q−q)δu_spatial`. At **q=1** that differential loses
  three directions. Continuing the ten columns to unity would not test
  flat rest. Nor do we use the [shear-free example][div] to tie arbitrary
  loaded variations to motion. At `q=0` the reciprocal chart is undefined.
* For lower `k=(t,s)` conjugate to `(cτ,x)` where `τ` is time,
  strip common Fourier factors per block. Stack four
  `k_μ δU^μν`, four `k∧A`, and all sixteen [Inc][inc] outputs with
  derivatives replaced by `k` and the common quarter removed. Raise with
  `diag(−1,1,1,1)`. Compare adding `k_μ A^μi` and then also `k_μ A^μ0`.
  The last row is an extra control beyond the displayed [spatial equation][wave].

Exact rational elimination gave these **rank/nullity** pairs at every
listed load. All 120 comparisons passed: rank plus basis size ten,
predicted vectors independent and equal in number to computed nullity,
and both bases annihilated exactly by the original operator.

| Lower covectors | Joint | + spatial skew | + full skew |
|---|---:|---:|---:|
| `(0,0,0,0)` | 0/10 | 0/10 | 0/10 |
| `(0,1,0,0)`, `(0,2,−3,1)` | 9/1 | 9/1 | 10/0 |
| `(1,0,0,0)` | 7/3 | 10/0 | 10/0 |
| `(1,1,0,0)`, `(−3,2,−2,1)` null | 8/2 | 8/2 | 8/2 |
| `(2,1,0,0)`, `(4,2,−2,1)` timelike | 10/0 | 10/0 | 10/0 |
| `(1,2,0,0)`, `(2,2,−2,1)` spacelike | 10/0 | 10/0 | 10/0 |

## Why these spans

For `s≠0`, rotate it to `(r,0,0)`. The symmetric double dual separates
by transpose symmetry. Its `00` row is proportional to `r² δq/q²`,
so `δq=0`; the `02,03` entries then kill transverse `p` via `r²`,
and `22` kills longitudinal `p` via `tr` when `t≠0`. Cyclic closure
gives `A=k∧b`, already killed by the double dual. For mixed covectors
total divergence thus reduces to `k² b − k(k·b)=0` with Minkowski products.
Non-null gives zero skew; null leaves two transverse directions, represented
by `b=(0,B)` with `s·B=0`. This explains the load independence without
extending the chart through its singularity.

For static `s≠0`, the surviving line is `p=s, A₀ᵢ=−sᵢ, Aᵢⱼ=0` up to
scale. The temporal output of total divergence cancels, but the skew
temporal output alone does not. For purely temporal `t≠0`, spatial Inc
forces `δq=0`, closure forces `Aᵢⱼ=0`, and `pᵢ=A₀ᵢ` is arbitrary until
separate spatial skew divergence removes it. At zero all rows vanish.
These cancellation modes are not evidence for physical longitudinal slip:
the [transverse derivation][wave] also invokes solenoidal slip.

Reproduce from repository root in the prepared cake lane:

```sh
ssh lila@cake 'cd ~/ilk-lanes/cm-symbol && exec nice -n 15 python3 -' < proto/amtflow/shatter/amt_symbol_check.py
```

[chart]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L184
[stress]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L225-L235
[div]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435
[inc]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380
[compatible]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518
[wave]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1852-L1869
