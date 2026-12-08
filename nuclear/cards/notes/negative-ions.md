# Negative ions (atomic anions)

An atomic anion is a neutral atom plus one extra electron. The **electron affinity** (EA) is the energy needed to remove that extra electron. EA > 0 means a bound anion exists; EA < 0 means it does not.

## Why some atoms bind an extra electron and others don't

- **Unscreened field:** a neutral atom has no net charge, so the extra electron feels no long-range Coulomb pull. Binding comes only from short-range polarization and correlation. That is why EAs are small (0.02 to 3.6 eV) next to ionization energies (4 to 25 eV).
- **Nearly-full shells bind strongly:**
  - the halogens: F 3.40 eV, Cl 3.61 eV;
  - the coinage and platinum metals: Au 2.31 eV, Pt 2.13 eV, where relativistic 6s contraction helps.
- **Closed shells mostly don't bind:**
  - noble gases (He, Ne, Ar, Xe): no bound ground-state anion;
  - Be and Mg (s²), Zn, Cd and Hg (d¹⁰s²);
  - N (half-filled 2p³).
- **The alkaline-earth surprise:** Ca, Sr and Ba bind a *p* electron weakly (Ca 25 meV, Sr 52 meV, Ba 145 meV). Ca⁻ was reported in 1987, overturning the belief that alkaline-earth anions do not exist.
- **Metastable anions:** He⁻ has no bound ground state, but its 1s2s2p ⁴P state lives for µs to ms against autodetachment, because spin selection rules forbid fast decay.

## Card coverage

- **How the sampler draws them:** from a hand list (`ANIONS` in [sample.py](../samples/sample.py), round 6). Its weight is 0 by default so that old seeds replay. Enable it with `--anion-weight`.
- **Card id:** `ion-<Z>-<N>-qm1`; per [schema.md](../schema.md), `qm1` means net charge −1.
- **Bound anions:** weight 1.0, and EA values carry 🍌.
- **Metastable states:** weight 0.6.
- **Estimated non-existent anions:** weight 0.3, and EA values carry 🍋, since they are estimates (Bratsch & Lagowski 1986).

## Sources

- **EA table:** Wikipedia, *Electron affinity (data page)*, fetched 2026-12-06. It is a compilation, and each row cites its primary measurement; the dossiers cite those primaries.
- **Older reference compilation:** T. Andersen, H.K. Haugen & H. Hotop, J. Phys. Chem. Ref. Data 28, 1511 (1999).
- **Ca⁻ discovery:** D.J. Pegg et al., PRL 59, 2267 (1987).
- **General statements** above (why shells bind, He⁻ ⁴P metastability) are textbook knowledge, not re-fetched.
