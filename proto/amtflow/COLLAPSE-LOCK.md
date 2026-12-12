# Does collapse create its own brake?

**Result:** the speed limit alone does not turn the wall. Elastic memory can, but the mechanism tested here needs enormous deviatoric loads. If the maximum *total outward reaction* equals the imposed load, it cannot do this. No persistent cavity is established.

Frozen instrument, 2026-12-12. **OURS, not a birth experiment**. Give the hypothesis an already empty spherical wall at rest and the full load P_c=1/2 in ρ=c=1 units. [Cavitation Mechanics](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L217) gives Rayleigh inertia 4πR³ and later assumes a turning point and a closed wave. Do not assume either. No gas, spin or internal pressure. Test whether *fast deformation*, rather than the low pressure itself, can make a shell resist closure.

Use R₀ as length unit. Replace the collective quadratic kinetic term by H/(4π)=R³(√(1+q²)−1), q=canonical momentum/(4πR³), so wall speed v=q/√(1+q²). This reproduces the Rayleigh mass at low speed. It is a proposed single-coordinate kinetic law, not relativistic hydrodynamics. Compare no shear, permanent elastic shear and Maxwell memory with τc/R₀=.1,1,10. Use G=α=1/137.035999084. This is not a switch at De=1. The material has the full instantaneous elastic response, but memory of past strain relaxes. A permanent solid is a limiting control, not a glass transition law.

For an incompressible spherical neo-Hookean exterior relaxed at radius a, radial and hoop stretches are (r_ref/r)² and r/r_ref with r_ref³=r³+a³−R³. Integrating the radial stress difference gives outward pressure G[(a/R)⁴+4a/R−5]/2. Average over reference radii with exponential renewal, starting relaxed at a=1. Store M_j=⟨(a/R)^j⟩, j=1,3,4. Stored energy per 4π is W=GR³(5/3−2M₁+M₄−2M₃/3)/2. Renewal removes W/τ as heat. This finite-strain Maxwell extension is proposed, not Binyamin's derivation. The exterior is incompressible in the displacement ansatz; this tests radial mechanics, not signal causality or a pressure ceiling.

Integrate in ds=dt/R, with x=ln R. Then x′=v, q′=−3(√(1+q²)−1)+P_el−P_c, M_j′=(1−M_j)R/τ−jvM_j. **Correction:** the first fluid book failed (relative error .99999988). In `61048d8` I used the canonical force without subtracting 3qv for the moving R³ in q. Differentiating R³(γ−1) gives the corrected equation above; the speed-only control must obey γ−1=(R⁻³−1)/6. Record first |v|τ/R=1 (hoop rate proxy only), first elastic load balance, first inward-to-outward turn, peak speed, and total energy including P_c R³/3 and heat. Stop at first turn or R=0.001 (observation boundary only; do not infer disappearance). Compare two tolerances; require turn radii within 0.1%, relative energy error <10⁻⁶. A rebound is not a stable cavity. Check separately whether a static positive radius is even possible after memory renewal.

## Measurements

Run on tosh with NumPy and SciPy: `OPENBLAS_NUM_THREADS=1 nice -n 15 python collapse_lock.py > receipts/collapse-lock.json` from the shatter directory. [Solver](shatter/collapse_lock.py) · [Both tolerances](shatter/receipts/collapse-lock.json). Radius fractions of R₀; pressure ratios use the integrated elastic resistance, **not local hydrostatic pressure**.

| Memory τc/R₀ | Rate proxy reaches 1 | P_el=P_c | First turn | P_el/P_c at turn |
|---|---:|---:|---:|---:|
| No shear | — | — | none by .001 | — |
| .1 | .100 | .0764 | none by .001 | — |
| 1 | .679 | .247 | .00859 | 510,343 |
| 10 | .990 | .291 | .01966 | 44,207 |
| Permanent solid | — | .297 | .02158 | 33,668 |

Worst sampled relative energy error 5.35×10⁻⁹. Both tolerances agree on the events. The speed-only endpoint has 1−|v|≈1.8×10⁻¹⁷, evaluated by rationalizing the difference, not by claiming exact attainment. The analytical speed-only trajectory continues toward zero in finite time since |v|→1. No continuation through zero is used.

**Why equality is too late.** Once q<0, P_el≤P_c implies q′<0 in this model. Equivalently, dK=(P_el−P_c)dV; while the cavity shrinks, matching pressure only stops further kinetic energy gain. Braking needs excess resistance or an additional channel transferring momentum. If the hydrostatic pressure alone is bounded, deviatoric stress could be such a channel. The computed extreme stresses are an extrapolation of an unbounded solid, not evidence the source medium sustains them. At any fixed positive radius, finite Maxwell memory gives M_j→1 and P_el→0. A static lock therefore needs a lasting change of material state or another load-bearing degree of freedom. No such change follows from a rate crossing alone.

The next test for a proposed phase law is a load–hold–unload cycle on initially intact material: measure retained stress, energy radiated or stored, and whether unloading erases the stiff state. Do not prescribe zero wall speed, redirect velocity by hand, or assign a closed wave its action at birth.
