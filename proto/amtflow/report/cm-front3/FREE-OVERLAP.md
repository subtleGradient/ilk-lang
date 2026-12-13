# Free tensor overlap: first failed slip bound

In [PP §6.5][wave], Binyamin linearizes the symmetric argument and in
source-free vacuum uses `□T=0` to obtain `□U=0`. Linearity gives both
sectors the same speed. In [defect-free weak load][closure], differentiating
raised skew divergence and substituting lower cyclic closure gives a wave
for solenoidal slip. Reading that backwards could miss a sign reversal:
[raising flips only mixed entries][raise]. We check both first-order
conditions and [total first-index divergence][balance] independently.
[PP §§2–3][load] charge squared slip against the same reserve that fixes
the reciprocal comoving diagonals. Common wave speed alone does not
establish that accounting. See the [tensor reading guide, archived](../../../../TOMBSTONES.md#cell-7-our-writing-off-the-path).

**Synthetic question.** Given only two lower tensor slices, derive future
entries and read their constraints. The shifted profiles and predicted
failure are comparisons only. No observation enters; no physical comparison
or vacuum admission is attempted.

## Frozen test

[635635b, archived](../../../../TOMBSTONES.md#cell-7-our-writing-off-the-path)
specifies 16 periodic sites, unit `Δx=Δs` (`s=ct`), inward peaks at
3 and 13 on slice −1, then 4 and 12 on slice 0. Choose dyadic
`q=1/2, α=1/4, a=1/16`, so `2a²=α³(1−q)`. Each slice expands to
`S=diag(−q,1/q,1/q,1/q)` plus lower skew pairs `(A₀₂,A₁₂)/a`
of `(1,−1)` on the right-going peak and `(1,1)` on the left-going peak.
The [checker](../../shatter/amt_free_overlap_check.py) computes
`U[n+1,j]=U[n,j−1]+U[n,j+1]−U[n−1,j]` on all 16 entries. No reassembly
between steps. Require exact equality to the integer shifts, zero reciprocal
error and exact agreement with the [b93b2a6 reader](../../shatter/amt_frame_load.py)
after [zero-error encoding](../../shatter/amt_sample.py).

For each spacetime cell, difference forward in one direction and average
the two parallel edges. Thus `D_s` averages the time increments at `j,j+1`;
`D_x` averages the spatial increments on the two slices. For either unit
shift these give `D_s f=−D_x f`, `D_s g=D_x g` by cancellation. Check
all columns `ηⁿⁿ(−D_s U₀ₙ+D_x U₁ₙ)` (no sum on n), likewise for `A`,
and all four lower cyclic sums, taking y,z derivatives zero. In particular
require `−D_s A₀₂+D_x A₁₂ = D_s A₁₂−D_x A₀₂ = 0`. This checks signed
cell residuals through the incoming interval at failure without looking
ahead. Averaging can hide alternating modes, so also check each nodal entry.

From [the slip entry and pressure partition][load], the deduction is
`C=Σᵢ A₀ᵢ²/α³` in this common rest frame. Require minimum normalized
margin `(1−q−C)/(1−q)` of 1/2 through step 3, then first negative at
step 4, site 8 only, pair `(2,0)`, normalized margin −1. Stop immediately.

## Receipt · 2026-12-13

`tosh`, isolated `cm-free-overlap.7q5L1zZc`, NumPy 2.5.5, exit 0.
Reproduce from the directory containing the checker and both readers:

```sh
nice -n 15 env OPENBLAS_NUM_THREADS=1 ~/ilk-lanes/.venv-ref/bin/python -B amt_free_overlap_check.py
```

All 96 nodal tensors matched, including the reciprocal and frame checks;
both divergences and closure were exactly zero on all 80 cells.

```text
step=-1 min=0.5 negative=[]
step=0 min=0.5 negative=[]
step=1 min=0.5 negative=[]
step=2 min=0.5 negative=[]
step=3 min=0.5 negative=[]
step=4 min=-1.0 negative=[8]
STOP site=8 pair/a=[2. 0.] charge=1.0 margin=-0.5
```

At step 3 the peaks were still separate at 7 and 9. At 8 on step 4
their spatial skew canceled and mixed entries added. Slip alone cost
twice the available reserve. The discrete checks therefore do not propagate
this necessary inequality. The initial [rotational cost][load] was never
certified; this quadratic failure neither rejects a linear approximation
nor demonstrates a physical transition. No diagonal repair or step 5.

[wave]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L819-L843
[closure]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873
[raise]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701
[balance]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L996-L1001
[load]: ../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L145-L203
