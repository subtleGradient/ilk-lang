# Target only: total half-life of the first excited state of ⁷Li

**73(2) fs** is the adopted **half-life**, not the mean life or the M1 partial half-life. The final state is the stable 3/2⁻ ground state; the initial state is 1/2⁻. Do not use a strength inferred from this lifetime as a second target.

[ENSDF fixed-column archive, adopted cards 37–48](https://github.com/ENSDF/ENSDF-Archive-Nuclides-by-A/blob/583c426f26a62ec91b3015c792199c5d2db04a9e/Nuclides/ensdf/007/7Li.ens#L37-L48), Hu, Tilley, Kelley, Godwin et al., *Nucl. Phys. A* **708**, 3 (2002); literature cutoff 23-Aug-2001, adopted header `200302`. Excerpt:

```text
  7LI  L 477.612    31/2-              73 FS     2
```

[IAEA LiveChart levels](https://www-nds.iaea.org/relnsd/v1/data?fields=levels&nuclides=7li), extraction 2026-12-06: `idx=1, energy=477.612, unc_e=0.003, jp=1/2-, half_life=73, unc_hl=2, unit_hl=fs`. The separate EC dataset quotes 72.8(2.0) fs; do not average the two evaluations. Energy and correction provenance are in [transition inputs](transition-inputs.md).

SHA-256 of retrieved bytes: full archived `7Li.ens` `c79915c790c89fce009075cb1788b0c3f2b91807247fe5626d983e08ecb09507`; LiveChart levels CSV `f60c4e1e1dd551f2909af81c5168d82990e06ac60fc5ffd791ab5012c73e3cfe`.
