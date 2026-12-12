# Can a smooth neutral medium give birth to separated ±1 charges?

UNRATIFIED, 2026-12-12. Paper only, **OURS** throughout (our derivations, not checked by a second party), no planted or evidence runs. Task: [task-alt-charge-birth](../../.tasks/task-alt-charge-birth.md). Builds on [ALT-CHARGE-MAP.md](ALT-CHARGE-MAP.md): his electric charge is the degree of the director m̂ on a sphere around a hole (CM l.808–812; NG l.497–511, upstream `02617fb`).

**Short answer.** A prescribed split of one neutral cavity can leave opposite degrees without singularities in the remaining director. This is a kinematic example, not a unique route or a dynamical prediction. A surrounding sphere continuously sweepable back to an intact ball has degree zero. The example supplies both the initial texture and a sealing rule; conservation alone selects neither. The P4 energy and the F²-only alternative face distinct far-field problems.

## Setting and notation

Spacetime M = ℝ × ℝ³. Holes (cavities) sweep **world tubes** W ⊂ M, closed sets whose time slices W_t are the holes at time t. The medium is X = M ∖ W. The director n: X → S² is continuous, and smooth in the interior of X. F = n*ω, with ω the area form of S² (∫ω = 4π), is a closed 2-form on X: dF = n*dω = 0, since dω is a 3-form on a 2-manifold. The charge of a hole at time t is Q = (1/4π)∫_S F over a sphere S ⊂ X_t enclosing that hole and no other; equally, the degree of n on the hole's boundary.

## Constraints, ordered by what they assume

**A0, mathematics only (n continuous on the medium, F closed):**

- **C1. No holes, no charge.** If W = ∅, every sphere bounds a ball in X, so Q = 0 (Stokes). This is the theorem behind P4's RR2 result.
- **C2. Whole steps.** A closed oriented enclosing surface maps to S² with integer degree. The surface itself can be a torus. Use a surface inside the medium unless a continuous boundary trace is established. This does not select ±1.
- **C3. Spacetime Stokes.** If a 2-cycle Σ ⊂ X is the boundary of a 3-chain in X, then ∫_Σ F = 0. Two homologous 2-cycles carry the same flux. Charge is a class in H²(X), evaluated on H₂(X).
- **C4. No charge at nucleation.** Let a hole be born at an event p, with its world tube near p a cap (W_t empty for t < t_p), and let it not meet another tube up to time t. A sphere S around it at t, swept back in time at fixed radius to before t_p and capped by a ball (all in X), is a boundary. So **Q = 0**. An isolated newborn hole is neutral, whatever happens inside it.
- **C5. Isolated split.** Suppose a common enclosing surface sweeps back through smooth exterior to a neutral parent, and bounds a region containing just two daughters after the split. Stokes on the exterior between this surface and the daughter surfaces forces **Q₁ + Q₂ = 0** but leaves Q₁ free. No classification of arbitrary spacetime complements follows.
- **C6. Sealing matters.** Q measures integrated flux, not a count of individual field lines. In C7 the new cap contributes zero flux; a cap restoring the missing flux would instead leave each daughter neutral. Other fillings are not excluded.

**A0 + a sealing law** (the director in newly occupied medium set by transport from the walls, i.e. advected with the material, or by a boundary law). **C7, a minimal explicit example.**

Cylindrical coordinates (r, φ, z); a skyrmion line n₀ = (sin Θ(r) cos φ, sin Θ(r) sin φ, cos Θ(r)), where Θ is smooth with Θ = π on the axis and Θ = 0 for r ≥ a. Each plane z = const carries flux −4π (degree −1 with normal +z); every sphere has degree 0, so the medium is neutral.

1. **t ∈ [0, 1], nucleation and growth.** A hole is born at the origin (an event in the line's core, where n = south pole) and grows to a capsule {r < R, |z| < Z} with R > a. The medium outside keeps its values. Its boundary carries the skyrmion disc on the top cap (degree −1 outward), the disc on the bottom cap (+1 outward), and n = north on the side walls (r = R > a). Total 0, as C4 requires.
2. **t ∈ [1, 2], pinch.** Material from the side walls (n = north) moves inward at z ≈ 0 and closes the neck, of radius R(2 − t), sealing it with n = north. The boundary's total degree stays 0. At t = 2 the neck closes on the axis, where every value on the shrinking circle is north: **n is continuous at the pinch event.**
3. **t > 2.** Two holes, z ∈ (w, Z) and z ∈ (−Z, −w), separated by a slab of north-valued medium. The top hole's boundary is its top cap (degree −1) plus faces at north (0): **Q = −1**. The bottom hole has **Q = +1**. The medium is continuous throughout, and smooth after rounding corners.

With a Hopf knot (a closed twisted skyrmion tube) in place of the infinite line, the cut leaves one open tube joining the +1 hole to the −1 hole: **a cut Hopf knot is a charge pair on a flux string.** The Hopf number is no longer defined (the domain has holes); merging the holes back closes the string.

**A0 + P4's static energy (quadratic coefficient 1):**

- **C8. Confinement bound for localized pairs.** Assume constant asymptotic director and no flux escaping at infinity. Every plane separating the two holes then carries net flux of magnitude 4π for unit charges. The 2D bound ∫(|∂₁n|² + |∂₂n|²) ≥ 8π|deg| gives **E ≥ 8π × clear separation** in P4 units. This lower bound excludes a finite isolated-pair energy limit. It does not apply directly to the infinite straight line example C7, which already carries flux to infinity.

**A0 + a far field with only the F² (his A:A) term:**

- **C9. F² alone.** Radial flux ∝ 1/r² is energetically possible, not a derived force law. About a uniform vacuum n₀, F is quadratic in a perturbation (F ∝ ∂δ × ∂δ), so F² is quartic. The linearized operator is zero: this term alone supplies no ordinary linear waves. This is not a no-go for every director action.

**A0 + his Clebsch construction (n from the pair λ, β):**

- **C10. Lift obstruction.** Nonzero degree on any closed surface forbids a global spinor lift (nontrivial pulled-back Hopf bundle). It also forbids global smooth real λ, β with dλ ∧ dβ proportional to F by a nonzero constant, since d(λ dβ) is exact. These are distinct necessary tests. Local charts with transition functions need not imply a physical string. If a global smooth velocity one-form is required with exterior derivative proportional to F, its flux on a closed surface must likewise vanish. A physical vortex would require additional dynamics or a specified defect.

**A0 + his framed linking:**

- **C11. His Lk is neither Q nor H.**
  - Upstream Lk is the Călugăreanu–White–Fuller **ribbon** linking of the trefoil centreline with its material framing, Lk = Tw + Wr (CM l.741, l.972–1001), with values −4 and −3.5.
  - Hopf number counts linking of regular preimages on compactified hole-free space. Identifying such preimages with a material ribbon requires an additional construction. Neither the ribbon nor the Hopf number alone establishes Q = 2(Lk − Lk₀).
  - A **half-integer** Lk needs a framing that returns to its negative after one circuit. A continuous S²-valued (oriented) director cannot supply it: its framings change Lk by integers.
  - With a nematic director (n ~ −n, values in ℝP²), half-integers are allowed, but π₁(ℝP²) = ℤ₂ acts on π₂(ℝP²) = ℤ by sign. So around a disclination line a point charge reverses sign, **the sign of charge is not globally defined**, and RR3 (conjugates) is at risk.
  - "4π spinor double-cover" (CM l.811) does not remove this: a spinor lift exists only where Q = 0 (C10).

## Where this leaves the razors (no runs)

| | Without holes (P4 as run) | Holes + transport-sealed pinch (C7) |
|---|---|---|
| RR2, unit charge | none (C1) | integer by construction (C2); unit = one cut tube |
| RR4, conservation; pair creation | trivial | zero sum at an isolated neutral split (C5); formation dynamics unknown |
| RR9, 1/r² | — | fails with the quadratic term (C8); F²-only fails RR7 (C9) |
| RR3, conjugates | — | sign of Q well defined for an S² director; at risk for a nematic one (C11) |

The ingredient list this points to, in order: cavitation (holes), a sealing law for the director at a closing neck, and **a far-field energy that is neither** P4's quadratic term **nor** F² alone (or a second field) for Coulomb and light together.

## Questions this sharpens for Binyamin (not sent)

1. At a closing neck between two cavities, what sets m̂ in the newly joined medium: advection with the material, a boundary law, or continuity through the cavity?
2. How do the Clebsch potentials and velocity match between patches around a charged cavity (C10)?
3. Is m̂ an oriented vector (S²) or an unoriented line (ℝP²)? How does its framing close for half-integer Lk? A spinor lift is a separate question.
