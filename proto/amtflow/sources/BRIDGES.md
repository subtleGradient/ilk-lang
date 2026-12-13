# Read the same word in its different settings

These are source readings, not assertions of physical validity. The passages below change the starting object or the observable. Keep those changes visible when reviewing [old decisions](WORK.md).

## Accelerator decisions

| Question | What the editions establish | Still open |
|---|---|---|
| [Which Reynolds number?](TRANSLATE-REYNOLDS.md) | The May 21 pinch-off proof changes the viscosity premise; the cited result in the fracture paragraph retains 137. | How the author connects the revised proof to the older identification. |
| [Which volume per product?](TRANSLATE-PAIR-VOLUME.md) | The conversion text changes the volume returned on annihilation from trapped fluid to the entrained share. | Whether §199 uses the product labels as shorthand for that share. |
| [Which clock?](TRANSLATE-CLOCKS.md) | The midpoint tick and material frequency occur in the same edition. The modular Lean correspondence assumes free fall and equal admittances. | What maps driven encounter timing to the applied probe interval. |

## Strain volume: start one section earlier

1. [Master §12, pp. 56–57](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=56) assigns inertia to the surrounding medium. For the spherical example the added volume is half the full displaced volume.
2. **[§48, pp. 94–95, equations 135–137](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=94) gives a geometric prescription.** In the specified radial field, the author identifies stretch `ε(r) = dr_true/dr` with `1 + z(r)`. Here `z` is local gravitational redshift. He integrates the *excess over the unstrained baseline*: `V_τ = ∫₀^∞ 4πr² z(r) dr`. He equates this exterior displacement to the displacement from the void and applies the added-mass rule. The order matters: the geometry comes before the mass assignment.
3. [§49, pp. 95–96](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=95) considers a travelling transverse wave and the dragged envelope after conversion. The author equates `V_wave` with `V_added`; the spherical example then uses twice that amount for `V_τ`. [§50](M049-090.md) locates the incompressible limit at the throat and describes compressible surroundings.
4. [CM Lecture 3](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L327-L352) explicitly names the hollow coordinate sphere `V_{r_c}` and the exterior strain `V_τ` separately. The [condensed derivation](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2578-L2588) makes the same distinction. Do not carry “void volume” from the May explanation into the later coordinate sphere by name.
5. [§219](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=263) now follows a moving body, with invariant added volume and exchanging dynamic and potential contributions. Compare the starting volumes in the [condensed exchange](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3065-L3105) before interpreting the bookkeeping.

Reading question for [AT297](../AMT-STRAIN-VOLUME.md): where does the author identify the radial excess stretch with the quantity used in our arbitrary launch? Our integrated compliance deficit came from our comparison. The §48 construction belongs in the record even if a generalization to a moving nonspherical field remains to be located.

## Pressure: identify both the source and the responding body

- [Nuclear Geometry §16](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L1642-L1656) explicitly describes higher strain slowing phase propagation and bending adjacent fronts inward. Binyamin follows a transient crest in a pre-existing pocket through a barrier-crossing argument. Read this before treating inward focusing as an unexamined possibility in our earlier comparisons.
- [§19](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=62) follows a freely falling particle moving with a current. Its relative speed enters the drag argument.
- [§55](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=101) places a sealed void in a pressure gradient. The force acts on the whole displaced volume, whereas the inertia uses the added mass. [§77](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=124) discusses ordinary fluid buoyancy. [CM’s pendulum](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L504-L536) specifies a bob and its environment.
- [§211](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=256) relates the **low-speed** optical energy increment to the Bernoulli decrease in static pressure. [§225](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=270) describes cancellation of opposing flows alongside addition of scalar potentials.
- [CM Lecture 8](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1086-L1098) gives a neighboring-body interaction. Follow the [condensed material acceleration](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2675-L2692) and [tensor account](PREPRINT.md) when looking for which terms describe the pressure of the disturbance acting back on the distributed strain itself.

## Curvature and dissipation: identify what is lost and where it goes

| Source setting | What the author tracks |
|---|---|
| [Nuclear Geometry, director and rotational stress](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L471-L473) | In a steady irrotational exterior, circulation persists despite zero local curl. The author explicitly distinguishes rotational elasticity from a symmetric shear law that would drain spin. |
| [CM 236–268](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L236-L268) | Radius-dependent curvature pressure and the opposing confinement at equilibrium. |
| [CM 558–576](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L558-L576) | A wall mismatch radiates acoustically into the wake. Compressing costs work. Outward relaxation lowers the frequency and ends at a nonradiating root in this example. |
| [CM 932–967](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L932-L967) | Higher roots resist immediate collapse but are metastable. The author relates decompression to fourth-power pressure, writes a separate Fourier equation and describes neutrinos receiving released strain volume. Maxwell relaxation and the Deborah number specify the time regime. |
| [Master §22](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=63) | Rapid forcing in the distant shear-wave example; the author neglects viscous loss at high Deborah number. |
| [§155](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=192) and [§163](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=198) | Shielding by material nodes and a complex material index: distinguish intensity attenuation from real propagation delay. |
| [Optical applications](OPTICS.md) and [condensed impedance](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2202-L2318) | Check whether “impedance” denotes advection, effective mass, rotational response or a propagation loss. Preserve the photon-number premise of the lensing example. |

Tom relayed that dissipation weakens with decreasing curvature and that background impedance matters over megaparsecs. The next reading question is which source relates *that travelling disturbance* to the curvature and recipient in each example. Do not substitute our [stopped rate comparison](../AMT-BIHARMONIC-LOSS.md) for that attribution.
