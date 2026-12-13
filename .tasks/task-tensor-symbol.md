---
id: task-tensor-symbol
level: low
status: in-progress
blocked_by: ["task-tensor-edge", "task-tensor-step"]
---

# Which tensor modes survive the weak operators?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

[Weak Inc](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) differentiates the full ordered lower perturbation before coarse-graining. [Stress conservation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) reduces to partial divergence only under the flat weak assumptions. Test [separate skew propagation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) only within its own regime. A grid derivative can vanish on a nonconstant sample.

- `symbol-theory` → `TENSOR-SYMBOL.md` in [sources](../proto/amtflow/sources/): derive the symbols from tensor plane modes; specify index placement, domains, ranks and kernels, distinguishing null covectors from zero.
- `cm-symbol` (cake) → `SYMBOL.md` in [cm-front3](../proto/amtflow/report/cm-front3/) and checks in [shatter](../proto/amtflow/shatter/): independently contract indexed fixtures, compare ranks and residuals on representative covectors and track discretization zeros separately. Record mismatches; do not turn a rank count into an evolution law.

## Reviewed evidence

[Conditional kernels](../proto/amtflow/sources/TENSOR-SYMBOL.md) `cdbaba2` · [loaded-rest ranks and cancellation modes](../proto/amtflow/report/cm-front3/SYMBOL.md) `6d41134`.

## Additional assignment beyond frozen acceptance

`cm-symbol` (cake) → flat endpoint supplement in [SYMBOL](../proto/amtflow/report/cm-front3/SYMBOL.md). Recompute admissible perturbations and kernels at exact flat rest and compare with the loaded limit. Identify any rank change caused by the representation rather than the operator.
