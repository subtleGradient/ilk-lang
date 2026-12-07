# M04 Hoyle block at two pins: control and the fixes promised in #106

Task: [M04 two-revision task](../../../.tasks/task-nuclear-calc-m04-two-revision.md).
Upstream reply: [#106, 2026-12-07 07:33Z](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7475121913).

**The Hoyle energy is exposed calibration** ([alpha-gas §2](alpha-gas.md)). Every number on
this page is a diagnostic of the code, not a prediction or a score.

## Bottom line

1. **The pushed M04 at `01ada1f` is the pre-fix control.** It still has both bugs Binyamin
   acknowledged and the Soldner Gordon element. Run as pushed, it gives E(0⁺₂) = −84.8219 MeV,
   0.0921 MeV *below* the model's 3α threshold, and Ex = 7.4664 MeV. That number is identical to
   `d2bda8d`, except that the ground energy is now computed (−92.2883 MeV), not the literal −92.288.
2. **The fixes do not give 7.47 MeV, or anything near 7.65 MeV, under upstream's own
   state-selection rule** (second eigenvalue, L1905; same 12.5 fm grid):

   | Variant | E(0⁺₂), MeV | vs 3α thr., MeV | Ex vs computed g.s., MeV |
   |---|---:|---:|---:|
   | control (as pushed) | −84.8219 | −0.0921 | 7.4664 |
   | Coulomb tail fix only | −83.4307 | +1.2990 | 8.8576 |
   | K = 2 removal only | −83.9709 | +0.7588 | 8.3174 |
   | both | −82.5923 | +2.1375 | 9.6961 |

3. **The selected level is not a state.** Once either fix is applied, the second level moves
   with the box size: 'both' drops from +2.14 at 12.5 fm to +0.75 MeV at 40 fm, so it is
   discretized continuum. With both fixes, the box-stable level is the *lowest*, at +0.098 MeV
   above 3α, which gives Ex = 7.657 MeV. Picking it is a post-hoc change of rule, so this is not
   scored. The near-hit is also partly cancellation: the model's ¹²C ground state lies 7.559 MeV
   below 3α against 7.275 measured. Relative to threshold, +0.098 compares with +0.3795 measured,
   and with +0.372 from our own [PHEM solve](alpha-gas.md) on the same Coulomb-joined curve.
4. **Binyamin's quoted V_BO points are reproduced only approximately.** They match to 0.01 MeV at
   7.5 and 10.5 fm. At R ≤ 4.2 fm both metrics come out 0.02–0.08 MeV higher than his numbers
   (§3).
5. **A note on [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106) was left**
   because the pushed code and the comment still disagree (§6).

## 1. What changed between pins (Hoyle path only)

- `01ada1f` (2026-12-07 05:26Z) rewrote M04: 3591 lines became 2475, sha256 `7ab92882…`
  became `de3fe4ec…`. Upstream HEAD `4d09c5e` has not touched M04 since. Its two later commits
  change only M05 and add `trefoil_00_Output.txt`.
- **Hoyle block:** old L3157–3203 became new L1858–1905. Three changes:
  - The mesh is renamed `r8` → `r8_h` (same 15 points, 1.50 + 0.78k fm).
  - `delta_t_box_cm(...)` became `delta_t_box_unified(..., sig_a0, 4, False)`.
  - The excitation now subtracts the computed `e12_gs` (L2200) instead of the literal
    `-92.288` (old L3203).
- **Unchanged at `01ada1f`:**
  - L1876 `v2a -= v2a[-1]` (bare Coulomb not restored).
  - L1890 `right=0.0` (no tail beyond 12.42 fm).
  - L1880 `k_modes = (0, 2, 4, 6)`.
  - L1905 selection `eigh(h_hyp)[0][1]`.
  - L1866–1868 `dgs, _ = delta_t_gordon_perp(...)`.
- The docstring (L17–22) and NG L95 still state 7.466 MeV, −2.46% / −2.45%.
- **Cross-pin consistency:**
  - The control reproduces the `d2bda8d` receipt E(0⁺₂) = −84.822 MeV
    ([cake replay, 2026-12-06](../../upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out),
    scripts byte-identical to `d2bda8d`).
  - The Coulomb-joined Soldner V_BO at 1.50/4.20/10.50 fm (9.140/−2.409/0.482) equals the
    [alpha-gas](alpha-gas.md#1-v_bor-recomputed-a-ag-1-a-ag-2) values at `d2bda8d` to all
    printed digits.
  - The box-term rewrite therefore does not move this curve at those points. The old pin was
    not re-run here.

## 2. Which return path executes

`delta_t_gordon_perp` has three returns. With `rot_only=True` it returns `(1 − f̄)·raw_g`
(L1585). Otherwise it returns the tuple `(sc_soldner·raw_g, f̄·raw_g)` (L1586), where
`sc_soldner = f̄/(1 + 1/√f̄)` (L1518). We wrapped the function at runtime and counted calls by
calling line during the full pushed `main()`:

| Caller (01ada1f line) | Block | Calls | Return used |
|---|---|---:|---|
| L1771/1775/1779 | Stage 0 checks | 1 each | tuple, element 0 (Soldner) |
| L1824 | ⁸Be bracket, `m8[1]` Helm / `m8[2]` Soldner; `v_bo8` and WKB use `m8[2]` | 91 | tuple, both elements |
| **L1871** | **Hoyle V_BO** | **15** | **tuple, element 0 (Soldner)** |
| L1938 | A ≤ 7 axial GCM (`run_ax_z3`: ²H, ³H, ³He, ⁷Li, ⁷Be) | 399 | `rot_only` (1 − f̄) |
| L2054 / L2058 | ⁶Li | 1680 / 1680 | `rot_only` / tuple |

Stages 3–4 (⁹Be through ¹⁴N, including `e12_gs`) do not call it. Two checks confirm that the
live Hoyle curve uses the Soldner element:

- Recomputing V_BO on `r8_h` with element 0 reproduces the pushed `v2a` with a maximum
  difference of **0.0** (bitwise).
- Using element 1 (Helmholtz) changes it by up to 3.27 MeV.

The subtracted constant is `v2a_raw[-1]` = 5.56018 MeV, and e2_4/12.42 fm = 0.463757 MeV.
This is exactly the per-pair offset Binyamin names.

## 3. Binyamin's V_BO points (#106), evaluated at exactly his R

We evaluated the same J = 0 dumbbell energies with the 16+16 β grid used in the code.
"Coulomb join" means V = raw − (raw(12.42) − 4αħc/12.42), the `v_bo8` convention of L1846.

| R (fm) | 1.50 | 3.00 | 4.20 | 7.50 | 10.50 |
|---|---:|---:|---:|---:|---:|
| Soldner, his quote | +9.06 | −0.25 | −2.43 | +0.20 | +0.48 |
| Soldner, ours (Coulomb join) | +9.140 | −0.210 | −2.409 | +0.200 | +0.482 |
| Helmholtz, his quote | +12.33 | +1.27 | −1.94 | +0.20 | +0.48 |
| Helmholtz, ours (Coulomb join) | +12.407 | +1.315 | −1.925 | +0.202 | +0.482 |
| Soldner as pushed (zero at 12.42) | +8.676 | −0.673 | −2.873 | −0.264 | +0.018 |

- **Agreement:** 7.5 and 10.5 fm match to the quoted digit under both metrics.
- **Disagreement:**
  - At 1.50/3.00/4.20 fm ours is higher by +0.08/+0.04/+0.02 MeV (Soldner) and
    +0.08/+0.05/+0.01 MeV (Helmholtz). The pattern is the same for both.
  - It is not the anchor. Helmholtz and Soldner coincide at large R: they differ by < 1.4 keV
    beyond 7.7 fm and by 1.1 × 10⁻⁷ MeV at 12.42 fm.
  - It is not the β quadrature either: 16+16 vs 32+32 nodes changes R ≤ 12.42 fm by < 2 keV
    ([alpha-gas §1](alpha-gas.md)).
  - Our guess, unverified: his numbers come from the unpushed update.
- **Metric shift:** his quoted Soldner → Helmholtz shifts are +3.27/+1.52/+0.49 MeV at
  1.5/3.0/4.2 fm. Ours are +3.267/+1.525/+0.484, matching to 0.01 MeV.

## 4. Four variants, one rule, plus diagnostics

**Rule, fixed before any variant was run:** eigenvalue index 1 of `h_hyp`, as at L1905, on the
unchanged grid:

- 180 hyperradial points, step 12.5/180 fm, box 12.5 fm;
- 40-node θ quadrature;
- the 15-point `r8_h` V_BO mesh.

**Patch (ours):** [m04-hoyle-coulomb-k2.patch](../patches/m04-hoyle-coulomb-k2.patch). It is
applied at runtime by [m04_two_revision.py](../machines/m04_two_revision.py); `repos/` is
untouched.

- **Coulomb tail fix:**
  - `v2a -= v2a[-1] - e2_4/r8_h[-1]`, as Binyamin states.
  - Also, beyond 12.42 fm the pair potential is e2_4/r instead of 0, the same join the ⁸Be WKB
    block already uses (L1852). The shift alone leaves the potential discontinuous. A
    shift-only variant is reported below.
- **K = 2 removal:** `k_modes = (0, 4, 6)`. The basis functions keep upstream's form,
  sin(2(K/2+1)θ).

Energies are relative to the model's own 3α threshold, 3E_α = −84.7297 MeV. The model's
E(¹²C g.s.) is −92.2883 MeV.

| Variant | Gordon | Coul. shift | Tail > 12.42 fm | K | eig 0 | **eig 1 (rule)** | eig 2 | Ex (rule) |
|---|---|---|---|---|---:|---:|---:|---:|
| control | Soldner | no | 0 | 0,2,4,6 | −1.699 | **−0.092** | +1.522 | 7.466 |
| coul | Soldner | yes | Coulomb | 0,2,4,6 | −0.308 | **+1.299** | +2.890 | 8.858 |
| nok2 | Soldner | no | 0 | 0,4,6 | −1.285 | **+0.759** | +3.106 | 8.317 |
| both | Soldner | yes | Coulomb | 0,4,6 | +0.106 | **+2.137** | +4.448 | 9.696 |
| *coul, shift only* | Soldner | yes | 0 | 0,2,4,6 | −0.309 | +1.297 | +2.519 | 8.856 |
| *both, shift only* | Soldner | yes | 0 | 0,4,6 | +0.098 | +1.976 | +4.058 | 9.535 |
| *Helmholtz only* | Helmholtz | no | 0 | 0,2,4,6 | −0.720 | +0.744 | +1.712 | 8.303 |
| *coul + Helm* | Helmholtz | yes | Coulomb | 0,2,4,6 | +0.671 | +2.135 | +3.073 | 9.694 |
| *nok2 + Helm* | Helmholtz | no | 0 | 0,4,6 | −0.459 | +1.375 | +3.510 | 8.934 |
| *both + Helmholtz* | Helmholtz | yes | Coulomb | 0,4,6 | +0.931 | +2.754 | +4.848 | 10.312 |

Italic rows are diagnostics. The Helmholtz rows are the fifth and sixth variants (Helmholtz
only; Helmholtz + both fixes), applying #103 Q1 to the Hoyle V_BO only. The A ≤ 7 GCM already
uses the `rot_only` path.

**Box stability.** [m04_hoyle_box.py](../machines/m04_hoyle_box.py) reuses the saved V_BO and
keeps the step, growing only the box. Levels below are eig 0 / eig 1, in MeV vs 3α:

| Variant | 12.5 fm | 20 fm | 30 fm | 40 fm |
|---|---|---|---|---|
| control | −1.699 / −0.092 | −1.708 / −0.568 | −1.708 / −0.633 | −1.708 / −0.634 |
| coul | −0.308 / +1.299 | −0.317 / +0.821 | −0.317 / +0.751 | −0.317 / +0.631 |
| nok2 | −1.285 / +0.759 | −1.292 / −0.012 | −1.292 / −0.188 | −1.292 / −0.207 |
| both | **+0.106** / +2.137 | **+0.098** / +1.213 | **+0.098** / +0.909 | **+0.098** / +0.749 |
| both + Helmholtz | +0.931 / +2.754 | +0.882 / +1.527 | +0.879 / +1.042 | +0.757 / +0.879 |

- **Control:** the rule's level is bound in the box at −0.09 MeV. At 40 fm it settles at
  −0.634 MeV, matching the 40-fm entry in [alpha-gas §2](alpha-gas.md). The as-pushed "Hoyle"
  value is therefore a box artefact of a potential with no Coulomb tail, as found at `d2bda8d`.
- **both:** the lowest level is stable to 1 keV from 20 to 40 fm, a narrow state behind the
  restored Coulomb barrier at +0.098 MeV. The rule's level is continuum.
- **both + Helmholtz:** no level is stable at 40 fm. The lowest drifts from +0.88 to +0.76 MeV,
  a likely avoided crossing with the continuum. Resolving it would need a larger box or a CAP.
  This was not done.

## 5. Run receipts

| | |
|---|---|
| Host | `cake` (Apple M4, arm64), Python 3.14.10, NumPy 2.5.4, SciPy 1.18.1 |
| Command | `tools/ilk-remote --lane nuclear-m04-worker cake -- ilk-python -B nuclear/theory/machines/m04_two_revision.py --out …` |
| Start | 2026-12-07T08:57:02Z |
| Wall | 2815.5 s upstream `main()` (under the profiler hook), 5.3 s V_BO recompute; 2822.1 s total |
| Peak RSS | 6435 MiB (`ru_maxrss`) |
| Upstream sha256 | `de3fe4ec2aefd217d82a1b4f84f5b6d2501e087609b0562ddb8044cffdbcd9d1` |
| Raw | [run-01ada1f-cake.json](m04-work/run-01ada1f-cake.json), [log](m04-work/run-01ada1f-cake.log) (full M04 stdout) |
| Box diagnostic | gold via `tools/gold-slot`, 17.7 s; [hoyle-box-gold.json](m04-work/hoyle-box-gold.json) |

- The first attempt was on `tosh`. `/usr/bin/time` was missing, and the host then went
  unreachable (ssh timeout). Nothing from tosh is used.
- The `d2bda8d` comparison uses the existing cake receipt (1975 s wall, 2026-12-06), not a new
  run.

## 6. Note left upstream

The pushed code (05:26Z) predates the 07:33Z reply that promises "both fixes + pure Helmholtz …
in the M04 update". This is not a contradiction of the reply, but the code at upstream HEAD
still contains both acknowledged bugs. Under its own selection rule, the fixed Hamiltonian no
longer yields the quoted 7.466 MeV. A [short comment](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7478133518)
was posted on #106 with the line citations,
the four rule-fixed energies, the box-stability finding, the V_BO mismatch at R ≤ 4.2 fm, and
one question: which state does the update select?

## 7. Open

- What selection rule the promised M04 update uses, and whether its V_BO is the curve quoted in
  #106.
- Helmholtz + both fixes has no box-stable level at 40 fm. A CAP or a larger box would settle it.
- The 1D θ basis sin(2(K/2+1)θ) with a single pair coordinate √2 ρ sin θ, weighted ×3, is
  upstream's simplification. We did not test it against a symmetrized hyperspherical basis here.
  The [PHEM solve](alpha-gas.md) is the independent check, and it gives +0.372 MeV on the
  Coulomb-joined Soldner curve.
