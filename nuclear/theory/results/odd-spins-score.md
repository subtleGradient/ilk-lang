# Odd-spins forecast on the ⁵⁶Ni core: score

Ours. Scored exactly as preregistered in [odd-spins-prereg.md](odd-spins-prereg.md) (commit
`26d4228`). The raw run was committed unscored in `f93fab3`
([`odd-spins-forecast.json`](odd-spins-forecast.json)).

- Host cake (M4 mini, macOS arm64). Wall 33.0 s (Stage 2A 25.4 s), peak RSS 1628 MiB, run
  2026-12-07T16:05Z.
- Code hashes in the JSON equal the prereg hashes, and `odd_spins_report.py` is unchanged
  (sha256 `947bff78…2622`).
- Stage 2A printout equals the published 03af72a table, and the ¹⁴α winner equals the replay run's.

## Verdict

**M05 does not earn credit.**

| | S (6) | E1: MAE ε(g.s. orbital) | E2: MAE Ex(0f5/2, 1p1/2) |
|---|---|---|---|
| **M05 Stage 3A** (h_rel roots) | 4/6 | **7.10 MeV** | **2.96 MeV** |
| **WS Universal** (comparator, no refit) | 4/6 | 1.10 MeV | 1.42 MeV |
| WS Seminole (in-sample, reference) | 4/6 | 0.51 MeV | 0.87 MeV |

- **Spins:** a tie at 4/6. Both models get all four ground-state J^π right: 3/2⁻ for ⁵⁷Ni/⁵⁷Cu
  and 7/2⁻ for ⁵⁵Ni/⁵⁵Co. Both miss the measured p3/2 < f5/2 < p1/2 ordering. The comparator is
  **not** perfect on spins, so the spin test discriminates nothing here.
- **Energies:** the ⁵⁶Ni±1 spins at A₀ ± 1 come out right in M05, as they do in any reasonable
  mean field. But its energies are 6.5 times (E1) and 2.1 times (E2) worse than an off-the-shelf
  Woods–Saxon.

## Table (scored grid)

| nucleus | measured gs | model | predicted gs (lowest root) | ε(meas-gs orbital) model / meas | Δ | excited orbitals: Ex model / meas (MeV) |
|---|---|---|---|---|---|---|
| 57Ni | 3/2- | M05 3A | 1p3/2 3/2- ✓ (-17.923) | -17.923 / -10.248 | -7.675 | 0f5/2 +5.19 / 0.77; 1p1/2 +2.88 / 1.11 |
|  |  | WS Universal | 1p3/2 3/2- ✓ (-12.129) | -12.129 / -10.248 | -1.881 | 0f5/2 +2.32 / 0.77; 1p1/2 +2.29 / 1.11 |
|  |  | WS Seminole (in-sample) | 1p3/2 3/2- ✓ (-10.661) | -10.661 / -10.248 | -0.414 | 0f5/2 +1.93 / 0.77; 1p1/2 +1.87 / 1.11 |
| 57Cu | 3/2- | M05 3A | 1p3/2 3/2- ✓ (-7.583) | -7.583 / -0.690 | -6.893 | 0f5/2 +5.12 / 1.03; 1p1/2 +2.66 / 1.11 |
|  |  | WS Universal | 1p3/2 3/2- ✓ (-0.593) | -0.593 / -0.690 | +0.097 | 0f5/2 +2.87 / 1.03 (box); 1p1/2 +2.21 / 1.11 |
|  |  | WS Seminole (in-sample) | 1p3/2 3/2- ✓ (-1.314) | -1.314 / -0.690 | -0.624 | 0f5/2 +2.00 / 1.03; 1p1/2 +1.70 / 1.11 |
| 55Ni | 7/2- | M05 3A | 0f7/2 7/2- ✓ (-24.659) | -24.659 / -16.643 | -8.016 |  |
|  |  | WS Universal | 0f7/2 7/2- ✓ (-16.937) | -16.937 / -16.643 | -0.294 |  |
|  |  | WS Seminole (in-sample) | 0f7/2 7/2- ✓ (-16.014) | -16.014 / -16.643 | +0.629 |  |
| 55Co | 7/2- | M05 3A | 0f7/2 7/2- ✓ (-12.987) | -12.987 / -7.167 | -5.821 |  |
|  |  | WS Universal | 0f7/2 7/2- ✓ (-5.038) | -5.038 / -7.167 | +2.129 |  |
|  |  | WS Seminole (in-sample) | 0f7/2 7/2- ✓ (-6.794) | -6.794 / -7.167 | +0.373 |  |

| model | gs J^π | MAE ε(gs orbital) MeV | MAE Ex MeV |
|---|---|---|---|
| m05 | 4/4 | 7.10 | 2.96 (n=4, 0 box-limited skipped) |
| universal | 4/4 | 1.10 | 1.28 (n=3, 1 box-limited skipped) |
| seminole | 4/4 | 0.51 | 0.87 (n=4, 0 box-limited skipped) |

### m05: S = 4/6, E1 = 7.101 MeV, E2 = 2.961 MeV
- ✓ 57Ni gs 3/2- vs 3/2-
- ✗ 57Ni order p3/2<f5/2<p1/2 (model -17.92,-12.73,-15.04)
- ✓ 57Cu gs 3/2- vs 3/2-
- ✗ 57Cu order p3/2<f5/2<p1/2 (model -7.58,-2.46,-4.92)
- ✓ 55Ni gs 7/2- vs 7/2-
- ✓ 55Co gs 7/2- vs 7/2-
- E1 57Ni: -17.923 vs -10.248 (Δ -7.675)
- E1 57Cu: -7.583 vs -0.690 (Δ -6.893)
- E1 55Ni: -24.659 vs -16.643 (Δ -8.016)
- E1 55Co: -12.987 vs -7.167 (Δ -5.821)
- E2 57Ni 0f5/2: +5.192 vs +0.768 (Δ +4.424)
- E2 57Ni 1p1/2: +2.883 vs +1.113 (Δ +1.771)
- E2 57Cu 0f5/2: +5.122 vs +1.028 (Δ +4.094)
- E2 57Cu 1p1/2: +2.661 vs +1.106 (Δ +1.555)

### universal: S = 4/6, E1 = 1.100 MeV, E2 = 1.421 MeV
- ✓ 57Ni gs 3/2- vs 3/2-
- ✗ 57Ni order p3/2<f5/2<p1/2 (model -12.13,-9.81,-9.84)
- ✓ 57Cu gs 3/2- vs 3/2-
- ✗ 57Cu order p3/2<f5/2<p1/2 (model -0.59,+2.28,+1.62)
- ✓ 55Ni gs 7/2- vs 7/2-
- ✓ 55Co gs 7/2- vs 7/2-
- E1 57Ni: -12.129 vs -10.248 (Δ -1.881)
- E1 57Cu: -0.593 vs -0.690 (Δ +0.097)
- E1 55Ni: -16.937 vs -16.643 (Δ -0.294)
- E1 55Co: -5.038 vs -7.167 (Δ +2.129)
- E2 57Ni 0f5/2: +2.322 vs +0.768 (Δ +1.553)
- E2 57Ni 1p1/2: +2.290 vs +1.113 (Δ +1.177)
- E2 57Cu 0f5/2: +2.874 vs +1.028 (Δ +1.846) box-limited
- E2 57Cu 1p1/2: +2.215 vs +1.106 (Δ +1.109)

### seminole: S = 4/6, E1 = 0.510 MeV, E2 = 0.871 MeV
- ✓ 57Ni gs 3/2- vs 3/2-
- ✗ 57Ni order p3/2<f5/2<p1/2 (model -10.66,-8.74,-8.79)
- ✓ 57Cu gs 3/2- vs 3/2-
- ✗ 57Cu order p3/2<f5/2<p1/2 (model -1.31,+0.69,+0.39)
- ✓ 55Ni gs 7/2- vs 7/2-
- ✓ 55Co gs 7/2- vs 7/2-
- E1 57Ni: -10.661 vs -10.248 (Δ -0.414)
- E1 57Cu: -1.314 vs -0.690 (Δ -0.624)
- E1 55Ni: -16.014 vs -16.643 (Δ +0.629)
- E1 55Co: -6.794 vs -7.167 (Δ +0.373)
- E2 57Ni 0f5/2: +1.926 vs +0.768 (Δ +1.157)
- E2 57Ni 1p1/2: +1.870 vs +1.113 (Δ +0.757)
- E2 57Cu 0f5/2: +2.002 vs +1.028 (Δ +0.974)
- E2 57Cu 1p1/2: +1.701 vs +1.106 (Δ +0.595)

VERDICT: M05 does NOT earn credit vs WS Universal (S 4 vs 4, E1 7.101 vs 1.100, E2 2.961 vs 1.421); WS Universal spins not perfect (4/6)

## Notes (reported, not scored)

- **M05 overbinds the whole spectrum by 5.8 to 8.0 MeV.** The relative gaps are closer:
  - N = 28 gap ε(ν1p3/2) − ε(ν0f7/2 hole): 6.74 against 6.40 measured.
  - Z = 28 gap: 5.40 against 6.48.
  - An untested hypothesis: this tracks the ⁵⁶Ni core's own overbinding (E_LOCV4 −521.17
    against −484.00 MeV).
- **⁵⁵Co was not blind.** ε(π0f7/2 hole) = −12.987 MeV equals the value implied by the
  published Stage 3B line (≈ −12.99), as the prereg recorded.
- **f splitting** ε(0f5/2, particle) − ε(0f7/2, hole):
  - M05: 11.93 ν / 10.53 π
  - Universal: 7.13 / 7.32
  - measured: 7.16 / 7.50
- **p splitting** ε(1p1/2) − ε(1p3/2):
  - M05: 2.88 / 2.66
  - Universal: 2.29 / 2.21
  - measured: 1.11 / 1.11
  - In the replay, M05's p-*hole* splittings in ¹⁵N/¹⁵O were too *small* (4.0 against 6.3).
    Here the p-*particle* splitting is too *large*.
- **Orderings.**
  - M05 puts 0f5/2 above 1p1/2 by 2.3 MeV (ν) and 2.5 MeV (π); measured, f5/2 is 0.34 / 0.08
    MeV *below* p1/2.
  - Universal nearly degenerates them, with ν p1/2 0.03 MeV below f5/2 and π p1/2 0.66 below.
  - Seminole, fitted on these very orbitals, also misorders them (by 0.05 and 0.30 MeV). So the
    ordering is a hard target for any plain spherical mean field.
- **Convergence.** Every scored M05 root moves by ≤ 0.007 MeV across box ×1.5, box ×2 and dr/2.
  The unscored ⁵⁷Cu 2s½ and 1d3/2 are box states. Universal's ⁵⁷Cu 0f5/2 (+2.28 MeV) is
  box-limited (> 0.1 MeV between 25 and 40 fm). It is scored as preregistered. Dropping it
  leaves Universal E2 at 1.28 MeV, and the verdict stands.
- **Post-hoc comparator check, not used in scoring.** Our Universal RMS on Schwierz's ⁵⁶Ni
  Table II orbitals is 1.03 MeV (n) and 1.57 MeV (p), against the published 1.18 / 1.40 (their
  Table IV). That is the same size of mismatch as the ⁴⁰Ca n check in the replay.
- **Data status.** ⁵⁵Ni and ⁵⁶Ni are holdout and lockbox cards (see the prereg). Their S_n and
  S_p entered this score, so the gap-loop lockbox-openings log should record that.
