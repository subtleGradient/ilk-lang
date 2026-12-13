---
id: task-tensor-symbol
level: low
status: done
blocked_by: ["task-tensor-edge", "task-tensor-step"]
---

# Which tensor modes survive the weak operators?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

[Weak Inc](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) differentiates the full ordered lower perturbation before coarse-graining. [Stress conservation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435) reduces to partial divergence only under the flat weak assumptions. Test [separate skew propagation](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1873) only within its own regime. A grid derivative can vanish on a nonconstant sample.

- `symbol-theory` → `TENSOR-SYMBOL.md` in [sources](../proto/amtflow/sources/): derive the symbols from tensor plane modes; specify index placement, domains, ranks and kernels, distinguishing null covectors from zero.
- `cm-symbol` (cake) → `SYMBOL.md` in [cm-front3](../proto/amtflow/report/cm-front3/) and checks in [shatter](../proto/amtflow/shatter/): independently contract indexed fixtures, compare ranks and residuals on representative covectors and track discretization zeros separately. Record mismatches; do not turn a rank count into an evolution law.

## Reviewed evidence

[Conditional kernels](../proto/amtflow/sources/TENSOR-SYMBOL.md) `cdbaba2` · [loaded-rest ranks and cancellation modes](../proto/amtflow/report/cm-front3/SYMBOL.md) `6d41134`.

## Endpoint verification

On cake, [the signed oblique and flat checks](../proto/amtflow/report/cm-front3/SYMBOL.md#signed-oblique-and-fixed-ambient-follow-up) `69a4cdd` matched all 12 additional ranks and repeated the 120 loaded checks. Reversing just the spatial skew sign failed; swapping the static mixed pair gave `D⁰=−98`. The fixed-ambient flat tangent loses the scalar and three frame columns. Its two propagating polarizations survive, but the loaded time-varying mean does not. A centered Nyquist zero is a sampling artifact. This closes the operator comparison only.
