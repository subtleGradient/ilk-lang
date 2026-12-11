# Preregistration: the shatter model

Frozen 2026-12-11 before any sweep run. The sha256 of this file is recorded in [task-shatter-prereg](../../.tasks/task-shatter-prereg.md). It changes only by dated amendments at the end of [SHATTER-LEDGER.md](SHATTER-LEDGER.md), each saying what had been seen. UNRATIFIED.

**Seen before freezing:**
- rung 0, G1 and attacks 1–3 ([CAVITY-RESULTS.md](CAVITY-RESULTS.md));
- the paper checks, including the sheath check on closed loops ([SHATTER-PAPER.md](SHATTER-PAPER.md));
- the known-answer checks of the compressible 1D code (`shatter/receipts/check1d.json`).

No sweep run, and no evidence run of any kind.

## 1. What is frozen by reference

These are frozen as written at commit `8a856c1`:

| File | sha256 (first 16) | Sections |
|---|---|---|
| [SHATTER-PLAN.md](SHATTER-PLAN.md) | `f79d6ac7905ed2d8` | §1 axioms; §2 axes and declared ranges; §3 scorecard: targets, dev/holdout split, tolerances (5 %; H4 20 %; "near" 30 %), knob rule (kept: m ≥ k + 2 with E1; gate: m ≥ k + 3 and all controls; pass: 3 holdout matches incl. H1 or H6, and H2), holdout custody and log; §6 controls, planted targets, stop rules |
| [COLLIDER-PLAN.md](COLLIDER-PLAN.md) | `8c8dcdc85fc5b740` | §1 evidence and planted labels, N axes, the genericity check; §2 the generic ensemble and seed blocks with the fresh-seed rule; §3 detection, books (1 %), the recurrence rule for a species; §4 razors E1–E10 and kill rules; §5 the scheduler and its stop rules; §6 recipes, determinism check, tiers, flag and eviction rules |

The axis values and their status (his, his read by us, ours, tweak) are in [SHATTER-LEDGER.md](SHATTER-LEDGER.md) §2–3. Where the ledger corrects the plan (the constant-sound-speed law, NG's law, L9, L10), the ledger wins.

## 2. Holdout custody

Targets H1 to H7 are evaluated only by the orchestrator, at a gate, from stored runs. The search never computes them and never tunes with them in view. Any look at a holdout target is logged in `report/holdout-log.md` with who, when, which runs and why. A planted wrong target (§4) is scored by the search like any dev target.

## 3. Stage S1: the 1D line probes, labelled `planted`

These runs start from a planted hollow vortex. By COLLIDER-PLAN §1 they kill nothing and score nothing: they give the scheduler priors and check the instruments.

**Code:** `shatter/core1d.py` at the commit recorded in each run.

**Variants (first sweep).** Two bases, then one axis at a time from each:
- **Base A, his defaults:** constant-K pressure law, ambient P_c/ρc² = ½, α_s loaded by the pressure (P_static/P_c), state test De = α/α_s ≥ 1, broken medium by law T, healing at once, his t_r, his μ_s, his α.
- **Base B, the day's survivor:** as A, with α_s loaded by all swirl as shear.
- **Axis values varied:**
  - test: cav, rate, Tresca k ∈ {½, 1, 2}; De* ∈ {0.5, 2};
  - load: shear, dh, vort;
  - broken: Y, Q, N, and I, H14, K as controls;
  - heal: 0.1, 1, 10 t_r, never;
  - t_r × {¼, ½, 2, 4}, place, none;
  - μ × {½, 2};
  - pressure law S, Q;
  - ambient 0.4, 0.6;
  - α ∈ {1/100, 1/200}.

**Per variant:**
- sizes a₀/(c t_r) ∈ {0.01, 0.0745 (neutron r_c), 0.3, 1, 3, 10, 30, 137.04 (electron r_c,e), 300};
- at the neutron and electron sizes, also a start off balance with the swirl × ½ and × 2;
- at each size and pressure law, an ideal control (μ = 0).

**Numerics:** 600 shells from the wall to 1000 a₀, the first a₀/40 wide; CFL 0.4; artificial viscosity c_q = 1. Each persisting variant is re-run at 1200 shells and at c_q = 2. A class that changes with either is labelled `engine-dependent`.

**Persistence**, at each size, over 300 turns of the wall (one turn = 2π a₀/u_wall):
- **dies:** G = wall circulation over its start falls below 0.5, or the cavity closes (a < a₀/100). The run stops there.
- **persists:** over turns 100 to 300, each of the following has a fitted exponential half-life above 10⁵ turns, or a loss rate within twice the ideal control's: G; the swirl energy within 5 a₀; the angular impulse within 5 a₀; the outer radius of the broken region, if there is one.
- **slowly dying:** anything between.
- **void:** the energy books (total + booked losses + work through the outer boundary − start) exceed 1 % of the starting swirl energy.

**Tolerances from the checks:**
- the ideal compressible hollow vortex holds its radius to 4e-5 (law K) and 7e-5 (law S) over 50 turns, and to 9e-3 for law Q, where the density goes to zero at the wall (first order);
- the ideal control loses no circulation at all, because the scheme is Lagrangian;
- the kill at v_s matches the incompressible code to 0.005 in G;
- with breaking, the books close to 3e-6;
- a re-run from a checkpoint is bit for bit.

The 1 % book limit and the thresholds above are 100 times or more above these.

**Determinism and recording, every run:**
- amtstream with the recipe (commit, upstream `02617fb`, variant, size, start, numerics, host, precision) and its sha256;
- scalars every turn, an event log, and profiles at 16 frames;
- the full state at turns 100 and 105, or at half and half plus 5 of a run that stops early.
- At the end, the runner re-runs turns 100 to 105 from the first checkpoint and requires the state to be equal bit for bit. A mismatch makes the run void.

**What the sweep reports (priors, not scores):**
- per variant, k (axes off his value: SHATTER-PLAN §3) and the sizes at which it persists;
- three pattern flags:
  - **two scales:** persists at both 0.0745 and 137.04;
  - **size selection:** persists at a size and dies at both scanned neighbours;
  - **circulation selection:** persists at balance and dies at × ½ and × 2.
- **Planted wrong target:** before the sweep, one size drawn uniformly in log from [50, 500] (Python `random.Random(20261211).uniform` on the log) is added to the scan: **152.197**. "Size selection" is counted at it as at 137.04. If it is flagged as often as 137.04, the flag carries no information about his constant, and the report says so.

**Go or no-go after S1:** reported to the orchestrator, who decides.
- SHATTER-PLAN §7's three cases are reported as written.
- By COLLIDER-PLAN §7 they are information only: the stop rules are E1 and E3 on evidence runs.
- A 1D result that only a probe shows (two scales, a selected size or circulation) is a prior for the scheduler and enters no table of results.

## 4. Later stages

Each later stage (2D planar, axisymmetric, 3D, collider) adds its numerical pass marks by amendment before its first run: grid floors from its own known-answer checks, detection thresholds, and razor pass marks in numbers. The rules of §1 and §2 hold throughout.
