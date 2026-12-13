---
id: task-tensor-weak-patch
level: low
status: done
blocked_by: ["task-tensor-compression-patch"]
---

# Can a compressive first derivative extend across a weak patch?

Use the [batch rules](task-shatter-accelerator.md#active-tensor-diagnostics).
[PP §5](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449) gets cubic momentum and quartic convective flux by boosting the shear-free strain. [Envelope continuity](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478) is a further premise. Given neighboring common-frame tensor samples on the smooth [gradient](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107) branch, derive the stress and derivative coefficients. Compare the envelope and [background compatibility](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518) independently. No physical input or launch.

- `bca6f1d` [stress orders](../proto/amtflow/sources/TENSOR-WEAK-PATCH.md) and `1c83208` [independent acoustic example](../proto/amtflow/sources/TENSOR-ACOUSTIC-CHECK.md): check a spatial neighborhood on both clocks; keep cubic and quartic claims distinct.
- `cm-weak-patch` (tosh): verify cubic coefficients by independent matrix expansion on oblique derivatives, including LC order and rest.
- `cm-acoustic-inc` (cake): compare the [predicted signed entries](../proto/amtflow/sources/TENSOR-ACOUSTIC-INC.md) with the [ordered double dual](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) at two events and a uniform control. Include all sixteen entries and stress. Close on comparison, recording discrepancies without retuning.

## Reviewed outcome

The [six exact jet checks](../proto/amtflow/report/cm-front3/WEAK-PATCH.md) `6bc386e` verify both clocks' coefficients, including the distinct envelope flux. On the slow clock, stress through cubic order excludes leading compression. On the acoustic clock it permits a local compressing gradient. The [quartic circulation condition](../proto/amtflow/sources/TENSOR-WEAK-PATCH.md#does-the-acoustic-example-extend-one-more-order) excludes it for a regular family without invoking the envelope.

Independently, [freeze](../proto/amtflow/report/cm-front3/ACOUSTIC-INC.md#predictions-before-execution) `80b00c9` and [comparison](../proto/amtflow/report/cm-front3/ACOUSTIC-INC.md#receipt) `aca2938` matched all 16 sets of four divergence and 16 compatibility entries. At `(0,1,0)` the cubic `4 Inc⁰⁰` is zero but `4 Inc⁰ˣ=4`. The [open-patch proof](../proto/amtflow/sources/TENSOR-ACOUSTIC-INC.md#a-slice-and-an-open-region-give-different-answers) needs compatibility at neighboring times. Keep both tests for any extension of this branch. Neither selects a physical clock.
