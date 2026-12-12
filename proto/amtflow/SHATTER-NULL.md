# The selection null: how often does the search find a species that isn't there?

2026-12-12, UNRATIFIED. Task [task-shatter-null](../../.tasks/task-shatter-null.md), prompted by [REVIEW-ASTRA.md](REVIEW-ASTRA.md) (lines 13 and 104). **Frozen before any replay:** §1–§4 below were committed before [shatter/nullmock.py](shatter/nullmock.py) was run, and the receipt names that commit. Mock dev targets only; H1–H7 are never used, never looked at.

The species pipeline itself (detector, clustering, scheduler) is not built yet. This calibrates the **rule** of [COLLIDER-PLAN.md](COLLIDER-PLAN.md) §3 through a toy interface: mock catalogues stand in for detected structures, and the same selection, recurrence and scoring code will be run on the real catalogue. When the real pipeline exists, this replay is repeated through it before any species is scored.

## 1. The mock search

The design mirrors the 2D ensemble of SA-1/SA-2: 4 variants (A and B, each under `cut = any` and `cut = broken`) × 230 cells (14 family settings; Mach 0.1–1.2 or six G6 pulses; scales l = 0.01–100 c t_r). The full design adds 2 seed blocks × 2 grids (128, 256) × 2 limiter settings (minmod, MC), 7360 runs per catalogue.

**Structures per run:** Poisson with mean λ. Each structure has dimensionless features:
- size a = Γ/(2πc · c t_r);
- spin s = S/(MΓ);
- moment g = g/2;
- mass M in units of the run's own energy scale.

The search then applies the same exclusions as the real one:
- **measurement floor:** a void under 4 cells of radius is not catalogued (dx = 8l/N);
- **censoring:** each structure has a lifetime. It is catalogued as persistent only if that lifetime passes 10 τ_R within the horizon of 100 l/c. Otherwise it is censored (window not complete) or dead.

**Correlations the real search has:**
- **Deterministic starts:** G6 has no random phase, so its seed blocks are the same start and give identical structures. Mirror images are the same start too. They count once.
- **Grid repeats:** the same start at 128 and 256 cells gives the same structures, with features moved by a relative 1 % (sd).
- **Limiter repeats:** moved by 2 % (sd).
- **Scale-tied features:** a structure's size follows the flow length it came from, log₁₀ a = log₁₀ l + U(−1.5, 0). This is the review's worry: a size can be built in by the choice of scales.

**Catalogues:**
- **N, continuous null:** the features above, continuous: s lognormal (median 0.1, σ 0.5 in ln), g lognormal (median 1, σ 0.3), M lognormal (median 1, σ 1). The persistent share is 0.3. λ ∈ {0.1, 1, 3}: 1000 catalogues each.
- **F, known discrete family:** N at λ = 1, plus one species in variant 0 only. It has fixed features (a = 3.0, s = 0.08, g = 1.0, M = 2.0, each with 0.5 % scatter). It appears in a share q of that variant's starts that can hold it (a < 2l, so the void fits the box), persists with probability 0.8, and has the same floor, censoring, grid and limiter repeats. The floor then decides at which grids it is seen. q ∈ {0.01, 0.03, 0.1}: 500 catalogues each.

## 2. The selection (the rule under test, as COLLIDER-PLAN §3 reads)

- **Features:** log a, log s, log g, log M. "Within 5 %" means every member is within ±5 % of the cluster's median in every feature.
- **Clustering (primary, frozen):** greedy densest window. Take the persistent structure with the most others within its ±5 % box, make the cluster of those whose features are within 5 % of that group's median, remove them, and repeat while a seed has at least 3 members.
- **Single linkage at 5 %** (chained) is reported as a secondary reading only.
- **Candidate species** (per variant): a cluster whose members come from at least 3 **distinct starts**, from at least 2 families, at least 2 Mach numbers and both seed blocks. It must include members at both grids and under both limiters. A start is (family setting, Mach, scale, seed block) after de-duplication. Grid and limiter repeats of one start are one start.
- **Loose reading** (secondary, as the plan's words allow): grid and limiter repeats count as separate runs.

## 3. Scoring against mock targets

- **Mock dev targets:** per catalogue, 4 fresh values: size log-uniform on [0.01, 300], spin log-uniform on [0.01, 1], moment uniform on [0.5, 2], mass ratio log-uniform on [2, 1000]. They are fresh for each catalogue, so no target is reused.
- **A hit:** a species whose median is within 5 % of a target. For a mass ratio, two species whose median masses are in that ratio within 5 %.
- **No rescaling is allowed** beyond the unit map c t_r. The best score over one free global length factor is reported beside it, to show what a rescaling would buy.
- **Best over variants:** the catalogue's score is the largest number of hits of any one variant, as a report would quote it.

## 4. The adaptive replay and its cost-matched random baseline

The real scheduler is not built. The toy replays its shape:
1. **Stage 1:** seed block 0 at grid 128, MC, every cell, every variant.
2. **Confirm:** cells where stage 1 catalogued a persistent structure get their confirmations (block 1, grid 256, minmod), and an extra 10 % of confirmations goes to cells drawn uniformly at random (the random share).
3. **Stop:** after one pass.

**The baseline** draws the same number of runs uniformly from the full design. Both are scored by §2 and §3.

**Acceptance, frozen:**
- **False species:** at most 5 % of N catalogues may hold one or more species in any variant (familywise, best over variants), at every λ.
- **Power:** at q = 0.03, the family is found as a species in at least 80 % of F catalogues.
- **Best score:** the 95th percentile of the null's best-over-variants score is the bar a real score must exceed.

If the rule fails, the failure and the smallest change that would pass are reported. The change itself needs a dated amendment, and it is calibrated again on fresh catalogue seeds.

**Seeds:** numpy `default_rng([2026, 1212, catalogue kind, λ or q index, catalogue number])`. Trial budget: 3000 N + 1500 F catalogues, each scored for both clusterings and both readings, under full design and under the adaptive and random replays.

## 5. Amendment N-1 (2026-12-12 12:46 EST, after reading the §1–§4 replay, before running this)

The frozen design clusters on four features, but a 2D run measures only two of them: size and mass. Spin S/(MΓ) and the moment need 3D, so a 2D catalogue has fewer features and more chance coincidences.

- **The change:** the replay is repeated with clustering and scoring on (log a, log M) only. The targets become size and mass ratio, so the best score is out of 2.
- **Fresh catalogue seeds:** a fifth seed element, 2.
- **Unchanged:** everything else, including the acceptance marks.

## 6. Results

Receipts: [nullmock.json](shatter/receipts/nullmock.json) (§1–§4, four features) and [nullmock-N1.json](shatter/receipts/nullmock-N1.json) (N-1, two features, as 2D measures).
- **Catalogues:** 1000 N per λ and 500 F per q, each read three ways: full design, adaptive replay, and cost-matched random (about 1730 runs at λ = 1, against 7360 for the full design).
- **Rates:** fractions of catalogues. With 1000 catalogues, 0/1000 has a one-sided 95 % bound of 0.3 %.
- **Clustering:** greedy is shown. Single linkage gave the same as greedy-strict to within 0.4 % in every row.

**False species, familywise, null catalogues** (bar: at most 5 % at every λ):

| | features | λ = 0.1 | λ = 1 | λ = 3 |
|---|---|---|---|---|
| strict, full design | 4 | 0 | 0 | 0 |
| loose, full design | 4 | 0 | 1.2 % | **9.6 %** |
| strict, full design | **2 (2D)** | 0 | 4.6 % | **67.5 %** (1.09 false species a catalogue) |
| strict, adaptive | 2 | 0 | 0.4 % | **24 %** |
| strict, random (cost-matched) | 2 | 0 | 0.3 % | **30 %** |
| loose, full design | 2 | 1.5 % | **81 %** | **100 %** (13.5 a catalogue) |

**Power: the planted family found as a species, F catalogues** (bar: at least 80 % at q = 0.03):

| strict | features | q = 0.01 | q = 0.03 | q = 0.1 |
|---|---|---|---|---|
| full design | 4 | 1.4 % | **24 %** | 91 % |
| adaptive | 4 | 0.2 % | 4.2 % | 43 % |
| random (cost-matched) | 4 | 0.2 % | 9.0 % | 67 % |
| full design | 2 | 2.6 % | **28 %** | 95 % |

**Best score against mock targets:** the 95th percentile of the null's best-over-variants score is 0 in every strict row. With one free length factor it reaches 1 of 2 at λ = 3, strict, two features. In the loose reading at λ = 3 it reaches 2 of 2: a null catalogue then matches both mock targets in 5 % of catalogues once a length factor is free.

**Verdict, against the frozen marks:**
- **The species rule of COLLIDER-PLAN §3 fails calibration for 2D.** With the two features a plane can measure, null catalogues make false species 67 % of the time at three persistent-capable structures a run (λ = 3), and 4.6 % at λ = 1.
- **The loose reading fails everywhere above λ = 0.1.** It must not be used.
- **Power fails at q = 0.03 under every reading.** The floor is the bottleneck: a size is resolvable only within about one decade of the flow scale, so few starts can hold any one species.
- **The adaptive shape is worse than random.** Gating confirmations on one coarse first run finds the planted family less often than cost-matched random runs, at every q (4 % against 9 % at q = 0.03).

**Limit on inference, as things stand:**
- **No 2D cluster may be called a species** while the catalogue holds more than about one persistent-capable structure a run.
- **A 2D null** ("no species") excludes only species that form in at least about 10 % of the starts able to hold them (91–95 % recovery at q = 0.1, full design).
- **This mock assumes** continuous scale-tied features and independent starts. A real catalogue with correlated debris would do worse.

**Smallest changes that might pass (PROPOSED; each needs a dated amendment and a fresh calibration before use):**
1. **Scale invariance as a criterion.** A species must recur at two flow scales l whose ratio is at least 10, with its size in c t_r unchanged. Scale-tied debris moves with l, and a real species does not. This is the physical meaning of a species in his units.
2. **Tighter feature tolerance** (2 %) with at least 5 distinct starts.
3. **Ungated confirmations** (seed and grid repeats chosen uniformly, not gated on the coarse run), and more scales per decade to raise power.
