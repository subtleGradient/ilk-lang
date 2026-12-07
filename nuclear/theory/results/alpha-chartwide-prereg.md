# Preregistration: M05 Stage 4A chart-wide α partial half-lives

[Task](../../../.tasks/task-nuclear-calc-alpha-chartwide.md) ·
[Stage 4A audit, §§4 and 6](m05-final-audit.md) · [comparator sources](../../cards/data/comparators/README.md)

## Frozen calculation

- Upstream `03af72a`: [M05](../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py),
  SHA-256 `f49585c12193a5d1c3b29949edcc0bf976c6e8d425407f8e97ee23587b0b94ff`.
  [`alpha_chartwide_run.py`](../machines/alpha_chartwide_run.py) captures the original
  nested `heavy_alpha_wkb` and its original α-only setup directly from the verified Python
  syntax tree. It never runs the unrelated neutron, β, or γ branches. The extracted
  function must reproduce all five exposed model half-lives to the precision printed
  upstream, using the upstream inputs, before running on the rest of the chart.
- Use measured Qα in MeV, daughter `A_d = A − 4`, `Z_d = Z − 2`, and
  `SuperNucleonEngine(b_core=1.43)` as in M05 `main()`. Stage 4A also takes
  a hand-set `G`: use 22 for parent `N ≤ 126` and 24 for `N > 126`. This is our
  extension of the code's two supplied values, splitting at the conventional neutron
  shell closure and recovering all five literals. The rule deliberately stays at
  `G = 22` below the illustrated shell instead of introducing more `G` values.
  It uses no lifetime data. No preformation, angular-momentum or parity hindrance
  factors are added; the upstream routine and its numerical grids are unchanged.

## Roster, target and comparison

- Freeze [`alpha_decay.csv`](../../cards/data/comparators/alpha_decay.csv) at `26b9b79`,
  SHA-256 `4fffde6eaa1d79ec012eb0a917125ec715904cbcb755c48d3cae1f44bb4f9927`.
  It already screens for ground-state parents, measured positive AME2020 Qα, measured
  NUBASE2020 total half-life, and an observed α branch. Run on the full table excluding
  the five exposed parents ²¹²Po, ²¹⁶Rn, ²²⁰Ra, ²²⁴Th and ²³⁸U. It includes branches
  established as positive by a lower bound or an `A=?` observation with no numeric
  fraction; those rows count toward run coverage only. No mass, Z or Q cut is made.
- Score the nominal evaluated partial half-life `T_parent / (α% / 100)` in seconds,
  from the table's `nominal_alpha_half_life_s`; a blank is never replaced with a total
  lifetime or a branch estimate. Keep numeric approximate values as evaluated. Use the
  table's stored Viola–Seaborg (Sobiczewski–Patyk–Ćwiok, 1989) and Royer (2000) partial
  lifetime predictions, with their own parity terms and no refitting. Compare nominal
  central values without weighting by uncertainty; evaluated uncertainty and flags
  remain traceable by card ID to the frozen table.
- Report RMS and median absolute `log10(T_model/s) − log10(T_eval/s)` on the paired
  finite-prediction subset, for all, even–even, odd-A combined and by `(Z,N)` parity.
  Report coverage and comparator metrics over each full nominal roster too. An empty
  sampled barrier (`bar_idx[0]` fails) or a nonpositive or nonfinite calculated lifetime
  means no prediction; no fallback or clipping. A chart-wide **PASS** requires a
  complete even–even nominal-lifetime score and strictly lower even–even RMS than
  Viola–Seaborg there; no complete score means the gate is unmet. Royer and odd-particle
  metrics are descriptive. Even–even is the fair primary subset because the WKB
  calculation omits odd-particle hindrance.
- This is a frozen conditional prediction on publicly evaluated data: Qα is measured
  input, and excluding the five demos rules out their direct replay. It is neither a
  blind new measurement nor a test of predicted Qα. Conventional coefficients were
  fitted historically and may have seen overlapping emitters.

Commit the prediction table and run receipt before computing scores. In the
[scoring pass](../machines/alpha_chartwide_score.py), run
[`lockbox.py`](../../gap-loop/lockbox.py), verify sorted-list SHA-256
`60332998bfeaf87b4706a33265288cb3449c3564fcd5967cca38ea5680dbef05`, and report overlap
for the forecast, nominal-lifetime and paired rosters, including the IDs. Log this
opening in the [gap-loop ledger](../../gap-loop/README.md#lockbox-openings); do not use
it to choose corrections.
