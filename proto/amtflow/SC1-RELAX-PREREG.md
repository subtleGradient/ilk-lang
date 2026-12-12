# SC-1 natural-memory relaxation: exact-check freeze

2026-12-12 · PROPOSED R1, before writing or running its checks. Scope:
smooth, single-current material in the primary `Φ_N` law of
[SC1-TANGENT](SC1-TANGENT.md), both [mass variants](SC1-ENERGY.md),
under H-M. No time stepping, search, fitted constants or capacity rescan.

## Candidate fixed in advance

In the tangent notation, let `C=s^(2/3) h⁻¹`, `Y=γ⁻¹C`, `Φ_N=(tr Y−3)/2`,
`μ=αs²`. Use positive definite `γ` of determinant one. With proper-time
derivative `D=u·∇` and the [CM 826–828](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826)
shear time `τ=t_r=r_e/c`, test just

    τ Dγ = C − γ tr(Y)/3,
    Q = μ tr[(dev Y)²]/(2τ),      s Dχ = Q,
    e = (m+χ)s + s²/2 + μ Φ_N,   m=½ or 1.

`χ≥0` is comoving heat per conserved unit, no conduction or thermal
pressure. Allow any differentiable caloric relation with positive
temperature and positive heat capacity; no calibrated entropy scale.
Evolve by projected total momentum conservation, the body map and the
two displayed rates. Do not assume the frozen homogeneous Euler–Lagrange
equation when the internal variables vary in space.

## Admission criteria

All require derivations. Algebraic controls use exact rationals, with
no tolerance. A failed identity or missed planted error stops admission;
report any instrument repair before a rerun.

1. Prove symmetry, positive definiteness and unit determinant preservation,
   objectivity (including material relabelling preserving reference volume),
   stationarity exactly at elastic isotropy, and relaxation at held strain.
2. Derive the sign, factor and observer of the lost power from the primary
   energy. Show total covariant energy-momentum conservation including
   gradients of the internal variables, entropy production and the exact
   held-strain heat budget. Identify any extra thermal assumptions.
3. Derive the proper-time linear Maxwell equation for deviatoric Cauchy
   stress and both storage and loss moduli. No bulk damper. Check the
   linear modes about equilibrium and distinguish them from wave fronts.
4. Account for the heat in the frozen acoustic tensor and inertia, and
   for the extra material characteristics. A claim about causality may
   only transfer at the **same cold state** for which the cold symbol
   meets the tangent conditions. No global or nonlinear stability claim.

## Controls

* Check the pinned TeX and Lean blobs. Use both masses, `α=1/137`,
  `τ=3` in test time units, `χ=0, 1/7`, and densities `s=1, 1/8`.
  Include relaxed states at nonidentity memory and noncommuting `h,γ`
  built with independent rational simple shears. Use a nonorthogonal
  determinant-one body transformation, spatial rotation and Lorentz boost.
* Check trace, dissipation, stress, heat and entropy identities. Include
  compressional work and a manufactured spacetime jet with nonuniform
  memory and heat. Require zero four-divergence in rest and boosted frames.
* Check the infinitesimal Maxwell coefficient, the complex modulus at
  nonzero frequency and the hot-minus-cold principal terms. Check that
  reversing the rate, omitting its trace projection, dropping heat, and
  ignoring its inertia give detectable failures on appropriate controls.

Run single-threaded with `tools/ilk-remote --lane amt-sc1-relax --no-merge
cake -- nice ...` (tosh fallback). Report in [SC1-RELAX](SC1-RELAX.md).
No conclusion on field feedback, fracture or the physical origin of heat.
