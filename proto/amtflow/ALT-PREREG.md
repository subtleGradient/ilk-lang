# Preregistration: the alternatives' first three runs

Frozen 2026-12-11 before any run of the alternatives, evidence or known-answer. The sha256 of this file is recorded in [task-alt-prereg](../../.tasks/task-alt-prereg.md). It changes only by dated amendments in §7, each saying what had been seen. UNRATIFIED.

**Seen before freezing:** [ALTERNATIVES.md](ALTERNATIVES.md) at `be27b71`; the clebsch package's earlier planted-knot runs ([clebsch README](../clebsch/README.md)); its spec's free dynamics, read (§4.1). No run of any alternative. Nothing from S1 beyond what the plans already say.

## 1. What is taken over unchanged

- **Objective, lexicographic:** reality razors first, then the distance of [ALTERNATIVES.md](ALTERNATIVES.md) §3. A path is compared on distance only among paths that have passed every razor run so far. Distance never buys back a razor.
- **From [SHATTER-PREREG.md](SHATTER-PREREG.md):** the scorecard, dev/holdout split, tolerances and knob rule; holdout custody (H1–H7 evaluated only by the orchestrator at a gate). **No run here computes, prints or stores any holdout quantity.** No mass ratio, moment or charge radius is evaluated.
- **From [COLLIDER-PLAN.md](COLLIDER-PLAN.md):** labels `evidence` / `planted` (and here `known-answer`, §2); the genericity check at t = 0; books to 1 %; seed blocks of 8, block 0 for development; recipes at T0, summaries at T1, T2 only by the flag rule; razors only kill, and a kill reproduces at a second grid (and, for evidence media, a second seed block before it enters the razor map).
- **A new constant is a knob.** Each path's new constants are listed in [ALT-LEDGER.md](ALT-LEDGER.md) with their distance cost before its first run.

## 2. Labels

| Label | Starts from | May | May not |
|---|---|---|---|
| `known-answer` | generic fields in a medium whose answers are known (run 1) | validate a razor instrument: it must say yes where the answer is yes, and no where it is no | stand for a candidate universe |
| `planted` | any planted shape, boost or wave | check code and instruments; give priors | kill, count as a species, score |
| `evidence` | the generic ensemble of the path, checked generic at t = 0 | decide a razor for that path | — |
| `prep` | an evidence start, damped for a declared time (run 3 only) | cool the field before the evidence stage | count as evidence itself |

## 3. The reality razors as instruments

Marks are the same in every run that applies them. "Floor" is the same quantity measured on the medium's own known-answer or planted control at the same grid and step.

| | Razor | Instrument and pass mark |
|---|---|---|
| RR1 | persists | total energy books close to 1 % (to 1e-6 relative where the scheme is symplectic, float64); each tracked species' rest energy has no trend: fitted \|d ln E_rest/dt\| × (tracked time) < 1 %, and below 3 × floor |
| RR2 | whole steps, all alike | every detected structure's charge within 1 % of a nonzero integer (or an integer multiple of the medium's step); rest energies (or core sizes) of one kind from different seeds agree within 2 % (5 % for core sizes in 2D) |
| RR3 | mirror pairs | the mirror of a species is a species of opposite charge with rest energy (or core size) equal within 2 %; in mirrored-start runs, charge counts are swapped exactly before chaos sets in (first 10 time units) |
| RR4 | charge books; pairs | net charge constant in every frame (integer instruments exactly; FFT instruments within 0.05); every change in the counts of + and − structures is by equal amounts (pair birth or annihilation) in ≥ 99 % of frames |
| RR5 | contraction and dilation | binned by speed \|v\|/c ∈ 0.3 ± 0.05, 0.6 ± 0.05, 0.9 ± 0.03: width × γ / width_rest and E / (γ E_rest) within 2 % of 1; an internal period, where one exists, / (γ P_rest) within 2 %. A bin needs ≥ 5 measurements; else it is undecided |
| RR6 | no ether from inside | (a) a free isolated species keeps its speed: \|Δv\| < 0.005 c over 50 time units; (b) the inside observer's two-way light time over a species-built rod, in species-built clock units, is the same moving and at rest within 2 % (computed from the measured RR5 widths and periods and the measured wave speeds fore and aft) |
| RR7 | waves at the limiting speed | small waves have one limiting group speed, equal to the speed that limits species, within 1 %; transverse, two polarisations (n/a in 1D and for a scalar) |
| RR8 | spin ½ | on paper only here |
| RR9 | 1/r² | not run here |
| RR10 | isotropy | the same start turned by 90° on the grid gives the same counts and energies within the chaos floor (2D, 3D) |

A razor result is `killed`, `survived` or `undecided`. A known-answer run tests the instrument: it is `validated` when the razor returns the known answer within its mark at two grids and two steps.

## 4. The three runs

### 4.1 Run 1: the razor bench (P1), `known-answer`

**Medium:** φ_tt − c²φ_xx + ω₀² sin φ = 0, c = ω₀ = 1 (kink width 1, rest energy 8), periodic line, float64, pseudo-spectral Laplacian, velocity Verlet.

**Two deliberately broken media**, the "no" cases, same code and starts:
- **B1 drag:** + η φ_t with η = 0.01. Expected: RR1 and RR6(a) say no.
- **B2 two speeds:** + ℓ² φ_xxxx with ℓ = 0.5 (energy-conserving, Lorentz broken). Expected: RR1 yes; RR5 and RR7 say no.

**Grids and steps:** L = 409.6; N = 8192 (dx = 0.05) with dt = 0.02 and 0.01; N = 16384 with dt = 0.01. T = 400, frames every 0.5.

**Starts (G1 in 1D):** φ and φ_t independent Gaussian random fields with spectrum E(k) ∝ k⁴ exp(−2k²/k₀²), k₀ = 0.5, zero mean, so the net winding is 0; rms φ = A·2π with A ∈ {0.5, 1, 2, 4, 8}; rms φ_t = A·2π·k₀. Seeds 0–7 (block 0). No kink is put in: the genericity check is that the start's winding is 0 and the field has no plateau at 2πm over more than 3 widths with a step to 2π(m ± 1) (a kink-like shape) beyond what the random field's own statistics give; recorded, not tuned.

**Push (secondary, `planted`):** for an RR5 bin left undecided by the free ensemble, a uniform drive F(t) = F₀ sin²(πt/t_p) for t < t_p, F₀ = 0.05, t_p = 40, added to the right side, then off; measurements only after it is off. This is a check, and it is labelled; it cannot validate a razor alone.

**Instruments:** kinks at half-integer crossings of φ/2π, charge = sign; tracked by nearest neighbour; isolated when no other crossing within 15 and the local background energy density below 1 % of the kink's peak; speed by a linear fit over 10 time units; width = ½∫ sin²(φ/2) dx over ± 8 around the kink; energy over ± 8, background subtracted from the ring [8, 16]. Breathers (zero-charge lumps with energy < 16, oscillating) give the internal period, compared with γ·2π/ω_b, where ω_b = √(1 − (E/(16γ))²); undecided if fewer than 5 per bin.

**Marks:** §3 as written. **The bench validates** RR1–RR6 (RR7's limiting speed) when SG passes each at both grids and steps, B1 is caught by RR1 and RR6(a), and B2 by RR5. A razor that SG passes and that also passes the broken medium it should catch is **not validated**, and is not used on a candidate until fixed.

### 4.2 Run 2: the phase fluid (P3), `evidence`

**Medium:** iψ_t = −½κ∇²ψ + (c²/κ)(|ψ|² − 1)ψ in 2D, periodic, split-step Fourier (Strang), complex64 on GPU with a float64 CPU reference run per cell. Units c = 1, c t_r = 1. One new constant: κ, as ξ = κ/c ∈ {0.1, 1, 10} c t_r.

**Grids:** box 16 c t_r; 512² (dx = 0.031) then 1024² for every outcome class found. dt = 0.25 min(dx, ξ)/c, and half that as the step check. T = 64 c t_r (four sound crossings).

**Starts (amended from ALTERNATIVES §5, see §6):** in a phase fluid any vorticity is a quantised vortex, so G1 (random swirl), G3 (jets with shear edges) and G5 (shear layer) cannot be started without putting vortices in. The representable families are run:
- **G2** random compression: θ a Gaussian random field, velocity κ∇θ with spectrum E(k) ∝ k⁴ exp(−2k²/k₀²), k₀ = 2π, rms speed M c; |ψ| = 1.
- **G4** impact: two slabs at ±M c along x, smooth (tanh, width 0.25) edges, zero mean velocity; phase noise 1e-3 at the interfaces.
- **G6** pressure pulse: |ψ|² = 1 + M·exp(−r²/σ²), σ = 1, at rest; cylindrical, and two pulses crossing (half the seeds each).
- M ∈ {0.3, 0.6, 0.9, 1.2}; seeds 0–7. 3 × 4 × 3 × 8 = 288 runs.

**Genericity at t = 0:** no plaquette with nonzero phase winding; min |ψ|² > 0.5.

**Instruments:** vortices are plaquettes with phase winding ±1 (exact integers); circulation on a loop of radius 4ξ (≥ 4 dx) from v = κ Im(ψ*∇ψ)/|ψ|²; core radius at |ψ|² = ½; holes = connected regions with |ψ|² < 0.05; tracked by nearest neighbour; frames every 0.5.

**Marks (COLLIDER E1–E6 here):**
- E1 breaks: some frame after t = 0 holds a hole. Dead if no hole in any run up to M = 1.2.
- E2 books: norm to 1e-5, energy to 1 %, momentum to 1 % of the start's rms momentum.
- E3 a hole outlives the flow that made it: a hole present for ≥ 30 time units after birth.
- E4 survivors spin: ≥ 90 % of holes that pass E3 carry winding ≠ 0.
- E5 kinds: the circulation histogram of persistent structures has gaps (support only at integer multiples of 2πκ within 1 %), the same in ≥ 2 families.
- E6 = RR4 for winding.
- RR2, RR3 (mirrored-start runs for seeds 0–1 of every cell), RR4, RR10 (90° turned start for seed 0) as §3.
- RR5, RR6 on paper and by one check: GP is Galilean. The check boosts a stored evidence state by e^{ivx/κ} (an exact symmetry) at v = 0.3, 0.6, 0.9 and measures species widths and sound-pulse speeds fore and aft. Expected killed.
- RR7: a scalar phase has sound only; killed on paper, confirmed by the Bogoliubov dispersion measured in a `planted` small-wave run.

**Relativistic form (M06),** ψ_tt in place of iψ_t: (1/c²)ψ_tt − ∇²ψ + (1/ξ²)(|ψ|² − 1)ψ = 0, leapfrog, same grids and starts (G2, G4 with ψ_t from the same flow). Marks as above plus RR5 on emergent vortices moving at the bin speeds. Run only after the GP batch.

### 4.3 Run 3: his Lagrangian as a director medium (P4)

**First check, before any evidence run (paper and `planted`):** is the package's free dynamics (`damp ≥ 0`) the wave equation of his action with one speed? Pass: its small waves and its nonlinear terms carry the same c, i.e. the equation is the Euler–Lagrange equation of a Lagrangian in which time derivatives enter Û's invariants with the c that limits space derivatives. If not, it is fixed (§4.3.1) and the fix checked before any evidence run.

**4.3.1 The fix, if needed** (reading HIS-R, in [ALT-LEDGER.md](ALT-LEDGER.md)): Û's indices run over spacetime, so the load and the vorticity invariant take their time components, with c = 1 in lattice units:
s₄ = Σᵢ|Dᵢn|² − |ṅ|², q₄ = Σ_{i<j}|Dᵢn × Dⱼn|² − Σᵢ ½(|ṅ(x) × Dᵢn|² + |ṅ(x + eᵢ) × Dᵢn|²), L = −h³ Σ_cells [f(ζ s₄)/ζ + q₄].
The cell's ṅ in s₄ is its origin point's. Integrated in (n, π) with RK4, π the conjugate momentum, ṅ from π by a pointwise 3 × 3 fixed-point solve, n renormalised. Checks (`planted`): the Hamiltonian is conserved to 1e-3 over 20 time units in float32 (1e-6 in float64); small waves along x, y and the diagonal have ω/k → 1 within 1 % at kh ≤ 0.3; a relaxed Q = 1 knot (from the package's planted ansatz) is still at rest after 20 time units with energy within 0.5 %; the same knot boosted analytically to 0.3c and 0.6c moves at its speed within 1 %, with E/γE₀ and width·γ/width₀ within 2 %. If hyperbolicity is lost (the kinetic 3 × 3 matrix not positive definite) the run stops and that is recorded.

**Evidence:** ζ ∈ {0.02, 0.05}, γ = 0, form 0, vacuum (0, 0, 1) on the boundary as in the package. Starts: m = e_z + A·w(x)·g(x), n = m/|m|, g three independent Gaussian random fields with spectrum k⁴ exp(−2k²/k₀²), k₀ = 2, unit rms; w a smooth window equal to 1 inside, 0 on the boundary; A ∈ {1, 2, 4} (the three energy levels); seeds 0–7. Box 9.45: N = 64 (h = 0.15), then the same fields at N = 96 (h = 0.1), generated from the same Fourier modes. A start whose largest load ζs exceeds 0.9 is recorded as past cavitation and not run. Mirrored starts (x → −x) for seeds 0–1.

**Stages:** `prep`: damping π̇ += −π for 10 time units; then `evidence`: free for 100 time units, frames every 1.

**Instruments:** total Hopf charge (the package's FFT diagnostic); textures = connected regions with n_z < −0.5 (the preimage of the antivacuum, dilated by 2 cells), each with its own Hopf charge by the same FFT formula on B masked to its region; energy per texture; planted checks: Q = 1, Q = 2 and a Q = 1 with its mirror image in one box are read as 1, 2 and (+1, −1) within 0.15.

**Marks:**
- E1 forms: a texture with |Q_texture| ≥ 0.5 at the end of `prep` in some run.
- E3 persists: such a texture keeps |Q| within 0.2 of its value and its energy within 5 % through the whole evidence stage.
- RR3: in mirrored starts total and texture charges flip sign, energies within 2 %.
- RR4: total Q constant through the evidence stage within 0.05; texture charges sum to the total within 0.15; textures born during the evidence stage come with opposite partners.
- Two grids: at 64³ and 96³ the same seed gives the same texture charges and energies within 5 %.
- The ensemble's net charge: mean total Q over seeds and mirrors is 0 within its standard error.
- RR5, RR6 on paper only here (by construction of §4.3.1), checked by the boosted planted knot; on evidence species only later.

## 5. Storage and hosts

T0 (recipe, scalars, events, structure tables) for every run, kept on tosh under `~/amtflow-data/alt/`; T1 (q16 fields at ≤ 128² or 64³, ≤ 64 frames) for runs that hold a structure; T2 none. Summaries to `proto/amtflow/alt/receipts/`. CPU runs niced 15 on at most 2 cores per host while S1 runs. GPU runs take the host's shared GPU lock: on tosh as the second slot (shared lock, standing back when the big-job flag is set or under 2.5 GB free), on cake in turns of ≤ 5 minutes when the lock is free. Nothing on gold.

## 6. Departures from ALTERNATIVES §5, decided before any run

- **Run 2 families:** G2, G4, G6 in place of G1, G3, G5, for the reason in §4.2. That a single-valued phase cannot carry a generic smooth swirl is itself recorded as a property of P3 (it constrains RR1-style persistence of anything that is not a quantised vortex).
- **Run 2 Mach range:** 0.3–1.2 in four steps, as written; 0.1 not run.
- **Run 3 kinetic term:** if §4.3's check fails, evidence runs use the fix, and the package's own dynamics is not used for evidence.

## 7. Amendments

The frozen text above has sha256 `f97b45ae…` (commit `50812bd`). Each amendment says what had been seen.

### A1 (2026-12-11), run 1 only, before any counted bench run

**Seen:** three smoke runs of `alt/sg_bench.py` on tosh, labelled `smoke`, not kept:
- SG, A = 2, seed 0, N = 8192, dt = 0.02, T = 100 in the periodic box as frozen: a dense gas of 145 kinks and 145 antikinks at the end, no kink isolated by 15, none quiet; energy drift −5.5e-5.
- Then with the design below, T = 400: SG and B2 at A = 2, seed 0 (113 kink measurements, rest energy 7.98, width × γ 0.997, free speeds ≤ 0.28; breather period ratio 1.003); B1 (medium dissipation 0.84 of H0); SG at A = 8 (no quiet kink measured).

**Why:** SG kinks pass through one another, so a periodic gas never thins; radiation never leaves a periodic box, so no kink is ever quiet. Verlet's energy error at these steps is O(dt²) and of order 1e-5, so a 1e-6 book mark measures the scheme, not the medium.

**Changes:**
1. **Start:** the G1 field (as frozen) multiplied by a window of half-width 50 with tanh edges of width 5, at the centre of the box; vacuum elsewhere. Net winding still 0.
2. **Sponge:** damping η_s(x) = 0.5 · ((40 − d)/40)² within d < 40 of the box ends, so radiation, and anything else, that reaches them leaves. Kinks and breathers are measured only within 145 of the centre.
3. **RR1 energy mark,** for every run: the books (H + medium dissipation + sponge absorption − H0)/H0 within 1e-3; the **medium's own dissipation** (the uniform η term, not the sponge) below 1e-6 of H0; species rest-energy trend as frozen. B1 is expected to fail the second.
4. **RR5 at 0.6c and 0.9c in the bench:** the push of §4.1 may populate these bins, with t_p ∈ {40, 100} (∫F ≈ 1 and 2.5, momentum 2π∫F), A ∈ {0.5, 1}, seeds 0–3, every medium and grid. A bench razor is validated if the instrument returns the known answer on SG at two grids and two steps and catches its broken medium, whatever accelerated the kink. **This applies to the bench only:** on a candidate medium, RR5 bins are filled only by free speeds from evidence runs.

### A2 (2026-12-11), run 2 numerics, before any counted run 2

**Seen:** smoke runs of `alt/phase2d.py` (`alt/smoke_p3.py`), T ≤ 16, seed 0, not kept:
- as frozen (box 16, 512², dt = 0.25 min(dx, ξ)), G4 M 0.9 and G6 M 1.2 at ξ = 0.1 filled the grid with 4e4–9e4 phase windings and the energy grew 30–8500-fold, in float64 as in float32. G2 and G4 at ξ = 1 and 10 were clean.
- With a smaller step, G6 at ξ = 0.1 in float64 kept its energy to 2e-7 at dt·ω_max = π/4, and at π/2 its high-k power grew from 4e-22 to 0.08 by t = 8: the split-step Fourier instability.
- Metal float32 loses 1–2 % of the norm over 16 time units (energy 3–8 %). With the norm restored every frame, energy drift is 0.4–2.3 %, and the vortex counts were the same as without it (G4 M 0.9 ξ 0.1: 222 at most, 42 at t = 16).
- Vortex counts seen: G4 M 0.9 ξ 0.1 up to 222, G2 M 1.2 ξ 0.1 up to 334; none at ξ = 1 (G4 M 1.2) or 10 (G2 M 1.2) by t = 8–16.

**Changes:**
1. **Step:** dt = min(0.25 min(dx, ξ)/c, dx²/(2πκ)).
2. **Grid per ξ** (box, level 0 N; level 1 doubles N): ξ = 0.1: box 8, 512² (dx = ξ/6.4); ξ = 1: box 16, 256²; ξ = 10: box 16, 128². The flow scale (k₀ = 2π) is resolved by at least 8 points everywhere. "Two grids" means levels 0 and 1.
3. **Precision:** evidence batches run in float32 on a GPU, with the global norm restored every frame and the largest correction logged (`normfix_max`). E2 (books) is judged on the float64 CPU reference (seed 0 of every cell at level 0, unchanged from §4.2). A float32 cell counts only if its seed-0 run agrees with the reference on the outcome class: broke or not; vortices formed or not; a vortex track of ≥ 30 or not.

### A3 (2026-12-11), run 1, the B2 integrator

**Seen:** B2 runs blew up to non-finite fields under velocity Verlet (ω_max·dt ≈ 20–40 with the ℓ²k⁴ term), and the crossing detector on the non-finite field exhausted memory on tosh (10 of our workers OOM-killed, nothing else) and probably hung cake. No B2 result was recorded. SG and B1 results already recorded are unaffected (their ω_max·dt ≈ 1.26 < 2).

**Change:** B2 is integrated by Strang splitting with its linear operator k² + ℓ²k⁴ rotated exactly in Fourier space, kicks by −sin φ, and the sponge as exp(−η dt/2) half-steps. Smoke: stable at both grids for T = 400. Every run now stops at the first non-finite value, or when crossings exceed N/10, and is recorded as a blow-up. Remote runs are capped at 4 GB of address space per process.

### A4 (2026-12-12), run 1: instrument fixes, re-validated on seed block 1

**Seen:** the whole bench on block 0 (`alt/receipts/sg-bench.json`, commit after this one). On SG, RR1's kink-trend (median |trend| 0.8–1.3 %) and books (1.3–3.7e-3) sat at their marks; RR3's median kink and antikink widths differed by 3 %; RR5's 0.6c bin read 0.973 in width and 0.977 in energy at the finer grids (0.3c and 0.9c passed). These are noise from radiation in the hot region, not answers: the mirrored-start check swapped exactly, and B1 was caught by its dissipation (0.91 of H0) and RR6(a), B2 by RR7 (group speed 13.3) and RR2 (rest-energy spread 10 %).

**Changes** (instruments only; media, starts and marks unchanged):
1. Kinks are measured only after they leave the hot region: |x − L/2| > 60 (and < 145 as before).
2. RR1's species trend is the signed mean over tracks of the fitted d ln E_rest/dt × tracked time (a loss does not average out; noise does), with its standard error reported.
3. Energy booked to the sponge and to drag by the trapezoid rule in time.
4. **Validation on seed block 1 (seeds 8–15),** every medium and grid, with mirrored starts for seeds 8–9 and pushes for seeds 8–11. Block 0's results stay as they are. A razor is validated only on block 1's outcome.

### A5 (2026-12-12), run 3: how the planted knot of the fix checks is relaxed

**Seen:** relaxing the package's Q = 1 ansatz with the covariant dynamics (damped) stalls by dt underflow at ζ = 0.05, directly or by continuation in ζ. The ansatz releases energy fast enough that ζ s₄ < −0.316, where f′(ζ s₄) < 0 and the kinetic matrix stops being positive: the covariant reading has a wall in the time direction as well as in space (|n_t|² ≤ |∇n|² + 0.316/ζ).

**Change:** the planted knot is relaxed as the package relaxes it, by arrested Newton flow on the static energy. The rest and boost checks then run under the covariant dynamics as frozen. Evidence runs are unchanged: their prep stage is the damped covariant dynamics, and a loss of hyperbolicity there is recorded as an event (§4.3.1).

### A6 (2026-12-12): Tom's rule, no fudge factors to avoid infinities; and the P4 audit

**Seen:** the rule ([proto/amtflow/AGENTS.md](AGENTS.md)); [REVIEW-ASTRA.md](REVIEW-ASTRA.md); the audit of `alt/` against both. Historical receipts are kept as they are. Their status:

| Item | Before | Now | Historical receipts |
|---|---|---|---|
| phase-fluid circulation | velocity divided by max(ρ, 1e-6) | current and density interpolated to the loop and divided there; ρ ≤ HOLE on the loop means unresolved (counted) | `circ` fields of every P3 receipt quarantined (diagnostic only) |
| phase-fluid float32 norm | restored every frame (A2) | no repair; a norm drift above 1e-3 (float32) or 1e-9 (float64) stops the batch as unresolved | the 144 GPU float32 runs (corrections up to 1.5e-4 per frame) quarantined; the 26 float64 references are clean apart from `circ` |
| bench γ | 1/√max(1e-12, 1 − v²) | a fitted \|v\| ≥ 1 is an invalid measurement, counted | none affected: 0 of 72 545 measurements had \|v\| ≥ 1 |
| diagnostic denominators | max(·, 1e-30) / 1e-300 | explicit zero cases (None) | none |
| director momentum solve | 4 fixed iterations | iterated to max\|Δu\| ≤ tol·max\|u\| (1e-12 in float64, 1e-6 in float32), else the lane stops unresolved | — |
| director hyperbolicity | the lower bound 2f′ − 4ζf″\|u\|² | the exact smallest tangent eigenvalue of the velocity Hessian; ≤ 0 stops the lane as unresolved | — |
| director lanes | one dead lane suppressed texture reads for all; inadmissible lanes were stepped | per-lane stops at the last valid state; inadmissible lanes never stepped; textures read every frame, including the end of prep | no evidence receipts existed |
| local Hopf charge | B masked, then used as is | the masked B projected to its divergence-free part; the dilation is the prereg's 2 cells (the code had 1 length unit) | — |
| persistence (E3) | `okp = True` on an empty track; compared with a fixed centroid | `p4classify.py`: complete coverage required, else undecided; tracked as it moves; planted tests | — |
| planted knot | ansatz past the wall (load 25.8 at R = 1); infinite energy accepted | R the first of 1, 1.25, 1.5, 2 with start load < 0.5, else unresolved; an infinite energy is a rise | the earlier fix-check receipts are void |
| exact limits kept | sin(Ωdt)/Ω → dt at Ω = 0; FFT k = 0 mode where every numerator is exactly zero | unchanged, documented | — |
| sponge (A1) | absorbing layer at the bench's ends | kept for the bench only (a declared open-boundary model, not a singularity device; measurements excluded there); a question for Tom | bench |
