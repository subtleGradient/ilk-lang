---
id: task-nuclear-calc-anchor-slater-scale
level: low
status: done
blocked_by: ["task-nuclear-calc-anchor-slater-replay"]
---

# Make the Slater calculator reach ²⁰⁸Pb at fixed choices

From the [anchor-Slater results](../nuclear/theory/results/anchor-slater.md):
(1) add a cheaper two-body contraction for HO shells N ≥ 4 (current method: about 0.4 GB per width
pair for g9/2, about 13 GB for i13/2), validated bit-for-bit or to < 1 keV against the current
method on ¹⁶O/⁴⁰Ca/⁵⁶Ni; (2) add radial freedom to the orbitals (e.g. two widths per l, or a
Gaussian expansion), showing convergence; (3) time and memory per evaluation for a dummy
N = Z = 82/126 occupation on cake/tosh **without** computing or printing any energy for a reserved
anchor (⁴⁸Ca, ⁶⁸Ni, ⁷⁸Ni, ⁹⁰Zr, ¹⁰⁰Sn, ¹³²Sn, ¹⁴⁶Gd, ²⁰⁸Pb). For the timing, use a nonphysical
test occupation or discard the energy unread.

Done when the calculator scales to i13/2 within 8 GiB, with fidelity, convergence and cost
receipts committed.

Extended on 2026-12-07 by the orchestrator: the release gates of the frozen heavy-anchor design
([FINAL.md](../log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md)) must pass before the
implementation hash is frozen.

## Evidence

Write-up: [anchor-slater-scale.md](../nuclear/theory/results/anchor-slater-scale.md).
Receipts: [anchor-slater-scale-work/](../nuclear/theory/results/anchor-slater-scale-work/).

- **Release hash.** `anchor_slater.py` sha256 `01519bc97b9c4fa11283cddd8454bb1c8cbed96b3d7f57a59c3b947b5c5c51ba`
  (commit `8ab74f0`). Every release gate passes at this hash: `gates-cake.json`, `all_pass: true`, cake, 557 s.
- **(1) Contraction.** An axis-factorised, parity-blocked contraction (`contraction="axis"`, the default) agrees with
  the dense method to 4.1e-10 MeV in E and in every component on 23 stored minima (`fidelity-tosh.json`). Agreement
  is 3.7e-10 MeV both before and after the exchange repair (gate 1). Re-validation of `anchor_slater_run.py`:
  `anchor-slater-run-tosh.json` (pre-repair, 2e-7 MeV) and `anchor-slater-run-cake.json` (final hash).
- **(2) Radial freedom.** `n_rad_extra=K` adds K HO radial functions per (l, j) block, with variational mixing.
  - Convergence on ⁴He, ¹⁶O, ⁴⁰Ca and ⁵⁶Ni to K = 5/5/4/4 (`radial-pass1-*.json`). Gains are 0.19, 2.5, 8.0 and
    13.0 MeV. The last steps are ≤ 3 keV (⁴He, ¹⁶O) and 0.2–0.4 MeV (⁴⁰Ca, ⁵⁶Ni). r_E is stable to ≤ 0.02 fm.
  - Repaired-exchange multi-start re-run (partial, stopped for the hash report): `radial-repaired-partial-*.log`.
  - The surface has several local minima, so starts matter.
- **(3) Cost.** 0i13/2 nonphysical occupation, energies discarded unread, one thread:
  - Legacy exchange, tosh: 0.52 s and 85 MiB per evaluation.
  - Repaired exchange, cake: 0.36 s / 44 MiB on the coarse grid and 1.36 s / 100 MiB on the fine grid.
  - With 3 extra radial functions (n_max = 12): 8 s / 556 MiB.
  - Dense needs ≈ 13 GB. Receipts: `cost-tosh.json`, `gates-cake.json` `4_cost`.
- **Gates.**
  - 1: exchange repaired (swapped ket widths); fixtures to 5e-11. Shifts +0.05 / +0.21 / +0.64 MeV at the
    ¹⁶O / ⁴⁰Ca / ⁵⁶Ni minima.
  - 2: species weights to 8e-13.
  - 3: skins to 2e-16 fm².
  - 4: ⁴⁰Ca trial −412.983015 reproduced to 5e-7 MeV on (40, 481, 351, 14) and (64, 961, 1401, 28). 96 minima
    succeed, with spreads ≤ 9.4e-3 MeV and ≤ 3e-5 fm.
  - 5: `READINGS` = primary, global, kappa0, kappa1, secant, curvature; `design_occupation()`.
- **M05.** Upstream moved to 03af72a mid-task. The engine span the calculator uses is byte-identical (sha256
  `7615e443…`). The calculator checks that span; replay/check stay strictly pinned to 01ada1f.
- **No reserved anchor, and no N ≠ Z nucleus beyond ⁵⁶Ni, was evaluated.** The (2,8)/(8,2) fixtures gave Σ and
  radii only.
