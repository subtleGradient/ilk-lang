# What does the tensor tell us?

[Wiki](README.md) · [Preprint ↔ Lean by section](PP.md)

**Start with the load, then the entries, then the law.** Binyamin first describes motion, accounts for pressure and assembles the tensor in a comoving frame. The later divergence condition concerns a field across spacetime. A component identity and an evolution statement answer different questions.

1. [PP 100–157](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L157): identify longitudinal motion, transverse slip and circulation. `α` is the modulus ratio; `α_g` describes the ambient reserve and `α_s` what remains after the local loads. In v6.1 [`nested_ledger_compliance`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L534-L542) check which ambient identities are supplied.
2. [PP 158–224](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L158-L224): read the comoving matrix and its symmetric and skew parts. For the wedge and projector, inspect v6.1 [`omega_clebsch_2form` and `h_projector`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L639-L662). Keep the pair of underlying potentials distinct from their antisymmetric derivative products.
3. [PP 421–515](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L515): identify the divergence and which index is differentiated. In v6.1 [`DynamicClebschFields`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194-L1207) carries conservation as a field. [`covariant_conservation`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1328-L1347) uses that witness; its component statements refer to the same state.
4. For a connection, compare [PP §12](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1770-L1837) with v6.1 [`flat_connection_divergence_limit`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4522-L4533). The reduction assumes vanishing connection components at the point.

Next: [rotation](rotation.md) · [buoyancy](attraction.md) · [which clock?](observer.md) · [Lean reading checklist](lean.md)
