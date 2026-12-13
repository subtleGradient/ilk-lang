# Which speed, measured by whom?

[Wiki](README.md) · [Lensing guide](CLE.md)

[CM 109–165](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L109-L165) introduces a ladder. Before assigning a speed, name what travels: the phase (`c`), circulating material at the shear limit (`√α c`) or drift (`α c`). The normal motion of an oscillating wall has its own symbol in the [radiation equation](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L564-L569).

For “does light slow down?” read [CM 1142–1167](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1142-L1167) in order:

1. Local bulk and shear moduli draw on the same pressure reserve. Both local speeds acquire the factor `α_s`.
2. The material ruler expands as `1/α_s` and the clock frequency acquires `α_s²`.
3. The author uses that ruler and clock to obtain `c_obs = c`. His optical index and local material speed occur at different steps.

For a change of frame, use [PP §10](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1400-L1540). For a received astronomical signal use [CLE Appendix D](../../../../repos/asymmetric-tensor/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L520-L571). Keep source and observer labels on the clocks.

**Which longitudinal speed?** [CM 152–166](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L152-L166) uses `c² = K_bulk/ρ_τ` for the bulk speed. [Nuclear Geometry 405–410](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L405-L410) uses `c² = (K_bulk + 4μ_s/3)/ρ_τ` for the P-wave. Keep each passage’s Poisson ratio with its definition. See [intact waves](../FRONT-WAVE.md).

**Is the transport velocity the slip?** [PP §5](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L478) carries the boost velocity into the convective flux. Lean v6.1 [`convective_deriv`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1547-L1555) uses the three fields that also enter the [transverse part of `v_clebsch_field`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1251-L1256). Check [the frame and the rate separately](../TENSOR-TRANSPORT.md) before using that derivative for a moving patch with zero slip.

## Preparing a moving projectile

In [May §145, p. 181](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=181), the transverse round trip sets the translating cavity’s clock. Matching the longitudinal round trip to it preserves resonance and gives [longitudinal length `L₀/γ`, p. 182](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=182). See [§§106 and 145 together](../PAIR-091-146.md).

For pressure-dependent measurements, [condensed 1320–1331](../../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1320-L1331) uses coordinate transit `dr = α_s² c dt_bg`, proper ruler `dr/α_s` and tick `α_s dt_bg`. [CM 1149–1163](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1149-L1163) instead follows a local speed `α_s c` across an expanded ruler with clock frequency `α_s² Ω₀`. Both obtain `c_obs = c`. Keep each quotient intact; neither alone describes how to accelerate a [recovered projectile](accelerator.md).

**Which interval times impact?** The [expanded material clock](../../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2148-L2158) also appears in the condensed text. The difference is not just edition date. In modular v5.9 [`tensor_four_effects_unification`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Optics.lean#L105-L136), `h_freefall` and `h_aa_eq` separately supply equal speeds and equal admittances. Before applying the [probe interval](../../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1826-L1836) to a collision, [trace the clocks](../TRANSLATE-CLOCKS.md). The mapping for driven projectiles remains open.

Next: [which pressure reserve?](tensor.md) · [why fronts bend inward](attraction.md) · [wall motion](wall.md)
