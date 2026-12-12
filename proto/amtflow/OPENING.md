# How fast does a newborn cavity open?

2026-12-12 · **PROPOSED / OURS**, not a derivation from AMT. Tom relayed that Binyamin has not yet worked out this transition. This is a candidate local matching condition and two falsifiable instrument predictions, not an assertion of novelty or a particle result.

**Update after testing: O1 alone fails for smooth onset with P ≥ 0.** The conditional quadratic width below is reproduced when tension is allowed, but a single cut cannot keep the surrounding liquid in its allowed domain. See the [finite-speed obstruction](OPENING-OBSTRUCTION.md). An imposed velocity jump can instead open a gap **linearly**. Do not extrapolate one experiment to the other.

## What we are adding

At upstream `02617fb`, [Cavitation Mechanics](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L191) describes depletion of static pressure; [Nuclear Geometry](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L642) gives zero total traction at an equilibrium free surface. [Lean](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Electromagnetism.lean#L540) distinguishes interior identities from a cleared polynomial at the boundary. These are different from specifying which trajectories separate. See [strict stops](SHATTER-STRICT.md#6-missing-physics-for-tom).

**O1 (conditional split).** Consider only a locally planar, shear-unloaded normal flow. Material obeys a barotropic pressure law P(ρ) on ρ ≥ ρ_b > 0, with P(ρ_b) = 0 and finite positive sound speed a = √P′. Vacuum has no material variables. Assume zero surface energy, no residual field stress, no mass transfer or impulsive source. Once independently eligible to break, at an isolated first zero of P with continuing expansion, allow the single material point to have two outgoing traces. Each faces vacuum. This change in connectivity is **our hypothesis**, not implied by a zero of P or by De = 1. If eligibility or unloading is unknown, leave the AMT event unresolved.

Mass and normal momentum jumps against vacuum at a face with speed s give

    ρ(u − s) = 0,       ρu(u − s) + P = 0.

Thus **s = u and P = 0** on the material side. With E = ρ(e + u²/2), e′ = P/ρ², relative energy flux (u − s)E + uP also vanishes. No fluid is deleted; the gap is new space between moving mass labels. This says nothing about where stored shear energy goes if unloading itself is discontinuous. With other stresses present the jump uses total traction and the corresponding energy flux. Do not simply reset the stress.

## Smooth first contact: a local prediction

Set first contact at x = t = 0. Write u₀ = u(0,0), g = ∂ₓu(0,0) > 0, a_b = a(ρ_b). Assume a smooth incident minimum Pₓ = 0, hence ρₓ = 0. A connected classical continuation gives DₜP = −ρa²g < 0 at contact, outside the allowed domain. This excludes that continuation, **not** every alternative to splitting.

Define H(ρ) = ∫[ρ_b,ρ] a(r) dr/r. For normal barotropic Euler flow u ± H are constant along dx/dt = u ± a. At the left face the incoming information from the material is u + H; at the right it is u − H. Both faces have H = 0. Assuming continuous one-sided traces, both initially travel at u₀. Tracing those incoming characteristics back to t = 0 gives feet −a_b t + o(t) and +a_b t + o(t). There H = o(t) and u = u₀ ± g a_b t + o(t), with the minus sign on the left. Therefore

    s_L = u₀ − a_b g t + o(t),    s_R = u₀ + a_b g t + o(t),
    width = x_R − x_L = a_b g t² + o(t²).

Units: (length/time)(1/time)time² = length. The common drift cancels. The smooth incident derivatives need **not** extend smoothly through the corner: the outgoing faces maintain P = 0 although DₜP was negative just before contact. This is a necessary short-time asymptotic under the stated continuation, not an existence or uniqueness proof. Degenerate minima with g = 0, simultaneous release over an interval, shocks, recontact and multidimensional edges need separate analysis.

## Discontinuous release: an independent exact control

Take uniform left/right states moving apart. In the two-rarefaction branch, release to P = 0 gives left material velocity u_L + H_L and right velocity u_R − H_R. Thus

    D = u_R − u_L − H_L − H_R.

- D > 0: empty width D t. Each fan ends a_b away in similarity speed from its material face; the intervening shelf is **fluid** at ρ_b, not empty.
- D = 0: touching, no positive-width gap.
- D < 0: H_* = −D/2, provided H_* ≤ min(H_L,H_R). Otherwise this two-fan construction does not apply.

In units ρ₀ = c = 1, for symmetric states at ρ = 1 and speeds ±U, separation requires U > H(1). For the [two pressure readings](SHATTER-PAPER.md#1-the-compressible-hollow-vortex-exactly-under-each-pressure-law-axis-l8):

| P(ρ) | ρ_b | a_b | critical U |
|---|---:|---:|---:|
| ½ + ρ − 1 | ½ | 1 | ln 2 ≈ 0.6931 |
| ½ + ln ρ | exp(−½) | exp(¼) | 2(exp(¼) − 1) ≈ 0.5681 |

These are classical normal-flow controls, **not** particle speed predictions. The log reading already has a_b > c; it cannot be promoted as causal on this basis. Even the constant-sound-speed classical equations add u to characteristic speeds. Neither control identifies barotropic pressure with AMT's full load-dependent pressure or selects an electric charge.

## Decision before using this in a collider

Check the jump control against independent conservation integrals, reflection, drift and threshold cases. For smooth contact, resolve the continuum solution at fixed times before testing width/(a_b g t²) → 1 as t decreases; vary curvature and expansion independently. Never choose a split location by fitting measured widths. Keep results as instrument checks. A post-opening evidence run still needs a source-mapped trigger, energy and traction accounting, a causal candidate, and a fresh amendment. No frozen verdict changes.
