# A = 7 mirror M1 lines from M04 at `01ada1f`: replay

Task: [gamma A=7 replay](../../../.tasks/task-nuclear-calc-gamma-a7-replay.md). Question:
[gamma patterns](../../questions/gamma-patterns.md). Code:
[`trefoil_04_part2_quantum_gcm_z3_to_z7.py`](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py)
at upstream `01ada1f` (sha256 `de3fe4ec…`). Line numbers refer to that file.

**This is a replay, not a prediction.** Binyamin's own exposure ledger
([#110, 2026-12-07 08:42Z](https://github.com/lilalittle/asymmetric-tensor/issues/110)) lists:

> **Previously benchmarked transitions (treat as known/replay, NOT blind):** […]
> **${}^7\mathrm{Li} / {}^7\mathrm{Be}$:** $1/2_1^- \to 3/2_1^-$ mirror $M1$ lines ($477.6$ & $429.1\text{ keV}$, $B(M1)$) — `M04` (your control).

The same ledger states that only (G_S, C_FB) were calibrated, at A = 2, and that no γ energy or
B(Mλ) was fitted. Nothing below tests that statement beyond what the code shows.

## Bottom line

- **Computed:** the two excited-level energies, and therefore both γ energies and the mirror
  shift. They come from a GCM diagonalization (18 hand-placed α + t/h configurations each).
  - ⁷Be*: **430.51 keV vs 429.07 ENSDF (+1.44 keV, +0.34%)**.
  - ⁷Li*: **454.65 keV vs 477.595 (−22.95 keV, −4.81%)**.
  - Mirror difference E_γ(⁷Li*) − E_γ(⁷Be*): **24.13 keV vs 48.53 (−24.39 keV)**. The model
    gets the sign and half the size.
- **Upstream's ⁷Li claim is not reproduced by its pushed code.** The docstring, NG L734,
  L1199, L1318 and L1497 all claim 474.1 keV (−0.73%) for ⁷Li*. The code at `01ada1f` prints
  454.6 keV. At `d2bda8d` the same rows printed 486.6 / 468.3 keV
  ([cake receipt](../../upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out)).
- **Not computed from any wavefunction:** B(M1), τ(⁷Li*) and the moments printed with them.
  - B(M1) is the textbook single-configuration (L = 1, S = ½) point-cluster formula,
    (g_s − g_l)²/2π.
  - Its inputs are a cluster g_s built from the measured proton or neutron moment plus a model
    offset, and g_l = Z/A.
  - It agrees with ENSDF to −1.0% (⁷Li) and −2.1% (⁷Be). Using the *measured* ³H/³He moments in
    the same formula gives the same numbers to 0.2%.
  - So the B(M1) agreement tests the cluster-limit formula plus the triton and helion moments,
    not the continuum Hamiltonian.
- **Conventional comparator** (Cohen–Kurath p-shell shell model, as tabulated by Pervin et al.
  2007): Γ_M1(⁷Li*) = 5.69 meV, i.e. B(M1) ≈ 4.46 μ_N² against measured 6.30(31) meV. M04's
  closed-form 4.87 μ_N² is closer, but it is not the same kind of calculation (above). No
  published CK value for ⁷Be* was found in that table.

## 1. Trace of `lab_rows` (L2444–2455) and its inputs

| Quantity | Where | Computed or literal | Value at `01ada1f` |
|---|---|---|---|
| ⁷Li/⁷Be configurations | L1966–1975 | **hand-chosen inputs**: α at −3r/7, t/h at +4r/7 on z, r ∈ {1.60, 2.25, 3.00, 3.90, 5.05, 6.50} fm × three 3N "modes" (b, b′, dz) from L1956 | 18 each |
| E(3/2⁻), E(1/2⁻) ⁷Li | L1977–1980 (`run_ax_z3`, J = 3/2, 1/2, π = −; `solve_hw_spectrum` lowest root) | **computed** | −38.35627, −37.90161 MeV |
| E(3/2⁻), E(1/2⁻) ⁷Be | L1978, L1981–1982 | **computed** | −36.57247, −36.14194 MeV |
| E_γ = ΔE − ΔE²/2M_A (`lkev`, L1728) | L2437–2438 | **computed** (recoil from the model's own mass) | 454.646 / 430.514 keV |
| Reference E_γ 477.6 / 429.1 keV | L2445–2446 | **literal** (measured) | — |
| Notes "mirror B(M1)=3.63", "tau=107.1 fs" | L2445–2446 | **literal strings**, not formatted from variables | — |
| g_l = 3/7, 4/7 | L1984 | **literal** (Z/A) | — |
| Δμ_IV = μ_p^mod − μ_p^emp | L1985 | literal model constant 2.9814 (L59, NG Table L561 "circulation subtotal") minus measured 2.79284734 | 0.18855 μ_N |
| B(M1; ⁷Li*) = (2(μ_p^emp + Δμ_IV) − 3/7)²/2π | L1987 | **closed form**, no wavefunction | 4.8745 μ_N² |
| B(M1; ⁷Be*) = (2(μ_n^emp − Δμ_IV) − 4/7)²/2π | L1988 | **closed form**, no wavefunction | 3.6283 μ_N² |
| τ(⁷Li*) | L1989–1991 | closed form from B(M1) and the **literal measured energy 0.47761 MeV**, not the computed 454.6 keV | 107.09 fs |
| μ(⁷Li), μ(⁷Be) = μ_{p,n}^emp + Z/A | L1986 | closed form from measured nucleon moments | +3.2214, −1.3416 μ_N |
| Table 10 g.s. references −39.245, −37.600 MeV | L2396, L2398 | **literal** | — |

We checked the B(M1) identification numerically, outside M04. For an l = 1 point cluster with
spin ½, μ = g_l L + g_s S, the quantity (3/4π)Σ|⟨3/2 M_f|μ_q|1/2 M_i⟩|² equals (g_s − g_l)²/2π
to 10⁻¹⁴. With M04's g_s and g_l it reproduces 4.87455 and 3.62827 μ_N². The effective cluster
moments 2.9814 and −2.1016 μ_N (NG eq. bth_mirror_moments, L1004) are close to the measured
μ(³H) = +2.978962 and μ(³He) = −2.127625 μ_N (CODATA 2018: Tiesinga et al., Rev. Mod. Phys. 93,
025010 (2021)). With those measured moments the same formula gives 4.8660 and 3.7078 μ_N².

**Our observation, not upstream's (no change made):** the orbital g-factor of α–t relative
motion is (Z₁A₂² + Z₂A₁²)/(A·A₁A₂) = 34/84 = 0.405 for α + t and 50/84 = 0.595 for α + h, not
3/7 and 4/7. Substituting these moves B(M1) by +0.9% (⁷Li) and +1.0% (⁷Be), the same size as
the residuals. This is a sensitivity, not a correction to score.

## 2. Comparison with ENSDF

Observed values come from `python3 nuclear/theory/gamma_lines.py Li --mass 7` and `Be --mass 7`
(adopted gammas: Tilley et al., ENSDF cut-off 23-Aug-2001). The catalogue carries no energy or
B(M1) uncertainties for these rows, so none are quoted. AME2020 binding energies are computed
from [ground-states.csv](../../atlas/ground-states.csv) atomic masses, with M(¹H) = 1007825.03190
μu and m_n = 1008664.91606 μu.

| Observable | M04 `01ada1f` | Observed | Residual |
|---|---:|---:|---:|
| B(⁷Li g.s.), MeV | 38.3563 | 39.2451 (AME2020) | −0.889 (−2.26%) |
| B(⁷Be g.s.), MeV | 36.5725 | 37.6008 (AME2020) | −1.028 (−2.73%) |
| B(⁷Li) − B(⁷Be), MeV | 1.7838 | 1.6442 | +0.140 |
| ⁷Li 1/2⁻ level, keV | 454.662 | 477.612 | −22.950 |
| ⁷Be 1/2⁻ level, keV | 430.528 | 429.08 | +1.448 |
| **E_γ ⁷Li\* → g.s., keV** | **454.646** | **477.595** | **−22.949 (−4.81%)** |
| **E_γ ⁷Be\* → g.s., keV** | **430.514** | **429.07** | **+1.444 (+0.34%)** |
| **Mirror shift E_γ(Li) − E_γ(Be), keV** | **24.132** | **48.525** | **−24.393** |
| B(M1↓; ⁷Li\*), μ_N² (closed form) | 4.8745 = 2.722 W.u. | 2.75 W.u. = 4.924 | −1.0% |
| B(M1↓; ⁷Be\*), μ_N² (closed form) | 3.6283 = 2.026 W.u. | 2.07 W.u. = 3.706 | −2.1% |

1 W.u.(M1) = 45/(8π) μ_N² = 1.7905 μ_N². τ is not in our ENSDF catalogue. Pervin et al. (below)
quote Γ_M1 = 6.30(31) meV, which gives τ = 104.5 fs. M04's 107.09 fs uses the literal energy.
With its own computed 454.6 keV, the same formula would give 124.1 fs (E³ scaling).

The excited levels sit 0.866 MeV (⁷Li) and 1.030 MeV (⁷Be) above the observed absolute levels.
The level *spacings* are what the γ lines test, and the ground-state errors mostly cancel in them.

## 3. Conventional comparator

Pervin, Pieper and Wiringa, *Phys. Rev. C* 76, 064319 (2007),
[arXiv:0710.1265](https://arxiv.org/abs/0710.1265), Table IV, gives electromagnetic widths in
eV. Their CK column is Cohen and Kurath, *Nucl. Phys.* 73, 1 (1965). We converted with
λ(M1) = 1.779 × 10¹³ E³ B(M1) s⁻¹, E in MeV, B in μ_N².

| ⁷Li(1/2⁻) → ⁷Li(3/2⁻) M1 | Γ (10⁻³ eV) | B(M1) at 477.595 keV, μ_N² |
|---|---:|---:|
| Cohen–Kurath shell model | 5.69 | 4.46 |
| GFMC, impulse approximation (Type I) | 4.58(3) | 3.59 |
| Experiment, as quoted there | 6.30(31) | 4.94(24) |

For ⁷Be(1/2⁻) → ⁷Be(3/2⁻) M1 the same table gives GFMC 2.62(1) and experiment 3.43(45) × 10⁻³ eV,
i.e. 2.83 and 3.71(49) μ_N², with no CK entry. We did not find a published conventional
shell-model ⁷Be B(M1) in this pass; a web search was unavailable (HTTP 402), and arXiv API
searches found none. The authors attribute the impulse-approximation deficit to missing
meson-exchange currents, expected at about 20%.

## 4. Runtime

| Run | Host | Wall | Peak RSS |
|---|---|---:|---:|
| Full pushed `main()` (both tasks) | cake (M4), 2026-12-07T08:57Z | 2815.5 s | 6435 MiB |
| M04 `main()` truncated before the ⁷Li configurations (checks, ⁸Be/Hoyle, ²H/³H/³He) | cake, 2026-12-07T09:48Z | 29.0 s | |
| Same, truncated before ⁶Li (adds the ⁷Li/⁷Be GCM and B(M1) formulas) | cake | 51.3 s | 317 MiB |
| **Marginal A = 7 block** | cake | **22.3 s** | |

The truncated run ([m04_a7_replay.py](../machines/m04_a7_replay.py)) reproduces every A = 7
value of the full run bitwise. Raw output: [a7-replay-cake.json](m04-work/a7-replay-cake.json)
and [run-01ada1f-cake.json](m04-work/run-01ada1f-cake.json) (`a7`, `lab_rows`). Cake was shared
with another worker's job (load ≈ 8–9 of 10 cores), so these times are upper bounds.

## 5. Verdict and what is open

- **Energies:** a replay with one hit and one miss. ⁷Be* is within 1.5 keV. ⁷Li* misses by
  23 keV, so the mirror shift comes out at half its observed size. That is a genuine
  model-vs-data difference: the Coulomb and isospin structure that splits the mirror pair is
  only half captured. Neither line was blind.
- **B(M1):** a closed-form cluster-limit replay that is insensitive to the Hamiltonian. It does
  not count as evidence for the wavefunctions.
- **Open:**
  - Whether the 474.1 keV in NG comes from an unpushed version. This was raised briefly on
    [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7478133518).
  - A GCM-wavefunction M1 matrix element, which M04 does not compute.
  - A conventional ⁷Be B(M1) with reference.
