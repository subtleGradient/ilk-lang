# What does “strain volume” measure?

[Wiki](README.md) · [Cross-edition reading](../BRIDGES.md)

**Start with geometry, one section before the energy formula.** In [Master §48, equations 135–137](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=94), Binyamin measures how much farther a radial interval stretches than its reference length. For this spherical example he integrates the excess stretch, identified with local redshift `z(r)`, over shells: `V_τ = ∫₀^∞ 4πr² z(r) dr`. The added-mass rule comes afterwards.

| Symbol in this passage | What to follow |
|---|---|
| `V_{r_c}` | The hollow coordinate sphere in [CM 334–341](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L334-L341). |
| `V_τ` | Exterior displaced strain in [CM 342–353](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L342-L353). Check the inverse-cube relation before substituting a sphere’s volume. |
| `V_added` | The inertial share of displacement. [CM 299–332](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L299-L332) writes the spherical rest energy as both `P_c V_τ` and `ρ_τ c² V_added`. |
| `V_wave` | The volume carried by the incident transverse wave. [Master §49](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=95) equates it to the dragged envelope on conversion. |

If the question concerns **a moving body slowing down**, compare [Master §219](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=263) with [condensed §27](../../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3060-L3116). First name the invariant volume and the two contributions exchanging strain. The spherical integral alone does not describe that exchange.

**Before applying a pressure gradient:** [May p. 56](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=56) calls `V_τ` a coordinate volume, but [pp. 57–58](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=57) distinguish bounding `V_R` from displacement. In [§55, pp. 101–102](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=101) pressure acts on the full displacement while the spherical inertial share is half. Follow the two roles rather than the word “volume.”

**Before counting pair energy:** [§49, p. 96](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=96) splits `V_τ = 2V_wave` into equal inertial and static shares. [May p. 105](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=105) explicitly writes `m = ρ_τ V_added = ½ρ_τ V_τ`. [§194](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=239) uses the half factor for the electron.

[§199, p. 245](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=245) writes `m = ρ_τ V_τ` in the pair argument. The [edition history](../TRANSLATE-PAIR-VOLUME.md) supports reading each product’s volume as its entrained share, but §199 does not explicitly say so. The two terms count two products, not the two shares of one displacement. Keep the printed energy threshold and the pressure condition separate. [Box and proof comparison](../PAIR-049-090.md#displacement-loading-and-yield) · [Accelerator](accelerator.md)

Next: [which volume feels a force?](attraction.md) · [radius selection](wall.md) · [which proton radius?](nuclear.md)
