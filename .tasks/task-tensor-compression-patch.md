---
id: task-tensor-compression-patch
level: low
status: done
blocked_by: ["task-tensor-transport"]
---

# Does the compression constraint depend on the chosen gradient?

[Tensor guide](../proto/amtflow/sources/wiki/tensor.md) · [Batch rules](task-shatter-accelerator.md#active-tensor-diagnostics)

The [longitudinal term](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L107) is a spatial gradient. [PP §5](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449) obtains momentum from a shear-free boost, then [§5.1](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478) assumes envelope continuity. Our question is whether these premises jointly permit compression on a smooth, unforced open patch, as distinct from one slice or an already sliding interface.

Given neighboring symmetric tensor samples on that branch, recover q and, where identifiable, the boost W. Test the potential-flow identification and `q=1−s`, `s=|W|²`, through the derivatives. Derive the time and projected momentum balances before comparing with the envelope. Keep [linear stress](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L226-L235), flat differentiation and [Levi-Civita](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1774-L1788) explicit.

- `compression-patch`: allow arbitrary symmetric spatial gradients. Determine which rates the rows constrain on a patch versus at rest. Distinguish exact chart identities from truncated weak orders.
- `cm-patch` (cake): independently assemble exact rational jets, including oblique and reflected directions and rest. Compare rank and determinants on `(∂₀s, W·∇s, div W)` under stated row conventions. Preserve failed predictions.

Close on a verified comparison and a next discriminator. These are conditional mathematical tests. No supplied motion as medium state, physical evolution or observational input.

## Reviewed outcome

[Analytic reduction](../proto/amtflow/sources/TENSOR-COMPRESSION-PATCH.md) `9644a82` and [indexed matrix check](../proto/amtflow/report/cm-front3/COMPRESSION-PATCH.md) `d55cf27` agree on the determinants. Put `q=1−s`, `r=1/q` and `N=(2+s(1−q³))/(2q²)` in the LC expression; `2r⁴−3r³+r−1=−(1−3s−sq³)/q⁴`. Both determinants begin at `−s`. Cake checked 99 basis derivatives in total with both operators. At rest the map to `(X,Y,div W)` has rank one, the formal three-row matrix rank two, and their **composition** rank zero. There is no acceleration measurement there.

Stress alone permits a compressive first derivative at one event. Adding the envelope throughout a smooth open patch forces constant velocity under the stated identification. Neither the exact chart proof nor a single jet settles [weak stress without the envelope](task-tensor-weak-patch.md).
