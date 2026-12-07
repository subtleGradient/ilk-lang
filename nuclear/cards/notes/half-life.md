# Half-life and stability class

The **half-life** T½ is the time after which half of a large sample of a state has decayed. The mean life is τ = T½ / ln 2, and the total decay width is Γ = ħ/τ. NUBASE2020 (eq. 2) gives the practical form T½ [s] ≃ 4.562×10⁻²² / Γ [MeV]. For some very short-lived light nuclei beyond the drip lines only Γ is measured, and the half-life is deduced from it this way.

Measurement method depends on the time scale:

- long-lived activities: counting decays over time, or the specific activity per atom for very long lives;
- ns to ps: delayed-coincidence and fast-timing electronics;
- shorter excited-state lifetimes: Doppler-shift methods;
- the shortest: widths from resonance line shapes.

The table does not record which method applied to each value.

**On the cards** (`half_life`, unit s):

- Values are converted to seconds from NUBASE units (ys … Yy) using NUBASE2020's convention **1 y = 365.2422 d = 31 556 926 s**. The original text is kept in `raw` and the original unit in `raw_unit`.
- Uncertainties are 1σ as printed. NUBASE symmetrises asymmetric uncertainties in its own averaging, so most are already symmetric.
- `<`, `>` and `~` become the flags `upper_limit`, `lower_limit` and `approx`.
- A limit printed in NUBASE's uncertainty field becomes `half_life_limit`. For nuclides observed by time of flight, NUBASE puts a lower limit there and a TNN estimate (`#`) as the value. For nuclides that were searched for but not observed, it puts an upper limit there.
- `stable` means NUBASE prints `stbl`: **stable, or no finite half-life established**. It is not a measured infinite lifetime. When NUBASE gives a lower bound (e.g. ²⁰⁸Pb `>2.6 Zy`), it is in `half_life_bound_stable`.
- `particle_unstable` means NUBASE prints `p-unst` and gives no half-life value.

**`stability_class`** is a coarse bin for colouring maps:

- `stable`
- `t_ge_1y`, `t_1s_1y`, `t_1ms_1s`, `t_lt_1ms`
- `particle_unstable`
- `limit_only`: only a bound is known
- `estimated`: only a `#` value is known
- `no_value`

Source: F.G. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties*, Chin. Phys. C 45, 030001 (2021), section 2.3 and Explanation of Table I.
