# Independent check of the returning sonic pulse (AT200)

## Freeze

Audit the [AT200 draft](AMT-NULL-PHASE-PULSE.md), Git blob
`8a41a4cc90f7541b7e4a208faf824b4c2f23474c`. Check the signed
polarization against the [periodic law](AMT-NULL-PHASE.md).
Independently shoot from the leading edge with a rescaled acoustic
variable and match the trailing magnetic slope. Reject a spurious
singular root, missing profile correction, wrong sign or factor,
uncontrolled rate error, or incompatible exterior or field observable.
Compare with the projected inverse and test zero coupling and pulse
reversal. Exact linear analysis of the OURS comparison only; no run
or [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass for each fixed nonzero pulse

The trailing slope matches at the stated positive rate. The magnetic
profile reduces the growth coefficient even though its variation
across the pulse tends to zero. Both magnetic tails are present;
the acoustic tail can depend on cancellation.

### Signed equations and exterior data

Write `B=f(X)=F₀`, `m=B′`, `s=x−ct`, `c=1/√3`, `D=1−c²`.
The [front flux check](AMT-NULL-PHASE-FRONT-REVIEW.md) needs only
the gradient bound: the χ current has `jˣ−c j⁰=−c` for either
sign of X′. In the quadratic interaction `−B δF∧dt∧dY`,
`Y=δ(σ−φ)`, integration by parts leaves only the spatial derivative
of B. Equivalently the density `B b·∇Y` reduces to `−m b_x Y`
by magnetic divergence. With `b_x=∂z A` this gives `+m ∂z Y`
in the A equation and `−2m ∂z A` in the difference equation
(two opposite clock variations). For `exp(λt+ikz)`, `Y=−i√2 U`,
both right sides therefore have the same sign:

    −D A″−2cλ A′+(k²+λ²)A = √2 k m U,
    −6cλ U′+(k²+3λ²)U = √2 k m A.

The second spatial derivative cancels only in the second row.
Let `[L,R]` enclose the support, `H=√(λ²+Dk²)` and
`p±=(H±cλ)/D>0`. Decay requires `U(R)=0`, `A′(R)=−p+ A(R)`
and `A′(L)=p− A(L)`. Set `A(R)=1`: zero there would give the
zero solution by uniqueness. No condition on U at L is needed.

### Regular shooting calculation

Set `k=ε²`, `λ=r ε³`, `α=1/(6cr)`, `V=ε U/(√2 α)`. Then

    V′=q V−m A,                  q=ε α(1+3r²ε²),
    D A″=−2α ε m V−2cλ A′+(k²+λ²)A.

The initial data and coefficients extend analytically through ε zero
near each positive r (use `H=ε²√(D+r²ε²)`). On the fixed interval
the iterated integral series converges uniformly by the exponential
series bound. Thus `V=−B+O(ε)` and `A=1+ε h+O(ε²)` in C¹.
From the right slope and the second row,

    D h″=2α m B,      h′=α B²/D,      h(R)=0.

In particular the order ε slope vanishes at **both** ends. Integrating
the first row against B removes the need to compute the next V:

    ∫ m V = −q ∫ B V − (1/2) ∫ B² A′
          = ε α ∫ (B²−B⁴/(2D)) + O(ε²).

The second term is the profile feedback. Integrating the magnetic
row backwards gives the analytic mismatch

    D [A′(L)−p− A(L)] / ε²
      = −2√D + 2α² ∫ (B²−B⁴/(2D)) + O(ε).

Here the drift and mass terms before division are O(ε⁴). The
constant exterior contribution uses **both** slopes. The limiting
zero satisfies

    r₀² = ∫ (B²−B⁴/(2D)) / (36 c² √D).

It is positive since `B²≤1/16<2D`; the mismatch derivative there is
`−4√D/r₀`. This proves local real analytic continuation without any
positivity assumption on m. Replacing X by −X flips U alone; spatial
reflection of the pulse also preserves the leading integral. For
`B≡0` the free decaying solutions cannot match, and the expansion
near a positive root no longer applies.

### Pole, error and observable

In the draft's integral equation the ordered inner primitive on the
input side is B, whereas on constant input the remaining integral
ahead is `−B`. With `w=mB`, the residue `C 1⊗w`, `C=α/√D`,
squares to zero. Subtracting the value at one point removes all
output-independent terms, leaving O(ε) in sup operator norm on the
bounded triangle. The derivative in s of the draft's first profile
correction is `C B²/√D=h′`, independent of normalization. Feeding
it back gives `C ∫ w h=−C α ∫ B⁴/(2D)`, as in shooting.

After the removable pole the scalar right side at ε zero is
`r₀²/r²`; its absolute r derivative is at least `1/(4r₀)` on
`[r₀/2,2r₀]`. Comparing at the continued root first in ε, then in r,
gives `|λ−r₀ k^(3/2)|≤4r₀ M k²` with the draft's finite derivative
bound M. This is pulse-dependent, not an explicit onset threshold.

Uniform closeness to one gives `|b_x|≥k/2` in peak amplitude on
the interval. Together `b_z=−A′`, `E_y=−λ A+c A′` enforce induction
and both divergence constraints. The right and left magnetic rates
are respectively `p+` and `p−`, both `k/√D+O(k^(3/2))`. Behind,
`U=U(L) exp(q(s−L))` with `q=√k/(6cr₀)+O(k)`; ahead U vanishes.
Growth follows the pulse in bath time. The [work exchange](AMT-NULL-PHASE-TRAVEL.md#3-energy-source-and-scope)
uses `∂t B=−c m`; the prepared planar background supplies energy.
This establishes neither finite transverse energy nor excitation
from zero perturbation.
