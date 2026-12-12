---
id: task-shatter-support
level: low
status: done
blocked_by: ["task-opening-traction", "task-shatter-closure"]
---

# Predict what could arrest collapse before inspecting survivors

Start from [pressure budget](../proto/amtflow/OPENING-SUPPORT.md), [virial audit](../proto/amtflow/REVIEW-REALITY.md) and [collapse control](../proto/amtflow/COLLAPSE-LOCK.md). Derive signed normal momentum and energy balance across a moving sheath, including inertia, pressure, shear, fields, surface work and outgoing flux. Distinguish equilibrium, translation, oscillation and transient reversal. Check which bounds survive nonspherical geometry.

Done with a dimensionless signature and uncertainty test for each mechanism, assumptions that could invalidate it, and a predicted response to both displacement signs. Freeze before viewing confirmation outcomes. No target radius or assumed wave action.

## Evidence

2026-12-12, UNRATIFIED, frozen on commit: [COLLAPSE-SUPPORT.md](../proto/amtflow/COLLAPSE-SUPPORT.md), [collapse_support.py](../proto/amtflow/shatter/collapse_support.py), `shatter/receipts/collapse-support.json` (tosh, two tolerances). Blind: no forward or confirmation outcome was opened. No mechanism is shown to arrest collapse.
- **Balances:** exact radial-impulse, virial and exergy identities across a moving wall, including surface stress, skin mass, fields and outgoing flux. They hold about any interior point of any shape: residuals ≤ 1.2e-14 on an off-centre Lamé hole and an off-axis hollow tube. Isotropic pressure gives no support; a hold is an anisotropy integral, bounded by (d−1) sup ΔΠ ln(B/r_in).
- **Speed limit:** with ordinary inertia, motion at v_s supplies ≤ 2α ln(B/r_in) of the load (3.4 % at 10 r_in). Arrest by conserved circulation needs wall swirl c. CM's compliance needs inertia ×137 or a hoop-compressive stress 136× capacity. Only diverging tangential inertia survives as a reading, and it needs Γ ≥ 15–69.
- **Shear lock:**
  - Swirl shear gives inward support (−N₁; −N₁+N₂ in 3D) for every Gordon–Schowalter and hyperelastic law tested.
  - Storage vanishes at zero frequency, and rectified breathing stays ≤ 4α(δR/R)².
  - Remembered compression holds only at R/a = 0.297 (3D), at 128× capacity, past Biot's threshold. Under Maxwell memory it creeps at −0.248/t_r.
- **Shape and ring-down:** radial-field support with an equipotential wall is l = 2 unstable for any γ ≥ 0. Negative tension is unstable for every l ≥ 2. Wall-localized breathing has ζ = (c/c_s)√(k/8) in 3D and is more damped in 2D.
- **Frozen in §8:** quiet zone, 5 % closure, resolution and window rules, predictions P1–P10, and the displacement-sign table for M0–M7. Signatures and invalidating assumptions are in §4.
