# What holds the hole open?

2026-12-12 · Independent paper audit at `8c647c7`, sources `02617fb`. No new runs. **No demonstrated route yet.** The credible lead is formation by release. The missing result is a *localized outward stress* that survives the release in a quiescent, positively pressurized bath. I would test that in 2D before another 3D sweep.

## Three different successes

- [SPALL](SPALL-RESULTS.md) isolates collision-induced separation. Its late width matches `NE−2s`: adding .02 strain adds 1.28 spacings. Beyond separation the link supplies zero traction. Under positive applied pressure the work increases by `P dV` on widening; there is no opposing static force. The unstretched high-amplitude slit reclosed.
- [SRVOID](SRVOID.md) proves enclosure with bounded parcel speeds **in tension** (initial virials −.2631/−.2735). The +.00105 control never witnessed vacuum. A useful null: relaxing uniform mass to zero-pressure density `b=exp(−½)` leaves fraction `1−.46/b ≈ .242` free. Empty pixels exclude a unit kernel radius. Adding that radius back to the equivalent disk gives `π(√(A/π)+1)²/L² ≈ .206, .213` for the matched boxes (13.514/12² and 31.382/16²). Nearly constant fraction, despite identical launch energy. This is a geometric estimate, not a pressure measurement. Stored energy grew 5.132 → 9.124. Late kinetic activity could be distant waves or local support; a whole-box fraction cannot decide.
- [G35](G35-REFINE.md) is the relevant positive-pressure opening (nominal +.16). Qualification ends before the speed violation; complete closure is unproved. At peak, [rim owners](G35RIM.md) get only 1.8%/4.9% of inward demand from **all** tangential motion. The [grazing](GRAZE-RESULTS.md) 46.4% outlier came from weaker inward force, with circulation reversing under refinement. More launch angular momentum is a poor bet. These are designed releases, not generic formation rates.

## A stationary obstruction independent of shape

Take a bounded empty hole at rest in an infinite resting bath. First test ordinary steady barotropic Euler, no other stresses, slip and zero traction, connected irrotational exterior. Write momentum flux `Π=ρuuᵀ+pI` outside and zero inside. Across the wall `Πn=0`. Integrating the divergence of `(Π−P∞I)x` gives

    ∫ tr(Π−P∞I) dV = lim ∮ x·(Π−P∞I)n dA = 0

for a localized disturbance with vanishing outer moment. But Bernoulli and monotone density give `P∞−p = ∫[h,h∞] ρ dh ≥ ρ|u|²/2`. Thus the exterior trace is at most `(1−d/2)ρ|u|²` in dimension d, and the hole contributes **−d P∞ V**. Impossible for d ≥ 2 and P∞ > 0. Even a torus fails. The infinite 2D `1/r` vortex retains an outer moment and logarithmically divergent kinetic energy. A translating ring, rotational sheath, time-dependent stress or nonlocal material needs its own balance. This strengthens and narrows [my earlier wall argument](REVIEW-ASTRA.md); [radial balance](SHATTER-CLOSURE.md) alone allows co-rotation.

**Check the source separately.** [Nuclear Geometry 637–654](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637) imposes `div σ=0`, not Euler. Apply the same identity to `σ+P_c I`, extending σ by zero inside. Deviatoric strain has zero trace; the printed field stress has trace minus its field energy density. For zero outer moment it requires

    E_field = 3 P_c V + 3 ∫exterior (P_c − p_NG) dV.

If pressure only depletes, the field must carry **at least 3 P_c V**. Check for overpressure or a surviving far-field moment before using this bound: even a `1/r³` elastic stress can contribute. No such field energy follows from an empty mask. The [boundary condition](OPENING-TRACTION.md) is zero **total** traction, not setting a density pixel's pressure to zero.

[CM 193–201](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L193) and [559–563](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L559) distinguish material `v_s R/r` from phase `cR/r`. Ordinary constant-density radial inertia supplies only `αP_c`. Even weighting it by [the proposed inertia](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2701) gives `ρτ v_s² ∫₀¹ x dx/√(1−x²) = 2αP_c`, just 1.46% (x=R/r). This tests that term alone; the singularity is integrable. [Lean](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2531) **assumes** the amplified pressure budget. It supplies no missing force. [Tom's literal material-c wall](SHATTER-LEDGER.md#1-axioms-the-users-fixed) conflicts with this shear reading and is unreachable at finite canonical momentum. None of these releases establishes De-triggered birth.

## One cheap decision: measure signed support across the whole sheath

Use the [archived SRVOID states](SRVOID.md#reproduction) and [safe G35 cutouts](G35-RESULTS.md#replay) first. Around a fixed point remaining in vacuum, take the angular mean of the **compressive-positive momentum flux** Π. Include `pᵢ⊗vᵢ` (canonical momentum) and each pair's `Fᵢⱼ⊗(xᵢ−xⱼ)` distributed along its bond once. Integrate from an empty, bond-free inner circle to several outer radii B:

    S(B) = ∫ (Πθθ − Πrr) dr/r
    S(B) − Πrr(B) = d/dt ∫ g_r dr                 (g = momentum density).

This is angularly averaged radial momentum conservation in 2D. Use shell averages and the time-integrated identity, including endpoint momentum. Split coherent rotation, fluctuations, radial streaming **with minus sign**, and signed bond stress. Isotropic heat cancels; positive surface tension costs support. Measure outer normal pressure, anisotropy and incoming flux independently. Do not substitute initial EOS pressure or count an outgoing pulse as binding.

**Decision:** require a quiet positive outer plateau, support accumulated locally matching that load with no secular radial impulse, and restoration after both signs of a small radial displacement (outward response to compression, inward to expansion). If sampling or box size cannot resolve the budget, report unresolved. The only new launch I'd prioritize is the same compact SRVOID .30 release at `ρ̄=exp(−.34)` (nominal +.16), matched rest, then larger box and refinement only on a hit. Verify actual virial and keep launch extent fixed. At fixed velocities the coarse launch energy scales to `2.7672 × .712/.46 ≈ 4.28`; displacing area 13 against .16 costs 2.08 before interface and compression costs in a sharp-interface model. So the launch is not trivially underpowered by that test. No hole means this launch failed; no local balance means stop pursuing it as binding. A hit earns an independent packet test, not a particle claim.

There is already a causal obstruction for that proposed material: [relaxed bulk K=1](MEMVOID-FREEZE.md) and unit small-velocity inertia per mass give long-wave `a²=1/ρ̄` about rest, **a≈1.19c** at +.16 and **1.47c** at .46 in the continuum limit. Instantaneous finite-range forces do not enforce a signal cone. Even a mechanical hit needs a different causal closure; [perfect-fluid support](OPENING-SUPPORT.md) has its own obstruction. Respect the [singular boundary](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307) and [stop rule](AGENTS.md); no clipping or extrapolation through failure.
