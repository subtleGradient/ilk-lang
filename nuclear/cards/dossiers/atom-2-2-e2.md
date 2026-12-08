# atom-2-2-e2 — helium-4 atom in the metastable 1s2s ³S₁ state ("metastable helium", He*)

Drawn twice: draw 7 of [seed 20261211](../samples/draws-20261211.csv) and draw 2 of [seed 20261213](../samples/draws-20261213.csv) · stratum `existence` · category `excited_atom` · p(draw) ≈ 2.9e-3
(Id per [schema.md](../schema.md): `-e2` is NIST ASD level 2 of He I. The sampler's earlier id was `atom-2-2-e2`.)
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: exists, and it is routine. This is the lowest triplet state of helium. A single-photon decay to the singlet ground state is forbidden (both spin flip and parity), so it lives very long in vacuum, of order hours (value not verified here). It is used for laser cooling and Bose–Einstein condensation, and as a precision-spectroscopy reference.**

## Facts

- **Ground-state ionization energy** of He I: 🍌 24.587389011(25) eV ([NIST ASD](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), ref L17714).
- **Excitation energy of 2³S₁** above the ground state: not fetched in this pass, so no number is given here. It is in NIST ASD levels for He I (see [nist-asd-levels](../notes/nist-asd-levels.md)).
- **Radiative lifetime:** the dominant decay is a magnetic-dipole (M1) relativistic transition to 1¹S₀. Its lifetime has been measured and is of order 10⁴ s, but I did **not** verify a value or reference in this pass, so it is blank in the table.

## Look away and look back

- **1 ns, 1 s:** still He* in vacuum.
- **Hours (value not verified):** decays radiatively to ground-state He, emitting a photon of about 20 eV (far UV).
- **In any gas or on any surface:** it de-excites immediately by Penning ionization or surface quenching. It carries about 20 eV of internal energy, which is why He* beams are used as surface probes and detected with microchannel plates (general).

## How to make one

Electron impact or a DC/RF discharge in helium populates it efficiently. Laser cooling then uses the 2³S₁ → 2³P transition near 1083 nm (general knowledge, wavelength not re-checked).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| He I ionization energy (ground) | 🍌 24.587389011(25) eV | NIST ASD L17714 |
| 2³S₁ level energy | blank (not fetched) | — |
| 2³S₁ radiative lifetime | blank (not verified) | — |

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine covers this kind of card (exotic atoms, hypernuclei, antimatter and Rydberg atoms are not yet in the [property map](../../theory/property-map.md)'s built machines).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NIST ASD (ionization energies of He).
