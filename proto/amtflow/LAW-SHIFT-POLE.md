# T2 about material rest with a uniform field: does the time matrix go singular at finite k?

2026-12-12 · **OURS** · Completes [LAW-SHIFT-CONSTRAINTS K5](LAW-SHIFT-CONSTRAINTS.md#k5--frame) ·
Checks: `shatter/law_shift_pole_check.py`

## Freeze

*Frozen before any check below was written or run.*

**Background.** Material at rest, homogeneous, with a uniform field
`F̃₀` in the material frame (`E₀, B₀`). Constant `λ₀, σ₀`, `w₀ = σ₀u₀`,
`dw₀ = 0`. Two kinds of state:

* **Isotropic relaxed memory, any s.** This is an **exact** stationary SC-1 + R1 solution: `Y = I`, so there is no relaxation, and the field stress is uniform.
* **Anisotropic memory.** This is **not** stationary under R1 (memory relaxes at rate `1/τ`). It is treated as frozen, which is valid only for `ω ≫ 1/τ`.

**Quadratic action.** `δ₁F̃ = da − λ₀ dδw` is absorbed exactly by
`a′ = a − λ₀δw`. Since H₀ is constant, `H₀·dδ₂w` is a total derivative.
All remaining terms are of second degree in `(ω, k)`, **except**

    L₃ = H₀^{μν} δλ ∂_μ δw_ν = δλ[−εσ₀E₀·ξ̈ − εE₀·∇δσ + νσ₀B₀·∇×ξ̇],

with `δλ = −ℓ:∇ξ` and `δσ = −ς:∇ξ`. Its Hermitian symbol is

    K₃ = ½(N + N†),  N = i Λ(k) bᵀ,  Λ = ℓk,
    b = εσ₀ω²E₀ − ε(E₀·k)Σ + νσ₀ω(B₀×k),  Σ = ςk.

**Claims.**

* **P1.** The symbol formula equals the exact phase average of the real `L₃` on plane waves. Gauss's law (varying `a′₀`) is unaffected by `L₃`.
* **P2, electric.** The ξ time matrix is `T(k) = M + T₀(F₀) + ½iεσ₀(Λ∧E₀)` (a Hermitian, imaginary antisymmetric addition), with `M = w₀I` at isotropic states. When `Λ(k) × E₀ ≠ 0` its eigenvalues are `w₀ ± ½εσ₀|Λ×E₀|` plus `O(F₀²)`, so it is **singular at finite** `k* ≈ 2w₀/(εσ₀|ℓk̂×E₀|)`. Gauss elimination adds only `O(F₀²/k²)` to the time matrix and leaves the crossing intact for small fields (continuity: positive at small k, indefinite at large k). For the ξ-block pencil with `k ⊥ E₀`:
  * `k < k*`: all roots real, and the high root `→ ∞` as `k → k*⁻`, with **positive** Krein energy;
  * `k = k*`: the degree drops;
  * `k > k*`: a negative `Ω = ω²` root, i.e. exponential growth, whose rate diverges as `k → k*⁺`.
* **P3, magnetic only** (`E₀ = 0`). No time-matrix singularity. But the term `iωνσ₀Λ∧(B₀×k)` gives a branch with `ω ≈ g k²/w₀`, `g = ½νσ₀|ℓ||B₀|` for the aligned geometry. It is superluminal for `k² > w₀²(1−c_L²)(1−c_T²)/g²` and its speed is unbounded.
* **P4, exceptions.** The obstruction vanishes when `Λ(k) ∥ E₀` and `Λ ∧ (B₀×k) = 0` for every k, e.g. `Λ ≡ 0`. A generic field is enough; not every field.
* **P5, matching the boost.**
  * Isotropic `λ = λ(s)`: `ℓ = λ_s s₀ I`.
  * The lab-homogeneous bracket of LAW-SHIFT-CONSTRAINTS, converted to physical velocity V at a fixed comoving state, has `|𝔅_V|/V → s₀|𝒟|` for `λ = s`. So `k′ = Vω_lab → w₀/(s₀|𝒟|)`. Compare this with `k*` at `𝒟 = εE₀` (both at `σ₀ = 1`).
  * The factor-of-2 bookkeeping between `K₃`'s ½ and the bracket is checked exactly. Any mismatch reopens P2 or P5.
* **P6, coefficients.** At exact isotropic states:
  * λ(D) has `ℓ = λ′(D)(s₀−1)s₀I ≠ 0` for `s₀ ≠ 1`, so it is obstructed.
  * λ(Φ) has `ℓ = 0`, so no `L₃` term: it survives at isotropic states.
  * At frozen anisotropic memory, λ(Φ) has `ℓ ≠ 0`, so it is obstructed within the frozen approximation.

**Correction planned.** LAW-SHIFT-CONSTRAINTS K3 calls the homogeneous
mode a negative-energy mode at an energy maximum. That was the lab
Routhian energy at fixed label momentum and displacement, which depends
on the frame. Replace it with the material-frame Krein result from P2.
