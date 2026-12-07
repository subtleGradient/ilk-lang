# Isomers, levels and isobaric analog states in NUBASE2020

NUBASE2020 covers ground states and excited **isomeric states with T½ ≥ 100 ns**. It also includes some shorter-lived levels, resonances and **isobaric analog states (IAS)** of interest.

Each row has a state index *i* (the last digit of column ZZZi) and a letter:

| i | letter | state |
|---|---|---|
| 0 | | ground state |
| 1, 2 | `m`, `n` | isomers |
| 3, 4 | `p`, `q` | levels |
| 5 | `r` | resonance |
| 8, 9 | `i`, `j` | IAS |

Indices 3–6 and the letters `p q r x` **can also be isomers** when a nuclide has more than two. Cards keep *i* in the id (`-m<i>`, `-ias1`, `-ias2`) and the letter as `nubase_letter`.

`excitation_energy` (keV) is the energy above the ground state. When it comes from an "external relation" (a mass measurement or a reaction, not γ-ray spectroscopy), NUBASE adds an origin code, kept as the flag `origin=…`:

| code | origin |
|---|---|
| `MD` | mass doublet |
| `RQ` | reaction Q-value |
| `AD` | α energy difference |
| `BD` | β end-point |
| `p`, `2p` | proton decay |
| `IT` | AME combined with γ data |
| `Nm` | Nilsson-model estimate |

`EU` (existence under discussion) and `RN` (reported non-existent) go into `nubase_existence_code`. An energy marked `#` is estimated, so the card labels it conventional.

Ordering flags: `*` becomes `order_uncertain`. It means it is unclear which state is the ground state, or that ΔE_x > E_x/2. `&` becomes `order_reversed`: the order is reversed relative to ENSDF.

The same physical state can appear both as a NUBASE `-m<i>` card and as an ENSDF `-L<k>` level. The ENSDF worker links the two with `same_state_as`.

Source: F.G. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties*, Chin. Phys. C 45, 030001 (2021), abstract, sections 2.1–2.2, Explanation of Table I.
