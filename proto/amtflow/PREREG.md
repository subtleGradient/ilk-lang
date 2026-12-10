# amtflow preregistration: proton against neutron in the AMT medium

**FROZEN.** Written 2026-12-10 before any campaign run. The sha256 of this file is recorded in [task-amtflow-plan](../../.tasks/task-amtflow-plan.md). Nothing here changes after the freeze. A correction goes in [PREREG-AMENDMENTS.md](PREREG-AMENDMENTS.md) (dated, with before, after and reason), and every run records the amendment set it ran under. A result obtained under an amendment made after seeing that result is labelled EXPLORATORY and cannot carry a verdict.

The equations, initial conditions and parameter values are in [GOVERNING.md](GOVERNING.md). The data products are in [REPORT-SHAPE.md](REPORT-SHAPE.md). The queue and the loop are in [PLAN.md](PLAN.md). If those files disagree with this one on a definition, a threshold or a control, this file wins.

Upstream: `repos/asymmetric-tensor` at `02617fb`. Sources are cited as NG (Nuclear Geometry.tex), CM (Cavitation Mechanics.tex), PP (Asymmetric Tensor Preprint.tex), CS (Cheat Sheet - Condensed.tex), with line numbers.

## 1. What is being tested

A flow experiment on single closed tubes in his medium: the neutron trefoil, the proton trefoil, and other lobe combinations. The question is whether the proton and neutron flows differ, by how much, and from which parameter the difference comes.

Both hypotheses are the user's. We try to break both. A third outcome, "undecided, because", is allowed and is expected to be common.

- **H0.** Proton and neutron flows are effectively the same.
- **H1.** They differ starkly. It has three separately judged parts:
  - **H1a.** The proton has much higher vorticity and shear than the neutron.
  - **H1b.** Most lobe combinations are short-lived, and their flow traces show why.
  - **H1c.** The proton is long-lived or stable, and the neutron less so.

## 2. Strata: a verdict is given per stratum, never pooled

His texts allow more than one reading of the medium and of the nucleon's flow. A difference that appears under one reading and not another is a finding about the reading. So each verdict is given for one stratum = (model level, flow reading, amplitude).

Model level ([GOVERNING.md](GOVERNING.md) §2):

| Level | Medium | Whose |
|---|---|---|
| M0 | incompressible Navier–Stokes, constant viscosity set by Re_Γ = Γ/ν ∈ {500, 2000} | OURS (Re is ours; the standard vortex-knot regime) |
| M1 | the same with his viscosity ν = ħ/2M, so Re_Γ = 4π (CM l.1042). Variant M1b: ν = α c r_e, Re_Γ = 64.2 (CM l.829) | HIS |
| M2 | M1 with his compliance throttle ν_eff = α_s ν, α_s² = 1 − Ma² − M_s² (CM l.199, l.1031) | HIS, with OURS reading of Ma and M_s |
| M3 | M2 plus his Maxwell elastic stress, μ_s = ρ_τ v_s², t_r = r_e/c (CM l.829, NG l.406) | HIS, standard Oldroyd-B numerics |

Flow reading ([GOVERNING.md](GOVERNING.md) §4):

| Reading | Initial flow | Source |
|---|---|---|
| R1 | vortex tube: vorticity along the centre line, circulation Γ around the core, no axial flow | NG l.469; the reading of our earlier `flow.py` |
| R2 | swirling jet: R1 plus an axial stream along the tube and a ribbon twist | CM l.787–795 (his Clebsch shaft) |
| R3 | jet loop: axial stream only, circulation Γ along the loop | NG l.646 (∮ over C∥) |

Amplitude: A1 is Γ = h/M (NG l.469). A2 caps the wall speed at v_s = √α c (NG l.472). At M0 the two are the same flow in scaled units, so A2 is run only at M1 and above.

**Primary stratum: (M0 Re 2000, R1, A1), then (M2, R1, A1), then (M0 Re 2000, R2, A1).** The others are secondary. The overall verdict table lists every stratum that reached its controls. A hypothesis is called "supported overall" only if no stratum that reached its controls contradicts it; otherwise the answer is "depends on the reading", with the table.

## 3. Units and times

- Length fm, speed c = 1, time fm/c. 1 fm/c = 3.33564e-24 s.
- Reference time τ0 = R_max(n)²/Γ_n = 0.37758 fm/c = 1.2595e-24 s (R_max(n) = 0.70587 fm, Γ_n = h/M_n = 1.31959 fm·c). τ0 is one constant for every run, so p and n are compared at equal physical time. Per-run scaled time t·Γ_a/R_max(a)² is recorded as a secondary axis.
- **Primary comparisons are in physical units**, because p and n share ν, Γ and r_t to 0.14 %. Scaled units are secondary: in them the proton's vorticity is larger by (R_max(p)/R_max(n))² = 1.327 from normalisation alone.
- Horizons: T1 = 20 τ0 (broad sweep), T2 = 60 τ0 (refinement), T3 = 200 τ0 (survivors only).

Mapping to physical time. His theory gives c and the fm scale, so τ0 = 1.26e-24 s. The free-neutron lifetime, 878.4 s, is 7.0e26 τ0. No run reaches it, and in his own theory β decay is an activated barrier crossing (E_act = 250.11 GeV, NG l.1622; τ_n = 880.5 s from the Fermi rate, CM l.1023), not a deterministic flow instability. Therefore:

- H1c is an **ordinal proxy**: which knot loses its identity first within the horizon.
- A free neutron or proton that unties within the horizon at a HIS level (M1–M3) is recorded as **a failure of that level against reality**, not as support for H1c. It can still decide the ordinal question.

## 4. Events and lifetimes

Per run, from the time series (definitions of the series in §5):

| Event | Definition |
|---|---|
| `t_rec` (reconnection) | first time the minimum distance between non-adjacent core strands, d_min, falls below 2σ_core(0) **and** the core-line component count or knot type changes within the next 2 τ0. If only the distance condition holds, it is a `near_miss` |
| `t_untie` | first time the extracted core lines are not a single closed curve of the initial knot type, holding for 3 consecutive samples. Knot type is the Alexander determinant \|Δ(−1)\| with the component count (trefoil 3, unknot 1) |
| `t_core` (core loss) | first time the peak vorticity ω_max(t) falls below 0.1 ω_max(0) |
| `t_cav` (cavitation loss, M2–M3) | first time the cavitated volume V_cav = vol{α_s² ≤ α} falls below 0.1 V_cav(0), or the cavitated set stops being a single tube around the core line |
| `t_life` | min(t_untie, t_core, t_cav). Right-censored at the horizon if none happened |

Lifetime classes, in τ0:

- **short-lived:** t_life < 10 τ0.
- **long-lived:** t_life ≥ 60 τ0 (uncensored, or censored at T2 or later).
- **stable within horizon:** no event by T3 = 200 τ0, and the fitted drifts of ln ω_max, d_min and writhe over the last 100 τ0 extrapolate to no event before 2000 τ0. This is not a claim of stability.
- anything between is **intermediate**.

A class counts only if it is the same at the two finest resolutions of the ladder (§7.2).

## 5. Metrics

All are computed by the instruments from stored data, with the same code for every run. Scalar series are sampled every 0.05 τ0.

Primary scalars:

| Id | Metric | Definition |
|---|---|---|
| `Z` | enstrophy | ½∫\|ω\|² dV |
| `E` | kinetic energy | ½∫\|u\|² dV (density 1) |
| `H` | helicity | ∫ u·ω dV |
| `w999` | extreme vorticity | 99.9th percentile of \|ω\| over cells with \|ω\| > 0.01 ω_max(0) |
| `s999` | extreme shear | 99.9th percentile of the strain-rate norm \|S\| = √(2 S:S) over the same cells |
| `wmax`, `smax` | maxima of \|ω\| and \|S\| | |
| `Gc` | core circulation | ∫ω·n dA over a disc of radius 3σ_core normal to the core line, median over 16 stations |
| `dmin` | strand gap | minimum distance between core-line points more than L/6 apart along the curve |
| `Wr`, `ncomp`, `adet` | writhe, component count, Alexander determinant of the core lines | |
| `Vcav`, `as_min` | cavitated volume and minimum α_s² | recorded at every level; they act on the flow only at M2–M3 |
| `eps` | dissipation | 2ν∫S:S dV (with ν_eff where it applies) |

Distributions, every 0.5 τ0: histograms of \|ω\| and \|S\| (128 log-spaced bins), and the joint histogram of the velocity-gradient invariants (Q, R) (64 × 64).

Pattern distances between two runs a and b at equal time. All are unchanged by a rotation or a translation of either run:

| Id | Distance |
|---|---|
| `D_spec` | rms over shells of ln E_a(k) − ln E_b(k), shell-averaged energy spectra, k up to k_max/2 |
| `D_sh` | relative L2 distance between the rotational power spectra P_l(r) of \|ω\|² about its centroid: 24 radial shells out to 2.5 fm, l = 0…12 |
| `D_qr` | Jensen–Shannon distance between the joint (Q, R) histograms |
| `D_hist` | Jensen–Shannon distance between the \|ω\| histograms |

The primary pattern distance is `D_sh`. A fifth distance, the aligned field difference (minimum over rotations about the knot axis and over translations of the relative L2 difference of \|ω\|), is secondary.

## 6. Decision statistics

**Noise floor.** For a metric m at time t, the floor F_m(t) is the largest of:

1. the chaos spread: the spread of m across the same-kind perturbed pairs and seeds (§7.1, §7.5),
2. the numerical error bar of m (§7.2),
3. the mirror asymmetry (§7.4).

**Signal-to-chaos ratio.** For a pattern distance D, SCR(t) = D_pn(t) / max(D_pp′(t), D_nn′(t), D_num(t)), where D_num is the distance between the same initial condition at the two finest resolutions. For a scalar m, the effect is the log ratio LR_m(t) = ln(m_p(t)/m_n(t)), and its floor is the spread of ln(m_a/m_a′) over same-kind pairs.

**Windows.** A statistic is evaluated on the window W = [1 τ0, min(t_life,p, t_life,n, horizon)]. Once the same-kind distance has saturated (D_pp′ or D_nn′ above half of D_pn), pointwise comparison stops and only ensemble statistics count: Hedges' g between the p ensemble and the n ensemble of each scalar, with a bootstrap 90 % interval (2000 resamples).

### H0: "effectively the same"

- **H0 is rejected** in a stratum if, for at least one primary scalar or for `D_sh`:
  - the effect exceeds the floor by a factor of 3 or more (SCR ≥ 3, or \|LR\| ≥ 3 × its floor) over at least 20 % of W,
  - at both of the two finest resolutions,
  - with a Richardson-extrapolated size of at least 10 % (\|LR\| ≥ ln 1.1, or D_sh ≥ 0.1) whose error bar excludes zero,
  - and the negative control passes (§7.3, `p_med` against `n` stays under the floor).
- **H0 is supported** in a stratum if every primary scalar has \|LR\| < ln 1.1 with its 90 % interval inside ±ln 1.25, and SCR < 1.5 for every pattern distance, over all of W, at both finest resolutions, with at least 8 seeds per kind.
- Otherwise **undecided**, with the reason.

Rejecting H0 does not support H1. A real but modest difference, or one wholly due to scale, rejects H0 and fails H1a.

### H1a: "proton much higher vorticity and shear"

- **Supported** if the time means over W of both `w999` and `s999` satisfy m_p/m_n ≥ 2 in physical units, with the 90 % interval above 1.5, at both finest resolutions, and the ratio is at least 3 floors above 1.
- **Rejected** if either ratio is below 1.25 with its interval below 2, or if the neutron's is the larger with the interval excluding 1.
- Otherwise undecided. The same ratios in scaled units are reported beside them but do not decide.

### H1b: "most lobe combinations are short-lived, and the traces show why"

The set is the lobe combinations of [GOVERNING.md](GOVERNING.md) §5 other than `n`, `p` and `p_med`, and other than the literature and code controls.

- **Supported** if at least two thirds of them are short-lived (§4) while `p` is not short-lived, **and** at least 80 % of the short-lived ones receive exactly one cause from the mechanism table below, the same cause at both finest resolutions.
- **Rejected** if fewer than one third are short-lived, or if `p` is itself short-lived in that stratum (then nothing separates the proton from the rest), or if fewer than half of the short-lived ones receive a single cause.
- Otherwise undecided.

Mechanism table. The cause is assigned by this rule, in this order, from the series before t_life:

| Cause | Signature |
|---|---|
| `reconnect` | `dmin` falls below 2σ_core(0) before t_life while `Gc` is still above 0.5 Gc(0), and `eps` peaks within 2 τ0 of t_life |
| `diffuse` | `wmax` decays as a spreading core (σ_core² grows linearly, R² ≥ 0.95) with `dmin` changing by less than 20 % |
| `core_instability` | the core-line displacement spectrum has a mode m ≥ 2 growing exponentially (fit R² ≥ 0.9) for at least 2 τ0 before t_life, without the `reconnect` signature |
| `axial_breakdown` (R2, R3) | the axial flux through the core drops below half its initial value before `Gc` does |
| `decavitate` (M2–M3) | t_cav is the first event |
| `unclassified` | none of the above, or more than one |

His own closure rule gives an implied ordering, recorded here as a prediction to test, not as a target: with lobe cosines u = +2/3 and d = −1/3 (CM l.981–992), the deficit \|Σcos² − 1\| is 0 for uud, 1/3 for udd, 1/3 for uuu and 2/3 for ddd. Prediction P-order: t_life(uud) > t_life(udd) ≈ t_life(uuu) > t_life(ddd). It is scored by Kendall's τ between deficit rank and lifetime rank.

### H1c: "proton long-lived or stable, neutron less so"

- **Supported** if `p` is long-lived or stable within horizon, and either `n` falls in a lower class, or t_life(p)/t_life(n) ≥ 1.5 with a 90 % interval that excludes 1; in at least 90 % of seed pairs; at both finest resolutions; and the lifetime difference exceeds the same-kind spread of t_life.
- **Rejected** if the two lifetimes agree within the same-kind spread (ratio interval inside [0.8, 1.25]), or if the neutron outlives the proton with the interval excluding 1, or if both are censored at T3 with all drifts equal within the floor.
- Otherwise undecided. If both are censored at the horizon, the verdict is "undecided: neither lost identity within T".

### Attribution (required whenever H0 is rejected)

The one-factor swaps of §7.3 give, for the deciding metric, the share of the p–n effect reproduced by each factor alone. The report states the factor with the largest share and whether the shares sum to the whole within the floor (additive) or not (interaction). If `p_med` against `n` is null, the report says so in these words: "the difference is the vacuum proton's shape; it vanishes for the in-medium proton".

## 7. Controls that must run

A stratum has "reached its controls" only when all of 7.1–7.5 are complete for it at the resolution of the verdict. Without them it has no verdict.

### 7.1 Chaos control

`p` against `p′` and `n` against `n′`, where the primed run adds a divergence-free random velocity of rms amplitude 1e-6 × u_rms(0), band-limited to wavenumbers below k_max/4, from a recorded seed. Run at every resolution and level at which p and n are compared. A p–n divergence counts only where it exceeds the same-kind divergence (§6). The growth rate of D_pp′ and D_nn′ (a Lyapunov estimate) is itself reported and compared between kinds.

### 7.2 Numerical ladder

- Resolution: at least three grids with ratio ≥ 1.33 at fixed box, for example N = 144, 192, 256, and 384 for the contested cases. Time step: CFL 0.5, 0.25, 0.125 at one resolution. Box: 1× and 1.5× the default side at one resolution. Precision: float32 against float64 at the coarsest grid. Dealiasing: on, always; one run with the alternative rule.
- For each scalar, the observed order p_obs from three grids, the Richardson-extrapolated value, and the error bar GCI = 1.25 × \|m_fine − m_extrap\| (Roache's grid convergence index). If the three values are not monotone, the error bar is the full range of the three and the metric is flagged `not_converged`.
- A metric is **converged** if GCI is below 5 % of its value or below one third of the effect it is used to test. An effect measured on a `not_converged` metric cannot support or reject anything; it yields "undecided: not converged".
- A resolution below 4 grid cells per σ_core is a smoke test only and decides nothing.

### 7.3 Null swaps

Identical knots with one factor exchanged at a time, in both directions (n with the proton's value, p with the neutron's value):

| Swap | Factor exchanged | Source |
|---|---|---|
| `X_b` | pitch b_u (√2/3 ↔ √2/6) at fixed arc length L | NG l.191, l.222 |
| `X_b_R` | pitch b_u at fixed R_max | the same; separates shape from size |
| `X_scale` | size R_max (0.70587 ↔ 0.81303 fm) at fixed b_u | NG l.312 |
| `X_M` | mass, so Γ, r_t and ν (0.14 %). Expected null: a sensitivity control | NG l.306, l.469 |
| `X_tw` | ribbon twist Tw_rib (n −0.0995 ↔ p +0.1447), the twist and its sign | CM l.996 |
| `X_sgn` | sign of the swirl relative to the axial stream (R2 only): the per-kind sign | M01 l.599–603, mapped by us |
| `X_oval` | cross-section ovalization η̄ (n +0.0787 ↔ p −0.1000) | NG l.546, l.660 |
| `p_med` vs `n` | the in-medium proton, b_u = √2/3 for both (NG l.738): only the mass differs. **Negative control: must be null.** If it exceeds the floor, the stratum is invalid until explained | NG l.738 |

### 7.4 Mirror and handedness

Each of `n` and `p` against its mirror image. Navier–Stokes is mirror-symmetric, so every scalar must agree and H must flip sign. The residual is the mirror asymmetry floor of §6. A residual above 1e-3 relative (float32) at the start, or growing faster than the chaos control, invalidates the stratum (a code or grid asymmetry).

Topology controls, same length, Γ and core: the unknotted ring, and the trefoil with one crossing flipped (an unknot of trefoil shape). They show whether an effect needs the knot.

### 7.5 Seeds and ensembles

A seed fixes a random rotation of the knot relative to the grid, a random sub-cell offset and the perturbation field. Seed 0 is the symmetric placement: knot axis along the grid's [1,1,1] diagonal, where the knot's C₃ symmetry is an exact grid symmetry, with no perturbation.

- Broad sweep: seeds {0, 1, 2}. Refinement of p, n, p_med: 8 seeds per kind. Contested cases: 16.
- Physical-noise ensemble (secondary): the same with amplitude 1e-3, to see whether conclusions survive a disturbance that is not infinitesimal.
- Seed 0 against seeds ≥ 1 is reported: a difference that exists only in the symmetric placement is a symmetry artefact.

## 8. Instrument checks (tripwire)

A path is aborted, with a receipt, the moment it deviates from his calculated numbers or from a conservation law. No parameter is adjusted to pass.

- **Initial condition against his printed values**, tolerance half a unit of his last printed digit plus the stated discretisation error: arc lengths ℓ_u 11.487086 / 9.986754; L 8.1083 / 8.1195 fm; R_max 0.7059 / 0.8130 fm; writhe −3.90050 / −3.64467; Frenet twist −2.09949 / −2.35532; total curvature 3.24956 / 3.25547; A₁₁₁/L² 0.020951 / 0.027719; jam ratio 0.0149543 / 0.0169615; r_t 0.12125 / 0.12142 fm (NG l.296–312, Table l.361–375); Γ = h/M; meson L_z = ∓4/3 and Wr = ±0.722 (NG l.386).
- **Solver:** ∇·u below 1e-5 relative; before any event, at M0 as Re grows, `Gc` drift and H drift converge to zero; energy balance dE/dt = −ε closed to 1 %; seed 0 keeps C₃ to round-off until an instability breaks it; the benchmark receipts of the CFD core (Taylor–Green Re 1600, ring speed, Kleckner–Irvine trefoil) are current for the build that ran.
- **His stated flow numbers** are measured and reported as deviations, never enforced: wall speed bound v_s = 0.0854c (NG l.472), pipe speed 0.3091c (NG l.475), swirl at r_t = √3 c under A1.

## 9. What may not be done

- No parameter is tuned to make the proton stable, the neutron unstable, the two alike or the two different. No threshold in this file moves after the freeze.
- The free parameters of §2 (Re at M0, reading, amplitude, core profile) are run as declared grids. A value may be added to a grid only by amendment, before its runs.
- A run is never dropped for its outcome. Runs are excluded only by a failed instrument check, and the excluded list is published with the receipts.
- SYNTHETIC records never enter a statistic or a verdict.
- Every verdict cell names its stratum, resolution, seeds, floor, amendment set and the count of OURS terms in the model.

## 10. Confidence grades

| Grade | Requirement |
|---|---|
| A | controls 7.1–7.5 complete; deciding metric converged at three grids; ≥ 16 seeds; holds in every stratum that reached its controls |
| B | controls complete; converged; ≥ 8 seeds; holds in the primary strata |
| C | controls complete at two grids only, or 3–7 seeds, or holds in one stratum |
| D | controls incomplete or metric not converged: reported as an observation, no verdict |

"Undecided" always carries its reason from this list: `not_converged`, `controls_incomplete`, `inside_floor`, `censored`, `strata_disagree`, `negative_control_failed`, `instrument_check_failed`, `not_run`.
