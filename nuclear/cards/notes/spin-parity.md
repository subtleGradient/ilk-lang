# Spin and parity (J^π)

J is the total angular momentum of the nuclear state in units of ħ, and π = ± is its parity. Spins can be measured directly, by atomic hyperfine structure (laser spectroscopy, atomic beams) and NMR-type methods. More often they are inferred from selection rules in decays and reactions and from γ-ray angular distributions.

NUBASE2020 conventions, all preserved on the cards:

- **no brackets**: the assignment rests on strong experimental arguments.
- **(…)**: weak experimental arguments. Flag `tentative`.
- **`*`**: the spin was measured directly. Flag `jp_direct`.
- **`#`**: the value comes from systematics (TNN) or theory and is printed *without* brackets. Flag `jp_systematics`. Here NUBASE differs from ENSDF, which puts such values in brackets; in ENSDF they cannot be told apart from tentative experimental values.
- `high`, `low`: high or low spin. `am`: same J^π as the α-decay parent. Flag `jp_keyword=…`.
- `T=…`: isospin of isobaric analog states, split out into the `isospin` property.
- `frg` (seen with IAS): kept as the flag `fragmented`. The NUBASE2020 Explanation of Table I we read does not define it.

The `spin_parity` value has the `*` and `#` markers removed (they are in `flags`). It keeps brackets and lists such as `(3/2-,5/2-)`. Spin-parity rows from ENSDF, written by the ENSDF worker, may differ in edition and style.

Source: F.G. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties*, Chin. Phys. C 45, 030001 (2021), section 2.4 and Explanation of Table I.
