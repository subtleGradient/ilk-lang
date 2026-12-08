# AMT chart: first-draft values from Binyamin's equations, per (Z, N)

```sh
python3 nuclear/anytime/amt_chart.py lookup 26 28      # instant, stdlib only (reads amt_chart.csv); fine on gold
python3 nuclear/anytime/amt_chart.py build             # the chart-wide run: NumPy + SciPy + a C compiler (cake/tosh)
python3 nuclear/anytime/amt_chart.py compare           # radii vs dev.csv folds 0..4, descriptive
```

For every nuclide in the [census](../atlas/ground-states.csv) (3,558 cells), [`amt_chart.py`](amt_chart.py) writes
the ground-state energy E (relative to free nucleons, MeV) and the rms charge radius r_E (fm). Each comes from the
cheapest tier that has a defensible path through Binyamin's published equations. Every value carries a provenance
tag, its source, and the next, more expensive tier (`next`); where we have already computed that tier, its value
is in `E_ref_MeV` / `rE_ref_fm`. Cells with no defensible path are `EMPTY`. None are extrapolated.

Outputs: [`amt_chart.csv`](amt_chart.csv) (the chart), [`amt_chart.json`](amt_chart.json) (cake receipt: timings,
cores, every ladder route and level, cross-tier checks), [`amt_chart_tosh.json`](amt_chart_tosh.json) (tosh
timings), [`amt_chart_compare.json`](amt_chart_compare.json) (radius comparison).

No measured value enters any number here. The only measurements read are radii in [`dev.csv`](dev.csv) folds 0–4,
and only by `compare`, after the fact. Fold −1 is skipped unread. The forecast targets ⁴⁴Ti, ⁴⁸Cr, ⁶⁰Zn, ⁶⁴Ge, ⁶⁸Se
and the pending ⁴²Si forecast are `WITHHELD`: no value is computed for them. Lockbox cards
([`lockbox.py`](../gap-loop/lockbox.py), card ids only) keep their model values with `custody=lockbox`. Nothing is
compared to them, and dev.csv has none of them.

## 1. What the published code can reach

Upstream at `03af72a` (sha256-checked). There is no M06 or later. M01/M02 are the nucleon and the static
scaffold (#103: "only a topological scaffold") and give no nuclear ground states.

| Module, path | Cells with a ground-state E or r_E, as published | Our use |
|---|---|---|
| M03 `main()` (A = 1–5) | ²H E_d = −2.2246 (the A = 2 **calibration input** of G_S, NG L807), r_E 2.208. ³H, ³He E (pre-LOCV, #103) and r_E 1.821 / 2.006. ⁵He only as a box gate (+0.40 MeV vs a 12-fm-box ⁴He), not a ground state | ²H E, r; ³H, ³He r |
| M04 `main()` thresholds | LOCV block energies ²H −2.144, ³H −8.287, ³He −7.419 (#103: authoritative) | ³H, ³He E |
| M04 Table 10 (Full-K GCM on hand-built cluster configurations) | ⁴He, ⁶Li, ⁷Li, ⁷Be, ⁸Be, ⁹Be, ¹⁰B, ¹²C, ¹³C, ¹⁴C, ¹⁴N: E_0 and r_E | all |
| M05 Stage 1 | ⁴He −28.243249, r_E 1.690; block EOS E_I^int(Σ) for α, 2n, 2p, d | ⁴He (= M04); the EOS feed the ladder |
| M05 Stage 2A tournament | ¹⁶O, ²⁰Ne, ²⁴Mg, ²⁸Si, ³²S, ³⁶Ar, ⁴⁰Ca, ⁵²Fe, ⁵⁶Ni: E_C3, E_LOCV4, r_E. `--gcm` (2×2 scale GCM) is the same nine | E_LOCV4 (the tournament's criterion), r_E |
| M05 Stage 2B | 3N immersion χ for t/h (printed, not a function), Pauli floor | not used |
| M05 Stage 3A | ¹⁷O, ¹⁷F, ¹⁵N, ¹⁵O, ⁴¹Ca, ⁴¹Sc, ³⁹K, ³⁹Ca: the printed gs orbital energy relative to the core. The printed r_rms is the **orbital's**, not a charge radius | E = E_LOCV4(core) + printed value |
| M05 Stage 3B | ⁵⁴Fe, ⁵⁶Fe (⁵⁶Ni − B_2p, then + B_2n), composed on **E_C3** of ⁵⁶Ni (M05:1464) | E |
| M05 Stage 4 | half-lives and one ¹⁷O resonance; heavy α chains use measured Q_α | none (no ground states) |

**UPSTREAM-EXACT** therefore covers 33 energies and 23 radii. **UPSTREAM-CONVERGED** applies his own tournament
rule (lowest E_LOCV4) after minimising the scale on converged Euler grids (N = 32, or 40 for ⁵²Fe/⁵⁶Ni), then reruns
Stage 3A/3B on those cores. The energies are read from the [audit receipt](../theory/results/m05-final-audit.md#3-variational-check)
(those grids cost 15 min). The radii are re-projected live with `rprep` + `rproj`, 0.12–0.22 s per core, and match
the receipt to ≤ 5 × 10⁻⁵ fm. This tier is the refinement (`E_ref`, `rE_ref`) of the 19 M05 cells.

Nothing upstream loops over the chart (#105 confirms it). Every other cell needs an extension.

## 2. The extension: OURS-ladder

NG Theorem L1355–1368 is the chart rule as Binyamin states it. A nucleus is a sealed 0⁺ anchor ⊕ a light block
B_I, or the anchor ⊖ a block: H = E_A0 ± E_I^int(Σ_core) ± h_rel(μ±). #105 adds "nearest 0⁺ anchor … choosing the
channel variationally", and NG L1412 spaces the stepping-stone anchors ΔA₀ ≤ 8. M05 implements this for B_n and B_p
around ¹⁶O and ⁴⁰Ca (Stage 3A), and for B_2p then B_2n around ⁵⁶Ni (3B). We call the same functions, unmodified, for
every case:

- **Anchors:** the nine M05 cores, as computed (author grid) and, for `ref`, as converged.
- **Blocks:** n, p, 2n, 2p, d and their holes. The displacement (ΔZ, ΔN) has one sign, and |ΔZ| + |ΔN| ≤ 4, which
  is half the stepping-stone spacing. (±2, ±2) is the α block, i.e. the adjacent core, and is skipped. Like
  nucleons pair first; a leftover p + n is a d block.
- **Levels:** the h_rel roots from `build_core_quasiparticle_fields` + `solve_quasiparticle_sturm_liouville`, on
  Stage 3A's grid, masses and fields, in every (l ≤ 5, j) channel. Particles take the lowest unoccupied roots and
  holes the highest occupied ones, as #108 asks. Occupancy is standard spherical filling of the core's Z₀ = N₀.
- **Block energies:** E_2n^int / E_2p^int from `singlet_pair_eos` and E_d^int from `quasideuteron_eos`. Each is
  evaluated at the core's Σ wake, taken at the pair's mean orbital rms. For holes the wake is that of the residual
  core, as Stage 3B does for ⁵⁴Fe. Single-nucleon blocks have no internal energy.
- **Route choice:** the nearest anchor first. At equal distance, an anchor NG L1351 names (¹⁶O, ²⁸Si, ⁴⁰Ca, ⁵⁶Ni)
  wins, then the lower energy. Pure lowest-E across anchors would always pick the core M05 overbinds most (⁵²Fe,
  −57 MeV off its literal). The tie rule reproduces his own 3B choice of ⁵⁶Ni over ⁵²Fe for ⁵⁴Fe.
- **Radius:** the core's point ms radius (M05:1212 inverted with its λ), plus each valence orbital's rms with CM
  recoil (independent valence coordinates). Holes remove their orbital's share. Then NG eq. 128:
  r_E² = ⟨r_p²⟩ + λ(r_Ep² + (N/Z) r_En²), with the core's λ.
- **Tags:** `OURS-ladder-sph` uses a closed-shell core (¹⁶O, ⁴⁰Ca, ⁵⁶Ni). `OURS-ladder-def` uses one of the six
  deformed cores, whose fields are spherically averaged. #108 says deformed mid-shell needs Nilsson/K projection,
  so treat `-def` as the weaker draft.

What it leaves out, each a refinement handle: the stepwise spectator refold that 3B does between its two steps,
block–block residual interactions, t/h/α blocks (Stage 2B prints χ but not a function), core polarisation, and
mixed-sign moves such as (+1, −1).

## 3. Run: timing and coverage

| | cake (M4, macOS, 10 cores) | tosh (i7-7700K, Linux) |
|---|---:|---:|
| M03 `main()` | 9.8 s | 17.1 s |
| M04 `main()` live, m04core kernels | 29.2 s | 51.7 s |
| M05 engine + Stage 2A, author grid (m05core) | 0.9 s | 1.5 s |
| Stage 3A/3B | 0.3 s | 0.4 s |
| ladder, author-grid cores (9 cores, 234 routes into 165 cells) | 11.8 s | 19.0 s |
| converged cores: `rprep` + `rproj` radii | 1.2 s | 4.4 s |
| Stage 3 + ladder on converged cores | 12.0 s | 20.2 s |
| **total** | **65.3 s** | **114.5 s** |
| peak RSS | 183 MiB | 143 MiB |

Both hosts were shared with other lanes; earlier runs under heavier load took 92 s (cake) and 183 s (tosh).
Without M03 and M04, the M05 part runs in 26 s on cake. `build --m04 receipt` reads the committed m04core
printout instead of rerunning M04. `lookup` takes 0.06 s on gold. cake and tosh write byte-identical CSVs (values rounded to 10⁻⁴). Unrounded, their routes differ by at most
1.8 × 10⁻⁷ MeV.

| tag | E | r_E | of which lockbox |
|---|---:|---:|---:|
| UPSTREAM-EXACT | 33 | 23 | 7 |
| OURS-ladder-sph | 60 | 69 | 19 |
| OURS-ladder-def | 92 | 93 | 26 |
| WITHHELD (forecast targets) | 6 | 6 | |
| EMPTY | 3,367 | 3,367 | |

Energy and radius counts differ because the ten 3A/3B cells have an UPSTREAM-EXACT energy but an OURS radius. The
OURS cells run from Z = 4 to 32.

**EMPTY, by reason:**

- 2 nucleons.
- 40 light cells (A ≤ 14) that M04 never built. Among them are ¹¹B and ¹¹C, which Binyamin picked for his first
  per-nuclide paper (#110, #112). M04 needs a hand-built cluster configuration per nucleus.
- 386 cells with Z ≤ 32 and A ≤ 64 that are more than 4 nucleons from any computed anchor: neutron-rich sd/fp, and
  the Ti–Cr gap left by the withheld ⁴⁴Ti/⁴⁸Cr.
- 2,939 heavier cells. Each needs a new 0⁺ anchor: M05 Stage 2 for N = Z (with an architecture he did not list),
  or #105's Slater prescription for N ≠ Z. [Ours failed its forecast](../theory/results/anchor-forecast.md) by
  89–1,058 MeV.

## 4. Checks

**Fidelity to the published code.**

- The nine author-grid cores equal the printed Stage 2A table to its last digit.
- Where the orbital is the same, the ladder reproduces Stage 3A exactly: ¹⁵N, ¹⁵O, ³⁹K, ³⁹Ca, ⁴¹Ca and ⁴¹Sc all to
  0.000 MeV.
- For ¹⁷O and ¹⁷F the ladder follows #108 and takes the lowest root, 1s½, which is 0.8 and 1.1 MeV below the 0d5/2
  row that Stage 3A prints as the ground state. The chart keeps the printed row as UPSTREAM-EXACT and notes the
  alternative.
- ⁵⁴Fe by the ladder (⁵⁶Ni ⊖ 2p) is −495.22, against 3B's −482.74. The −12.48 MeV gap is exactly
  E_LOCV4 − E_C3 of ⁵⁶Ni: 3B composes on the other energy column.

**Where tiers overlap (internal, no data).** In the overlap region below ¹⁶O, the ladder's ¹⁶O ⊖ holes give
¹³C, ¹⁴C and ¹⁴N **10–20 MeV more bound** than M04's own GCM values. The two published engines disagree by that much
there. The chart shows M04 there because it is upstream.

**Route spread.** 64 of the 152 OURS cells are reached from two anchors. NG L1368's α-complement duality says the
routes should agree. The spread has median 8.9 MeV, 90th percentile 23.8 MeV and maximum 58 MeV (around ⁵²Fe–⁵⁶Ni,
whose core energies M05 overbinds by different amounts: 57 and 37 MeV against its own literals). Read the
spread as a floor on the draft's energy uncertainty, not as a bound.

**Converged cores (`ref`) move things a lot.** Energies shift by up to 26 MeV (largest for hole routes off ⁵²Fe, e.g. ⁴⁸Fe,
⁴⁸Mn). Radii shrink by up to 0.28 fm, because the printed scales are not energy minima
([audit](../theory/results/m05-final-audit.md)). Only the ¹⁶O family is unchanged.

## 5. Radii against dev.csv (folds 0–4, descriptive)

31 cells have both a model radius and a development radius. These numbers describe the draft; they do not score
it, and no choice above was made after looking at them.

| tag | n | mean (model − meas) | rms | max \|Δ\| | converged-core `ref`: mean / rms |
|---|---:|---:|---:|---:|---:|
| OURS-ladder-def | 18 | +0.021 fm | 0.100 fm | 0.193 fm | −0.141 / 0.168 fm |
| OURS-ladder-sph | 11 | −0.020 fm | 0.122 fm | 0.281 fm | −0.188 / 0.245 fm |
| UPSTREAM-EXACT (²⁰Ne, ²⁴Mg) | 2 | −0.053 fm | 0.078 fm | 0.111 fm | −0.167 / 0.168 fm |

- The author-grid draft is closer to the measured radii than the converged one. This is the audit's finding again:
  the printed core radii look right partly because the scales are not at the energy minimum.
- Within an isotope chain the draft is almost flat. Adding neutrons changes r_E only through CM recoil and the
  (N/Z) r_En² term. ⁴¹,⁴³,⁴⁴Ca come out at 3.366–3.367 fm, while dev.csv rises from 3.478 to 3.518. The model has no
  isotope-shift mechanism yet.

## 6. What we'd ask Binyamin

Each of these settles a choice we made for OURS-ladder.

1. **Several blocks.** For |ΔA| ≤ 4, may block energies simply add on one frozen core field? Or must the spectator
   core be refolded after each block, as 3B does between ⁵⁴Fe and ⁵⁶Fe?
2. **Which anchors.** NG L1351 lists ⁴He, ¹²C, ¹⁶O, ²⁸Si, ⁴⁰Ca, ⁴⁸Ca, ⁵⁶Ni, ²⁰⁸Pb. Are the deformed M05 cores (²⁰Ne,
   ²⁴Mg, ³²S, ³⁶Ar, ⁵²Fe) anchors too? When two anchors are equally near, which wins? Lowest E across anchors picks
   the most overbound core.
3. **P_occ for a deformed core.** In a spherical basis, which h_rel roots are Pauli-blocked for, e.g., ²⁰Ne's
   partly filled 0d5/2?
4. **Which core column.** Stage 3A's masses and the baryon table use E_LOCV4, but 3B composes on E_C3. That is
   12.5 MeV on ⁵⁴Fe. Which is the anchor energy E_A0?
5. **The d and t/h blocks.** Is E_d^int(Σ̄), with Σ̄ the mean of the proton and neutron wakes at the orbitals, the
   intended E_I^int for a valence p + n? Could Stage 2B's t/h χ be published as E_t^int(Σ), E_h^int(Σ)?
6. **Ground-state orbital.** By #108's lowest-root rule ¹⁷O and ¹⁷F come out 1s½, but Stage 3A prints 0d5/2 as the
   ground state. Which one defines E?
7. **Radius with valence neutrons.** Is eq. 128, with the core's λ, the intended composition? Should added neutrons
   change the proton distribution through the Σ wake? Without that, the Ca isotope shift is zero.
8. **The A = 12–15 overlap.** ¹⁶O ⊖ holes give ¹³C, ¹⁴C and ¹⁴N 10–20 MeV more bound than M04's GCM. Which engine is
   authoritative there?
