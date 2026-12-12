# Alternatives: results of the first three runs so far

UNRATIFIED, 2026-12-12 (rewritten after [REVIEW-ASTRA.md](REVIEW-ASTRA.md), Tom's no-fudge rule ([AGENTS.md](AGENTS.md)) and the hosts' return). Marks: [ALT-PREREG.md](ALT-PREREG.md), frozen `f97b45ae…`, amendments A1–A6; departures: [ALT-LEDGER.md](ALT-LEDGER.md); charge: [ALT-CHARGE-MAP.md](ALT-CHARGE-MAP.md). Receipts in `alt/receipts/`. No holdout quantity was computed.

**Kinds of verdict.** *Analytic* (a theorem or exact symmetry about the medium, possibly backed by a planted check), *instrument* (does a razor return the known answer), and *evidence* (generic runs). An analytic result retires an interpretation; it is not a generic-run kill. Unknown is not a pass.

## The table

| Path | Razor | Verdict | Kind and evidence | Distance |
|---|---|---|---|---|
| P1 bench | RR1 persists | **not validated as frozen**: SG's books residual is 3.5e-3, 1.4e-3 and 1.4e-3 (mark 1e-3) on both blocks, so the composite says "no" on SG. Subtests that do separate: medium dissipation (SG 0, B2 0, B1 0.91) and breather rest-energy trend (SG 0.1–0.3 %, B1 27–84 %) | instrument; `sg-bench.json` (block 0), `sg-bench-a4.json` (block 1) | — |
| P1 | RR2 whole steps | validated on block 0 (SG ±1, spread 1.3 %; B2 flagged at 10 %); block 1 undecided (A4 leaves no kink at rest) | instrument | — |
| P1 | RR3 mirror | the mirrored-start subtest is exact (every block, medium and grid); the species-median subtest is not validated (3 % on SG, block 0) | instrument | — |
| P1 | RR4 books | yes-side only (exact); no broken case | instrument | — |
| P1 | RR5 contraction | **not validated**: block 0 SG off by 2.3–2.7 % at 0.6c; block 1 SG off in every bin (−3 %, +59–67 %, −4–6 %). Only the breather clock passes (0.3c, 1.002–1.004) | instrument | — |
| P1 | RR6a no drag | validated (SG \|Δv\| ≈ 1e-4; B1 0.022, every track) | instrument | — |
| P1 | RR6b light clock | null or false | instrument | — |
| P1 | RR7 one speed | validated at dt ≤ 0.01 (SG 1.0013; B2 13.3) | instrument | — |
| P3 phase fluid | RR7 | **killed** | analytic: a scalar has sound only, no transverse waves. Measured, at 256² and 512²: Bogoliubov ω(k) to 1e-4, group speed 1.01c rising to 5.1c | 16 |
| P3 | RR8 | killed | analytic: a scalar phase returns at 2π | 16 |
| P3 | RR2 in his charge | killed | analytic: no carrier of a surface degree (π₁ in 2D, lines in 3D) | 16 |
| P3 | RR5, RR6 | **undecided (earlier kill retracted)** | The planted check boosted the whole bath, which is Galilean symmetry and says nothing about a species moving relative to the bath. The γ² light-clock argument used fixed lab endpoints, not a comoving rod (REVIEW-ASTRA RR5–6). A test needs a species moving through the bath (the Jones–Roberts branch, E² − c²p²) | 16 |
| P3 | RR1–RR4, E1–E6 (circulation) | undecided; **deferred** | The 144 GPU float32 runs are quarantined (norm repair, A6). 26 float64 references are clean apart from their circulation field. Not resumed: the path is cut by RR7 | 16 |
| P4 director | first check | **the package's free dynamics is not the wave equation of his action** (waves at √2, no time components) | analytic + `p4-check.json` | — |
| P4 | small waves in vacuum | one speed for both tangent modes (ω/k_lat = 1.0000 along x, y and the diagonal) | planted, `p4-fixchecks` (GPU run, 2026-12-12) | 24.5 |
| P4 | RR7 light | **not shown (earlier pass retracted)**: the two tangent components are internal modes, not a vector response transverse to **k** | analytic | 24.5 |
| P4 | RR5 universal c | **fails for the A4-6 reading under any load** | analytic: in the great-circle sector the in-plane mode along a static load has v² = 1 + 2εf″/f′ > 1 (1.048 at ε 0.01, 1.384 at 0.1); time-like loads too, where the time coefficient f′ + 2εf″ vanishes at ε = −0.0844, before f′ does (−0.316). Numerical, director.py's own stepper, ε = 0.1, two grids and steps: pulses 1.379/1.396, standing waves 1.368; out-of-plane branch 0.646/0.662 (theory 0.668), tachyonic m² 0.67/0.83 (0.89); solve residual ≤ 3e-6. `p4-cones.json`. It retires the universal-c interpretation; it is not a generic-run kill | 24.5 |
| P4 | RR2, RR4 in **his** charge | **killed on paper for P4 as run** | analytic: his charge is the surface degree (CM l.808–812, NG l.497–511). A smooth director has degree 0 on every sphere, and below the wall P4 cannot hold a hedgehog core. The Hopf textures are neutral | 24.5 |
| P4 | RR3, RR4 in Hopf number | open (a neutral quantity) | evidence runs gated: planted fix checks running on tosh (CPU float64) | 24.5 |
| P4 | RR8 | conditional (Finkelstein–Rubinstein allows a fermionic quantization for odd H; it does not prove one) | analytic | 24.5 |

**Survivors ranked by distance:** none. P3 is cut by RR7 (and RR2, RR8 on paper). P4 as run is cut by RR2 in his charge, and its universal-c reading fails under load.

## Walls, and PROPOSED repairs with their distance cost

1. **A covariant cavitation wall is superluminal (P4).** In this class (L = −F(X), X = ∂_μn·∂^μn), the speed along a static load is v² = 1 + 2XF″/F′. A wall at finite load (F → +∞) needs F convex near it, so v > c there: **a spatial cavitation wall and one universal speed cannot both hold.** His own Lean lemma `lorentz_symmetry_broken` (FieldCalculus l.961) says a boost leaves the medium unchanged only at α_s = 1, which is consistent. PROPOSED, each a variant run beside his, not instead of it:
   - (a) **Keep his loaded rest frame:** distance +0 against his text. Reality cost: loaded regions (knot cores; the whole far field of any charge) carry signals faster than c. That has to face RR6/RR7 as an inside-observer effect, and probably fails wherever the vacuum is loaded.
   - (b) **A concave, Born–Infeld-type load with no spatial wall:** characteristics stay inside c. It loses the wall that held knots in [the clebsch package](../clebsch/README.md); `topological_phase_lock_cavitation` (w 8) and the α_s law H12–H15 (w 4) are dropped: **+12**.
   - (c) **Restrict the reading to weak loads:** useless, since knot cores reach a load of about 0.5.
2. **No electric charge in a smooth director (P4).** His charge needs holes. PROPOSED: a cavitated core with a boundary law (a new equation; he names the cores: +2), plus a far field where the S-load term does not see transverse director gradients, so that only F² (his A:A) carries a Coulomb 1/r. That changes his load law (w 4, s 1): **+6 in total**. Alternatively, a gauge field (P8, about +35). The question for Binyamin is in [ALT-CHARGE-MAP.md](ALT-CHARGE-MAP.md).
3. **The RR5 instrument (bench):** not validated after two blocks. It needs a shape gate (a profile fit that rejects composites) and a rest calibration that does not depend on which kinks enter a bin. Prospective amendment only; the frozen marks stay.
4. **Phase fluid:** sound only and Galilean. The ingredient remains a second component with transverse waves.

## What is running, and what waits

- **P4 planted fix checks** (CPU float64, tosh, nice 19): static energy and force against spec.py, vacuum waves, a relaxed knot at rest, boosts, and the texture calibrations (trivial, Q = 1, Q = 2, ±1 pair) gated by `p4gate.py`. Earlier receipts with the ansatz past the wall are void.
- **The sponge (A1) is for the bench only.** No physical inference is drawn from boundary-affected measurements (Tom, 2026-12-12).
- **Charge birth on paper:** [ALT-CHARGE-BIRTH.md](ALT-CHARGE-BIRTH.md) (OURS).
- **P4 evidence runs: not launched, and no large P3/P4 evidence runs are planned** (Tom, 2026-12-12). Their verdicts would speak only to neutral Hopf textures; the charge and cone results above go to the orchestrator first, as [task-alt-director-cones](../../.tasks/task-alt-director-cones.md) asks.
- **P3 evidence: deferred** (cut by RR7; REVIEW-ASTRA advises against a broad GP sweep).
