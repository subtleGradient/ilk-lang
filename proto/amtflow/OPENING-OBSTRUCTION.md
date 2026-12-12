# Why a single cut cannot relieve smooth expansion fast enough

2026-12-12 · OURS, derived after the [smooth test](OPENING-SMOOTH.md). This rejects a particular continuation in [O1](OPENING.md), not AMT or the possibility of cavitation.

## Local obstruction

In a frame comoving with first contact, suppose initially P(x,0) = Bx² + o(x²), B > 0, u(0,0) = 0, uₓ(0,0) = g > 0. Assume a smooth barotropic liquid with finite ρ_b > 0 and 0 < a_b² = P′(ρ_b) < ∞. The admissible liquid has P ≥ 0. Away from a proposed single split, assume the same source-free classical equations until a signal arrives. Characteristic and interface speeds are locally bounded.

Mass conservation gives Pₜ + uPₓ = −ρa²uₓ. Thus the incident time derivative at the origin is −A, A = ρ_b a_b² g > 0. For the S and K laws a smooth **mathematical** extension through P = 0 exists locally (both remain strictly hyperbolic). Use it only to calculate what the unchanged equations require outside the split's cone of influence:

    P_intact(x,t) = Bx² − A t + o(x² + t).

This expansion follows by integrating the continuous Pₜ at fixed x. Take x = Vt with any fixed V larger than the local signal bound. For sufficiently small t > 0, this point is outside the cone from the cut but P_intact(Vt,t) = −A t + o(t) < 0. By local dependence on initial data, a single cut at the origin cannot change that prediction. **There is no continuation of this kind that maintains P ≥ 0.** The argument also rules out any change confined to a bounded-speed cone from that event. It does not require differentiable face accelerations.

The two edges of the region that would require tension are at x ≈ ±√(A t/B), whereas the response from one cut reaches only O(t). This is a locus of independently reached thresholds, **not a faster-than-light signal or the width of a vacuum**. The contradiction uses only short-time smooth dependence outside the cone, not a physical evolution at negative pressure.

## Independent sign check

If one-sided accelerations are regular, a left material face moving into the left liquid with initial acceleration −a_b g would require Pₓ = +ρ_b a_b g on its liquid side by Euler's equation. With P = 0 at the face, this gives **negative** P just to its left. The right face has the reflected conflict. The conditional width formula is therefore consistent with tension, not a cure for it.

## Computation and scope

All 32 strict smooth probes stopped at the first interior intersection. The separately declared signed-pressure control passed 48 fixed-time refinement checks. Its normalized width approaches one. [Details](OPENING-SMOOTH.md). The [discontinuous release instrument](shatter/opening1d.py) starts with different data and survives this objection.

**Next discriminant:** does the medium change its stress response *before* first zero, or independently at each newly depleted label? Derive the full normal stress and characteristic speeds first. A distributed phase change must account for mass, momentum, energy and empty volume; no pressure floor, cellwise deletion or one crack per grid cell. Vanishing boundary density or sound speed, nonzero shear, tensile strength and singular initial data require separate arguments. None is selected by this result.
