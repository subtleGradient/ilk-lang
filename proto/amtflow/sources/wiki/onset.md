# How does compression turn into circulation?

[Wiki](README.md) · [Lecture 1 guide](CM.md#lecture-1)

Binyamin starts with **axial compression and lateral expansion**. The strain matrix is diagonal in those axes. Resolving the same loading on a plane inclined at 45° exposes the maximum sliding shear. Rotating the coordinate axes has not yet described material rolling.

In the next step **two offset fronts** slide past each other in opposite directions. The couple turns the material between them. Binyamin writes down vorticity transport here, before introducing the pressure threshold.

1. [CM 169–181: resolve the slip plane](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L181). Read for the initial strain, signs and orientation.
2. [CM 182–188: follow the moving layers](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L188). Look for the offset, velocity gradient and closed path. This is the passage to cite for roll-up.
3. [CM 190–207: ask when a cavity opens](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L190-L207). Both longitudinal flow and rotational shear consume static pressure. The pure shear example uses the full shear allowance.

**Check your starting state.** [Master §199](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=244) supplies a gamma wave and a nuclear gradient. [Lecture 2](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L217-L235) supplies an existing void. Which ingredients does your question already assume?

**What shortened?** [PP's packing](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L713-L718) is isotropic in the rest frame. [CM's velocity-gradient split](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L404-L408) gives a rate in a spin argument. Compare both with the [signed displacement strain](../../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4120-L4129). Our [observer check](../TENSOR-AXIAL-READING.md) explains why an absolute shear match cannot recover the initial shortening.

A launch can contain the sliding couple without containing a closed vortex. [G5 prescribes the opposing streams](../../shatter/ensemble2d.py#L63-L66). Check [launch provenance](../FRONT-LAUNCHES.md) and [trace both curl derivatives and the density–pressure cross product](../FRONT-SLIP.md) before attributing rotation to overlap.

**Does a transverse momentum change prove first slip?** Even [shear-free translation carries symmetric momentum](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L449). Our [first-slip test](../TENSOR-FIRST-SLIP.md) checks the temporal conservation equation alongside [spatial momentum balance](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L452-L478) on an initially skew-free patch. A residual can rule out a proposed symmetric continuation without establishing how the [offset streams](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L188) arise.

**Can the density term be dropped during a transient?** [PP §5.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L466-L478) groups the product-rule terms and assumes envelope continuity. Lean v6.1 [`eulerian_momentum_pde_eq46`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1592-L1606) takes continuity and conservation separately. Compare the [three rates](../TENSOR-CONTINUITY.md) and [connection correction](../TENSOR-COVARIANT-JET.md) before transferring the simplification to a compressing patch. Our [independent rate check](../../report/cm-front3/RATE-JET.md) differentiates the [projector](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L177) before imposing the shear-free speed relation. Substituting first would assume the very derivative under test.

**Does spatial compatibility admit the launch?** [PP’s linear double dual](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L371-L380) includes a purely spatial constraint in its time-time slot. Our [local profile](../TENSOR-JET-ADMISSION.md) passes even the full linear test when held static, but then fails [stress conservation](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435). Keep both checks.

**Can a pulse leave the drive?** [PP §5](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L425) specifies total balance. Before attributing sliding to the pulse, distinguish [full reserve, full rest and a flat initial slice](tensor.md#what-counts-as-rest-at-the-edge-of-a-pulse). Check whether an unforced spacetime path connects the candidate pulse to a region that was exactly at rest.

Next: [which speed?](observer.md) · [rotation after roll-up](rotation.md) · [what holds the wall open?](wall.md) · [collider cascades](accelerator.md)
