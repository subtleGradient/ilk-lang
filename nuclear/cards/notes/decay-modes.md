# Decay modes and branching ratios

NUBASE2020 lists each state's decay modes in decreasing order of intensity, in %. The card keeps the whole field verbatim as `decay_modes` and adds one row per mode as `branch[<mode>]`.

Notation (NUBASE2020, Explanation of Table I):

| symbol | meaning |
|---|---|
| `A` | α emission |
| `p`, `2p` | proton, two-proton emission |
| `n`, `2n` | neutron, two-neutron emission |
| `EC` | electron capture |
| `e+` | positron emission |
| `B+` | β⁺ (= EC + e⁺) |
| `B-` | β⁻ |
| `2B-`, `2B+` | double β |
| `B-n`, `B-2n`, `B-3n` | β⁻-delayed neutron emission |
| `B+p`, `B+2p`, `B+3p` | β⁺-delayed proton emission |
| `B-A`, `B+A` | β-delayed α |
| `B-d`, `B-t` | β⁻-delayed deuteron, triton |
| `IT` | internal transition: γ decay or conversion to a lower state |
| `SF` | spontaneous fission |
| `B+SF`, `B-SF` | β-delayed fission |
| `24Ne` etc. | heavy-cluster emission |

`IS` is not a decay mode. It is the isotopic abundance (see [natural-abundance](natural-abundance.md)).

Reading the values:

- `A ?` means the mode is energetically allowed but **not experimentally observed**. The card row has value `?` and flag `allowed_not_observed`.
- `A=?` means the mode is observed but its **intensity is not known** (flag `observed_intensity_unknown`).
- `<`, `>` and `~` mark limits or approximations (flags `upper_limit`, `lower_limit`, `approx`).
- Uncertainties are printed **ENSDF style**, in units of the last digit: `A=25.9 23` means 25.9 % ± 2.3 %. The cards convert them to absolute %. A few entries print a decimal uncertainty instead (e.g. `B+p=83.4 13.2`); the cards read those as absolute and flag them `unc_as_printed`.
- `1.8e-12` means 1.8×10⁻¹².
- Bracketed notes such as `IT=100[gs=0,m=100]` are kept in the flag `bracket=…`.

Branchings can add up to more than 100 %, because delayed-particle modes (β⁻n, β⁺p, …) are sub-branches of the β decay that precedes them.

Branchings are measured by counting decay products (particles, γ rays, daughter activities) per decay, with calibrated detector efficiencies. The table does not record the method for each entry.

Source: F.G. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties*, Chin. Phys. C 45, 030001 (2021), section 2.5 and Explanation of Table I.
