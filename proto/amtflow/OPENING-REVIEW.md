# What can open an empty gap?

2026-12-12 · Independent review · **PROPOSED**, paper only. See the [shatter axioms](SHATTER-LEDGER.md#1-axioms-the-users-fixed).

**Keep the jump test as an exact benchmark for a released liquid. It does not select where smooth AMT material breaks.** In particular, a smooth first touch of zero pressure can require separation with *zero initial opening speed*. The strongest objection to identifying the benchmark with AMT is the normal stress at that same limit.

## Scope of the “if and only if”

Take planar, inviscid, barotropic Euler after complete unloading of extra stresses. Admit only liquid at ρ ≥ ρ_b and empty space, with no tensile branch, vapor, surface mass, surface energy or applied traction. This is a constitutive choice: both pressure laws remain hyperbolic just below ρ_b. Zero pressure is not a loss of hyperbolicity.

For a single Riemann step, choose the usual self-similar Lax waves in the liquid and allow one separating pair of material faces. In units ρ₀ = c = 1, P_c = ½, set a² = dP/dρ and I(ρ) = ∫ from ρ_b to ρ of a(s) ds/s.

| P | ρ_b | I(ρ) | Critical jump for ρ_L = ρ_R = 1 |
|---|---|---|---|
| ½ + ln ρ | exp(−½) | 2(exp(¼) − 1/√ρ) | 4(exp(¼) − 1) ≈ 1.1361 |
| ½ + ρ − 1 | ½ | ln(2ρ) | 2 ln 2 ≈ 1.3863 |

Mass and momentum jumps against empty space give face speed s = u and P = 0 on the liquid side. The outgoing releases leave left and right faces at s_L = u_L + I_L and s_R = u_R − I_R. A positive gap has width (s_R − s_L)t. **Equality gives a contiguous zero-pressure liquid shelf**, not missing mass. Since a_b > 0, the inner fan edges are s_L − a_b and s_R + a_b; each side has a constant liquid layer between fan and face. Do not draw a gas fan tapering to zero density.

For a smaller jump, the two liquid wave curves intersect at positive pressure: each side's velocity cost increases strictly from −I_i at P = 0 through zero at P_i to arbitrarily large compression. Above P_i use the shock cost √[(P − P_i)(1/ρ_i − 1/ρ(P))], not a continued rarefaction. Both laws have a + ρa′ > 0. This establishes selection in that wave class, not uniqueness among all possible fracture, contact or multiphase evolutions. Recontact needs its own admissibility decision.

## Strongest onset test: remove the prescribed jump

At the first isolated minimum, use a comoving frame with x = t = 0 at contact. Take smooth local data P(x,0) = Bx², u(x,0) = kx, B,k > 0, with shear already unloaded. Then D_t P = −ρa²u_x < 0 at the origin. A smooth intact continuation immediately exits the allowed domain. Yet both point traces have I = 0 and Δu = 0. A strict jump detector gives no initial gap speed and supplies no next state.

**Conditional prediction if that material label splits:** for short positive time the incoming invariants u + I from the left and u − I from the right reach the faces from x = ∓a_b t + o(t). There I = O(t²) initially and I = 0 at the faces. Hence

    s_L(t) = −k a_b t + o(t),    s_R(t) = k a_b t + o(t),
    gap(t) = k a_b t² + o(t²).

This is a one-sided characteristic prediction, not an existence proof. The new boundary requires D_t P = 0 there, incompatible with the initial expanding gradient at the corner. Allow a derivative change propagating into each liquid. The initial normal pressure gradient also vanishes, so a strict Taylor sign cannot be assumed.

**Next test:** start just before touch by locally evolving the smooth data backward, then predict onset forward without planting a face. Compare a grid centered on the minimum with one shifted half a cell, refining at fixed physical data and fixed positive observation times before taking the short-time limit. Require the same birth label, time, empty mass and gap/(k a_b t²) → 1 on the single-split branch. Adjacent samples alone give Δu = O(Δx) against I_L + I_R = O(Δx²); a mesh-selected cut can pass the step test. A converged different coefficient under the stated branch falsifies the release calculation; grid-dependent fragmentation rejects the detector. A stalled or undefined continuation is unresolved.

**Hard counterexample to universal single-site selection:** in a uniform expanding patch u = kx/(1 + kt), ρ = ρ₀/(1 + kt) exactly solve the intact equations until the entire patch reaches ρ_b simultaneously. No finite set of cuts can rescue its untouched open intervals by finite-speed waves. A homogeneous opening rule must specify a distributed state, a physical symmetry breaker, or stop there. Neither a smaller step nor one cut per cell supplies that physics.

## Energy, stress and signal speed

- **Energy.** Choose e(ρ_b) = 0, e′ = P/ρ². Mechanical energy E = ρ(e + u²/2) has flux u(E + P); its relative flux at each face is zero. Releases conserve it; compressive shocks obey the mechanical entropy inequality. Include the pressure offset in e′. Account separately for pre-release elastic energy, dissipation, and any impulse changing the initial velocities. A finite cost per newborn planar face cannot be funded at t = 0 by bounded bulk energy in a region of width O(t) alone. Zero creation cost is an assumption, not an entropy theorem.
- **Traction.** For Cauchy stress −PI + S require (−PI + S)n = 0, including tangential components. Slip alone does not remove S_nn; even a longitudinal strain can generate deviatoric stress. If unloading takes time, the incoming waves and stored energy must be recalculated. A normal release does not set the tangential speed of [A4](SHATTER-CLOSURE.md#1-the-wall-speed-radial-balance-for-a-general-swirl).
- **Causality.** Euler signals follow u ± a. The log law reaches a_b = exp(¼)c even in the local rest frame; the linear law has a = c but Galilean advection can exceed c in the lab. Neither implements a universal light cone. Conversely a relative jump above c is not itself a signal. If c is a hard causal bound, derive the characteristics and invariants from a causal stress-energy law before using these thresholds. An instantaneous reset of a finite neighborhood is not a local release.

## Direct source check

Checked the TeX and Lean subtree at upstream `02617fb` (local import `5edc9cd`). I found thresholds and existing-wall balances, no newborn two-trace evolution or selection of fracture sites.

1. [Cavitation Mechanics, lines 191–201](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L191) gives a stationary vortex inception condition; [lines 218–228](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L218) start with a sphere and discuss a turning point. Neither yields the planar release law. [Line 273](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L273) even gives K_local = 2P_static for a depleted ambient state. If applied as ρP′ = 2P here it gives P = ½ρ², no positive-density zero. The two trial EOS are not consequences of that reading.
2. **Decisive AMT check:** the [preprint, lines 251–263](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L251) gives T̂₀₀ = P_c − P_static but T̂ᵢᵢ = P_c(P_c − P_static)/P_static. In a resting planar face frame, if this spatial component directly supplies normal momentum flux, it diverges where the proposal needs zero. [Lean `spatial_stress_proof`](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L84) rewrites a numerator under a hypothesis; [the one-sided theorem](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Electromagnetism.lean#L505) exhibits Û₁₁ = n² at α_s = 1/n. Neither licenses evaluating a quotient at zero as a physical limit. **Ask for the actual normal flux through a moving surface**, including metric factors and post-yield stress. If its liquid-side limit is nonzero or divergent against empty space with no surface source, reject the AMT identification even if every Euler test passes.
3. **De is not the jump.** The [collision reading](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1919) uses De = α/α_s; with α_s² = P_static/P_c, unity still leaves α²P_c > 0. The [glass shell](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2025) freezes. The [geometric ratio](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1343) needs nonzero rotational denominator, absent in pure normal irrotational flow. [Lean `su3_mass_gap_transition`](../../repos/asymmetric-tensor/AsymmetricTensor/FutureTargets.lean#L680) assumes positive imaginary part and the solid-regime ordering. A [Maxwell clock](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L955) also needs a specified loading time, not the numerical step. Hold the released states fixed and vary prior shear history: the gap test cannot distinguish them. If De must cause opening, supply the map from that history to released traces and energy first.

## Prior art and limits of the analogy

- R. Young, [The p-system I: The Riemann problem](https://doi.org/10.1090/conm/301/05166) and [II: The vacuum](https://doi.org/10.4064/bc60-0-19): wave curves and vacuum are prior art. Here the release integral stops at a finite liquid density.
- A. Miroshnikov and R. Young, [Weak* Solutions II: The Vacuum in Lagrangian Gas Dynamics](https://doi.org/10.1137/16M1094968): useful for representing empty length at a material label separately from ordinary specific volume.
- H. Lindblad, [Well Posedness for the Motion of a Compressible Liquid with Free Surface Boundary](https://doi.org/10.1007/s00220-005-1406-6): relevant to evolution of an existing liquid surface under initial hypotheses, not its creation at an interior minimum.

These are precedents for the ingredients. None is invoked as a theorem of smooth AMT nucleation.
