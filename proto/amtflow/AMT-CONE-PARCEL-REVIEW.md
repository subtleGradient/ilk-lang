# Independent audit of AT279 · material parcels

## Freeze

Target: [AT279](AMT-CONE-PARCEL.md), working blob
`5bf274cb42ca5d5f4c05a2da2bfc9d90ba4aa937` seen at `e530abc`.
Analytic only. Check the raised current against its source convention,
including a rest-frame sign test and the integrating factor. Test the
zero extension at arbitrary vacuum sets and identify what could escape
the classical balance. Rebuild the annular estimate from the launch
hypotheses and test the time endpoints, infinite mass and sign of the
required source. Flag any conclusion needing stronger assumptions.

## Verdict · passes for nonzero load

The signs, sufficient vacuum regularity and infinite-content bound
check out. Read “nonzero history” as **positive load on a set of
positive spacetime measure**. The estimate detects neither a choice of
axis at zero load nor an independently supplied skew field there.
The quantitative sink statement requires a measure divergence. Even
without that hypothesis, a nonnegative distribution is a positive
Radon measure, so the exclusion of nonnegative divergence still holds.

### First-index sign check

Use the [raised slots](AMT-CHANNELS.md#force-energy-and-moving-faces)
and [symmetric deviation](AMT-CONE-TRACE.md), signature `−+++`.
Choose one inertial frame instantaneously at rest, **after**
differentiation. Here `∂μu⁰=0`, `∂₀V⁰=aᵢVⁱ` by orthogonality,
and differentiating `Ωⁱ⁰=Ωⁱʲuʲ/u⁰` gives
`∂ᵢΩⁱ⁰=Ωⁱʲ∂ᵢuʲ`. Thus the energy column of conservation reads

    0 = ∂₀e + (e+p)∂ᵢuⁱ − α(∂ᵢVⁱ + Ωⁱʲ∂ᵢuʲ).

In particular the slip term inside parentheses is `∂·V−a·V`.
For `Ω¹²=B`, `∂₁u²=κ`, `∂₂u¹=−κ` and no other spatial
wedge entries, the wedge contributes `+2αBκ` to material power.
Freezing the rest-frame zero `Ωⁱ⁰` before differentiation loses it;
transposing the current reverses it. Since `e+p=(1−q²)/q`,
`d log n/de=1/(e+p)` gives `n=√(1−q²)` at unit normalization.
The multiplier of power is `dn/de=q/n>0` on load. Thus for positive
α and projected solenoidal slip, aligned wedge and vorticity produce
parcels rather than remove them.

### Vacuum and weak balance

Adding the background to the lowered symmetric deviation gives
rest eigenvalues `−q,1/q,1/q,1/q`; the determinant therefore recovers
`q` smoothly from the tensor even at ordinary vacuum. On load let
`f=q(ρ+p)=n²γ²` and `gᵢ=q mᵢ=f wᵢ`. The time and spatial
components are `√f` and `gᵢ/√f`. On interior compact boxes the
nonnegative C¹,¹ functions `h=f,f±gᵢ` obey `|Dh|²≤K h` by Taylor
descent (enlarge the Hessian bound so the step stays inside a larger
box). Since `h≤2f`, both `Df` and `Dgᵢ` are `O(√f)`. In particular

    |D(gᵢ/√f)| ≤ |Dgᵢ|/√f + |gᵢ| |Df|/(2 f^(3/2)) = O(1).

Both components tend to zero at any zero of f. On a segment crossing
vacuum, bound each endpoint by its distance to the nearest intervening
zero times the same derivative bound. This proves local Lipschitz
continuity regardless of the number of crossings. At density points
of the zero set where j is differentiable its derivative vanishes.
Hence no boundary measure survives, and no separate limit of `q/n`
is needed. For piecewise smooth data a jump instead contributes
`[j]·ν` per interface area with normal from minus to plus; a loss
there counts even if the classical production is zero on both sides.

### Escape and time cuts

Use the same stationary bath center for both
[AT137 bounds](AMT-CONE-LAUNCH.md#1-boundary-condition-and-estimate)
and [charged velocity](AMT-CONE-DRIFT.md#1-which-velocity-is-charged).
Write `P_R=∫_{t>0,r>R} p/r` and `∫_{t>0,r≤R}ρ≤KR`.
On the spacetime annulus `R<r<2R`, `∫ρ≤2KR`, `∫p≤2R P_R`.
Since `f=qρ+e≤2ρ` and `|w|²≤Cp`, Cauchy–Schwarz gives

    ∫ |j_sp·∇χ_R| ≤ 2c₀ √(2CK P_R) → 0,
    ∫₀^∞ N_R² dt ≤ 4KR |B_{2R}|.

Only the first bound needs to vanish. The second gives late Lebesgue
cuts with arbitrarily small content **at fixed R**. For ordinary
endpoints `s<T`, testing `σ=∂·j` gives

    N_R(s) + ∫_(s,T) χ_R dσ⁺
      = N_R(T) + ∫_(s,T) χ_R dσ⁻ − ∫_(s,T) j_sp·∇χ_R dx dt.

Drop the positive term before sending T along those cuts. This avoids
subtracting infinite variations. Take one scaled nonincreasing cutoff
profile and dyadic R, intersecting the full-measure sets of ordinary
starting cuts. Monotone convergence then yields the claimed lower
bound on future negative variation, even for infinite initial content.
There is no assertion at the launch itself without a parcel trace.
The [interior energy estimate](AMT-CONE-INTERIOR.md) alone would
miss the pressure tail that makes the first bound vanish.
