# SC-1 relativistic tangent: preregistration

Frozen 2026-12-12, **before** any relativistic tangent was computed. The only prior numbers are the isotropic closed forms in [CAUSAL-MATERIAL](CAUSAL-MATERIAL.md), which were assumed there rather than derived. Results go in [SC1-TANGENT.md](SC1-TANGENT.md). Code: `shatter/sc1_tangent.py` and `shatter/sc1_tangent_check.py`. Diagnostic only: no physical promotion and no time integration. Thermodynamic admissibility belongs to another agent.

## Correction carried in

CAUSAL-MATERIAL called e₀ = ρ_τc² the "rest-mass reading". That is wrong, and the correction is fixed here before any results. In SC-1 as written, e(s) = s(½ + ½s) with s = n/n₀. At the reference state its total energy is e₀ = 1 = ρ_τc². Its **conserved rest mass** per reference particle is lim_{s→0} e/s = ½, so the rest-mass density at n₀ is ½ρ_τ, and the other ½ is internal energy at rest. Both readings are carried as separate labelled variants:

| Variant | e_vol(s) | Total energy at rest e₀ | Conserved rest mass m = lim e/s | Enthalpy at rest w₀ |
|---|---|---:|---:|---:|
| **SC-1a** (as stated) | s(½ + ½s) | 1 | ½ | 3/2 |
| **SC-1b** (rest mass ρ_τ) | s(1 + ½s) | 3/2 | 1 | 2 |

Both have p = s e′ − e = P_c s², with P_c = ½ (CM 154, CM 1145 K = 2p). Units: c = ρ_τ = n₀ = 1.

## Model family E (OURS, labelled)

Flat spacetime, η = diag(−1, 1, 1, 1). Body coordinates ψ^A(x); h^{AB} = η^{μν}∂_μψ^A ∂_νψ^B. Frozen natural-state metric γ_AB, with det γ = 1 (Maxwell memory is deviatoric).
- Elastic tensor X = hγ (mixed).
- s = √det X = n/n₀.
- X̂ = s^{−2/3} X.

Rest-frame energy density per unit rest volume:

e(h; γ) = e_vol(s) + μ(s) Φ(X̂),  μ(s) = 2α p(s) = α s²  (CM 1145).

Shear invariants, all normalized so that small-strain deviatoric Cauchy stress is 2μ ε_dev:
- **Φ_N (primary)** = ½(tr X̂⁻¹ − 3), neo-Hookean in C̄;
- Φ_I = ½(tr X̂ − 3);
- Φ_M = ½(Φ_N + Φ_I).

Only Φ_N can decide. Φ_I and Φ_M are reported as sensitivity and are never chosen by outcome. Nothing in the family is fitted.

## Field equations and two derivation routes

L = −e(h). The material equations are ∂_μ(∂L/∂ψ^A_μ) = 0. The stress-energy tensor is T_μν = 2 ∂e/∂h^{AB} ψ^A_μ ψ^B_ν − e η_μν, which is pressure-positive and has T₀₀ = e at rest. On a homogeneous background, with ξ = (−ω, k):

- **R-EL:** principal symbol M^{μρ}_{AC} ξ_μ ξ_ρ, with M the Hessian of L in ψ_μ.
- **R-T:** principal symbol of ∂_μ T^μ_ν, computed from T(ψ_μ) on its own.

Requirement: R-T = ±ψ̄^A_ν × (R-EL symbol), as the Noether identity requires, with relative residual ≤ 10⁻⁷. Characteristics are the ξ where the symbol is singular.

**Hypothesis H-M (memory).** The relaxation rate u·∂γ = f(h, γ) is algebraic in (h, γ). The principal symbol is then block-triangular. It gives the frozen-γ elastic characteristics plus u·ξ = 0 (material worldlines). If H-M fails, nothing here about memory carries over.

## Criteria at one state

In the rest frame, M^{0i} = 0 and ω² solves det(Q(k) − ω² M⁰⁰) = 0.

- **H (hyperbolic):** M⁰⁰ is positive definite, and Q(k̂) is positive definite for every sampled unit k̂.
- **C (causal):** max ω² over sampled k̂ ≤ 1. Numerical tolerance 10⁻⁹. A violation is called only beyond 10⁻⁷.

The sample is 1,200 hemisphere directions plus local refinement of the worst direction. A failure in one direction is a valid counterexample. A pass is sampled evidence, not a proof.

## States

- **Isotropic grid:** s ∈ {0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.85, 1, 2, 8, 32, 64}.
- **Capacity set S_cap:**
  - s ∈ {0.05, 0.1, 0.2, 0.35, 0.5, 0.7, 0.85, 1}. Above s = 1 the static pressure exceeds the CM ceiling P_c.
  - Isochoric elastic strain X̂ = exp(2r D(θ)), where D(θ) is the unit traceless diagonal with Lode angle θ = jπ/24, j = 0…47.
  - r rises from 0 until the largest principal deviatoric rest-frame stress magnitude reaches αP_c (CM 155 shear capacity), or until log-strain norm 2r = 2 (a declared cap, reported if it binds).
  - **S_loc** uses the local capacity α p(s) instead. It is a subset of S_cap.
- **Outer diagnostic set**, used only to locate obstructions and never for admission: the same angles out to log-strain norm 3, at s ∈ {0.05, 0.2, 1, 8, 64}.
- **Memory:** γ = exp(2q D(θ′)) with q ∈ {0.3, 1}. States with the same X̂, s must give identical rest-frame speeds. The relaxed state X = I with γ ≠ I must give the rest spectrum.

## Exact controls, run first

1. Isotropic rest speeds for 1a and 1b against c_L² = (K + 4μ/3)/w and c_T² = μ/w, with K = 2p (tolerance 10⁻⁸).
   - Expected 1a: c_L = 0.82046, c_T = 0.069749.
   - Expected 1b: c_L² = (1 + 4α/3)/2, c_T² = α/2.

   The isotropic formula is the hypothesis being tested, not an input.
2. Stiff fluid e = P_c s², μ = 0: c_L = 1 at every s, and no transverse stiffness.
3. The inertia M⁰⁰ pushed forward equals e δ + T.
4. R-EL against R-T (above).
5. Boost covariance for β ∈ {0.3, 0.6, 0.9, 0.99} along x and along a fixed oblique direction:
   - lab characteristic covectors map to rest-frame characteristics;
   - the lab maximum speed is ≤ 1 exactly when the rest maximum is ≤ 1;
   - the longitudinal speed along the boost composes as (c_L + β)/(1 + βc_L).
6. Frozen natural-state invariance (above).
7. Planted errors that must be caught:
   - inertia without the stress term, e δ instead of e δ + T;
   - a shear modulus off by a factor of 2.

## First obstruction

For each variant (1a, 1b) with Φ_N, the scan order is:
1. controls;
2. the isotropic grid, ascending;
3. S_cap, ascending r at each (s, θ);
4. the outer set.

The first obstruction is the first H or C failure, reported with (s, θ, r, criterion, direction).
- **Inside S_cap:** any failure is an obstruction *within source capacity*.
- **Outside S_cap:** a failure is a limit on the extension, not a rejection of SC-1 within capacity.

Φ_I and Φ_M are scanned the same way and reported separately.

## Decision

SC-1 (variant 1a or 1b) passes this gate if Φ_N has no H or C failure on S_cap and every control passes. Passing means only that **this labelled extension** has causal, hyperbolic characteristics at sampled states within capacity. It does not mean:
- uniqueness of the extension;
- thermodynamic admissibility;
- correctness of the velocity-load or field channels;
- moving faces or global existence.

A control failure stops the run with no verdict.
