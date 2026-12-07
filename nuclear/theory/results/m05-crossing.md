# M05 singlet-pair crossing, α-response trace and Stage 2 replay

Task: [replay the M05 dineutron crossing](../../../.tasks/task-nuclear-calc-m05-crossing.md).
Pin: upstream `01ada1f` ([trefoil_05_supernucleon_periodic_ladder.py](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py)),
imported unmodified. The driver is ours: [m05_crossing.py](../machines/m05_crossing.py). Raw numbers:
[m05-crossing.json](m05-crossing.json). The full upstream printout from our run is in [m05-full-run.txt](m05-full-run.txt).
Every number here is a **replay** of the author's code or a numerical-convergence check on it.
Nothing here is a prediction.

Runs:

- **Driver:** tosh, via `tools/ilk-remote --lane m05-crossing tosh -- ilk-python …`. Wall time 266 s, of which 248 s is the dr/4 point, because the author's dense eigh is called about 60 times at n = 1200. Peak RSS 147 MB.
- **Full M05 `main()`:** tosh, 52.1 s by its own timer. Another lane job was running on tosh at the same time. Stage 2 is not timed separately, so the "~15 s for 9 cores" claim in #106 is not checked.

## 1. Replay

The Stage 1 table reproduces digit for digit against the code's own printout and Binyamin's reply on
[#106](https://github.com/lilalittle/asymmetric-tensor/issues/106):

- E_α = (−28.243, −29.592, −30.758, −32.228, −34.071) MeV
- E_d = (−2.231, −3.865, −5.545, −7.729, −10.277) MeV
- E_2n = (+0.3690, +0.0314, −0.4163, −1.1977, −2.3485) MeV
- E_2p = (+0.6360, +0.4175, +0.1444, −0.3596, −1.1766) MeV
- Σ_crit(2n) = **0.1621**, Σ_crit(2p) = **0.3647**
- χ₁ = −9.439 MeV, χ₂ = −40.531 MeV, ⟨V_C^pp⟩ = +0.728 MeV, Σ_α0 = 0.21271

## 2. Box and mesh refinement

We call the author's `singlet_pair_eos(Σ, is_pp, r_box, n_grid)` (M05 L354–389) with non-default
arguments and find the root with brentq to xtol 1e-7.

| Grid | r_box (fm) | n_grid | dr (fm) | Σ_crit(2n) | Σ_crit(2p) | E_2n(0) | E_2p(0) | E_2n(0.30) |
|---|---|---|---|---|---|---|---|---|
| author default | 22 | 300 | 0.0733 | 0.16208 | 0.36466 | +0.3690 | +0.6360 | −0.4163 |
| box ×2, same dr | 44 | 600 | 0.0733 | 0.11348 | 0.34322 | +0.1104 | +0.2313 | −0.4315 |
| box ×4, same dr | 88 | 1200 | 0.0733 | 0.09079 | 0.33749 | +0.0342 | +0.0615 | −0.4315 |
| dr ÷2, same box | 22 | 600 | 0.0367 | 0.16282 | 0.36579 | +0.3704 | +0.6374 | −0.4132 |
| dr ÷4, same box | 22 | 1200 | 0.0183 | 0.16302 | 0.36609 | +0.3709 | +0.6379 | −0.4125 |

- **Mesh:** stable. Σ_crit(2n) changes by +0.0009 (+0.6%) from dr to dr/4, and Σ_crit(2p) by +0.0014.
- **Box:** not stable. Σ_crit(2n) falls by 30% when the box doubles and by 44% when it quadruples. The steps between boxes (0.0486, then 0.0227) shrink by about ×2, as 1/R scaling predicts. A linear fit in 1/R gives about **0.066** (0.069 quadratic) for 2n and about **0.327** (0.335) for 2p as R → ∞. That extrapolation is ours and rough, three points.
- **Cause (our analysis):** the wall term at L385 is a Dirichlet condition at r_box. For an s-wave pair, the box ground state reaches E = 0 when the zero-energy scattering length is a = +R. At that point a bound state of about ħ²/(m R²) already exists. The physical threshold, 1/a = 0, is only reached as R → ∞. The lowest free box level ħ²π²/(M_N R²) is +0.845 MeV at R = 22 fm, so E_2n(0) = +0.369 MeV is a discretized continuum level. It falls as about 1/R²: +0.110 at 44 fm, +0.034 at 88 fm.
- **States that are truly bound converge.** At Σ = 0.75, E_2n = −2.3485 MeV is unchanged by the box. At Σ = 0.30, E_2n moves from −0.4163 to −0.4315 MeV between R = 22 and 44 fm, then stays there.

**Verdict:** "Σ_crit(B_2n) = 0.1621" is a property of the 22-fm box, not a resolved physical threshold. The mesh is converged. The box is not.

- **Consequence:** Stage 3B (M05 L1141–1157) gates the ⁵⁶Ni → ⁵⁴Fe step on Σ_surf(2p) = 0.342 < 0.365 ("unbound"). At R = 44 fm, Σ_crit(2p) = 0.3432, and the pair is still marginally unbound. At R = 88 fm, Σ_crit(2p) = 0.3375 < 0.342, and the gate flips to bound.
- **Unchanged gate:** the 2n gate (Σ_surf = 0.290) stays bound for every box.
- **⁹Li/¹¹Li:** the #105 argument depends on the exact 0.1621 value and is box-dependent in the same way.

## 3. α-response formula against its table

Formula (#106, M05 L449–455): E(Σ) = E(0) + χ₁Λ̃ + ½χ₂Λ̃² + Σ⟨V_C^pp⟩, with Λ̃ = Σ/(1 + Σ_α0 + Σ).
The energies E, χ₁, χ₂ and V are in MeV. Λ̃ and Σ are dimensionless, so the units are consistent.

| Σ | Λ̃ | χ₁Λ̃ | ½χ₂Λ̃² | Σ⟨V_C⟩ | Closed form | Direct solver (= table) | Closed − direct |
|---|---|---|---|---|---|---|---|
| 0.00 | 0 | 0 | 0 | 0 | −28.2432 | −28.2432 | 0 |
| 0.15 | 0.11008 | −1.0390 | −0.2455 | +0.1092 | −29.4186 | −29.5924 | +0.174 |
| 0.30 | 0.19832 | −1.8719 | −0.7971 | +0.2183 | −30.6939 | −30.7585 | +0.065 |
| 0.50 | 0.29194 | −2.7556 | −1.7272 | +0.3639 | −32.3621 | −32.2282 | −0.134 |
| 0.75 | 0.38213 | −3.6069 | −2.9592 | +0.5458 | −34.2635 | −34.0714 | −0.192 |

With the rounded constants from the reply, the closed form gives −34.2633 at Σ = 0.75. The relayed review's **−34.26 is the correct value of the formula**. The quoted **−34.07 is also correct, as the direct `alpha_immersion_eos` output**: the "verification points" are solver output, not evaluations of the formula.

**Cause (traced):** χ₁ and χ₂ come from a two-parameter least-squares fit of the solver at Σ = (0.05, 0.15, 0.30, 0.50, 0.80, 1.10). The fit residuals are (−0.112, −0.174, −0.065, +0.134, +0.171, −0.148) MeV, so the closed form matches the table only to about 0.2 MeV. That is a fit error, not a bug. Use `alpha_immersion_eos` directly, or carry ±0.2 MeV if you use the χ form.

## 4. G_M units

G_M = (9/10)√α·ħc = 15.1709. √α is dimensionless and ħc is in MeV·fm, so as written the formula has units **MeV·fm**. The upstream sources label it MeV/fm: NG L95, L155, L804, L1489; M00 L19; M03 L13.

Usage requires MeV/fm. In M00 L282–288, M_v = Σ 3(T̂_a·T̂_b) g e^{−d/λ}/d · ds_a ds_b/4π, with the unit tangents T̂ and g dimensionless and ds = L₀/n_s in fm (M00 L138). Its units are therefore fm·fm/fm = **fm**, which matches NG L771. For −G_M·M_v to be in MeV, G_M must be in MeV/fm.

The code uses the number 15.171 either way. **Unexplained:** the formula has dimension MeV·fm while its use needs MeV/fm, so an implicit (1 fm)⁻² is applied somewhere. We asked about it on #106.

## 5. Other #106/#105 claims (replay only)

- **t/h response:** we found no code at `01ada1f` that computes χ₁, χ₂ = (−10.71, −17.51) / (−10.98, −16.56), Σ_3N,0 = 0.1235 or ⟨V_C⟩_h = 0.707. A grep of all upstream `.py` and `.tex` finds only an unrelated 10.98 (M01 L2073, a Kelly fit). **Not reproducible from pushed code;** we asked which script produces them.
- **Stage 2 radii (#105):** printed as 3.262 (³²S), 3.490 (⁴⁰Ca) and 3.739 fm (⁵⁶Ni). ✓
- **Stage 2 mean Σ (#105):** printed as 0.37 (¹⁶O), 0.43 (⁴⁰Ca) and 0.46 (⁵⁶Ni), with 0.213 for ⁴He (Σ_α0 = 0.21271 in Stage 1). ✓
- **Stage 2 energies (#106):** the quoted energies do mix columns. ¹⁶O −128.20 is the E_IE4 column (+0.5%; E_C3 = −125.33, −1.8%), while ²⁴Mg −203.06, ²⁸Si −239.94 and ³⁶Ar −304.91 are E_C3. The cores not quoted miss by more:

  | Core | E_C3 | E_IE4 |
  |---|---|---|
  | ²⁰Ne | +9.3% | +11.4% |
  | ³²S | +10.6% | +12.8% |
  | ⁴⁰Ca | −9.1% | −5.8% |
  | ⁵²Fe | +15.3% | +18.6% |
  | ⁵⁶Ni | +15.1% | +19.8% |
- **Named scales:** M05 L841–891 assigns each of the nine named nuclei its own `scale` (or a GCM pair) in `specs` (L846–854). The measured E and r_E feed only the residual columns. No rule in the code derives those scales, so the Stage 2 rows are a **replay of anchored configurations, not a prediction** for a tenth nucleus.
- **Ladder scope (#105 reply):** M05 covers Stages 1–4 for the named systems and "does **not** yet loop over all 2,548 arbitrary (Z, N) nuclides".

## Open

- **Upstream question** ([#106 comment](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7476751587)): is Σ_crit meant at 22 fm or at R → ∞? Where does G_M's fm⁻² come from? Which code produces the t/h χ values?
- **Converged threshold (not done):** a proper R → ∞ threshold from the zero-energy scattering length would replace our 1/R extrapolation.
