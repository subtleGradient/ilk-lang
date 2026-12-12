# Can a rebound be mistaken for a held cavity?

2026-12-12 · Paper review for [task-shatter-support](../../.tasks/task-shatter-support.md), **UNRATIFIED**, OURS. Inputs: [collapse control](COLLAPSE-LOCK.md), [its solver](shatter/collapse_lock.py) and [receipt](shatter/receipts/collapse-lock.json), [virial audit](REVIEW-REALITY.md), all unchanged from `1aab784` to this commit. No simulation. [collapse_exclusions_check.py](shatter/collapse_exclusions_check.py) checks the algebra, the code transcription, the receipt values and every table number below. It ran on tosh and wrote [its receipt](shatter/collapse_exclusions_check.json): 9/9 pass. The moving-interface balance belongs to another lane, and nothing here uses an interface jump condition.

**Result.** Neither one turn nor many turns show that a cavity is held. The COLLAPSE-LOCK model proves this twice:

- **C1.** With finite Maxwell memory, no orbit stays above any positive radius, whatever turns come first.
- **C2.** The permanent solid really is held, but by its remembered reference hole: R*/a is fixed.

For oscillating or radiating candidates, this note gives a fixed-sphere energy ledger, one spherical radiation model with its scope, and a list of confounds. Each confound needs a control experiment, not an energy count. Every threshold here is a proposal; none is frozen.

## C1. Finite memory gives turns, never a held orbit

Units, equations and per-4π normalization follow [COLLAPSE-LOCK](COLLAPSE-LOCK.md). That note stops at the first turn; this argument continues the same equations beyond it.

**Age distribution.** Let y = a/R for a parcel with reference radius a. Between renewals a parcel obeys y′ = −vy. It renews to y = 1 at rate R/τ in s, which is 1/τ in t. The stored moments are therefore M_j = ⟨y^j⟩ over a real probability distribution, and the code's moment equations M_j′ = (1−M_j)R/τ − jvM_j are exact for it. With

    f(y) = 5/3 − 2y + y⁴ − 2y³/3 = (y−1)²(y² + 4y/3 + 5/3),     W    = G R³ ⟨f⟩/2,
    g(y) = y⁴ + 4y − 5          = (y−1)(y³ + y² + y + 5),        P_el = G ⟨g⟩/2,
    3f − y f′ = −g,

the parcel picture gives dW/ds = −R³vP_el − (R/τ)W. The code's momentum equation is q′ = −3qvγ/(γ+1) + P_el − P_c = −3(γ−1) + P_el − P_c, so

    E = R³(γ−1) + P_c R³/3 + W,      dE/ds = −(R/τ) W ≤ 0.

This is the solver's E + heat = 1/6. The checker verified the polynomial identities exactly, the transcription of the solver's right-hand side, and the identity at 2000 random states drawn from explicit parcel distributions (worst residual relative to term sizes: 5×10⁻¹⁶ for dE/ds, 3×10⁻¹⁴ for the parcel form of dW/ds).

**Claim.** Take 0 < τ < ∞, G > 0, P_c > 0, and any start with finite E and finite ⟨f⟩. Then R has infimum 0 over the maximal solution, so every orbit crosses every positive radius.

**Proof.** Suppose R ≥ ε > 0 for all t ≥ t₀.

1. **Energy bounds.** P_cR³/3 ≤ E ≤ E₀ gives R ≤ R_max = (3E₀/P_c)^{1/3}. Also W ≤ E₀ and ⟨f⟩ = 2W/(GR³) ≤ 2E₀/(Gε³).
2. **Tail control, with no moment assumption beyond finite ⟨f⟩.** On (0,2], |g| ≤ 19|y−1| and f ≥ (5/3)(y−1)². On [2,∞), g ≤ 1.5y⁴ ≤ 6f. Hence |g| ≤ 19√(3/5)√f + 6f for every y > 0. The checker found max ratio .272 on 10⁻⁶ ≤ y ≤ 10⁴. By Jensen, |P_el| ≤ (G/2)(14.72√⟨f⟩ + 6⟨f⟩). f dominates the y⁴ tail of g, so this needs no uniform-integrability condition.
3. **Global existence on the tail.**
   - v stays in (−1,1).
   - The M_j obey linear equations with bounded coefficients.
   - |q′| ≤ 3|q| + |P_el| + P_c, so q cannot blow up in finite s.
   - With ε ≤ R ≤ R_max, dt = R ds makes t → ∞ exactly when s → ∞.
   - If the time interval were finite, the solution would extend, contradicting maximality.
4. **W → 0.** The heat is finite: ∫W/τ dt ≤ E₀. Also dW/dt = −R²vP_el − W/τ is bounded by steps 1–2, so W is Lipschitz. A nonnegative Lipschitz function with finite integral tends to 0. So ⟨f⟩ → 0, and step 2 gives P_el → 0.
5. **Contradiction.** Eventually |P_el| ≤ P_c/2. Since −3(γ−1) ≤ 0, q′ ≤ −P_c/2. Then q → −∞ linearly in s, v → −1, and x = ln R → −∞. This contradicts R ≥ ε. ∎

**Consequences.**
- **No equilibrium and no periodic orbit.** Either would need zero heat over a period, so W ≡ 0 and P_el ≡ 0, which gives q′ ≤ −P_c.
- **Recorded turns are borrowed.** The first turns at R/R₀ = .008587 (τc/R₀ = 1) and .019656 (τc/R₀ = 10) rest on stored stress of 5.1×10⁵ and 4.4×10⁴ P_c. That stress relaxes at rate 1/τ at fixed radius.

**Scope.**
- **What is proved.** inf R = 0. It does not prove R → 0, a number of turns, or the time to cross a given radius.
- **What the .001 boundary means.** COLLAPSE-LOCK set it as an observation boundary, not a floor; under the [no-fudge rule](AGENTS.md) crossing it reports nothing physical. Crossing it is an observation event. The model has no law at R = 0, and nothing here infers closure or disappearance.
- **Model assumed.** The single-coordinate ODE only: incompressible neo-Hookean exterior, exponential renewal, the proposed kinetic law. It does not cover AMT's medium.

## C2. The permanent solid is held by a remembered hole

**The held state.** With τ = ∞ and every parcel at reference a, P_el(R) = G[(a/R)⁴ + 4a/R − 5]/2 strictly decreases in R. The balance P_el = P_c then has one root:
- **Root:** y* = a/R* = 3.36730, so R* = .296974a (P_c = 1/2, G = α).
- **Stiffness:** κ ≡ −(R/P_c)dP_el/dR = (2G/P_c)(y*⁴ + y*) = 3.85108, independent of a. A finite-difference check agrees to 4×10⁻¹¹ relative.
- **Periodic orbit:** U = P_cR³/3 + W grows as G/(2R) for small R and has R* as its only stationary point. The kinetic term is convex in q, so the start at rest at R = 1 is periodic between 1 and the inner root of U = 1/6, R = .0215769336. That matches the receipt's turn radius to 3×10⁻⁹ at the looser solver tolerance and 1×10⁻¹⁰ at the tighter one.

So the model does contain a held state.

**It is held by memory.**
- **Intact limit.** As a → 0 the same law gives P_el → −5G/2 at every R, which is Ball's cavitation tension (checker: −2.5G). An intact solid has no equilibrium for any P_c ≥ 0.
- **Scale-free hole.** For a > 0 the neo-Hookean law has no length of its own, so R*/a = .297 exactly and **d ln R*/d ln a = 1**.
- **Link to C1.** C1 is C2 with forgetting: renewal pulls a toward R, and the held state disappears.

**Exclusion rule (proposal).** Suppose the end radius scales with the launch geometry or a remembered reference while separately measured conserved charges stay fixed. Then the cavity is remembered, not self-bound. A self-bound radius has to come from a material length (cτ, a surface energy over P∞, a field length) or a conserved charge.

## A ledger on truly fixed spheres

Take a sphere B **fixed in the lab frame**. It must enclose the cavity for the whole window, and the bath state is (ρ∞, P∞, 𝓔∞) with h∞ = (𝓔∞ + P∞)/ρ∞. Let 𝓔 be the total energy density and J_E its flux, with bond and field energy counted once, as in the momentum ledger. Then

    𝒜_B = ∫_B (𝓔 − h∞ρ + P∞) dV,     d𝒜_B/dt = −Φ_B,     Φ_B = ∮_∂B (J_E − h∞ ρu)·n dA.

**What holds.**
- **The identity is exact** for any material that conserves mass and total energy locally, shocks included.
- **Empty space contributes P∞,** plus any field energy stored there.
- **A simple fluid with convex e(s,v) contributes** ρ[u²/2 + e − e∞ + P∞(1/ρ − 1/ρ∞)] ≥ ρu²/2 + ρT∞(s − s∞). This is nonnegative in barotropic flow, or in adiabatic flow where no parcel is below bath entropy.
- **With heat conduction,** use the exergy 𝓔 − T∞𝓢 − μ∞ρ + P∞ instead. It is nonnegative, but entropy production destroys it, so it is not conserved.
- **Elastic, memory and field stores:** nonnegativity relative to the bath must be shown for the actual law. It is not assumed here.

Where the integrand is nonnegative, P∞V_c(t′) ≤ 𝒜_B(t) − ∫_t^{t′} Φ_B dt.

**What it does not give.**
- **It is a budget, not a cause.** Closing the ledger with independently measured sides checks the instrument. The ledger bounds the cavity by what lies inside B plus net inflow. It does not say what opened or reopened the cavity.
- **Outflow is not positive at every instant.** Even with no incoming wave, the near field makes the instantaneous flux change sign. For a linear outgoing monopole p′ = f(t − r/a)/r, the cumulative outflow through B is (4π/ρa)∫f² dt + (2π/ρB)[F²], where F = ∫f dt. The bracket is the change in incompressible kinetic energy outside B. 𝒜_B is non-increasing only up to that bounded term.
- **Finite outflow does not mean convergence.** If ∫Φ_B is finite, Φ_B is integrable. That neither makes the state converge nor forces Φ_B → 0 pointwise: narrowing spikes remain possible. Convergence needs extra regularity, as step 4 of C1 supplies for the ODE. A held end state must still be shown directly: 𝒜_B levels off, V_c is static, and the static support budget of [REVIEW-REALITY](REVIEW-REALITY.md) holds.
- **Moving spheres need transport terms.** For a sphere moving at w, the flux becomes ∮(J_E − h∞ρu − (𝓔 − h∞ρ + P∞)w)·n dA. Momentum and virial ledgers about a moving origin gain −Ẋ·P. Prefer fixed spheres with the centre chosen once.

## Spherical breathing in a uniform acoustic exterior (reference model only)

**Setup.** Linear ℓ = 0 motion of an empty cavity about a static R*:
- **Exterior:** uniform, inviscid, linear acoustic, with density ρ and speed a.
- **Interface:** massless.
- **Support:** instantaneous wall support P_s(R), with κ = −(R/P∞)dP_s/dR.

The exact outgoing impedance of a pulsating sphere, ρa·ikR/(1 + ikR), gives

    Ω² − iβ²Ω − β² = 0,     Ω = ωR*/a  (e^{iωt}; decay when Im Ω > 0),     β² = κP∞/(ρa²).

- **β² < 4 (oscillating).**
  - **Roots:** Ω = iβ²/2 ± β√(1 − β²/4), so measured (Ω_r, Ω_i) must lie on Ω_r² + (Ω_i − 1)² = 1, and Ω_r ≤ 1.
  - **Two branches:** inverting from Ω_r alone leaves Ω_i = 1 ∓ √(1 − Ω_r²), with β² = 2Ω_i below or above 2.
  - **Choosing between them:** use an independent κ, for example from the static response to displacements of both signs. Never choose by default. Near Ω_r → 1 the branches merge (κ = 3.851 at P/ρa² = .5 gives .963 and 1.037), so the inversion is ill-conditioned there.
- **β² ≥ 4 (overdamped).** There is no oscillation. The two decay rates are Ω_i = β²/2 ± β√(β²/4 − 1), both ≥ 1, and inverting gives β² = Ω_i²/(Ω_i − 1).

| P∞/ρa² | κ | Ω_r | Ω_i | Q | amplitude kept per cycle | branch |
|---|---:|---:|---:|---:|---:|---|
| .16 (bath, K = 1) | .1 | .126 | .008 | 7.9 | .67 | 1 − √ |
| .16 | 1 | .392 | .080 | 2.4 | .28 | 1 − √ |
| .16 | 3 | .650 | .240 | 1.35 | .098 | 1 − √ |
| .5 (P_c = ρc²/2, a = c) | 1 | .661 | .250 | 1.32 | .093 | 1 − √ |
| .5 | 3.851 (C2's κ) | .9993 | .963 | .52 | .0024 | 1 − √ |
| .5 | 4.2 | .9987 | 1.050 | .48 | .0014 | 1 + √ |
| .5 | 10 | — | 1.382, 3.618 | — | overdamped | — |
| 4.4×10⁻⁵ (water bubble) | 4.2 | .0137 | 9.3×10⁻⁵ | 73 | .96 | 1 − √ |

The water row reproduces the classical radiation Q.

**This is a consistency model, not an inequality.** Sheath mass or impedance, memory, extra loss, nonspherical coupling and finite amplitude can all move the eigenvalue off this curve, in either direction. In the overdamped regime, added damping can even slow the slow root. A departure shows that the model is incomplete or that energy is coming back. It does not say which.

**Scope.** This covers only the ℓ = 0 breathing mode of this reference exterior. AMT's exterior has things this model lacks:
- shear and Maxwell memory;
- fields and asymmetric stress;
- a relaxed long-wave speed above c ([REVIEW-REALITY](REVIEW-REALITY.md));
- possibly a dense or rarefied sheath.

No Q or ringing claim is made for any AMT mode. Shape modes at constant volume radiate far more weakly at small kR and can ring longer. They carry no net volume change.

## Confounds to exclude by intervention

Enough energy arriving does not prove that it caused anything. Each confound needs a control that changes the suspected cause.

- **Returning waves.**
  - **Timing:** in a periodic cube, image waves return roughly (L − 2R)/a after emission, then at about √2L and √3L. Illustrative values borrowed from the proposed 2D launch (ρ̄ = e^{−.34}, a = 1.185, P∞ = .16; no 3D run uses them): for R = 2.5, L = 16 the first echo arrives at 9.3, against a Rayleigh time .915R√(ρ/P∞) = 4.8.
  - **Measuring arrivals:** take monopole only, linear and kB ≳ 2. Write rp′ = f + g and g′ = [∂_t(rp′) + a∂_r(rp′)]/2, with ∂_r p′ = −∂_t g_r. Then E_in = (4π/ρa)∫g² dt shows that energy arrived, not that it caused an opening.
  - **Control:** change L and test whether event times shift by about ΔL/a.
- **Box tension.** Closing the cavity at fixed mass lowers the bath pressure by about ρa²V_c/(V_box − V_c) (linear, no heating). The box also adds stiffness of about 3(ρa²/P∞)V_c/V_box.

  | R | L | pressure drop | added stiffness |
  |---:|---:|---:|---:|
  | 2.5 | 16 | .10P∞ | .30 |
  | 4 | 16 | .44P∞ | 1.2 |
  | 4 | 12 | 1.15P∞ | 2.9 |

  Control: run a box-size series. Then check that P_meas − ρa²V_c/(V_box − V_c) > 0 and look at κ(L) at large L.
- **Incoming waves can open a cavity with zero support.** Smooth ideal flow is time-reversible. Suppose an unsupported cavity collapses from rest at R₀ to R₁ while radiating. The reversed segment is also a solution, in which an incoming wave expands the cavity from R₁ to rest at R₀. This does not hold through the collapse singularity or through shocks.
- **Discreteness.** Nonlinear lattices support breathers above the phonon band edge, which is of order a/h; compute it from the actual dispersion. A turn at R_min ~ h is a numerical core. Just one spacing across the recorded turn radii takes R₀/h ≳ 1/.0086 ≈ 120 (Maxwell, τc/R₀ = 1) or 1/.0216 ≈ 46 (solid). Resolving them takes several times that in each direction of a 3D run.
- **Translation.** A drifting cavity adds a secular Ẋ·P to a fixed-origin virial and carries energy across a fixed B. Use the transport terms above, or a larger fixed B.

## Proposed order of tests (not frozen)

These are proposals for whoever preregisters a run. Freeze them, with numbers, before looking at outcomes.

1. **Close the ledger.** Use two fixed spheres, two resolutions and two time windows. Report unresolved whenever the sign of a decision quantity flips across them.
2. **Run the confound controls.** Vary box size L, resolution h, and launch scale at fixed measured charges. The thresholds |d ln R*/d ln R_launch| < .2 and |d ln R_min/d ln h| < .2 are placeholders.
3. **Breathing check.** Run it only where the reference model applies, and keep both inverse branches.
4. **Displacements of both signs.** Displace the converged state by a proposed ±3% of its radius. Watch for several memory times and stop before the first echo. Predictions:
   - **Held:** both signs return.
   - **Relaxing store (C1):** restoring while t ≪ τ; both signs drift inward once t ≫ τ.
   - **Remembered (C2):** restoring, with R* ∝ a.
   - **Box-held:** restoring, with stiffness falling as L grows.
   - **Echo-fed:** recurrence times follow L.
5. **Static budget last.** Only then apply REVIEW-REALITY's static support budget at the end state.

## Corrections to the first, unrecorded draft of this review

- **Fixed or moving spheres.** "Fixed sphere comoving with the centroid" was inconsistent. Use lab-fixed spheres, or add the transport terms.
- **Finite radiated energy.** It was taken to imply that flux vanishes. It implies only that the flux is integrable.
- **Incoming energy.** Enough incoming energy was read as "fed". It is now only a confound flag; causation needs an intervention.
- **Damping inequality.** "Γ ≥ 1 for passive media" is withdrawn. Extra loss or mass can move the decay either way.
- **Inverse formula.** A single-branch formula for the radiation decay is replaced by both branches plus the overdamped case.
- **AMT ringing.** "A bound cavity cannot ring in AMT" now applies only to the ℓ = 0 reference model above.
- **Radiation virial signs.** The radiation contributions to the virial (−W r_s/a, −EV_c) are dropped. They depend on a second-order mean pressure that is boundary dependent, and they were not checked.
