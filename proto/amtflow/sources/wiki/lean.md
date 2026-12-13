# Where is the formal statement?

[Wiki](README.md) · [All indexed declarations](../LEAN.md) · [Preprint ↔ v6.1](PP.md)

The [umbrella imports](../../../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8-L29) describe a modular **v5.9** library. The [v6.1 single-file draft](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L55-L92) is a separate reading. Give the file, declaration name, lines and premises, even when the two editions use the same name.

| In the modular library, start with… | When to use it |
|---|---|
| [Model](../LEAN.md#model) | Check constants and dimensions before translating a symbol. |
| [MatrixAlgebra](../LEAN.md#matrixalgebra) | Check symmetric/skew splits, raising and contraction conventions. |
| [FieldCalculus](../LEAN.md#fieldcalculus) | Find derivatives, stress and conservation assumptions. |
| [MechanicsMass](../LEAN.md#mechanicsmass) | Trace yield and mass identities to their mechanical premises. |
| [Electromagnetism](../LEAN.md#electromagnetism) | Compare impedance, axes and field coupling. |
| [Geometry](../LEAN.md#geometry) | Check observer transformations and connections. |
| [WavesForces](../LEAN.md#wavesforces) | Identify the wave balance assumed before a speed is extracted. |
| [Optics](../LEAN.md#optics) | Locate the pressure and frequency assumptions behind a refractive index. |
| [FutureTargets](../LEAN.md#futuretargets) | Check the scope of a named corollary before calling it an evolution result. |

**Worked reading.** In v6.1 [`modified_poisson_equation`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2129-L2137), `h_variation` already contains the fourth-order operator. The theorem translates that balance using a weak-field relation and linearity hypotheses. For the physical motivation read [PP 788–817](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L788-L817). For time-dependent radiation read [loss](loss.md).

See also: [conservation witness](tensor.md) · [gradient orthogonality](rotation.md) · [buoyancy premises](attraction.md). These are source pointers, not build evidence.
