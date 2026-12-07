# Rydberg atoms

A **Rydberg atom** has one electron in a state of high principal quantum number n. The ion core looks almost like a point charge to it, so the energy follows the hydrogen formula with a **quantum defect** δ_ℓ that is significant only for low ℓ:

E_n = −R_M / (n − δ_ℓ)², where R_M = R∞ / (1 + m_e/M) is the Rydberg constant for nuclear mass M.

Numbers on cards computed this way are labelled 🍎 (hydrogenic Rydberg model), with inputs from CODATA 2018 and AME2020.

**Scaling laws** (textbook, e.g. T.F. Gallagher, *Rydberg Atoms*, CUP 1994):

| Quantity | Scales as |
|---|---|
| binding energy | n⁻² |
| orbit size | n² a₀ |
| spacing between neighbouring n | n⁻³ |
| radiative lifetime | about n³ for low ℓ, n⁵ for circular (ℓ = n − 1) states |
| classical field-ionization threshold | F ≈ 1/(16 n⁴) atomic units |
| blackbody-induced transfer and ionization | grows in importance with n; at room temperature it limits lifetimes |

**Card examples** (our arithmetic):

| Card | Binding | Size | Nearest transitions |
|---|---|---|---|
| [H, n = 53](../dossiers/atom-1-0-ryd53.md) | 4.84 meV | 149 nm | 54→53 at 42.95 GHz |
| [Cs, n = 777](../dossiers/atom-55-78-ryd777.md) | 22.5 µeV | 32 µm | ionized by about 0.9 mV/cm |

**Where they are seen.**
- **Lab:** laser excitation from atomic beams or cold traps. Hydrogen Rydberg–Stark states with n = 25–35 have been decelerated and trapped ([Seiler et al., J. Phys. B 49, 094006 (2016)](https://arxiv.org/abs/1704.03278)). Strontium has reached n ≈ 300–500 ([PRA 88, 043430 (2013)](https://arxiv.org/abs/1309.7359)).
- **Space:** radio recombination lines. Carbon α lines at 10–33 MHz toward Cas A (LOFAR, [arXiv:1701.08802](https://arxiv.org/abs/1701.08802)) correspond to n ≈ 580–840.

Card ids: `atom-<Z>-<N>-ryd<n>` ([schema.md](../schema.md)). The value of ℓ is not part of the id; a card means "some state with this n" unless a dossier says otherwise.
