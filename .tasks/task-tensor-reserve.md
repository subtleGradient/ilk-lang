---
id: task-tensor-reserve
level: low
status: in-progress
blocked_by: ["task-tensor-wave-load", "task-tensor-random"]
---

# What pressure cost is unavoidable without a known frame?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

[PP §§2–3](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L209) charges squared slip in the comoving chart. The [signed contraction](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701) and [Pfaffian distinction](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2298) concern the ordered skew entries. Derive a necessary frame-independent bound, if possible, from these quantities alone. Distinguish a limiting infimum from a timelike frame that realizes it. Test boosts, parallel, orthogonal, null and zero cases before applying to the [random recordings](../proto/amtflow/report/cm-front3/RANDOM.md). Compare to known-frame calculations only as independent controls. Do not set q, infer the missing frame, fit a rotation cost or feed a bound into the step.

- `reserve-theory` → `TENSOR-RESERVE.md` in [sources](../proto/amtflow/sources/): establish necessity, sharpness and attainment by case or document the obstruction.
- `cm-reserve` (cake) → `amt_reserve.py` and implementation tests in [shatter](../proto/amtflow/shatter/): check the six-entry bound under boosts and near degeneracy; expose unresolved arithmetic.
- `cm-oracle` (tosh) → `amt_reserve_oracle.py` in [shatter](../proto/amtflow/shatter/): construct independent exact cases and compare the implementation against them, including null versus zero.
- `cm-reserve-history` (tosh) → `amt_reserve_history.py` in [shatter](../proto/amtflow/shatter/) and `RESERVE.md` in [reports](../proto/amtflow/report/cm-front3/). **Hold archive evaluation until implementation and oracle tests pass.** Record test receipts, input identity, coverage and bound statistics by preparation; preserve failures. A lower bound is not a recovered load.
