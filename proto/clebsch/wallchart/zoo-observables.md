# Telling trefoil architectures apart with measured observables (Phase 2, design only)

UNRATIFIED. Nothing here has been run. No measured value was read to write it. Only property names and row counts in
[`nuclides.csv` / `properties.csv`](../../../nuclear/cards/data/measured/README.md) were looked at. Any check
must use the **dev split only** (`judge.load_reference()` → `holdout.side(card_id) == "dev"`), never holdout or
lockbox cells.

## Why this is needed

Module 02's static V cannot pick a ground state on its own. Module 02 says so itself (M02 l.15–19): static
pair-counting "falsely favors" deuteron rings that Module 04's antisymmetrisation overturns by 18–35 MeV. The zoo
search ([`zoo.py`](zoo.py)) and the assembler ([`assemble.py`](assemble.py)) both minimise that V, so their rank 1
is a static draft. They do produce a short list of distinct, contact-valid architectures per nuclide (assembler top
k, or zoo bests from different rounds and seeds). The cheapest way to narrow that list is with numbers each
architecture fixes geometrically and the data already has.

## Observables

Available counts (all splits together): spin_parity 8,382 rows, charge_radius 22,241 (many sources per nuclide),
magnetic_moment 2,247, quadrupole_moment 593, deformation_beta2 24, intrinsic_quadrupole_moment 24.

| Observable | What the geometry gives directly (ours, cheap) | What his code computes | Cost per candidate | Expected narrowing |
|---|---|---|---|---|
| **Ground-state Jπ** | Net spin vector S = ½ Σ ŝᵢ from the frames (M02 `eval_assembly(full_audit)` already returns \|Σŝ\| as `s_net`). An even-even 0⁺ needs S ≈ 0. Odd A needs \|S\| ≥ ½ and a plausible K = J. Parity has no static meaning; leave it to M04. | M02 labels some architectures with Jπ (e.g. ¹⁰B 3⁺ for parallel 5d, \|S\| = 6). M04's Full-K GCM projects Jπ on hand-built configurations (A ≤ 14 only). | microseconds | Strong for even-even nuclei: spin-aligned stacks are out, and since every measured even-even ground state is 0⁺ (rule known, no values read) about half the zoo gets this filter. Weak for odd-odd nuclei. |
| **Quadrupole moment Q, β₂** | Intrinsic Q₀ = Σ_p ⟨2z² − x² − y²⟩ over proton stations, in the principal frame of the proton cloud. β₂ = √(5π)/3 · Q₀ / (Z R₀²). Spectroscopic Q_s = Q₀ (3K² − J(J+1)) / ((J+1)(2J+3)) with K = J. | M04 `q2_slater_batch` and its B(E2) on C₃/axial states (Plebanski cavity, bare); M05 Bernoulli-tidal B(E2) for ¹⁷O/¹⁷F. Light nuclei only. | milliseconds | Strong where measured. It separates prolate chains (⁸Be-like, Hoyle hinge, a---a---n) from oblate rings and compact clumps, and the sign of Q₀ splits polar from equatorial valence placements (¹⁴C polar vs outer 2n, ¹¹Li polar vs outer 2n). Coverage: ~600 Q rows, mostly odd A. Even-even β₂ would need B(E2)↑, which the cards do not hold yet. |
| **Charge radius** | ⟨r_p²⟩ from proton stations (CM-corrected), then NG eq. 128: r_E² = ⟨r_p²⟩ + λ (r_Ep² + (N/Z) r_En²). λ is the core's (M05) or 1 for unclear cases; record which. | M03 r_E for A ≤ 3; M04 r_E for its eleven light nuclei; M05 `rprep` + `rproj` for the nine α cores (Gaussian packets). | milliseconds | Moderate. Contact-packed candidates share a density, so radius mostly separates elongated from compact (chain vs ring ¹²C differ by ~20–30% in ⟨r²⟩^½). Radius differences between isotopes (δ⟨r²⟩) cancel the static over-compression and test where the added neutrons sit. ~1,000 nuclides have a radius. |
| **Magnetic moment** | Static spin sum: μ = Σᵢ μᵢ ŝᵢ·Ĵ with μ_p, μ_n from M01 (Darboux, his values) or the empirical ones M03–M05 carry (`MU_P_EMP`, `MU_N_EMP`), plus a collective g_R = Z/A term if the shape rotates. | M01 computes μ_p and μ_n; M04 computes the A = 7 mirror M1 lines. Nothing for general A. | microseconds | Weak for even-even nuclei (0⁺ gives μ = 0, which the Jπ filter already uses). Useful for odd A: it tells which spins pair off and whether the odd nucleon is a lone valence block or sits inside a cluster. ~2,200 rows, many of them isomers; take ground states only. |

## Procedure (when run)

1. Per nuclide, take a candidate set: the assembler top 5 (A ≤ 56), or for the zoo the best of each of several
   independent search lineages. A single best per nuclide cannot be narrowed.
2. Compute the four geometric observables per candidate in one vectorised pass. Each is a few lines on the
   stations [`zoo.py`](zoo.py) already builds.
3. On **dev** cells only: score each candidate by Σ ((model − data) / tolerance)², with tolerances fixed before
   looking. Suggested tolerances: Jπ as a hard filter (even-even S ≈ 0); radius ±5%; Q_s with its sign, ±50%;
   μ by sign and Schmidt-line side. Report per nuclide how many candidates survive. The expected narrowing is
   about 5 → 1–2 for light nuclei with a measured Q, and about 5 → 3 with radius and Jπ alone.
4. Holdout and lockbox cells keep their candidate sets unscored. Narrowing them would leak the data.

## What would change the picture

- If Binyamin confirms that the static V ranking is meant only as a scaffold (M02 l.15–19), the zoo needs his
  antisymmetrised energy (M04) to rank, not the observables. The observables then become checks.
- If he wants the in-medium proton with the neutron's b_u = √2/3 (tex l.738), proton charge distributions and Q₀
  change for every candidate. Decide that before any comparison.
