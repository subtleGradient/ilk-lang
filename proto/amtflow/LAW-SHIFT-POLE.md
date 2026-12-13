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

## Results · 2026-12-12

**The boosted inference is confirmed directly in the material frame.**
One normalization in the freeze was wrong, and correcting it makes the
match exact. About material rest with a generic uniform electric
displacement, the ξ time matrix of the T2 law becomes singular at a
finite wavenumber. As `k → k*` a root of the dispersion relation
diverges, and for `k > k*` modes grow exponentially. A purely magnetic
background avoids the singularity but carries a branch with `ω ∝ k²`
and unbounded speed.

### P1 · The cubic term (exact)

The phase average of the real `L₃` on plane waves equals `¼ x†K₃x` with

    K₃ = i (Λ ∧ b),   Λ = ℓk,   b = εσ₀ω²E₀ − ε(E₀·k)Σ + νσ₀ω(B₀×k).

This was checked at three frequencies with generic non-symmetric ℓ, ς,
E₀ and B₀. In the same convention `½w₀|ξ̇|²` gives `K = w₀ω²I`.
**Freeze correction:** the frozen `½iεσ₀(Λ∧E₀)` and `k* ≈ 2w₀/…` drop
this common ½. The correct time matrix is

    T(k) = M + T₀(F₀) + iεσ₀ (Λ(k) ∧ E₀),   k* = w₀/(εσ₀|ℓk̂ × E₀|)

at isotropic states.

`L₃` does not involve `a′₀`, so Gauss's law is unchanged by it. The
remaining time-matrix entries are constant `O(F₀)` terms (frame and
coefficient variations), plus `O(F₀²/k²)` from eliminating `a′₀`
(argued, not computed). For small fields `T` is positive at small k and
indefinite at large k, because `iεσ₀Λ∧E₀` has eigenvalues ±. So
`det T` vanishes at a finite k*.

### P2 · Below, at and above k* (exact plane block, `k ⊥ E₀`)

With `A = m² − (εσ₀|Λ||E₀|)²` and the cross term proportional to `Ω`,
the block is `AΩ² − m²k²(c_L²+c_T²)Ω + m²c_L²c_T²k⁴`.

* **Below k*:** both roots are positive. The rational instance has roots 1 and 1/9. Both Krein energies are **positive** (adjugate rule: at a root, `K₁₁K₂₂ = |K₁₂|²`, so `tr K` has the sign of `K₁₁`).
* **Approaching k*:** the high root `≈ B/A` diverges.
* **At k*:** the degree drops.
* **Above k*:** the product of the roots is negative, so there is a negative `Ω`. That is **exponential growth**, at a rate that diverges as `k → k*⁺`.

### P3 · Magnetic only

    det(k²) = k⁴[m²(1−c_L²)(1−c_T²) − g²k²].

This is negative above a threshold, giving a superluminal root, and
`det(Mk²) < 0` at large k for every M. The speeds are unbounded, with
`ω ≈ gk²/m`. There is no time-matrix singularity.

### P4 · Generic, not every field

The singularity needs `Λ(k) × E₀ ≠ 0` for some k. The magnetic branch
needs `Λ ∧ (B₀×k) ≠ 0`. Both vanish for `ℓ = 0`. For isotropic
`ℓ = λ_s s₀ I`, `Λ ∥ k`, so only `k ∥ E₀` escapes the electric
obstruction: a measure-zero set of directions.

### P5 · Boost match (exact jets)

For `λ = s, w = u` at fixed comoving state, the lab bracket in physical
velocity gives `|𝔅_V|/V → s₀|𝒟|` (within 0.1% at `t = 10⁻⁴`). So
`k′ = Vω_lab → w₀/(s₀|𝒟|)`, which **equals** the material-frame
`k* = w₀/(εσ₀s₀|E₀|)` at `σ₀ = 1`, `𝒟 = εE₀`. The comoving field is
held fixed. The lab displacement differs from `εE₀` by `O(V)` for
`E₀ ⊥ V`, which vanishes in the limit.

### P6 · Which shifts

| λ | Exact isotropic relaxed states | Frozen anisotropic memory (`ω ≫ 1/τ` only) |
|---|---|---|
| `λ(s)`, `λ(χ)`-type with `λ_s ≠ 0` | obstructed (finite-k pole, growth, magnetic branch) | obstructed |
| `λ(D)` | obstructed for `s₀ ≠ 1` (`ℓ = λ′(s₀−1)s₀ I`) | obstructed |
| `λ(Φ)` | **`ℓ = 0`: no `L₃`, survives this test** | `ℓ ≠ 0` (uniaxial `δΦ = −17/36·t` at the sampled memory), obstructed |

Anisotropic memory is not a stationary R1 state, so its row is a
frozen-coefficient statement only.

**What remains for `λ(Φ)`:** exact isotropic states pass every test made
so far. LAW-SOURCE-SHIFT's luminal jet tests also vanish there, because
`∇Φ = 0`. Shear, relaxation and heat drive reachable states away from
isotropy. The next check is whether R1's relaxation time keeps
anisotropy `≪` the obstruction scale, comparing `k*(Φ)` with `1/(c_Tτ)`,
or whether any finite shear with field is obstructed. Note also that
`k* ∝ 1/|E₀|` grows without bound as the field vanishes, so weak fields
push the pole to short wavelengths but never remove it.

### Receipt

```sh
tools/ilk-remote --lane amt-source --no-merge cake -- nice -n 10 env \
  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python -B proto/amtflow/shatter/law_shift_pole_check.py
```

2026-12-12, cake (Apple M4), one BLAS thread: **6/6 OK, first run**.
The ½-normalization error was in the frozen text, not in the checks.
The P1 test fixes the convention and P5 confirms it.

**Not computed exactly:** the `O(F₀)` and Gauss `O(F₀²/k²)` time-matrix
entries (only bounded, by structure); anisotropic directions other than
the sampled uniaxial strain; nonlinear evolution.
