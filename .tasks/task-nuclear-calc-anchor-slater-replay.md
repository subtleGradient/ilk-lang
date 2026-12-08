---
id: task-nuclear-calc-anchor-slater-replay
level: low
status: done
blocked_by: []
---

# Replay M05's compact anchor cores and build the heavy-anchor Slater calculator

Binyamin's [#105 reply](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707)
gives a target-independent prescription for closed-shell anchors: a nonlocal Slater determinant
with direct + exchange traces using `poly[ch](Σ)` from `STEP12_BANK_B85`, V_LS, and anti-screened
Coulomb, minimizing E(b_p, b_n). See the [reply record](../nuclear/theory/upstream-replies-2026-12-07.md).
At `01ada1f`, (1) run M05 Stage 2 on cake or tosh and record its nine cores (energy, r_E, Σ̄,
R_scale, and runtime), noting which inputs are assigned per nucleus; (2) implement the spherical
Slater calculator from the published operators only. Validate it against M05's own ¹⁶O, ⁴⁰Ca and
⁵⁶Ni values (fidelity, not physics). Do not compute ⁴⁸Ca, ⁹⁰Zr, ¹³²Sn or ²⁰⁸Pb before the
prereg task freezes them.

Done when the replay table and a validated calculator (code hash, fidelity residuals, cost) are
committed, or a results file records where the prescription is underdetermined. Post any gap on
#105.

## Evidence

Results: [anchor-slater.md](../nuclear/theory/results/anchor-slater.md). Raw output: `nuclear/theory/results/anchor-slater-work/`.

- **Replay.** M05 Stage 2 nine cores at the author's grid: tosh, 10.95 s, 888 MiB. Both energy columns, r_E, Σ̄, polyhedron, scale and per-core wall time are tabulated, plus the GCM variant.
- **Quoted values mix columns.** ¹⁶O −128.20 is IE4; ²⁴Mg, ²⁸Si and ³⁶Ar are C3. All four come from the unconverged 4-point grid.
- **Converged grid.** Our N = 32/40 values for ¹⁶O, ⁴⁰Ca and ⁵⁶Ni match the gap loop. ⁵⁶Ni is still ±1 MeV.
- **Scales are assigned, not variational.** E(scale) falls without bound for 8 of 9 cores, at both N = 4 and N = 24. The cause is traced to the df/dt cluster terms (M05 L582–587, L686, L693–705).
- **Calculator.** `anchor_slater.py`, code hash `a2f6ddc4e2d3bd3e`.
  - ⁴He: −28.2420 vs M05 −28.2432.
  - Brink-limit traces: ¹⁶O to 1 keV, ⁴⁰Ca to 0.3–0.4 MeV.
- **Variational minima** (cake, 175 s for 22 jobs): ¹⁶O −132.6, ⁴⁰Ca −414.3, ⁵⁶Ni −580.3 MeV.
- **Fidelity vs converged M05:** ¹⁶O +5.1 (C3) / +8.1 (IE4); ⁴⁰Ca −126 / −115; ⁵⁶Ni −65 / −44 MeV. It holds for ¹⁶O only.
- **Open choices.** CHOICE-1…9 are listed. The two that matter are Σ_ab with its truncation, and the V_LS normalisation (±50 MeV at ⁵⁶Ni).
- **Gap posted:** [#105 comment](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7481565054).
- **Scope.** No nucleus outside M05's cores was computed.

Left for the prereg anchors: freeze CHOICE-2/4 (or get the author's answer), add the N_max ≥ 4 contraction, and add radial freedom.
