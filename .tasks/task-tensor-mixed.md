---
id: task-tensor-mixed
level: low
status: pending
blocked_by: ["task-tensor-step"]
---

# Can compatibility distinguish the two candidate updates?

[PP 371–380](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) uses second derivatives of the complete lower tensor. [PP 516–518](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L518) distinguishes compatible intact strain from yield. Given past tensor slices and common boundary samples, derive the full mixed and spatial contributions to the weak double dual. Compare the [two algebraic futures](../proto/amtflow/report/cm-front3/STEP.md) against that additional test, including temporal-index residuals. Check the admissibility of the perturbations, not just matrix rank. Verify against independent polynomial and sign controls. Do not assume separate transverse conservation for a mixed disturbance or prescribe the missing motion. Record which applicable equations select the future or leave it unresolved.
