# nuc-4-0 — "beryllium-4": four protons, no neutrons (the tetraproton)

Draw 3 of [seed 20261209](../samples/draws-20261209.csv) · stratum **`expensive`** · subclass `dripline` · p(draw) ≈ 4.0e-4
Value kinds ([provenance](../notes/provenance.md)): 🍌 measured · 🥝 systematics · 🍋 semi-empirical · 🍊 theory-calc quoted by a data source · 🍎 conventional model (named) · 🍏 Binyamin-derived · 🍍 fitted.

**Verdict: not a nucleus. No bound or narrow low-lying state of four protons is known or expected. One 2026 emulsion-type experiment claims four-proton "resonance" peaks at very high excitation, around 140 MeV above threshold. That claim is unconfirmed.**

## Is it real?

- **Tables:** no evaluated table lists A = 4 beryllium. The lightest Be in NUBASE2020 is ⁵Be, which is "p-unst", with a mass purely from 🥝 systematics (37140#(2000#) keV), no discovery year and no FRIB abstract. ⁶Be is the lightest *observed* Be: two-proton unbound, 🍌 width 91.6(5.6) keV per Wikipedia's table, which cites NUBASE2020 and FRIB.
- **Analogues:** even two protons don't bind (no diproton bound state). Four neutrons show at most a correlated, unbound "tetraneutron" signal ([Duer et al., Nature 606, 678 (2022)](https://doi.org/10.1038/s41586-022-04827-6), "Observation of a correlated free four-neutron system"). Four protons add Coulomb repulsion on top of that.
- **The claim:** Olimov et al. report peak structures at M(pppp) = 3890 and 3920 MeV, each with "statistical significance greater than 4σ" and widths (1.3 ± 0.6) and (1.2 ± 0.6) MeV. They looked in ¹²C¹²C collisions at 3.37 GeV/nucleon, in events with five or more protons ([Int. J. Mod. Phys. E 35, 2550054 (2026)](https://doi.org/10.1142/S0218301325500545)). Four proton masses total 4 × 938.272 = 3753.1 MeV (our arithmetic from the PDG proton mass), so these peaks would sit about 137 and 167 MeV above the four-proton threshold. That is far above any nuclear binding scale and nothing like a nucleus. → [weird.md](../samples/weird.md)

## Theoretically possible?

No bound state. Without neutrons the Pauli principle allows only two protons in the lowest s-state, and the pp interaction does not bind even two (general knowledge; see [drip lines](../notes/drip-lines.md)). The four-proton unbound system *is* reached as a decay channel: ¹⁸Mg decays to ¹⁴O + 4p by two sequential 2p emissions, with decay energy 🍌 4.865(34) MeV ([Jin et al., PRL 127, 262502 (2021)](https://doi.org/10.1103/PhysRevLett.127.262502)).

## Look away and look back

- **10⁻²² s:** four free protons flying apart. The timescale is our order-of-magnitude for an unbound system with no barrier.
- **1 ns onward:** four protons (hydrogen nuclei). They pick up electrons in matter.

## How to make one

You can't, as a nucleus. Four-proton final states are made in multi-proton decays (¹⁸Mg) or in high-energy collisions (Olimov 2026).

## Measured properties

| Property | Value | Who / when |
|---|---|---|
| bound state | none | — |
| claimed pppp resonance masses | 🍌 3890 and 3920 MeV, Γ ≈ 1.3(6) and 1.2(6) MeV | Olimov et al. 2026, unconfirmed |

## Why conventional theory finds this hard / expensive

Subclass `dripline`. Unbound few-body systems need continuum (scattering) methods, such as Faddeev–Yakubovsky equations or complex scaling, rather than bound-state techniques. Even the tetraneutron signal is debated between theorists: some predict a resonance, others only a final-state correlation (Duer 2022 discusses the tension). A narrow pppp state 137 MeV above threshold has no conventional nuclear explanation that I found.

## Theory (Binyamin's asymmetric metric/continuum mechanics)

What the property machines in [`../../theory/`](../../theory/) give for this card today (upstream rev `d2bda8d`). 🍏 = derived without this card's measured value; 🍍 = fitted. The "±" on block-bond values is the machine's per-A-band q68 error, earned over *all* measured nuclides including this one (flag `unc_calibrated_on_card`), so a z-score here is not an independent test.

No machine output for `nuc-4-0` (block-bond covers AME2020 nuclides plus the WS4/FRDM 'beyond' set; this card is outside it).

Not yet derived: everything else on this card (half-life, decay modes, spin, moments, levels). Gap-fill assumptions are listed in [assumptions.md](../../theory/assumptions.md).

## Sources

NUBASE2020; M. Duer et al., Nature 606, 678 (2022); Y. Jin et al., PRL 127, 262502 (2021); K. Olimov et al., IJMPE 35, 2550054 (2026); Wikipedia "Isotopes of beryllium" (consulted 2026-12-07).
